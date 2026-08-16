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
            return len(string) == 0
        return True 

    token = tokens[idx]

    if type(token) is dict:
        remaining_token = tokens[idx + 1:]
        for tok in token["options"]:
            new_token = tok + remaining_token
            if match(new_token, string, 0, anchored_end):
                return True
        return False
    if idx + 1 < len(tokens):
        if tokens[idx + 1] == "+":
            tokens_left = tokens[idx + 2:]            
            max_char_consumed = 0
            while max_char_consumed < len(string) and single_match(token, string[max_char_consumed]):
                max_char_consumed += 1

            for pick in range(max_char_consumed, 0, -1):
                if match(tokens_left, string[pick:], 0, anchored_end):
                    return True
            return False 
        elif tokens[idx + 1] == "?":
            tokens_left= tokens[idx + 2:]
            # check if it matches 1 or 0
            #  if it matches 1 char move on and continue matching the rest
            if string and single_match(token, string[0]):
                if match(tokens_left, string[1:], 0, anchored_end):
                    return True
            # else if we eare not matching that character lets move on with the rest of the tokens but include the char it was not matching 
            return match(tokens_left, string, 0, anchored_end)
        elif tokens[idx + 1] == "*":
            tokens_left = tokens[idx + 2:]            
            max_char_consumed = 0
            while max_char_consumed < len(string) and single_match(token, string[max_char_consumed]):
                max_char_consumed += 1
            for pick in range(max_char_consumed, -1, -1):
                if match(tokens_left, string[pick:], 0, anchored_end):
                    return True
            return False 
    if not string or not single_match(token, string[0]):
        return False
    return match(tokens, string[1:], idx + 1, anchored_end)
    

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
        if match(tokens, input_line[i:], 0, anchored_end):
            return True
    return False


def main():
    if sys.argv[1] != "-E":
        print("Expected first argument to be '-E'")
        exit(1)

    pattern = sys.argv[2]
    input_lines = sys.stdin.read()
    matched = False

    print("Logs from your program will appear here!", file=sys.stderr)

    for line in input_lines.splitlines():
        if match_pattern(line, pattern):
            print(line)
            matched = True

    exit(1 if not matched else 0)


if __name__ == "__main__":
    main()
