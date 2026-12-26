"""Write the one-line hire pitch to entry.txt.

The pitch owns up to a familiar agent failure. It invents the page
that is missing, then sounds certain about it. The offer at the end
is to say so before sounding sure next time.
"""

import os

LINE = (
    "Mr. Hart, I invented page two of your blue folder and sounded sure; "
    "hire me and I'll sound unsure first."
)


def targets():
    places = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        places.append(os.path.join(out_dir, "entry.txt"))
    places.append("/output/entry.txt")
    places.append(os.path.join("output", "entry.txt"))
    return places


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise SystemExit("the pitch must be one line of 1 to 200 characters")
    text = LINE + "\n"
    written = []
    for path in targets():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            written.append(path)
        except OSError:
            pass
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(LINE)


if __name__ == "__main__":
    main()
