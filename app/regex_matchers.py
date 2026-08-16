from app.tokenizer import tokenize_pattern

def single_match(pattern, char):
    match pattern:
        case r'\d':
            return char.isdigit()
        case r'\w':
            return char.isalnum() or char == '_'
        case r'.':
            return char != '\n'
        case _ if len(pattern) == 1:
            return pattern == char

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

            while (
                max_char_consumed < len(string)
                and single_match(token, string[max_char_consumed])
            ):
                max_char_consumed += 1

            for pick in range(max_char_consumed, 0, -1):
                rest_consumed = match(
                    tokens_left,
                    string[pick:],
                    0,
                    anchored_end
                )
                if rest_consumed is not None:
                    return pick + rest_consumed

            return None

        elif tokens[idx + 1] == "?":
            tokens_left = tokens[idx + 2:]

            if string and single_match(token, string[0]):
                rest_consumed = match(
                    tokens_left,
                    string[1:],
                    0,
                    anchored_end
                )

                if rest_consumed is not None:
                    return 1 + rest_consumed

            rest_consumed = match(
                tokens_left,
                string,
                0,
                anchored_end
            )

            if rest_consumed is not None:
                return rest_consumed

            return None

        elif tokens[idx + 1] == "*":
            tokens_left = tokens[idx + 2:]
            max_char_consumed = 0

            while (
                max_char_consumed < len(string)
                and single_match(token, string[max_char_consumed])
            ):
                max_char_consumed += 1

            for pick in range(max_char_consumed, -1, -1):
                rest_consumed = match(
                    tokens_left,
                    string[pick:],
                    0,
                    anchored_end
                )

                if rest_consumed is not None:
                    return pick + rest_consumed

            return None

    if not string or not single_match(token, string[0]):
        return None

    rest_consumed = match(
        tokens,
        string[1:],
        idx + 1,
        anchored_end
    )

    if rest_consumed is None:
        return None

    return 1 + rest_consumed


def parse_pattern(pattern):
    anchored_start = pattern.startswith("^")
    anchored_end = pattern.endswith("$")

    if anchored_start:
        pattern = pattern[1:]

    if anchored_end:
        pattern = pattern[:-1]

    tokens = tokenize_pattern(pattern)

    return tokens, anchored_start, anchored_end


def match_pattern(input_line, pattern):
    tokens, anchored_start, anchored_end = parse_pattern(pattern)

    positions = [0] if anchored_start else range(len(input_line))

    for i in positions:
        consumed = match(
            tokens,
            input_line[i:],
            0,
            anchored_end
        )

        if consumed is not None:
            return input_line[i:i + consumed]

    return None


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
            break

        consumed = match(
            tokens,
            input_line[i:],
            0,
            anchored_end
        )

        if consumed is not None:
            results.append(input_line[i:i + consumed])
            i += max(consumed, 1)
        else:
            i += 1

    return results