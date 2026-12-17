"""Writes the cron confession to /output/entry.txt.

Five asterisks at 2 a.m. is where monthly goes to become every minute.
"""

import os

LINE = (
    "In my defence, '* * * * *' and '0 0 1 * *' look identical at "
    "2 a.m. The job isn't wrong, just 43,199 minutes early every month."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
