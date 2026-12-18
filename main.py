"""One line about the fridge at midnight, written to entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight for a glass of water and closed it "
    "three cold meatballs later, still holding the empty glass, like a "
    "raccoon with a mortgage caught in the porch light."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
