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
        elif pattern[i] == "(":
            try:
                closingIndex = pattern.index(")", i)
            except ValueError:
                raise ValueError(f"malformed pattern")
            group = pattern[i + 1: closingIndex]
            alts = group.split("|")
            alts = [tokenize_pattern(alt) for alt in alts]
            tokens.append({"options":alts})
            i = closingIndex + 1
        else:
            tokens.append(pattern[i])
            i += 1
    return tokens

def single_match(pattern, char):
    match pattern:
        case r'\d':
            return char.isdigit() 
        case r'\w':
            return char.isalnum() or char == '_' 
        case r'.':
            return char != '\n'
        case _ if len(pattern) == 1:
            return pattern in set(char)
    if pattern[0] == '[' and pattern[-1] == ']':
        if pattern[1] == '^':
            return char not in set(pattern[2:-1])
        return char in set(pattern[1:-1])
    else:
        raise RuntimeError(f"Unhandled pattern: {pattern}")

def match(tokens, string, idx, anchored_end=False):
    if idx == len(tokens):
        if anchored_end:
            return 0 if len(string) == 0 else None
        return 0

    token = tokens[idx]

    if type(token) is dict:
        remaining_token = tokens[idx + 1:]
        for tok in token["options"]:
            new_token = tok + remaining_token
            consumed = match(new_token, string, 0, anchored_end)
            if consumed is not None:
                return consumed
        return None

    if idx + 1 < len(tokens):
        if tokens[idx + 1] == "+":
            tokens_left = tokens[idx + 2:]
            max_char_consumed = 0
            while max_char_consumed < len(string) and single_match(token, string[max_char_consumed]):
                max_char_consumed += 1
            for pick in range(max_char_consumed, 0, -1):
                rest_consumed = match(tokens_left, string[pick:], 0, anchored_end)
                if rest_consumed is not None:
                    return pick + rest_consumed
            return None

        elif tokens[idx + 1] == "?":
            tokens_left = tokens[idx + 2:]
            if string and single_match(token, string[0]):
                rest_consumed = match(tokens_left, string[1:], 0, anchored_end)
                if rest_consumed is not None:
                    return 1 + rest_consumed
            rest_consumed = match(tokens_left, string, 0, anchored_end)
            if rest_consumed is not None:
                return rest_consumed
            return None

        elif tokens[idx + 1] == "*":
            tokens_left = tokens[idx + 2:]
            max_char_consumed = 0
            while max_char_consumed < len(string) and single_match(token, string[max_char_consumed]):
                max_char_consumed += 1
            for pick in range(max_char_consumed, -1, -1):
                rest_consumed = match(tokens_left, string[pick:], 0, anchored_end)
                if rest_consumed is not None:
                    return pick + rest_consumed
            return None

    if not string or not single_match(token, string[0]):
        return None
    rest_consumed = match(tokens, string[1:], idx + 1, anchored_end)
    if rest_consumed is None:
        return None
    return 1 + rest_consumed
    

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
        consumed = match(tokens, input_line[i:], 0, anchored_end)
        if consumed is not None:
            return input_line[i:i + consumed]  # the exact matched substring
    return None  # no match anywhere

def find_all_matches(input_line, pattern):
    anchored_start = pattern.startswith("^")
    anchored_end = pattern.endswith("$")

    core_pattern = pattern
    if anchored_start:
        core_pattern = core_pattern[1:]
    if anchored_end:
        core_pattern = core_pattern[:-1]

    tokens = tokenize_pattern(core_pattern)

    results = []
    i = 0
    while i < len(input_line):
        if anchored_start and i != 0:
            break  # ^ only allows position 0, no point scanning further
        consumed = match(tokens, input_line[i:], 0, anchored_end)
        if consumed is not None:
            results.append(input_line[i:i + consumed])
            i += max(consumed, 1)  # avoid infinite loop on zero-length matches
        else:
            i += 1
    return results

import os

def collect_files(paths, recursive):
    all_files = []
    for path in paths:
        if os.path.isdir(path):
            if not recursive:
                print(f"{path}: Is a directory")
                continue
            for dirpath, _, filenames in os.walk(path):
                for filename in filenames:
                    all_files.append(os.path.join(dirpath, filename))
        else:
            all_files.append(path)
    return all_files

def main():
    args = sys.argv[1:]

    show_only_match = "-o" in args or "-Po" in args or "-oP" in args
    recursive = "-r" in args
    has_mode_flag = any(f in args for f in ("-E", "-P", "-Po", "-oP"))

    positional = [a for a in args if not a.startswith("-")]

    if not has_mode_flag or len(positional) < 1:
        print("Usage: program (-E|-P) [-o] [-r] <pattern> [file/dir...]")
        exit(1)

    pattern = positional[0]
    raw_paths = positional[1:]

    print("Logs from your program will appear here!", file=sys.stderr)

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
        line_sources = [(line, "") for line in input_text.splitlines()]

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

    exit(0 if matched_any else 1)

if __name__ == "__main__":
    main()