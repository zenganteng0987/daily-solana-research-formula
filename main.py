import os

ENTRY = (
    "1)07:00 WIB cron: Helius RPC/webhooks(wallet flows), "
    "Birdeye/DexScreener(price/vol/liq), Pyth(SOL oracle), Jupiter(slippage), "
    "LunarCrush(social). 2)Filter liq≥$50k,vol24h≥$100k; flag ±8%/1h or "
    "±15%/24h AND vol≥3×7d median, smart-wallet net-buy≥$25k/1h, "
    "new-pool liq≥$100k. 3)Actionable only if 2 sources agree+persists "
    "2 checks/15m, else noise-log; Claude Sonnet ranks evidence→action/no-action. "
    "4)Telegram P1≥2 flags,P2=1; hash dedup,4h cooldown,PagerDuty if P1 "
    "unacked30m; quiet day 07:15 no-action digest. 5)Cache+quota;429 "
    "backoff2/4/8s×3;stale>10m flagged;source down=fail loud,no trade call."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
