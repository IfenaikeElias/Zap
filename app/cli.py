import sys


def parse_args():
    args = sys.argv[1:]

    show_only_match = "-o" in args or "-Po" in args or "-oP" in args
    recursive = "-r" in args
    has_mode_flag = any(
        f in args for f in ("-E", "-P", "-Po", "-oP")
    )

    positional = [a for a in args if not a.startswith("-")]

    if not has_mode_flag or len(positional) < 1:
        print(
            "Usage: program (-E|-P) [-o] [-r] "
            "<pattern> [file/dir...]"
        )
        raise SystemExit(1)

    pattern = positional[0]
    raw_paths = positional[1:]

    return pattern, raw_paths, show_only_match, recursive