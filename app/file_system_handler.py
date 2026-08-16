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
                    all_files.append(
                        os.path.join(dirpath, filename)
                    )
        else:
            all_files.append(path)

    return all_files