# SPDX-License-Identifier: MIT
"""Write the make.fun entry for "One Packet, One Genius Upgrade".

The bounty gate is a single sentence of 1-180 characters. This program
writes the entry as UTF-8 (no BOM, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then reads it back and
verifies it byte for byte before exiting successfully.
"""

import os
import sys

ENTRY = (
    "Brown a knob of butter with sliced garlic until nutty, bloom the "
    "seasoning packet in it, then toss in the noodles and a splash of "
    "starchy water for a glossy, savoury coat."
)
MAX_CHARS = 180


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        return fail(f"entry length {len(ENTRY)} outside 1-{MAX_CHARS} characters")
    if ENTRY != ENTRY.strip():
        return fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in ENTRY):
        return fail("entry contains control characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        return fail("entry is not a single line")
    if not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        return fail("entry must be exactly one sentence ending in a full stop")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    payload = ENTRY.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(payload)

    with open(output_path, "rb") as handle:
        written = handle.read()
    if written != payload:
        return fail("read-back does not match the entry bytes")
    if written.startswith(b"\xef\xbb\xbf"):
        return fail("entry.txt starts with a UTF-8 BOM")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        return fail("entry.txt ends with a newline")

    decoded = written.decode("utf-8")
    if decoded != ENTRY:
        return fail("decoded read-back differs from the entry")
    if not 1 <= len(decoded) <= MAX_CHARS:
        return fail("written entry length outside the gate")

    print(f"wrote {output_path} ({len(decoded)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
