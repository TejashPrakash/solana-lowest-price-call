#!/usr/bin/env python3
import os

# Competition: Prediction: Solana's Lowest Price in the Next 24 Hours
# Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# Gate: UTF-8, 1-180 chars, one line, price + concrete reason.

out_dir = os.path.expanduser((os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")

# Revised call: 24h shelf troughs $58.55/$58.56/$58.63 (Coinbase low $58.54);
# avg hourly range ~$0.55. A small break below the shelf targets $58.40.
line = "$58.40 lowest SOL next 24h - triple-bottom shelf $58.55/$58.56/$58.63 (24h low $58.54); avg hourly range $0.55, shelf break targets $58.40 exactly."
assert 0 < len(line) <= 180, f"entry length {len(line)} outside 1-180 gate"

with open(out_path, "w", encoding="utf-8") as f:
    f.write(line)
print(line)
