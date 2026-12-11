"""Replay the four CP154–157 waiting studies on their immutable numbered source."""

import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from studies.verify_numbered_no_credit import canonical, check_checkout, lean_environment, sha


LOCK_PATH = Path(__file__).with_name("numbered-waiting-lock.json")
RUNS = ("154", "155", "156", "157")


def selected_rows(lock, registry_body, verifier_body):
    if lock["schema"] != 1:
        raise ValueError("Unsupported waiting lock schema")
    if sha(verifier_body) != lock["source_verifier_sha256"]:
        raise ValueError("Numbered verifier digest changed")
    if sha(registry_body) != lock["source_registry_sha256"]:
        raise ValueError("Numbered registry digest changed")
    registry = json.loads(registry_body)
    count = lock["predecessor_prefix_count"]
    if len(registry) != lock["source_registry_count"]:
        raise ValueError("Numbered registry count changed")
    ids = tuple(row["run"] for row in registry)
    if len(ids) != len(set(ids)):
        raise ValueError("Numbered registry contains duplicate IDs")
    if not 0 < count < len(registry) or ids[count - 1] != "153":
        raise ValueError("The CP153 predecessor boundary changed")
    if sha(canonical(registry[:count])) != lock["predecessor_prefix_sha256"]:
        raise ValueError("The CP153 predecessor registry prefix changed")
    if ids[count:] != RUNS:
        raise ValueError("Unexpected numbered suffix or waiting replay scope")
    selected = registry[count:]
    if selected != lock["archive_rows"]:
        raise ValueError("Waiting archive records do not match the main lock")
    return selected


def replay(source):
    source = source.resolve()
    lock = json.loads(LOCK_PATH.read_bytes())
    check_checkout(source, lock)
    script = source / "studies" / "verify.py"
    registry_body = (script.parent / "archives.json").read_bytes()
    selected = selected_rows(lock, registry_body, script.read_bytes())
    env = lean_environment(source, os.environ | {"PYTHONDONTWRITEBYTECODE": "1"})

    # Inspect the complete original manifest and dependency closure before
    # executing only the four new packages with their own native verifier.
    subprocess.run(
        [sys.executable, "-B", str(script), "manifest"],
        cwd=source, env=env, check=True,
    )
    spec = importlib.util.spec_from_file_location("numbered_waiting_native", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    with tempfile.TemporaryDirectory(prefix="waiting-replay-") as work:
        for row in selected:
            run = row["run"]
            with tempfile.TemporaryDirectory(prefix=f"cp{run}-", dir=work) as extracted:
                out = Path(extracted)
                native.unpack(row, out)
                native.python_checks(run, out)
                print(f"CP{run}: native Python replay passed", flush=True)
                native.lean_checks(row, out, env)

    print(
        f"Waiting replay: {len(selected)} archives (CP{RUNS[0]}–CP{RUNS[-1]}) "
        f"from {lock['source_commit']}; "
        f"{sum(row['theorems'] for row in selected)} Lean declarations audited.",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Clean checkout at the locked numbered commit")
    args = parser.parse_args()
    # Do not leave an import artifact in the pinned checkout.
    sys.dont_write_bytecode = True
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    replay(args.source)
