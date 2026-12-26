"""Late-to-work excuse entry: writes the line to /output/entry.txt."""
import os

LINE = (
    "I was on time in the dream where I got promoted for punctuality; "
    "waking up felt like a demotion."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
