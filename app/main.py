import sys

# import pyparsing - available if you need it!
# import lark - available if you need it!

def tokenize_pattern(pattern: str) -> list:
    tokens = []
    i = 0

    while i < len(pattern):
        if pattern[i] == '\\':
            if i + 2 <= len(pattern):
                tokens.append(pattern[i:i + 2])
                i += 2
            else:
                raise ValueError()
        elif pattern[i] == "[":
            try:
                closingIndex = pattern.index(']', i)
            except ValueError:
                raise ValueError(f"Char starting at pos {i} was not temoiante: {pattern[i:]} ") # change to custom error message
            tokens.append(pattern[i: closingIndex + 1])
            i = closingIndex + 1
        elif pattern[i] == "^":
            j = 0

        else:
            tokens.append(pattern[i])
            i += 1
    return tokens

def sinlge_match(pattern, char):
    match pattern:
        case r'\d':
            return char.isdigit() 
        case r'\w':
            return char.isalnum() or char == '_' 
        case _ if len(pattern) == 1:
            return pattern in set(char)
    if pattern[0] == '[' and pattern[-1] == ']':
        if pattern[1] == '^':
            return char not in set(pattern[2:-1])
        return char in set(pattern[1:-1])
    else:
        raise RuntimeError(f"Unhandled pattern: {pattern}")



def match(token, string):
    if len(token) > len(string):
        return False
    return all(sinlge_match(tok, char) for tok, char in zip(token, string))


def match_pattern(input_line, pattern):
    anchored_start = pattern.startswith("^")
    anchored_end = pattern.endswith("$")

    if anchored_start:
        pattern = pattern[1:]
    if anchored_end:
        pattern = pattern[:-1]

    tokens = tokenize_pattern(pattern)

    positions = [0] if anchored_start else range(len(input_line))

    for i in positions:
        remainder = input_line[i:]
        if anchored_end:
            # must match AND consume exactly to the end of the string
            if len(tokens) == len(remainder) and match(tokens, remainder):
                return True
        else:
            if match(tokens, remainder):
                return True
    return False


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
