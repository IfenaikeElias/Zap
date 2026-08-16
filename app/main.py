import sys

from app.cli import parse_args
from app.file_system_handler import collect_files
from app.regex_matchers import match_pattern, find_all_matches


def main():
    pattern, raw_paths, show_only_match, recursive = parse_args()

    if raw_paths:
        file_paths = collect_files(raw_paths, recursive)

        multiple_files = len(file_paths) > 1

        line_sources = []

        for path in file_paths:
            with open(path) as f:
                lines = f.read().splitlines()

            for line in lines:
                prefix = f"{path}:" if multiple_files else ""
                line_sources.append((line, prefix))

    else:
        input_text = sys.stdin.read()
        line_sources = [
            (line, "")
            for line in input_text.splitlines()
        ]

    matched_any = False

    for line, prefix in line_sources:
        if show_only_match:
            results = find_all_matches(line, pattern)

            if results:
                matched_any = True

                for result in results:
                    print(f"{prefix}{result}")

        else:
            result = match_pattern(line, pattern)

            if result is not None:
                print(f"{prefix}{line}")
                matched_any = True

    return 0 if matched_any else 1


if __name__ == "__main__":
    raise SystemExit(main())