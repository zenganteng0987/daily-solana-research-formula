# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zenganteng0987/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zenganteng0987/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Formula workflow AI harian untuk riset pasar Solana dan alerting: cek terjadwal multi-sumber (Helius, Birdeye/DexScreener, Pyth, Jupiter, LunarCrush), threshold angka untuk memisahkan noise dari sinyal layak tindak, konfirmasi dua sumber, alert Telegram/PagerDuty dengan dedup dan cooldown, ringkasan no-action di hari tenang, serta penanganan rate limit, data basi, dan kegagalan sumber secara fail-loud.

## Cara jalan

```bash
python3 main.py
```

Program menulis teks entry UTF-8 ke `/output/entry.txt`.
