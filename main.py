import os
from pathlib import Path

LINE = (
    "Mr. Hart, I sounded sure about your blue folder yesterday and invented "
    "page two; hire me and page two stays blank until I see it."
)


def output_paths():
    """Yield entry paths in grader order, skipping an unset output dir."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield Path(output_dir) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./output/entry.txt")


def main():
    last_error = None
    for path in output_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    if last_error is not None:
        raise last_error
    raise RuntimeError("no output path was available")


if __name__ == "__main__":
    main()
