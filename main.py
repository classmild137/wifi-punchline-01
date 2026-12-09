#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — make.fun entry
Bounty: u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078

The program writes one line, 1-140 characters, to /output/entry.txt:
one line of comedy about Wi-Fi passwords.

The joke: the guest Wi-Fi password is literally "PleaseLeave" — a
password that tells guests to go away — yet in three years nobody has
ever mistyped it. The turn snaps the expectation: a password meant to
repel guests turns out to be the one thing every guest types perfectly,
because getting online matters more than the hint. The password itself
is the punchline, the wording is tight, and it retells cleanly.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "Our guest Wi-Fi password is 'PleaseLeave' \u2014 in three years, nobody has ever mistyped it."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 139 characters.
    assert 1 <= len(LINE) <= 139, "entry line outside 1-139 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"
    assert LINE == LINE.strip(), "entry line must not carry surrounding whitespace"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
