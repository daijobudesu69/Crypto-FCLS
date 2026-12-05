# Changelog

## local-1.2 — 2026-12-05 (kembali ke sistem GitHub Actions lama)

- Keputusan pemilik: workflow lama dipulihkan persis (bot.yml watcher, watchdog.yml, control.yml, ci.yml, smoke.yml, bootstrap.yml) dari `docs/disabled-github-workflows/`, tanpa perubahan isi. `fcl-daily.yml` dihapus. Kode bot dan state tidak diubah.
- Secret Telegram / Google Sheets belum diisi di repo ini.

## local-1.1 — 2026-12-05 (jadwal pindah ke GitHub Actions harian)

- `.github/workflows/fcl-daily.yml`: 1 run per hari (08:45 UTC) memakai `run_local.py`, maksimal 1 commit. Tanpa watcher / dispatch ulang. fclbot/ tidak diubah.
- Routine cloud Claude "FCL paper daily" dimatikan supaya state tidak ditulis dua kali.
- Repo di-rename dari `Crypto-FCL-Paper` ke `Crypto-FCLS`.

## local-1.0 — 2026-11-29 (mode darurat: repo GitHub lama diblokir)

- Repo `daijobudesu69/Crypto-FCL` diblokir GitHub (ToS) sejak 2026-11-24. Bot dilanjutkan di repo private baru `daijobudesu69/Crypto-FCL-Paper`.
- `run_local.py`: runner catch-up memakai kode bot yang sama (fclbot/ tidak diubah). Grid 10 menit (stop), funding + mark tiap jam, rebalance 08:20 UTC; sinyal funding Binance dari arsip premium index harian (fclbot.bootstrap). Menulis `FCL_LOGBOOK.md`.
- State dilanjutkan dari checkpoint 2026-11-22 00:05 UTC; 22-29 Nov diisi ulang oleh runner.
- GitHub Actions dimatikan: workflow dipindah ke `docs/disabled-github-workflows/*.yml.txt` (watcher 24/7 + commit tiap 10 menit diduga penyebab blokir). Jadwal sekarang dari routine cloud Claude, 1 run + 1 commit per hari.
- Telegram / Google Sheets tidak aktif di mode ini.

## 2026-10-25 — infra v1.0.2 (aturan strategi tidak berubah)
- Feed BinPerp putus ≥ 14 hari: semua posisi paper ditutup, `control/bot.yaml` → `mode: off` (di-commit `save_state.sh`), alarm. Setelah dinyalakan lagi, hitungan putus mulai dari nol dan 15 hari terakhir diisi dari arsip.
- 2 tes baru (17 total).

## 2026-10-25 — infra v1.0.1 (aturan strategi tidak berubah)
- Gagal `predictedFundings` tidak lagi menghentikan mark, stop short, dan funding HYPE.
- Feed BinPerp putus ≥ 8 jam: alarm, run dihitung error, dan ledger diisi otomatis dari arsip premium index Binance (`fclbot/bootstrap.py`); celah diisi juga setelah feed pulih.
- Universe melewati koin yang candle terakhirnya basi (delisting HYPE); posisi yang hilang dari `allMids` 3 siklus ditutup di harga terakhir.
- > 10% candle gagal: rebalance ditunda ke siklus berikutnya, paling lama 4 jam setelah jadwal; jumlah candle gagal masuk pesan rebalance.
- Tanpa Telegram, pesan muncul sebagai anotasi `::notice` di run Actions.
- 6 tes baru (15 total).

## 2026-10-25 — v1.0 paper
- Bot paper FCL v1.0 di GitHub Actions (pola RNT): watcher 10 menit, watchdog, control, bootstrap.
- Funding Binance direkam dari `predictedFundings` HYPE; 16 hari pertama di-bootstrap dari arsip premium index Binance.
- Rebalance harian 08:20 UTC (15:20 WIB).
