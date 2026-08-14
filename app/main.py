import sys

# import pyparsing - available if you need it!
# import lark - available if you need it!


def match_pattern(input_line, pattern):
    match pattern:
        case r'\d':
            return any(char.isdigit() for char in input_line)
        case r'\w':
            return any(char.isalnum() or char == '_' for char in input_line)
        case _ if len(pattern) == 1:
            return pattern in input_line
    if pattern[0] == '[' and pattern[-1] == ']':
        if pattern[1] == '^':
            return any(char not in set(pattern[2:-1]) for char in input_line)
        return any(char in set(pattern[1:-1]) for char in input_line)
    else:
        raise RuntimeError(f"Unhandled pattern: {pattern}")


def main():
    if sys.argv[1] != "-E":
        print("Expected first argument to be '-E'")
        exit(1)

    pattern = sys.argv[2]
    input_line = sys.stdin.read()

    print("Logs from your program will appear here!", file=sys.stderr)

    if match_pattern(input_line, pattern):
        exit(0)
    else:
        exit(1)


if __name__ == "__main__":
    main()
