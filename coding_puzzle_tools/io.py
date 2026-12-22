"""Input/output utilities for puzzle solutions."""

import re
from pathlib import Path


def puzzle_info(
    filepath: Path, pad_day: bool = False
) -> tuple[int, int | str, int | None]:
    """Return (year, day, part) from a path like y2024/d01_2.py. Part is None for d01.py."""
    # Extract year from parent directory (e.g., "y2024" or "2024")
    parent_dir = filepath.parts[-2]
    if parent_dir.startswith("y"):
        year = int(parent_dir[1:])
    else:
        year = int(parent_dir)

    # Extract day from filename (e.g., "d01_1.py" or "d01.py")
    filename = filepath.stem  # Gets filename without extension
    day_part = filename.split("_")[0]  # Gets "d01" from "d01_1"
    day = int(re.sub(r"d(ay)?", "", day_part))
    day = f"{day:02d}" if pad_day else day

    # part 1, part 2, etc.
    # e.g., d01_2.py for part 2 of day 1
    part = int(filename.split("_")[1]) if "_" in filename else None

    return year, day, part


def read_input_lines(
    filepath: str,
    *,
    test: bool = False,
    data_dir: str = "../../data",
) -> list[str]:
    """Read the calling solution's input file as a list of lines."""
    input_path = _derive_input_path(data_dir, filepath, test)
    return input_path.read_text().splitlines()


def read_input_text(
    filepath: str,
    *,
    test: bool = False,
    strip: bool = True,
    data_dir: str = "../../data",
) -> str:
    """Read the calling solution's input file as one string."""
    input_path = _derive_input_path(data_dir, filepath, test)
    text = input_path.read_text()
    return text.strip() if strip else text


def _derive_input_path(data_dir: str, filepath: str, test: bool) -> Path:
    """Return the input file for a solution, falling back to inputDD.txt when no part-specific file exists."""
    calling_file = Path(filepath)
    year, day, part = puzzle_info(calling_file, pad_day=True)

    filetype = "test" if test else "input"

    if part is None:
        input_path = calling_file.parent / data_dir / str(year) / f"{filetype}{day}.txt"
    else:
        input_path = (
            calling_file.parent / data_dir / str(year) / f"{filetype}{day}_{part}.txt"
        )

        # allows user to just save first part as eg input01.txt
        if not input_path.is_file():
            input_path = (
                calling_file.parent / data_dir / str(year) / f"{filetype}{day}.txt"
            )
    return input_path
