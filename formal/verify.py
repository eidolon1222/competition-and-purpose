#!/usr/bin/env python3
"""Compile the Lean package and audit the axioms of every project theorem.

This project intentionally uses one namespace and one-line theorem names.
Fail closed if that convention changes: the compiled audit must contain the
same theorem names as the source declarations. This is a gate for this small
package, not a general Lean parser or an independent Lean kernel.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys


ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
ROOT = Path(__file__).resolve().parent


def run(command: list[str]) -> str:
    result = subprocess.run(
        command, cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}): {' '.join(command)}\n{result.stdout}")
    return result.stdout


def audit_output(text: str, expected: set[str]) -> dict[str, list[str]]:
    audit: dict[str, list[str]] = {}
    pattern = re.compile(
        r"'(?P<name>CompetitionPurpose\.[A-Za-z_][A-Za-z0-9_]*)' "
        r"(?:does not depend on any axioms|depends on axioms:\s*\[(?P<axioms>[^\]]*)\])",
        re.MULTILINE,
    )
    for match in pattern.finditer(text):
        name = match.group("name")
        if name in audit:
            raise RuntimeError(f"Duplicate audit entry: {name}")
        axioms = sorted(x.strip() for x in (match.group("axioms") or "").split(",") if x.strip())
        unexpected = set(axioms) - ALLOWED_AXIOMS
        if unexpected:
            raise RuntimeError(f"Disallowed axioms in {name}: {sorted(unexpected)}")
        audit[name] = axioms
    if set(audit) != expected:
        raise RuntimeError(
            "Theorem/audit mismatch. "
            f"Missing: {sorted(expected - set(audit))}; "
            f"unexpected: {sorted(set(audit) - expected)}"
        )
    if not expected:
        raise RuntimeError("No project theorem declarations were found")
    return dict(sorted(audit.items()))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lake", default=shutil.which("lake"), help="Path to Lake (default: PATH)")
    parser.add_argument("--record", action="store_true", help="Refresh committed local verification evidence")
    args = parser.parse_args()
    if not args.lake:
        parser.error("Lake was not found. Install the pinned Lean toolchain or supply --lake.")
    try:
        lean_files = sorted((ROOT / "CompetitionPurpose").glob("*.lean"))
        expected = {
            f"CompetitionPurpose.{name}"
            for path in lean_files
            for name in re.findall(r"^theorem\s+([A-Za-z_][A-Za-z0-9_]*)", path.read_text(), re.MULTILINE)
        }
        compiler = run([args.lake, "env", "lean", "--version"]).strip()
        build_output = run([args.lake, "build", "--wfail"])
        proof_output = run([args.lake, "env", "lean", "ProofAudit.lean"])
        audit = audit_output(proof_output, expected)
        source_files = lean_files + [
            ROOT / "CompetitionPurpose.lean", ROOT / "ProofAudit.lean",
            ROOT / "lakefile.toml", ROOT / "lean-toolchain", ROOT / "verify.py",
        ]
        report = {
            "schema_version": 1,
            "verified_at_utc": datetime.now(timezone.utc).isoformat() if args.record else None,
            "compiler": compiler,
            "kernel_build_passed": True,
            "theorem_count": len(audit),
            "allowed_axioms": sorted(ALLOWED_AXIOMS),
            "theorems": audit,
            "source_sha256": {
                path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in sorted(source_files)
            },
            "scope": "Finite-time natural/integer selection arithmetic, deterministic behavior, cleared payoff inequalities, and conditional investment accounting/path costs including delayed optional storage and proportional goal floors, plus local escrow and partner renewal incentives, funding guards, noisy-signal pooling comparisons, and local mixed-response modes, cutoff comparisons, and two explicit witnesses. Identification adds integer inverse-choice/menu/intersection statements and an explicitly restricted persistent-institution witness. Costly verification adds conditional continuation-payoff bounds, exact tie-support comparisons, and upfront budget feasibility. Robust identification adds funded integer common-cost inversion, finite-bound joint projections, universal integer shift equivalence, shared/varying cost comparisons, strict supplied-probe cutoffs, equivalent worlds, a singleton, and nonnegative-return censoring; no rational/real normalization or density bridge, real-valued convergence, complete infinite game, or Python optimizer correctness formalization.",
        }
        if args.record:
            evidence = ROOT / "verification"
            evidence.mkdir(exist_ok=True)
            (evidence / "build.txt").write_text(compiler + "\n" + build_output)
            (evidence / "axioms.txt").write_text(proof_output)
            (evidence / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(json.dumps({
            "compiler": compiler,
            "kernel_build_passed": True,
            "theorem_count": len(audit),
            "axiom_audit_passed": True,
            "recorded": args.record,
        }, indent=2))
        return 0
    except (OSError, RuntimeError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
