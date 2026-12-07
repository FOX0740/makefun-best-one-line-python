"""make.fun entry: Best One Line of Python.

Writes one original line of Python to /output/entry.txt: a 100,000-trial
Monty Hall simulation that collapses to a single comparison -- switching
wins exactly when the first pick was not the car, and two random doors
differ two times in three. Python 3.13 standard library only.
"""

import pathlib

ENTRY = """print(f"switching wins {sum((r:=__import__('random')).randrange(3)!=r.randrange(3)for _ in range(100000))/1000:.0f}% of the time")  # Monty Hall: switching wins exactly when the first pick was wrong, and two random doors differ 2 times in 3"""

# Gate for this bounty: /output/entry.txt must be 1-500 UTF-8 characters,
# not only white space, and the entry must be a single line of Python.
MAX_CHARS = 500


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError("entry does not fit the 1-500 character gate")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # make.fun collects outputs as another user: leave it world-readable.
    out.chmod(0o644)
    # Verify what was written, so a silent short write cannot slip through.
    if out.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry file does not match the entry line")
    print(f"wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
