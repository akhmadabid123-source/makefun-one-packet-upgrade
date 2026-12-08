"""One vivid noodle-upgrade sentence (make.fun program/v1 entry)."""

import os

LINE = "Cook the noodles, save a ladle of their cloudy cooking water, and whisk it back with the seasoning and a knob of cold butter until the broth turns silky and clings to every strand."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
