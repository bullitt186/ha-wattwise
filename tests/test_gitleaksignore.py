"""The secret-scan exceptions: each entry is a gitleaks fingerprint with a reason above it."""

import pathlib
import re

FILE = pathlib.Path(__file__).parent.parent / ".gitleaksignore"
FINGERPRINT = re.compile(r"^[0-9a-f]{40}:[^:\s]+:[a-z0-9-]+:\d+$")


def test_every_entry_is_a_fingerprint_with_a_reason():
    lines = FILE.read_text().splitlines()
    for i, line in enumerate(lines):
        if not line.startswith("#"):
            assert FINGERPRINT.match(line), line
            assert lines[i - 1].startswith("#"), f"no reason above: {line}"
