# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zenganteng0987/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zenganteng0987/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Formula workflow AI harian untuk riset pasar Solana dan alerting: brief 06:30 WIB dan scan tiap 15 menit dari Helius, Birdeye, Pyth, Jupiter, dan LunarCrush; safety gate likuiditas, volume, mint/freeze authority, LP, dan konsentrasi holder; skor berbobot flow/volume/liquidity/price/social; aksi hanya pada skor minimal 70 dengan konfirmasi dua sumber dan persistensi dua scan, lengkap dengan thesis, entry, invalidation, dan batas size; alert Telegram/PagerDuty bertingkat dengan dedup, cooldown, dan batas harian; cap biaya, penanganan data basi, fail-loud saat sumber inti kurang, serta journal 24h/7d dan review presisi mingguan.

## Cara jalan

```bash
python3 main.py
```

Program menulis teks entry UTF-8 ke `/output/entry.txt`.
