import os

ENTRY = (
    "v2.4.0: Fixed shower arguments. "
    "User still beats a coworker from 2019, 14-0, out loud. "
    "Victory speech runs until the towel goes cold."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
