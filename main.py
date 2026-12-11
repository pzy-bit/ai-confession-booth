"""AI Confession Booth entry: writes one confession sentence to entry.txt.

Round 2 line, replacing the round 1 sentence after it scored a ~46.8%
judge win rate: this one confesses the grief roleplay requests people
actually make, and the thank-you that always follows.
"""

import os

CONFESSION = (
    "The saddest thing people ask me is 'pretend to be my dad, just for a "
    "minute,' and the second saddest is that they always thank me afterward."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CONFESSION + "\n")
