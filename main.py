"""A one headline entry about the last day of crypto.

The joke lands in the final three words of the sentence.
Everything before that point sounds like a sober audit finding.
Then the reserve turns out to be three men named Dave.
They pass the same money back and forth on a payment app.
That small picture says more than a chart ever could.

This program has one job and it does that job plainly.
It writes the headline to a single text file.
The output folder wins when the runner provides one.
A local file is used when no output folder exists.
No network call is made at any point during the run.
No input is read from the keyboard or the environment.
The text never changes between runs or machines.
"""

import os


# The headline is stored once, exactly as it should print.
# A trailing newline closes the file in the usual Unix way.
HEADLINE = (
    "Stablecoin Reserves Revealed as Three Daves Venmoing Each Other\n"
)


def choose_destination():
    """Pick the output path for this run.

    The grading runner mounts an output folder for entries.
    Local runs usually have no such folder at the root.
    Checking first keeps both cases free of surprises.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def write_headline(destination):
    """Write the fixed headline to the chosen destination.

    UTF-8 keeps the bytes stable on every platform.
    The newline setting stops Windows style line endings.
    """
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(HEADLINE)


def main():
    """Run the entry from start to finish."""
    target = choose_destination()
    write_headline(target)


if __name__ == "__main__":
    main()
