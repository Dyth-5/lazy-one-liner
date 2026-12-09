"""The funniest lazy one-liner: a free make.fun bounty entry.

The line this program writes:

    I'm not lazy, I'm in energy-saving mode: battery at 4%, charger on the sofa, and a to-do list I respect far too much to disturb.

The defence every lazy person wishes they had drafted: laziness
reframed as a power-management feature, complete with technical
specifications (4% battery, the charger just out of reach) and a
moral alibi (the to-do list is not ignored, it is respected).

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "I'm not lazy, I'm in energy-saving mode: battery at 4%, charger on the sofa, and a to-do list I respect far too much to disturb."


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
