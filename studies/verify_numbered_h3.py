"""Reproduce the curated CP158–161 bid studies on their immutable numbered source."""

import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from studies.verify_numbered_no_credit import check_checkout, lean_environment, sha
from studies.verify_numbered_waiting import LOCK_PATH as PREDECESSOR_LOCK


LOCK_PATH = Path(__file__).with_name("numbered-h3-lock.json")
RUNS = ("158", "159", "160", "161")


def selected_rows(lock, prior, registry_body, verifier_body):
    if lock["schema"] != 1:
        raise ValueError("Unsupported H3 lock schema")
    if sha(verifier_body) != lock["source_verifier_sha256"]:
        raise ValueError("Numbered verifier digest changed")
    if sha(registry_body) != lock["source_registry_sha256"]:
        raise ValueError("Numbered registry digest changed")
    if lock["predecessor_commit"] != prior["source_commit"]:
        raise ValueError("CP157 predecessor revision changed")
    registry = json.loads(registry_body)
    count = lock["predecessor_prefix_count"]
    if len(registry) != lock["source_registry_count"]:
        raise ValueError("Numbered registry count changed")
    ids = tuple(row["run"] for row in registry)
    if len(ids) != len(set(ids)):
        raise ValueError("Numbered registry contains duplicate IDs")
    if count != prior["source_registry_count"] or not 0 < count < len(registry) or ids[count - 1] != "157":
        raise ValueError("CP157 predecessor boundary changed")
    # Render the whole historical prefix in its original registry format.
    # Its digest is already pinned by the separate CP157 verification job.
    prefix = (json.dumps(registry[:count], indent=2, sort_keys=True) + "\n").encode()
    if sha(prefix) != prior["source_registry_sha256"]:
        raise ValueError("CP157 predecessor registry prefix changed")
    if ids[count:] != RUNS:
        raise ValueError("Unexpected numbered suffix or H3 replay scope")
    selected = registry[count:]
    if selected != lock["archive_rows"]:
        raise ValueError("H3 archive records do not match the main lock")
    return selected


def replay(source):
    source = source.resolve()
    lock = json.loads(LOCK_PATH.read_bytes())
    check_checkout(source, lock)
    prior = json.loads(PREDECESSOR_LOCK.read_bytes())
    script = source / "studies" / "verify.py"
    registry_body = (script.parent / "archives.json").read_bytes()
    selected = selected_rows(lock, prior, registry_body, script.read_bytes())
    env = lean_environment(source, os.environ | {"PYTHONDONTWRITEBYTECODE": "1"})

    # Check every historical manifest pin before executing these four
    # native replays. The other main jobs still check earlier experiments.
    subprocess.run(
        [sys.executable, "-B", str(script), "manifest"],
        cwd=source, env=env, check=True,
    )
    spec = importlib.util.spec_from_file_location("numbered_h3_native", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    with tempfile.TemporaryDirectory(prefix="h3-intake-") as work:
        for row in selected:
            run = row["run"]
            with tempfile.TemporaryDirectory(prefix=f"cp{run}-", dir=work) as extracted:
                out = Path(extracted)
                native.unpack(row, out)
                native.python_checks(run, out)
                print(f"CP{run}: native Python replay passed", flush=True)
                native.lean_checks(row, out, env)

    check_checkout(source, lock)
    print(
        f"H3 replay: {len(selected)} archives (CP{RUNS[0]}–CP{RUNS[-1]}) "
        f"from {lock['source_commit']}; "
        f"{sum(row['theorems'] for row in selected)} Lean declarations audited.",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Clean checkout at the locked numbered commit")
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    replay(args.source)
