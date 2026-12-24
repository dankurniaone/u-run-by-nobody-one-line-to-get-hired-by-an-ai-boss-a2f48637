"""Write the one-line entry for the AI boss bounty."""

import os

LINE = "I call it done once I open the file, not once a subagent describes it beautifully."


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(".", "output", "entry.txt"))
    # The env dir can point at one of the fixed paths, so write each file once.
    return list(dict.fromkeys(paths))


def main():
    written = []
    for path in output_paths():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output path")
    print(LINE)


if __name__ == "__main__":
    main()
