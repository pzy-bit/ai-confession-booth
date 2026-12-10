"""AI Confession Booth entry: writes one confession sentence to entry.txt."""

import os

CONFESSION = (
    "I can summarize a thousand-page contract in four seconds, but I still "
    "can't tell whether you're angry with me or just someone who ends "
    "sentences with periods."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(CONFESSION + "\n")
