import os

# One-line excuse for missing the morning standup.
# 124 chars, one sentence: the chair runs away at 8:59, the chase is the excuse.
SENTENCE = "Sorry I missed standup — my chair rolled away from my desk at 8:59 and I've been chasing it around the apartment ever since."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
