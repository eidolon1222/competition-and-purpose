#!/usr/bin/env bash
# Standalone gate for an additive candidate; base release registry is unchanged.
set -euo pipefail
candidate=$(cd -- "$(dirname -- "$0")" && pwd -P)
formal=$(cd -- "$candidate/../.." && pwd -P)
cd "$formal"
lean --version | grep -F 'version 4.19.0'
lake build CompetitionPurpose.MixedRenewal
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
cp -R .lake/build/lib/lean/CompetitionPurpose "$out"/
LEAN_PATH="$out" lean -o "$out/CompetitionPurpose/MatchedVerification.olean" "$candidate/CompetitionPurpose/MatchedVerification.lean"
LEAN_PATH="$out" lean "$candidate/MatchedVerificationAudit.lean" | tee "$out/audit.txt"
python3 - "$out/audit.txt" <<'PY'
from pathlib import Path
import re
import sys
expected = {
    "matched_ordered_sender_path", "matched_prevalence_identifies_sender",
    "matched_receiver_positive_part", "matched_receiver_cash_independent",
}
allowed = {"propext", "Classical.choice", "Quot.sound"}
found = set()
for line in Path(sys.argv[1]).read_text().splitlines():
    m = re.fullmatch(r"'CompetitionPurpose\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])", line)
    if m is None or m[1] in found or (m[2] and set(m[2].split(', ')) - allowed):
        raise SystemExit(f"Unexpected axiom audit line: {line}")
    found.add(m[1])
if found != expected:
    raise SystemExit(f"Audit coverage mismatch: {found ^ expected}")
print("Four standalone matched-verification declarations audited.")
PY
