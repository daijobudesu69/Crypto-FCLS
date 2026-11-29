"""FCL paper bot — LOCAL catch-up runner (dipakai selama repo GitHub Crypto-FCL diblokir).

    python -I run_local.py                  # proses dari run terakhir sampai sekarang, lalu tulis FCL_LOGBOOK.md
    python -I run_local.py --logbook-only   # tulis ulang FCL_LOGBOOK.md saja

Logika = kode bot asli (fclbot/strategy.py, paper.py, ledger.py, bootstrap.py), tidak diubah.
Bedanya dengan bot GitHub:
  * Waktu diproses mundur (catch-up) pada grid 10 menit memakai candle 5m HYPE yang sudah close:
    stop dicek tiap 10 menit, funding + mark tiap jam, rebalance tepat 08:20 UTC.
  * Funding Binance untuk sinyal F14 diisi dari arsip premium index harian (fclbot.bootstrap),
    karena rekaman predictedFundings tiap 10 menit tidak ada. Arsip satu hari terbit setelah hari itu selesai.
  * Tidak ada Telegram / Google Sheets (secret ada di GitHub, tidak disalin ke lokal).
Checkpoint awal: state clone lokal terakhir (2026-11-22 00:05 UTC).
Candle 5m HYPE hanya tersedia ~17 hari ke belakang: jalankan minimal sekali per 2 minggu.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

import pandas as pd  # noqa: E402

from fclbot import bootstrap, config, ledger, paper, store, strategy  # noqa: E402
from fclbot.hype import InfoClient  # noqa: E402

UTC = dt.timezone.utc
META = os.path.join(ROOT, "state", "local_runner.json")
LOGBOOK = os.path.join(ROOT, "FCL_LOGBOOK.md")
LOG_FROM = "2026-11-22"
STEP = dt.timedelta(minutes=10)


def floor10(t: dt.datetime) -> dt.datetime:
    return t.replace(minute=t.minute - t.minute % 10, second=0, microsecond=0)


def load_meta() -> dict:
    if os.path.exists(META):
        return json.load(open(META, encoding="utf-8"))
    eq = store.read("equity")
    last = dt.datetime.fromisoformat(eq[-1]["time_utc"])
    return {"last_t": floor10(last).isoformat(), "runs": []}


def main() -> None:
    cfg = config.load()
    p = cfg.strategy
    import yaml
    mode = (yaml.safe_load(open(os.path.join(ROOT, "control", "bot.yaml"), encoding="utf-8")) or {}).get("mode", "off")
    if mode != "paper":
        print(f"control/bot.yaml mode={mode!r}: runner tidak memproses apa pun"); write_logbook(cfg); return
    meta = load_meta()
    last_t = dt.datetime.fromisoformat(meta["last_t"])
    now = floor10(dt.datetime.now(UTC) - dt.timedelta(minutes=5))   # last fully closed 5m bar
    if now <= last_t:
        print("tidak ada yang perlu diproses"); write_logbook(cfg); return
    if (now - last_t) > dt.timedelta(days=16):
        raise SystemExit(f"jeda {now - last_t} > 16 hari: candle 5m HYPE sudah tidak lengkap, catch-up dibatalkan")

    # 1) funding Binance (arsip premium index) untuk hari yang sudah selesai
    d0 = min(last_t.date() - dt.timedelta(days=1), now.date() - dt.timedelta(days=3))
    days = [d0 + dt.timedelta(d) for d in range((now.date() - d0).days)]
    n_boot, complete = bootstrap.fill(cfg, days, bootstrap.known_intervals(), now, log=lambda *_: None)

    # 2) data HYPE
    info = InfoClient(cfg.hype["info_url"], cfg.hype["weight_per_minute"])
    s1d = int((now - dt.timedelta(days=p["min_history_days"] + 40)).timestamp() * 1000)
    s5 = int((last_t - dt.timedelta(minutes=30)).timestamp() * 1000)
    c1d, c5, failed = {}, {}, []
    for c in cfg.coins:
        try:
            c1d[c] = info.candles(c, "1d", s1d, include_open=True)
            c5[c] = info.candles(c, "5m", s5, include_open=True).set_index("ts")
        except Exception as e:  # noqa: BLE001
            failed.append(c); c1d[c] = None; c5[c] = None
            print(f"candle {c} gagal ({type(e).__name__})")
    if len(failed) > 0.2 * len(cfg.coins):
        raise SystemExit(f"candle gagal {len(failed)} koin, coba lagi nanti")

    fund_cache: dict = {}

    class Funding:  # fundingHistory HYPE, diambil sekali per koin
        def funding_history(self, coin, start_ms, end_ms):
            if coin not in fund_cache:
                fund_cache[coin] = info.funding_history(coin, s5 - 7 * 86_400_000, int(now.timestamp() * 1000))
            return [(t, r) for t, r in fund_cache[coin] if start_ms <= t <= end_ms]

    fi = Funding()

    def mids_at(t: dt.datetime) -> dict:
        """Close bar 5m terakhir yang sudah selesai sebelum t; koin tanpa bar 1 jam terakhir dianggap hilang."""
        out = {}
        for c, df in c5.items():
            if df is None or df.empty:
                continue
            sub = df.loc[: t - dt.timedelta(minutes=5)]
            if len(sub) and (t - sub.index[-1].to_pydatetime()) <= dt.timedelta(hours=1):
                out[c] = float(sub.iloc[-1]["close"])
        return out

    st = paper.load(cfg.paper["equity0"])
    cost, min_order = cfg.paper["cost_per_side"], cfg.paper["min_order_usd"]
    h, m = cfg.rebalance_hm
    n_reb = n_stop = 0
    t = last_t + STEP
    while t <= now:
        mids = mids_at(t)
        for coin, pnl in paper.stops(st, mids, p, cost, t):
            n_stop += 1
            print(f"STOP {coin} {t:%Y-%m-%d %H:%M} pnl {pnl:+.2f}")
        for coin in paper.close_missing(st, mids, cost, t):
            print(f"CLOSE (hilang dari HYPE) {coin} {t:%Y-%m-%d %H:%M}")
        day = t.date().isoformat()
        if t.hour == h and t.minute == m and st.get("last_rebalance_day") != day:
            cut = pd.Timestamp(t.date(), tz="UTC")
            candles = {c: (df[df.ts < cut].reset_index(drop=True) if df is not None else None) for c, df in c1d.items()}
            f = ledger.f14(t, p["funding_days"])
            book = strategy.targets(candles, f, st["equity"], set(st["banned"]), p)
            paper.funding(st, fi, t)
            paper.mark(st, mids)
            n = paper.rebalance(st, book.weights, mids, cost, min_order, t)
            st["banned"] = []
            st["last_rebalance_day"] = day
            for row in book.table:
                store.append("targets", {"day": day, **row}, mirror=False)
            store.append("equity", {"time_utc": t.isoformat(timespec="seconds"), "event": "rebalance",
                                    **paper.snapshot(st)}, mirror=False)
            rows = ledger.rows_in_window(t, p["funding_days"])
            boot = sum(r["source"] == "bootstrap" for r in rows)
            meta.setdefault("rebalances", []).append({"day": day, "k": book.k, "N": book.n_universe, "orders": n,
                                                      "bootstrap_share": round(boot / max(1, len(rows)), 3),
                                                      "note": book.note})
            n_reb += 1
        if t.minute == 0:
            paper.funding(st, fi, t)
            paper.mark(st, mids)
            st["last_equity_hour"] = t.strftime("%Y-%m-%dT%H")
            store.append("equity", {"time_utc": t.isoformat(timespec="seconds"), "event": "mark",
                                    **paper.snapshot(st)}, mirror=False)
        t += STEP

    paper.save(st)
    meta["last_t"] = now.isoformat()
    meta.setdefault("runs", []).append({"run_utc": dt.datetime.now(UTC).isoformat(timespec="seconds"),
                                        "processed_to": now.isoformat(), "rebalances": n_reb, "stops": n_stop,
                                        "bootstrap_rows": n_boot, "archive_days": [d.isoformat() for d in complete],
                                        "candle_failed": failed})
    json.dump(meta, open(META, "w", encoding="utf-8"), indent=1)
    write_logbook(cfg)
    s = paper.snapshot(st)
    print(f"OK sampai {now:%Y-%m-%d %H:%M} UTC | rebalance {n_reb} | stop {n_stop} | equity {s['equity']:.2f} "
          f"| L/S {s['n_long']}/{s['n_short']}")


# ----------------------------------------------------------------------------- logbook
def _tbl(rows: list[dict], cols: list[str]) -> str:
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        out.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    return "\n".join(out)


def _n(x, d=4):
    try:
        return f"{float(x):.{d}f}"
    except (TypeError, ValueError):
        return str(x)


def write_logbook(cfg) -> None:
    st = paper.load(cfg.paper["equity0"])
    meta = json.load(open(META, encoding="utf-8")) if os.path.exists(META) else {}
    eq = [r for r in store.read("equity") if r["time_utc"][:10] >= LOG_FROM]
    orders = [r for r in store.read("orders") if r["day"] >= LOG_FROM]
    stops = [r for r in store.read("stops") if r["time_utc"][:10] >= LOG_FROM] if os.path.exists(store.path("stops")) else []
    targets = [r for r in store.read("targets") if r["day"] >= LOG_FROM]
    s = paper.snapshot(st)
    eq0 = st["equity0"]
    base = float([r for r in store.read("equity") if r["time_utc"] < LOG_FROM + "T00:10"][-1]["equity"])

    md = ["# FCL — logbook paper trading (runner lokal)", "",
          f"Update terakhir: **{meta.get('last_t', '?')[:16]} UTC**. Mulai paper 2026-10-24 18:11 UTC, modal {eq0:.0f} USD.",
          "",
          "> Repo GitHub `daijobudesu69/Crypto-FCL` diblokir sejak 2026-11-24. Mulai 2026-11-22 00:05 UTC "
          "(checkpoint clone lokal) bot dijalankan **lokal** dengan kode asli via `run_local.py`. "
          "Sinyal funding Binance diisi dari arsip premium index harian (bukan rekaman predictedFundings), "
          "harga dari candle 5m HYPE. Rekaman asli bot GitHub 22–24 Nov tidak bisa diakses, jadi angka sejak 22 Nov "
          "bisa sedikit berbeda dari yang akan dicatat bot GitHub.", "",
          "## Ringkasan", "",
          _tbl([{"metrik": k, "nilai": v} for k, v in [
              ("Ekuitas", f"{s['equity']:.2f} USD"),
              ("Return sejak start", f"{(s['equity'] / eq0 - 1) * 100:+.2f}%"),
              ("Return sejak 22 Nov (runner lokal)", f"{(s['equity'] / base - 1) * 100:+.2f}%"),
              ("Puncak / drawdown", f"{s['peak']:.2f} / {s['dd_pct']:.2f}%"),
              ("PnL harga (kumulatif)", f"{s['price_pnl_cum']:+.2f}"),
              ("Funding (kumulatif)", f"{s['funding_cum']:+.2f}"),
              ("Fee (kumulatif)", f"-{s['fees_cum']:.2f}"),
              ("Long / short", f"{s['n_long']} / {s['n_short']}"),
              ("Gross / net exposure", f"{s['gross']:.2f} / {s['net']:+.2f}")]], ["metrik", "nilai"]), "",
          "## Ekuitas harian (00:00 UTC) dan rebalance", ""]
    daily = [r for r in eq if r["event"] == "rebalance" or r["time_utc"][11:16] == "00:00"]
    if eq and (not daily or daily[-1] is not eq[-1]):
        daily.append(eq[-1])                      # mark terakhir
    md.append(_tbl([{"time_utc": r["time_utc"][:16], "event": r["event"], "equity": _n(r["equity"], 2),
                     "dd_pct": _n(r["dd_pct"], 2), "n_long": r["n_long"], "n_short": r["n_short"],
                     "price_cum": _n(r["price_pnl_cum"], 2), "funding_cum": _n(r["funding_cum"], 2),
                     "fees_cum": _n(r["fees_cum"], 2)} for r in daily],
                   ["time_utc", "event", "equity", "dd_pct", "n_long", "n_short", "price_cum", "funding_cum", "fees_cum"]))
    md += ["", "## Posisi terbuka", ""]
    pos = []
    for c, q in sorted(st["positions"].items(), key=lambda kv: (kv[1]["qty"] > 0, kv[0])):
        pos.append({"coin": c, "side": "long" if q["qty"] > 0 else "short", "qty": _n(q["qty"], 6),
                    "entry_px": q["entry_px"], "last_px": q["last_px"], "notional": _n(abs(q["qty"]) * q["last_px"], 2),
                    "uPnL": _n(q["qty"] * (q["last_px"] - q["entry_px"]), 2), "opened_utc": q["opened_utc"][:16]})
    md.append(_tbl(pos, ["coin", "side", "qty", "entry_px", "last_px", "notional", "uPnL", "opened_utc"]))
    md += ["", "## Rebalance harian (08:20 UTC = 15:20 WIB)", ""]
    reb = {r["day"]: r for r in meta.get("rebalances", [])}
    rows = []
    for day in sorted({r["day"] for r in targets}):
        tt = [r for r in targets if r["day"] == day]
        oo = [r for r in orders if r["day"] == day]
        rows.append({"day": day, "k": reb.get(day, {}).get("k", ""), "universe": reb.get(day, {}).get("N", len(tt)),
                     "long": ", ".join(r["coin"] for r in tt if r["side"] == "long"),
                     "short": ", ".join(r["coin"] for r in tt if r["side"] == "short"),
                     "masuk": ", ".join(r["coin"] for r in oo if r["kind"] == "open"),
                     "keluar": ", ".join(r["coin"] for r in oo if r["kind"] == "close"),
                     "porsi_bootstrap": reb.get(day, {}).get("bootstrap_share", "")})
    md.append(_tbl(rows, ["day", "k", "universe", "long", "short", "masuk", "keluar", "porsi_bootstrap"]))
    md += ["", f"## Logbook order (sejak {LOG_FROM})", ""]
    md.append(_tbl([{**r, "qty": _n(r["qty"], 8), "px": r["px"], "notional": _n(r["notional"], 8), "fee": _n(r["fee"], 8)}
                    for r in orders], ["time_utc", "day", "coin", "side", "kind", "qty", "px", "notional", "fee", "reason"]))
    md += ["", "## Stop", ""]
    md.append(_tbl(stops, ["time_utc", "coin", "entry_px", "trigger_px", "fill_px", "pnl"]) if stops else "Belum ada stop sejak 22 Nov.")
    md += ["", "## Riwayat run lokal", ""]
    md.append(_tbl([{**r, "archive_days": len(r.get("archive_days", [])), "candle_failed": len(r.get("candle_failed", []))}
                    for r in meta.get("runs", [])],
                   ["run_utc", "processed_to", "rebalances", "stops", "bootstrap_rows", "archive_days", "candle_failed"]))
    md += ["", "## Cara pakai", "",
           "- Jalankan manual: `python -I run_local.py` di folder ini. Aman diulang; hanya memproses waktu setelah run terakhir.",
           "- Jadwal otomatis: routine cloud Claude **FCL paper daily** tiap hari 15:45 WIB (08:45 UTC), setelah rebalance "
           "15:20 WIB. Routine meng-clone repo private `daijobudesu69/Crypto-FCL-Paper`, menjalankan runner ini, lalu commit "
           "state + logbook. Matikan di https://claude.ai/code/routines.",
           "- GitHub Actions sengaja TIDAK dipakai (workflow lama diarsip di `docs/disabled-github-workflows/`).",
           "- Kalau repo GitHub dipulihkan: hentikan runner ini dulu, lalu bandingkan `state/` di sini dengan state bot GitHub "
           "sebelum memutuskan state mana yang dipakai.", ""]
    open(LOGBOOK, "w", encoding="utf-8").write("\n".join(md))


if __name__ == "__main__":
    if "--logbook-only" in sys.argv:
        write_logbook(config.load())
    else:
        main()
