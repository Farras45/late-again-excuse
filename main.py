"""make.fun entry: Late Again — one-line excuse for arriving late.

Writes exactly one sentence (<=140 chars) to /output/entry.txt.
Deterministic: no randomness, no network, stdlib only.
"""
import os

ENTRY = "I set two alarms and my phone snoozed both for me, so technically I was on time and it was late."

# Gate self-check: the entry must be 1-140 characters.
assert 1 <= len(ENTRY) <= 140, len(ENTRY)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
