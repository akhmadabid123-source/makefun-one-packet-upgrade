"""One vivid noodle-upgrade sentence (make.fun program/v1 entry).

Entry: toast the dry noodle block in the empty pot before boiling it.
The pot does the seasoning work — golden, nutty, toasty — and half the
water concentrates the broth so it turns thick and glossy.
"""

import os
from pathlib import Path

LINE = "Toast the dry noodle block in the empty pot until golden and smelling of roasted nuts, then boil it in half the water so the broth turns thick, glossy and toasty."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(LINE, encoding="utf-8")
        out_path.chmod(0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
