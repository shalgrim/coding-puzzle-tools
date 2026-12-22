# coding-puzzle-tools

Utilities for coding puzzle competitions like Advent of Code, Everybody Codes, and similar challenges.

## Installation

### From GitHub (recommended for use)

```bash
pip install git+https://github.com/shalgrim/coding-puzzle-tools.git
```

### Local editable install (recommended for development)

```bash
# Clone the repository
git clone https://github.com/shalgrim/coding-puzzle-tools.git
cd coding-puzzle-tools

# Install in editable mode
pip install -e .
```

### In requirements.txt

```
# From GitHub
coding-puzzle-tools @ git+https://github.com/shalgrim/coding-puzzle-tools.git

# Or local editable (for development)
-e /path/to/coding-puzzle-tools
```

## Usage

### Basic example

```python
from pathlib import Path

from coding_puzzle_tools import puzzle_info, read_input_text

# Extract year, day, and part from your file path
# If your file is y2024/day01_1.py, this returns (2024, 1, 1)
year, day, part = puzzle_info(Path(__file__))

# Or get a zero-padded day string
year, day, part = puzzle_info(Path(__file__), pad_day=True)  # Returns (2024, "01", 1)

# Read the input file next to your solution
text = read_input_text(__file__)  # Reads ../../data/2024/input01.txt
test_text = read_input_text(__file__, test=True)  # Reads ../../data/2024/test01.txt
```

### Complete solution example

```python
# File: y2024/day01_1.py
from coding_puzzle_tools import read_input_lines

def main(lines):
    # Your solution here
    return answer

if __name__ == "__main__":
    lines = read_input_lines(__file__)  # Automatically finds correct input file
    print(main(lines))
```

## Expected Directory Structure

The tools assume a directory structure like:

```
your-project/
  ├── data/
  │   └── 2024/
  │       ├── input01.txt
  │       ├── test01.txt
  │       ├── input02.txt
  │       └── test02.txt
  └── y2024/
      ├── day01_1.py
      ├── day01_2.py
      ├── day02_1.py
      └── day02_2.py
```

Or alternatively:

```
your-project/
  ├── data/
  │   └── 2024/
  │       └── input01.txt
  └── 2024/
      └── day01.py
```

## API Reference

### `puzzle_info(filepath, pad_day=False)`

Extracts year, day, and part from a solution file's path.

**Parameters:**
- `filepath` (Path): Path to the solution file, e.g. `Path(__file__)`.
- `pad_day` (bool): If True, return day as a zero-padded string (e.g., "01"). Default False.

**Returns:**
- `tuple`: `(year, day, part)`. `part` is `None` for files like `day01.py`.

**Example:**
```python
# In file y2024/day05_2.py
year, day, part = puzzle_info(Path(__file__))  # Returns (2024, 5, 2)
year, day, part = puzzle_info(Path(__file__), pad_day=True)  # Returns (2024, "05", 2)
```

### `read_input_lines(filepath, test=False, data_dir="../../data")`

Reads a solution's puzzle input file as a list of lines.

**Parameters:**
- `filepath` (str): Path to the solution file, e.g. `__file__`.
- `test` (bool): If True, read `testXX.txt`. If False, read `inputXX.txt`. Default False.
- `data_dir` (str): Path to the data directory, relative to the solution file. Default "../../data".

**Returns:**
- `list[str]`: The file's lines, without line endings.

**Example:**
```python
# In file y2024/day01_1.py
lines = read_input_lines(__file__)  # Reads ../../data/2024/input01.txt
sample = read_input_lines(__file__, test=True)  # Reads ../../data/2024/test01.txt
```

### `read_input_text(filepath, test=False, strip=True, data_dir="../../data")`

Reads a solution's puzzle input file as one string.

**Parameters:**
- `filepath` (str): Path to the solution file, e.g. `__file__`.
- `test` (bool): If True, read `testXX.txt`. If False, read `inputXX.txt`. Default False.
- `strip` (bool): If True, strip leading and trailing whitespace. Default True.
- `data_dir` (str): Path to the data directory, relative to the solution file. Default "../../data".

**Returns:**
- `str`: The file's contents.

**Example:**
```python
# In file y2024/day01_1.py
text = read_input_text(__file__)  # Reads ../../data/2024/input01.txt
raw = read_input_text(__file__, strip=False)  # Preserves whitespace
```

## License

MIT License
