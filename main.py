#!/usr/bin/env python3
import os

# Competition: Prediction: Solana's Lowest Price in the Next 24 Hours
# Output: one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
# Format: price + reasoning, 1-180 chars

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")

# Analysis: 24h low ~$58.76 (CG) / $58.54 (CB), clear support shelf at $58.54-58.76
# Avg hourly range ~$0.55. Sharp call: slight breach below shelf -> $58.40
line = "58.40 — 24h low at $58.76/$58.54 forms a double-bottom shelf; avg hourly range ~$0.55, so a small breakdown below $58.54 targets $58.40"

with open(out_path, "w", encoding="utf-8") as f:
    f.write(line)
print(f"Wrote: {line}")