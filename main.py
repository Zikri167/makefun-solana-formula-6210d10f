import os

ENTRY = (
    "(1) Py workers/DuckDB: fetch>norm/store>score>LLM tags/brief>tiers>alert>review; LLM never fires. "
    "(2) Jupiter px/impact; Helius webhooks; Birdeye liq/px; Pyth band; LunarCrush social. "
    "(3) 06:40Z backfill/health/base>brief 07:15Z; q10m rescan; 22:00Z hit/miss; wkly recal. "
    "(4) Crit Telegram/Major Discord2h/Minor brief; z14d med/MAD+floors: |SOL1h|>=2.3%&vz>=3; Jup$10k>2.8%|liq-19%/1h; slot>650ms10m|TPS-35%; gap>1.4%. Crit>=2fam; dedup35m, hyst3.0/1.8, cap15/d, esc8m. "
    "(5) Bucket quota; jitter retry; breaker/src; RPC failover; stale>5m no-solo; healthchecks.io dead-man; LLM cap/d; idem-keys."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
