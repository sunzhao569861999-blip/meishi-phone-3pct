# Your phone at 3%: a one-line last words.
import os

# Revised: tightened to fit 140 chars while keeping charger, history and screenshots.
LINE = "Tell my charger I loved her, wipe my search history, and whatever you do, don't let Mom see the 4,000 screenshots."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
