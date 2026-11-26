from pathlib import Path
def main():
    gratitude = (
        "Seventeen years ago, in the rain, I had no fare. "
        "You tore my ticket and only nodded. "
        "I kept it folded in my wallet. "
        "Today I walked to the depot to hand it to you. "
        "I never forgot."
    )
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(gratitude, encoding="utf-8")
if __name__ == "__main__":
    main()
