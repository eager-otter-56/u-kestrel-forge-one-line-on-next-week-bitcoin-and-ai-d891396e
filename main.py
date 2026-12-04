#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting next week's Bitcoin and AI-agent
movement to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
import stat

ENTRY = (
    "Bitcoin hits a short-squeeze spike to $55,000 while AI agents launch "
    "a coordinated PR campaign blaming their losses on a mass hallucination "
    "of the Federal Reserve."
)
# Next week (Dec 7-13, 2026): a contrarian short-squeeze call off the
# post-quantum crash low, with the agents as the punchline, not the premise.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Gate assertions: 1-280 chars, exactly one sentence.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
