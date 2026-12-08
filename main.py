"""One-line SOL lowest-price call for the next 24 hours.

Market read at entry time: SOL traded near $59.73 after a 24h range of
$58.68-$62.23. A bounce toward $60.50 failed to reclaim that level and
hourly highs kept stepping down, so the call is a sweep under the
$58.68 low before buyers defend price.
"""

from pathlib import Path

ENTRY = (
    "$58.17 low: SOL sweeps $58.68 after $60.50 reclaim "
    "failed; lower highs keep sellers pressing."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
