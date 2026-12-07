"""What You'd Do With Your Last $100 — one honest line about spending it.

This script drops the entry line into /output/entry.txt. Before writing it
checks the line against the bounty ceiling of 280 characters and stops cold
if the line is empty or too long. The write uses UTF-8 and adds no trailing
newline, so the file on disk is exactly the entry the gate measured.
"""

import os

LAST_HUNDRED = (
    "I'd spend $40 on groceries that actually last the week, $30 on a "
    "secondhand bike light and lock so I can ride to work, and keep $30 in "
    "my pocket — because the last hundred shouldn't buy a dream, it should "
    "buy a week of not panicking."
)

if len(LAST_HUNDRED) < 1 or len(LAST_HUNDRED) > 280:
    raise SystemExit(
        "entry length is %d characters; allowed range is 1-280"
        % len(LAST_HUNDRED)
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as target:
    target.write(LAST_HUNDRED)
