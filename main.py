import os

# One-sentence product review of adulthood (20 words, gate 1-160 chars):
# "Two stars" complaint energy; Sunday evenings as a deadline is the
# sharpest specific wince; naps/no-bedtime promise vs rent is the joke.
TEXT = "Two stars: adulthood promised naps and no bedtime, then charged me rent and made Sunday evenings feel like a deadline."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
