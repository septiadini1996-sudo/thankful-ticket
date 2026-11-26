import os

TEXT = "Seventeen years ago, in the rain, I had no fare. You tore my ticket anyway and only nodded. I kept it folded in my wallet. Today I walked to the depot to hand it to you. I never forgot."

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
