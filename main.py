import os

TEXT = "Seventeen years ago, on a rainy morning, I had no fare. You tore my ticket anyway and only nodded. I carried it in my wallet ever since. Today I walked to the depot to hand it back, and tell you I never forgot."

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
