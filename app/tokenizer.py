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
                raise ValueError(
                    f"malformed pattern '[' at pos {i} was not teminated: {pattern[i:]}"
                )
            tokens.append(pattern[i: closingIndex + 1])
            i = closingIndex + 1
        elif pattern[i] == "(":
            try:
                closingIndex = pattern.index(")", i)
            except ValueError:
                raise ValueError(
                    f"malformed pattern '(' at pos {i} was not teminated: {pattern[i:]}"
                )
            group = pattern[i + 1: closingIndex]
            alts = group.split("|")
            alts = [tokenize_pattern(alt) for alt in alts]
            tokens.append({"options": alts})
            i = closingIndex + 1
        else:
            tokens.append(pattern[i])
            i += 1

    return tokens