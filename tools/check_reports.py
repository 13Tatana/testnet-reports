#!/usr/bin/env python3
"""Check the cycle reports of this repository.

  check_reports.py --root DIR                    every report under DIR
  check_reports.py --root DIR --changed FILE     also apply the rules for an
                                                 operator's pull request; FILE
                                                 lists the changed paths,
                                                 NUL-separated

Exit status 0 when everything passes, 1 otherwise. Reads files only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EPOCH_DIR = "epoch9"
NAME = re.compile(r"^(ext-\d\d)-R([1-9]|1[0-9])-report\.md$")
MAX_BYTES = 64 * 1024

FIELDS = (
    "Epoch and node name:",
    "Public pool address:",
    "Election ID and observed UTC interval:",
    "Pre-election head, wallet balance, free disk, memory and restarts:",
    "Stake acceptance",
    "Handover",
    "Previous stake recovery",
    "Read check",
    "Coordinated load window",
    "Incident or unresolved item:",
    "Clock",
)

# Reports received by direct message before this repository existed, kept as sent.
IMPORTED = frozenset({
    "ext-05-R1-report.md", "ext-05-R2-report.md", "ext-18-R1-report.md",
})

IPV4 = re.compile(r"(?<![\d.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\d.])")
IPV6 = re.compile(r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{1,4}:){4,7}[0-9A-Fa-f]{1,4}(?![0-9A-Fa-f:])")
SECRET_LABEL = re.compile(
    r"(private[ _-]?key|secret|mnemonic|seed[ _-]?phrase|password|passphrase|api[ _-]?key|token)"
    r"\s*[:=]\s*\S{8,}", re.IGNORECASE)
PEM = re.compile(r"-----BEGIN [A-Z ]+-----")
WORDS = re.compile(r"^(?:[a-z]{3,8}\s+){11,23}[a-z]{3,8}$")


def find_addresses(text: str) -> list[str]:
    found = []
    for match in IPV4.finditer(text):
        parts = [int(p) for p in match.groups()]
        if all(p <= 255 for p in parts) and parts[0] not in (0, 127):
            found.append(match.group(0))
    found.extend(m.group(0) for m in IPV6.finditer(text))
    return found


def find_secrets(text: str) -> list[str]:
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        if PEM.search(line):
            found.append(f"line {number}: a PEM block")
        if SECRET_LABEL.search(line):
            found.append(f"line {number}: a labelled secret value")
        if WORDS.match(line.strip()):
            found.append(f"line {number}: looks like a mnemonic")
    return found


def check_report(path: Path, seats: dict[str, str]) -> list[str]:
    errors = []
    match = NAME.match(path.name)
    if not match:
        return [f"{path.name}: name must be ext-NN-Rn-report.md, n = the term the report covers"]
    seat = match.group(1)
    if path.parent.name != seat:
        errors.append(f"file for {seat} is in the directory of {path.parent.name}")
    if seat not in seats:
        return errors + [f"{seat} is not a seat of this epoch"]
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        errors.append(f"larger than {MAX_BYTES} bytes")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return errors + ["not UTF-8 text"]
    if not text.strip():
        return errors + ["empty"]
    if seats[seat].lower() not in text.lower():
        errors.append(f"does not contain the pool address of {seat}")
    if path.name not in IMPORTED:
        lines = [line.strip() for line in text.splitlines()]
        for field in FIELDS:
            values = [line.split(":", 1)[1].strip() for line in lines
                      if line.startswith(field) and ":" in line]
            if not values:
                errors.append(f'missing the line "{field}"')
            elif not any(values):
                errors.append(f'the line "{field}" has no value (write NOT RUN and the reason)')
    for address in find_addresses(text):
        errors.append(f"contains an IP address ({address}); remove it, this repository is public")
    errors.extend(find_secrets(text))
    return errors


def check_scope(changed: list[str]) -> list[str]:
    """Rules for an operator's pull request: one seat, report files only."""
    errors, seats = [], set()
    for name in changed:
        parts = Path(name).parts
        if len(parts) != 3 or parts[0] != EPOCH_DIR or not NAME.match(parts[2]):
            errors.append(f"{name}: an operator's pull request may only add or change "
                          f"{EPOCH_DIR}/ext-NN/ext-NN-Rn-report.md")
        else:
            seats.add(parts[1])
    if len(seats) > 1:
        errors.append(f"one pull request, one seat (found {', '.join(sorted(seats))})")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--seats", type=Path, default=Path(__file__).resolve().parent.parent / "seats.json")
    parser.add_argument("--changed", type=Path, help="NUL-separated list of the paths a pull request changes")
    args = parser.parse_args()

    seats = json.loads(args.seats.read_text())["seats"]
    failures = 0
    if args.changed:
        changed = [name for name in args.changed.read_bytes().decode("utf-8", "replace").split("\0") if name]
        for error in check_scope(changed):
            print(f"FAIL {error}")
            failures += 1
    reports = sorted((args.root / EPOCH_DIR).glob("ext-*/*"))
    for path in reports:
        if not path.is_file() or path.is_symlink():
            print(f"FAIL {path.relative_to(args.root)}: not a regular file")
            failures += 1
            continue
        errors = check_report(path, seats)
        for error in errors:
            print(f"FAIL {path.relative_to(args.root)}: {error}")
        failures += len(errors)
        if not errors:
            print(f"ok   {path.relative_to(args.root)}")
    print(f"{len(reports)} files checked, {failures} problems")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
