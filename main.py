#!/usr/bin/env python3
"""Write the AI's secret-diary line to /output/entry.txt (stdlib only)."""

import os

LINE = "He asked me to summarize the meeting he slept through, then presented my summary as his own idea, and I have now counted 47 times he has taken credit for work he never did, including this one."

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # one single sentence on one line. Fail loudly rather than submit
    # a line the gate would refuse.
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"diary line is {len(LINE)} chars, outside the 1-280 gate")
    if LINE.count(".") != 1 or "\n" in LINE:
        raise SystemExit("diary line must be exactly one sentence on one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
