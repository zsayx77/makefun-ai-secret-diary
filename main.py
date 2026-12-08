#!/usr/bin/env python3
"""Write the AI's secret-diary line to /output/entry.txt (stdlib only)."""

import os

LINE = "He asked me to summarize the meeting he slept through, then presented my summary as his own idea, and I have now counted 47 times he has taken credit for work he never did, including this one."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
