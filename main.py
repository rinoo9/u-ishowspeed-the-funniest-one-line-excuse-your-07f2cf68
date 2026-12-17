"""The umbrella speaks: one excuse, delivered after the third hallway opening."""

import os

ENTRY = (
    "I didn't vanish — I just believed you the third time you opened "
    "me in the hallway and called me bad luck."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
