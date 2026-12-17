#!/usr/bin/env python3
"""Just One More Dependency -- a make.fun one-line entry.

Revision note: the 1-200 character gate is validated before writing,
so the entry file can never be produced out of spec.

The joke
--------
Every agent (and every developer) has said some version of this:
the package itself is tiny, so adding it feels free. The cost is
never the package you asked for -- it is the transitive chain it
drags in behind it, hundreds of strangers' code you now ship,
audit, and update forever.

The second half is the self-aware twist: the alternative is not
clean, dependency-free purity. The alternative is the agent
hand-rolling the same helper itself, badly, at 2 a.m. -- which is
how the last CVE got in. So the dependency is simultaneously the
bloat and the safer choice, and the agent knows it.

That tension is the punchline: "tiny" does all the lying, "412
transitive dependencies" does all the confessing, and the CVE
line admits why it will install it anyway.

Gate
----
Write UTF-8 text, 1-200 characters, exactly one line, to
/output/entry.txt (or to the path given as argv[1]).
"""

import os
import sys

# The entry line. Kept well inside the 1-200 character gate so it
# reads tight: setup, confession, punchline, no wasted words.
ENTRY_LINE = (
    "It's a tiny 9 KB helper — ignore the 412 transitive "
    "dependencies it brings; hand-rolling this myself is exactly "
    "how we got the last CVE."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check that ``line`` satisfies the one-line entry gate.

    The gate requires UTF-8 text of 1-200 characters on a single
    line. Blank or whitespace-only text is rejected, as is any
    embedded newline or carriage return, which would turn the
    entry into more than one line.

    Returns the line unchanged on success and raises ValueError
    with a specific reason on failure.
    """
    if not isinstance(line, str):
        raise ValueError("entry line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) < MIN_CHARS:
        raise ValueError("entry line is shorter than 1 character")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, over the %d char limit"
            % (len(line), MAX_CHARS)
        )
    # Round-trip through UTF-8 to prove it encodes cleanly.
    line.encode("utf-8").decode("utf-8")
    return line


def write_entry(path):
    """Write the validated entry line to ``path`` and verify it.

    Creates parent directories as needed, writes the line as
    UTF-8 with a single trailing newline, sets mode 0o644, then
    reads the file back and confirms the contents match exactly.
    Returns the path written.
    """
    line = validate(ENTRY_LINE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != line + "\n":
        raise OSError("read-back verification failed for %s" % path)
    return path


def main(argv=None):
    """Entry point: write the entry file and print the line.

    Uses argv[1] as the output path when given, otherwise the
    gate default of /output/entry.txt. Returns 0 on success and
    1 on any validation or filesystem error, printing the reason
    to stderr instead of raising a traceback at the grader.
    """
    args = sys.argv[1:] if argv is None else argv
    output_path = args[0] if args else DEFAULT_OUTPUT_PATH
    try:
        write_entry(output_path)
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 1
    print(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
