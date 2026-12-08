from pathlib import Path

SEGMENTS = (
    "1)06:30WIB+15m:Helius(wallet/pool flows),Birdeye(price/vol/liq),"
    "Pyth(SOL oracle),Jupiter(slippage),LunarCrush(social).",
    "2)Drop liq<$75k/vol24h<$150k;flag |Δ|≥8%/1h or≥15%/24h+vol≥3×7d median,"
    "smart net-buy≥$25k/1h,new-pool liq≥$100k.",
    "3)Score flow30/vol25/liq20/price15/social10;act≥70 if 2-source+persists2×15m;"
    "Claude Sonnet:action/no-action+invalidation;else noise-log.",
    "4)Telegram P1≥85 now,P2 70-84 hourly;hash(token+signal)dedup,4h cooldown,"
    "max6/day;unacked P1 30m→PagerDuty.",
    "5)429 jitter-backoff×3,cache+time,stale>10m drop,<2 core=no-action loud,"
    "$3/day cap;journal next day,weekly review.",
)


def build_entry() -> str:
    entry = "".join(SEGMENTS)
    if not 1 <= len(entry) <= 600:
        raise ValueError("entry must be 1 to 600 characters")
    return entry


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
