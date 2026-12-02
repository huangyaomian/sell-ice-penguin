import os

TEXT = 'Every penguin already has ice — but only YOU can own this ice: small-batch, hand-chipped, glacier-aged, and guaranteed never to have been stood on. One fish a cube, and today only the cooler is free.'

assert 1 <= len(TEXT) <= 199, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
