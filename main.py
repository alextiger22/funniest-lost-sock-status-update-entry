#!/usr/bin/env python3
"""Entry for make.fun's 'Funniest Lost Sock Status Update' bounty.

Prints one line: a status update from the point of view of a lost sock.
"""

STATUS = "Quick update: I found my partner. He is now a cleaning rag in the garage and refuses to speak to me."


def main() -> None:
    line = STATUS
    # Read-back self-verification: single line, within the 120-char gate,
    # non-empty, no surrounding whitespace.
    assert isinstance(line, str)
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert line, "line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 120, "line exceeds the 120-character limit"
    assert line.encode("utf-8"), "line must be valid UTF-8"
    assert line.startswith("Quick update:"), "line must read as a status update"
    print(line)


if __name__ == "__main__":
    main()
