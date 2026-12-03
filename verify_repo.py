#!/usr/bin/env python3
"""Deterministic integrity, checksum, and anti-drift verifier for plfm-radar-rnd."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REQUIRED_DOCS = [
    "INDEX.md",
    "README.md",
    "AGENT.md",
    "IDENTITY.md",
    "PROMPTS.md",
    "CONTEXT.md",
    "MEMORY.md",
    "PLAN.md",
    "CHANGELOG.md",
    "STATE.md",
    "TASK.md",
    "MONITOR.md",
    "JOB.md",
    "SUBAGENTS.md",
    "TODO.md",
    "CHECKLIST.md",
    "SPEC.md",
    "QUICKSTART.md",
    "GUIDE.md",
    "COOKBOOK.md",
    "SOURCE_INVENTORY.md",
    "MISSING_MATERIALS.md",
    "CHECKSUMS.sha256",
]

FORBIDDEN_TOKEN_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"glpat-[A-Za-z0-9_-]{15,}"),
    re.compile(r"tskey-[A-Za-z0-9_-]{15,}"),
]


def verify_checksums(manifest_path: Path) -> tuple[int, list[str]]:
    errors: list[str] = []
    checked = 0
    for line_no, raw in enumerate(manifest_path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2:
            errors.append(f"CHECKSUMS.sha256:{line_no}: malformed line")
            continue
        expected_hash, rel_path = parts
        target = ROOT / rel_path
        if not target.is_file():
            errors.append(f"MISSING FILE: {rel_path}")
            continue
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        if digest != expected_hash:
            errors.append(f"HASH MISMATCH: {rel_path} (expected {expected_hash}, got {digest})")
        checked += 1
    return checked, errors


def main() -> int:
    failures: list[str] = []

    for name in REQUIRED_DOCS:
        p = ROOT / name
        if not p.is_file() or p.stat().st_size == 0:
            failures.append(f"Missing or empty required document: {name}")

    state_file = ROOT / "docs" / "project-context" / "state.json"
    if not state_file.is_file():
        failures.append("Missing docs/project-context/state.json")
    else:
        try:
            json.loads(state_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failures.append(f"Invalid state.json: {exc}")

    for doc in REQUIRED_DOCS:
        p = ROOT / doc
        if p.is_file() and doc != "CHECKSUMS.sha256":
            text = p.read_text(encoding="utf-8", errors="ignore")
            failures.extend(
                f"Secret pattern detected in {doc}"
                for pat in FORBIDDEN_TOKEN_PATTERNS
                if pat.search(text)
            )
            if re.search(r"MainBoard\s+Rev[-]ECO1", text):
                failures.append(f"Forbidden fabricated ECO revision term found in {doc}")

    manifest = ROOT / "CHECKSUMS.sha256"
    checked_count = 0
    if manifest.is_file():
        checked_count, cs_errors = verify_checksums(manifest)
        failures.extend(cs_errors)

    clock_script = ROOT / "tools" / "manufacturing" / "check_fpga_clocks.py"
    if clock_script.is_file():
        res = subprocess.run(
            [sys.executable, str(clock_script), "--verify-xdc"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            failures.append(f"check_fpga_clocks.py --verify-xdc failed: {res.stdout} {res.stderr}")

    if failures:
        sys.stdout.write("VERIFY_REPO_FAIL\n")
        for item in failures:
            sys.stdout.write(f" - {item}\n")
        return 1

    sys.stdout.write(
        f"VERIFY_REPO_PASS | docs={len(REQUIRED_DOCS)} | checksums_verified={checked_count}\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
