# codecrafters-grep-python



A small, test-driven reimplementation of GNU grep in Python for the CodeCrafters kata. It supports common grep flags and aims to match the behavior required by the challenge.

## Features

- Search for PATTERN in one or more FILEs (or STDIN)
- Flags:
  - -n : print line numbers
  - -l : print only file names with matches
  - -i : ignore case
  - -v : invert match (show non-matching lines)
  - -x : match whole line
  - -c : print count of matching lines per file
- Works with multiple files and piped input
- Small, well-tested, and easy to extend

## Requirements

- Python 3.8+
- pytest (for running tests)

## Installation

Clone the repo and create a virtual environment:

```bash
git clone https://github.com/your-username/codecrafters-grep-python.git
cd codecrafters-grep-python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # if provided
```

## Usage

Run the CLI script (example assumes entry point is `grep.py`):

```bash
# Basic usage
python grep.py PATTERN FILE1 [FILE2 ...]

# Read from stdin
echo -e "hello\nworld" | python grep.py hello

# With flags
python grep.py -n -i "pattern" file.txt
python grep.py -c file1.txt file2.txt
python grep.py -l "TODO" src/*.py
```

Examples:

- Show matching lines with line numbers:
  python grep.py -n "TODO" README.md
- Count matches per file:
  python grep.py -c "import" src/*.py
- Ignore case and invert match:
  python grep.py -i -v "error" logs.txt

Adjust commands to your project structure (script name/path may vary).

## Tests

Run tests with pytest:

```bash
pytest
```

Add or update tests in the tests/ directory to validate behavior for each flag and combinations.

## Project Structure

- grep.py               - CLI entrypoint and argument parsing
- src/                  - core matching and file handling logic
- tests/                - unit and integration tests
- README.md             - this file

## Contributing

- Fork the repo and create feature branches.
- Write tests for new behavior.
- Open a PR with a clear summary and test coverage.

## License

MIT License — see LICENSE file.

## Author

Ifenaike Elias