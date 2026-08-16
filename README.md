# Zap

This project is a lightweight Python implementation of a grep-style search tool built for the CodeCrafters challenge. It reads from files or standard input, matches custom regex-like patterns, and prints the relevant lines or substrings without using external libraries.

> The implementation is intentionally focused on the core matching engine and CLI behavior required by the challenge, rather than a full GNU grep clone.

---

## Table of Contents

- [Core Features](#core-features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Supported Pattern Features](#supported-pattern-features)
- [Running the Tests](#running-the-tests)
- [Project Notes](#project-notes)

---

## Core Features

- Search one or more files or read from standard input
- Recursively scan directories when `-r` is set
- Match against a custom regex engine with support for common pattern operators
- Print either the whole matching line or just the matched substring with `-o`
- Return exit code `0` when a match is found and `1` otherwise
- Keep the implementation small, readable, and test-driven

---

## Project Structure

```text
zap/
├── app/
│   ├── __init__.py
│   ├── cli.py                 # CLI parsing and flag handling
│   ├── file_system_handler.py # file and directory discovery
│   ├── main.py                # entry point for the program
│   ├── regex_matchers.py      # match logic and regex-style scanning
│   └── tokenizer.py           # pattern tokenization
├── tests/
│   ├── test_files_system.py
│   ├── test_regex_matcher.py
│   └── test_tokenizer.py
├── codecrafters.yml          # CodeCrafters runtime config
├── pyproject.toml            # Python project metadata and pytest settings
├── your_program.sh           # local runner script
├── uv.lock                   # uv lock file
├── README.md                 # project documentation
├── .gitignore                # ignored local build and environment files
└── .venv/                    # local virtual environment (ignored)
```

---

## Installation

### Prerequisites

- Python 3.14+
- [uv](https://docs.astral.sh/uv/) for the recommended workflow

### Setup

```bash
git clone <your-repo-url>
cd Zap
uv sync --group dev
```

If you are not using `uv`, a standard venv setup also works:

```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest
```

---

## Usage

The CLI expects a mode flag (`-E` or `-P`), a pattern, and then one or more files or directories.

### Basic file search

```bash
uv run --quiet -m app.main -E "hello" sample.txt
```

### Search multiple files

```bash
uv run --quiet -m app.main -P "error" file1.txt file2.txt
```

### Read from standard input

```bash
echo -e "hello\nworld" | uv run --quiet -m app.main -P "hello"
```

### Recursive directory search

```bash
uv run --quiet -m app.main -E -r "TODO" .
```

### Print only the matched substring

```bash
uv run --quiet -m app.main -Po "\d+" data.txt
```

### Exit behavior

- `0` if at least one match is found
- `1` if no matches are found
- `1` if usage is invalid

---

## Supported Pattern Features

The implementation supports a focused subset of regex-style syntax that matches the project’s actual matcher:

- Literal text: `hello`, `world`
- Dot wildcard: `.`
- Digit class: `\d`
- Word class: `\w`
- Character classes: `[abc]`, `[^abc]`
- Alternation: `(cat|dog)`
- Anchors: `^hello`, `world$`, `^hello$`
- Quantifiers: `a+`, `a?`, `a*`

Examples:

```bash
uv run --quiet -m app.main -E "a+" text.txt
uv run --quiet -m app.main -E "(cat|dog)" text.txt
uv run --quiet -m app.main -E "^hello" text.txt
uv run --quiet -m app.main -E "\d+" data.txt
```

---

## Running the Tests

The project includes a pytest suite for tokenization, matching, and recursive file collection.

```bash
uv run pytest
```

Or, without uv:

```bash
pytest
```

The tests validate:

- literal and wildcard matching
- anchors and quantifiers
- digit and word classes
- character classes and alternation
- recursive directory discovery

---

## Project Notes

This project is a practical example of building a search tool from first principles:

- It demonstrates custom tokenization and recursive pattern matching
- It keeps the CLI minimal and easy to reason about
- It balances practical grep-like behavior with test-driven development
- It is intentionally simpler than a full production regex engine, but it covers the core challenge requirements well

The codebase is cleanly split between argument parsing, file handling, and the matching engine, which makes the project easy to extend if more grep functionality is needed later.

---

## Future Improvements

- Add broader GNU grep flag support
- Expand pattern coverage beyond the current subset
- Improve edge-case handling for more complex inputs
- Add more CLI integration tests