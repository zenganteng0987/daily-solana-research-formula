from pathlib import Path

PARTS = [
    "06:30WIB brief+15m:Helius smart/pool flow,Birdeye price/vol/liq,Pyth SOL,",
    "Jupiter slippage,LunarCrush social.",
    "Reject liq<$75k,vol24<$150k,mint/freeze on,LP unlocked,top10>35%.",
    "Flag Δ≥8%/1h+vol≥3×7d median,smart net-buy≥$25k/1h,",
    "new-pool liq≥$100k.",
    "Score flow30/vol25/liq20/price15/social10;",
    "act≥70 only 2-source+2-scan persist.",
    "Claude Sonnet:thesis/entry/invalidation(-12%/liq-20%)/size≤1%;",
    "else noise-log.",
    "Telegram P1≥85 now,P2 70-84 hourly;hash dedup,4h cooldown,",
    "max6/day;unacked P1 30m→PagerDuty.",
    "429 jitter-backoff×3,stale>10m drop,<2 core=no-action loud,",
    "$3/day cap;journal 24h/7d,weekly precision retune.",
]


def entry_text() -> str:
    text = "".join(PARTS)
    if not 1 <= len(text) <= 600 or not text.strip():
        raise ValueError("entry must be 1-600 non-blank characters")
    return text


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
