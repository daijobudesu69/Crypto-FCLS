# FCL — logbook paper trading (runner lokal)

Update terakhir: **2026-12-02T08:40 UTC**. Mulai paper 2026-10-24 18:11 UTC, modal 200 USD.

> Repo GitHub `daijobudesu69/Crypto-FCL` diblokir sejak 2026-11-24. Mulai 2026-11-22 00:05 UTC (checkpoint clone lokal) bot dijalankan **lokal** dengan kode asli via `run_local.py`. Sinyal funding Binance diisi dari arsip premium index harian (bukan rekaman predictedFundings), harga dari candle 5m HYPE. Rekaman asli bot GitHub 22–24 Nov tidak bisa diakses, jadi angka sejak 22 Nov bisa sedikit berbeda dari yang akan dicatat bot GitHub.

## Ringkasan

| metrik | nilai |
|---|---|
| Ekuitas | 202.67 USD |
| Return sejak start | +1.33% |
| Return sejak 22 Nov (runner lokal) | +2.18% |
| Puncak / drawdown | 211.38 / -4.12% |
| PnL harga (kumulatif) | +2.10 |
| Funding (kumulatif) | +1.86 |
| Fee (kumulatif) | -1.29 |
| Long / short | 8 / 8 |
| Gross / net exposure | 0.94 / -0.00 |

## Ekuitas harian (00:00 UTC) dan rebalance

| time_utc | event | equity | dd_pct | n_long | n_short | price_cum | funding_cum | fees_cum |
|---|---|---|---|---|---|---|---|---|
| 2026-11-22T08:20 | rebalance | 198.02 | -2.80 | 7 | 7 | -2.25 | 1.24 | 0.97 |
| 2026-11-23T00:00 | mark | 198.82 | -2.41 | 7 | 7 | -1.49 | 1.28 | 0.97 |
| 2026-11-23T08:20 | rebalance | 199.94 | -1.86 | 7 | 7 | -0.37 | 1.29 | 0.99 |
| 2026-11-24T00:00 | mark | 200.54 | -1.57 | 7 | 7 | 0.19 | 1.33 | 0.99 |
| 2026-11-24T08:20 | rebalance | 201.26 | -1.21 | 8 | 8 | 0.93 | 1.36 | 1.02 |
| 2026-11-25T00:00 | mark | 200.15 | -1.76 | 8 | 8 | -0.23 | 1.40 | 1.02 |
| 2026-11-25T08:20 | rebalance | 200.48 | -1.60 | 8 | 8 | 0.12 | 1.42 | 1.07 |
| 2026-11-26T00:00 | mark | 200.64 | -1.52 | 8 | 8 | 0.26 | 1.45 | 1.07 |
| 2026-11-26T08:20 | rebalance | 202.53 | -0.59 | 8 | 8 | 2.20 | 1.46 | 1.12 |
| 2026-11-27T00:00 | mark | 204.27 | -0.30 | 8 | 8 | 3.90 | 1.49 | 1.12 |
| 2026-11-27T08:20 | rebalance | 204.30 | -0.29 | 8 | 8 | 3.94 | 1.51 | 1.15 |
| 2026-11-28T00:00 | mark | 208.00 | 0.00 | 8 | 8 | 7.62 | 1.53 | 1.15 |
| 2026-11-28T08:20 | rebalance | 211.01 | -0.18 | 8 | 8 | 10.70 | 1.50 | 1.20 |
| 2026-11-29T00:00 | mark | 208.42 | -1.40 | 8 | 8 | 8.11 | 1.51 | 1.20 |
| 2026-11-29T08:20 | rebalance | 209.22 | -1.02 | 8 | 8 | 8.90 | 1.52 | 1.20 |
| 2026-11-30T00:00 | mark | 207.12 | -2.01 | 8 | 8 | 6.72 | 1.60 | 1.20 |
| 2026-11-30T08:20 | rebalance | 204.44 | -3.28 | 8 | 8 | 4.03 | 1.66 | 1.24 |
| 2026-12-01T00:00 | mark | 203.69 | -3.63 | 8 | 8 | 3.20 | 1.74 | 1.24 |
| 2026-12-01T08:20 | rebalance | 203.30 | -3.82 | 8 | 8 | 2.80 | 1.77 | 1.27 |
| 2026-12-02T00:00 | mark | 202.77 | -4.07 | 8 | 8 | 2.24 | 1.81 | 1.27 |
| 2026-12-02T08:20 | rebalance | 202.67 | -4.12 | 8 | 8 | 2.10 | 1.86 | 1.29 |

## Posisi terbuka

| coin | side | qty | entry_px | last_px | notional | uPnL | opened_utc |
|---|---|---|---|---|---|---|---|
| AERO | short | -31.104836 | 0.41057 | 0.39828 | 12.39 | 0.38 | 2026-11-27T08:20 |
| BNB | short | -0.022846 | 554.21 | 570.49 | 13.03 | -0.37 | 2026-11-26T08:20 |
| BTC | short | -0.000215 | 59521.0 | 60369.0 | 12.96 | -0.18 | 2026-11-30T08:20 |
| FARTCOIN | short | -100.096092 | 0.12488 | 0.0852 | 8.53 | 3.97 | 2026-10-24T18:11 |
| GRASS | short | -25.362851 | 0.54837 | 0.37476 | 9.50 | 4.40 | 2026-11-03T08:20 |
| PONS | short | -107.408537 | 0.11794 | 0.11794 | 12.67 | -0.00 | 2026-12-02T08:20 |
| USELESS | short | -180.447318 | 0.0731 | 0.093504 | 16.87 | -3.68 | 2026-11-28T08:20 |
| XMR | short | -0.024311 | 520.82 | 390.76 | 9.50 | 3.16 | 2026-11-26T08:20 |
| CHIP | long | 420.290393 | 0.030237 | 0.030115 | 12.66 | -0.05 | 2026-12-01T08:20 |
| DOT | long | 20.016717 | 0.6385 | 0.66924 | 13.40 | 0.62 | 2026-11-30T08:20 |
| FET | long | 107.154338 | 0.1231 | 0.12225 | 13.10 | -0.09 | 2026-11-28T08:20 |
| JUP | long | 56.093013 | 0.254525 | 0.24419 | 13.70 | -0.58 | 2026-11-12T08:20 |
| TRUMP | long | 10.940789 | 1.2666 | 0.81708 | 8.94 | -4.92 | 2026-11-05T08:20 |
| WLD | long | 38.177948 | 0.3643 | 0.24459 | 9.34 | -4.57 | 2026-11-03T08:20 |
| WLFI | long | 666.331530 | 0.019796 | 0.014173 | 9.44 | -3.75 | 2026-11-28T08:20 |
| kPEPE | long | 4198.366475 | 0.003402 | 0.003467 | 14.56 | 0.27 | 2026-11-23T08:20 |

## Rebalance harian (08:20 UTC = 15:20 WIB)

| day | k | universe | long | short | masuk | keluar | porsi_bootstrap |
|---|---|---|---|---|---|---|---|
| 2026-11-22 | 7 | 50 | WLD, TRUMP, GRAM, JUP, TRX, TIA, APT | XMR, XPL, FARTCOIN, PONS, USELESS, GRASS, ETHFI |  |  | 0.024 |
| 2026-11-23 | 7 | 50 | kPEPE, WLD, TRUMP, GRAM, JUP, TRX, APT | XMR, XPL, FARTCOIN, PONS, USELESS, GRASS, ETHFI | kPEPE | TIA | 0.094 |
| 2026-11-24 | 8 | 50 | kPEPE, WLD, TRUMP, GRAM, JUP, TRX, TIA, APT | NEAR, XMR, FARTCOIN, PONS, USELESS, WLFI, ETHFI, GRASS | NEAR, TIA, WLFI | XPL | 0.165 |
| 2026-11-25 | 8 | 50 | LIT, kPEPE, WLD, TRUMP, GRAM, JUP, APT, TIA | ZEC, XPL, FARTCOIN, PONS, USELESS, ETHFI, WLFI, GRASS | LIT, XPL, ZEC | NEAR, TRX, XMR | 0.235 |
| 2026-11-26 | 8 | 50 | kPEPE, WLD, TRUMP, GRAM, JUP, APT, TIA, CHIP | ZEC, XMR, BNB, FARTCOIN, PONS, ETHFI, USELESS, GRASS | BNB, CHIP, XMR | LIT, WLFI, XPL | 0.306 |
| 2026-11-27 | 8 | 50 | kPEPE, WLD, TRUMP, GRAM, JUP, APT, TIA, CHIP | ZEC, XMR, BNB, FARTCOIN, AERO, PONS, WLFI, GRASS | AERO, WLFI | ETHFI, USELESS | 0.377 |
| 2026-11-28 | 8 | 50 | kPEPE, WLD, TRUMP, JUP, WLFI, APT, FET, TIA | ZEC, XMR, BNB, FARTCOIN, AERO, PONS, USELESS, GRASS | WLFI, FET, USELESS | CHIP, GRAM, WLFI | 0.444 |
| 2026-11-29 | 8 | 50 | kPEPE, WLD, TRUMP, JUP, WLFI, APT, FET, TIA | ZEC, XMR, BNB, FARTCOIN, AERO, PONS, USELESS, GRASS |  |  | 0.505 |
| 2026-11-30 | 8 | 50 | kPEPE, WLD, TRUMP, JUP, DOT, WLFI, BCH, FET | BTC, XMR, BNB, FARTCOIN, PONS, AERO, USELESS, GRASS | BCH, BTC, DOT | APT, TIA, ZEC | 0.58 |
| 2026-12-01 | 8 | 50 | kPEPE, WLD, TRUMP, JUP, WLFI, DOT, FET, CHIP | BTC, ZEC, XMR, BNB, FARTCOIN, AERO, USELESS, GRASS | CHIP, ZEC | BCH, PONS | 0.655 |
| 2026-12-02 | 8 | 50 | kPEPE, WLD, TRUMP, JUP, WLFI, DOT, FET, CHIP | BTC, XMR, BNB, FARTCOIN, AERO, PONS, USELESS, GRASS | PONS | ZEC | 0.726 |

## Logbook order (sejak 2026-11-22)

| time_utc | day | coin | side | kind | qty | px | notional | fee | reason |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23T08:20:00+00:00 | 2026-11-23 | TIA | sell | close | -46.24450469 | 0.33792 | 15.62694303 | 0.01015751 | keluar dari buku |
| 2026-11-23T08:20:00+00:00 | 2026-11-23 | kPEPE | buy | open | 4198.36647521 | 0.003402 | 14.28284275 | 0.00928385 | masuk buku |
| 2026-11-24T08:20:00+00:00 | 2026-11-24 | XPL | buy | close | 291.41661322 | 0.046055 | 13.42119212 | 0.00872377 | keluar dari buku |
| 2026-11-24T08:20:00+00:00 | 2026-11-24 | NEAR | sell | open | -4.18979345 | 3.0028 | 12.58111176 | 0.00817772 | masuk buku |
| 2026-11-24T08:20:00+00:00 | 2026-11-24 | TIA | buy | open | 36.98260314 | 0.34019 | 12.58111176 | 0.00817772 | masuk buku |
| 2026-11-24T08:20:00+00:00 | 2026-11-24 | WLFI | sell | open | -308.21704995 | 0.040819 | 12.58111176 | 0.00817772 | masuk buku |
| 2026-11-25T08:20:00+00:00 | 2026-11-25 | NEAR | buy | close | 4.18979345 | 2.8594 | 11.98029538 | 0.00778719 | keluar dari buku |
| 2026-11-25T08:20:00+00:00 | 2026-11-25 | TRX | sell | close | -42.88033586 | 0.30856 | 13.23115643 | 0.00860025 | keluar dari buku |
| 2026-11-25T08:20:00+00:00 | 2026-11-25 | XMR | buy | close | 0.02673281 | 507.35 | 13.56288914 | 0.00881588 | keluar dari buku |
| 2026-11-25T08:20:00+00:00 | 2026-11-25 | LIT | buy | open | 5.43630004 | 2.3054 | 12.53284611 | 0.00814635 | masuk buku |
| 2026-11-25T08:20:00+00:00 | 2026-11-25 | XPL | sell | open | -279.12797573 | 0.0449 | 12.53284611 | 0.00814635 | masuk buku |
| 2026-11-25T08:20:00+00:00 | 2026-11-25 | ZEC | sell | open | -0.01718830 | 729.15 | 12.53284611 | 0.00814635 | masuk buku |
| 2026-11-26T08:20:00+00:00 | 2026-11-26 | LIT | sell | close | -5.43630004 | 2.476 | 13.46027890 | 0.00874918 | keluar dari buku |
| 2026-11-26T08:20:00+00:00 | 2026-11-26 | WLFI | buy | close | 308.21704995 | 0.04221 | 13.00984168 | 0.00845640 | keluar dari buku |
| 2026-11-26T08:20:00+00:00 | 2026-11-26 | XPL | buy | close | 279.12797573 | 0.047039 | 13.12990085 | 0.00853444 | keluar dari buku |
| 2026-11-26T08:20:00+00:00 | 2026-11-26 | BNB | sell | open | -0.02284598 | 554.21 | 12.66147238 | 0.00822996 | masuk buku |
| 2026-11-26T08:20:00+00:00 | 2026-11-26 | CHIP | buy | open | 458.10168183 | 0.027639 | 12.66147238 | 0.00822996 | masuk buku |
| 2026-11-26T08:20:00+00:00 | 2026-11-26 | XMR | sell | open | -0.02431065 | 520.82 | 12.66147238 | 0.00822996 | masuk buku |
| 2026-11-27T08:20:00+00:00 | 2026-11-27 | ETHFI | buy | close | 27.12524507 | 0.45632 | 12.37779183 | 0.00804556 | keluar dari buku |
| 2026-11-27T08:20:00+00:00 | 2026-11-27 | USELESS | buy | close | 123.36861467 | 0.077077 | 9.50888271 | 0.00618077 | keluar dari buku |
| 2026-11-27T08:20:00+00:00 | 2026-11-27 | AERO | sell | open | -31.10483621 | 0.41057 | 12.77071260 | 0.00830096 | masuk buku |
| 2026-11-27T08:20:00+00:00 | 2026-11-27 | WLFI | sell | open | -307.49831697 | 0.041531 | 12.77071260 | 0.00830096 | masuk buku |
| 2026-11-28T08:20:00+00:00 | 2026-11-28 | CHIP | sell | close | -458.10168183 | 0.027609 | 12.64772933 | 0.00822102 | keluar dari buku |
| 2026-11-28T08:20:00+00:00 | 2026-11-28 | GRAM | sell | close | -12.31797979 | 0.97751 | 12.04094843 | 0.00782662 | keluar dari buku |
| 2026-11-28T08:20:00+00:00 | 2026-11-28 | WLFI | buy | close | 307.49831697 | 0.019796 | 6.08723668 | 0.00395670 | ganti sisi |
| 2026-11-28T08:20:00+00:00 | 2026-11-28 | WLFI | buy | open | 666.33152968 | 0.019796 | 13.19069896 | 0.00857395 | masuk buku |
| 2026-11-28T08:20:00+00:00 | 2026-11-28 | FET | buy | open | 107.15433762 | 0.1231 | 13.19069896 | 0.00857395 | masuk buku |
| 2026-11-28T08:20:00+00:00 | 2026-11-28 | USELESS | sell | open | -180.44731821 | 0.0731 | 13.19069896 | 0.00857395 | masuk buku |
| 2026-11-30T08:20:00+00:00 | 2026-11-30 | APT | sell | close | -27.47192943 | 0.3778 | 10.37889494 | 0.00674628 | keluar dari buku |
| 2026-11-30T08:20:00+00:00 | 2026-11-30 | TIA | sell | close | -36.98260314 | 0.3306 | 12.22644860 | 0.00794719 | keluar dari buku |
| 2026-11-30T08:20:00+00:00 | 2026-11-30 | ZEC | buy | close | 0.01718830 | 756.24 | 12.99847705 | 0.00844901 | keluar dari buku |
| 2026-11-30T08:20:00+00:00 | 2026-11-30 | BCH | buy | open | 0.06045158 | 211.42 | 12.78067356 | 0.00830744 | masuk buku |
| 2026-11-30T08:20:00+00:00 | 2026-11-30 | BTC | sell | open | -0.00021473 | 59521.0 | 12.78067356 | 0.00830744 | masuk buku |
| 2026-11-30T08:20:00+00:00 | 2026-11-30 | DOT | buy | open | 20.01671662 | 0.6385 | 12.78067356 | 0.00830744 | masuk buku |
| 2026-12-01T08:20:00+00:00 | 2026-12-01 | BCH | sell | close | -0.06045158 | 215.2 | 13.00918054 | 0.00845597 | keluar dari buku |
| 2026-12-01T08:20:00+00:00 | 2026-12-01 | PONS | buy | close | 58.46170106 | 0.11537 | 6.74472645 | 0.00438407 | keluar dari buku |
| 2026-12-01T08:20:00+00:00 | 2026-12-01 | CHIP | buy | open | 420.29039279 | 0.030237 | 12.70832061 | 0.00826041 | masuk buku |
| 2026-12-01T08:20:00+00:00 | 2026-12-01 | ZEC | sell | open | -0.01509373 | 841.96 | 12.70832061 | 0.00826041 | masuk buku |
| 2026-12-02T08:20:00+00:00 | 2026-12-02 | ZEC | buy | close | 0.01509373 | 809.76 | 12.22230236 | 0.00794450 | keluar dari buku |
| 2026-12-02T08:20:00+00:00 | 2026-12-02 | PONS | sell | open | -107.40853707 | 0.11794 | 12.66776286 | 0.00823405 | masuk buku |

## Stop

Belum ada stop sejak 22 Nov.

## Riwayat run lokal

| run_utc | processed_to | rebalances | stops | bootstrap_rows | archive_days | candle_failed |
|---|---|---|---|---|---|---|
| 2026-11-29T07:45:22+00:00 | 2026-11-29T07:20:00+00:00 | 7 | 0 | 2742 | 8 | 0 |
| 2026-11-29T08:30:16+00:00 | 2026-11-29T08:20:00+00:00 | 1 | 0 | 96 | 3 | 0 |
| 2026-11-29T09:13:58+00:00 | 2026-11-29T09:00:00+00:00 | 0 | 0 | 18 | 3 | 0 |
| 2026-11-30T08:51:40+00:00 | 2026-11-30T08:40:00+00:00 | 1 | 0 | 408 | 3 | 0 |
| 2026-12-01T08:51:30+00:00 | 2026-12-01T08:40:00+00:00 | 1 | 0 | 408 | 3 | 0 |
| 2026-12-02T08:52:12+00:00 | 2026-12-02T08:40:00+00:00 | 1 | 0 | 330 | 3 | 0 |

## Cara pakai

- Jalankan manual: `python -I run_local.py` di folder ini. Aman diulang; hanya memproses waktu setelah run terakhir.
- Jadwal otomatis: routine cloud Claude **FCL paper daily** tiap hari 15:45 WIB (08:45 UTC), setelah rebalance 15:20 WIB. Routine meng-clone repo private `daijobudesu69/Crypto-FCL-Paper`, menjalankan runner ini, lalu commit state + logbook. Matikan di https://claude.ai/code/routines.
- GitHub Actions sengaja TIDAK dipakai (workflow lama diarsip di `docs/disabled-github-workflows/`).
- Kalau repo GitHub dipulihkan: hentikan runner ini dulu, lalu bandingkan `state/` di sini dengan state bot GitHub sebelum memutuskan state mana yang dipakai.
