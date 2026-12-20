"""Write the dog's 3 a.m. staring-loop text to entry.txt."""

import os

ENTRY_TEXT = (
    "why did you google 'why does my dog stare at me' at 3:12am? "
    "I was staring because you were awake googling. "
    "we're in a staring loop and I refuse to lose."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
