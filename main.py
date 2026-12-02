import os
from pathlib import Path

ENTRY = (
    "v2.4.1: Shower arguments patched. 2019 coworker still loses 14-0 "
    "nightly, out loud; towel timeout added. Known issue: user remains "
    "undefeated and unbearable."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
