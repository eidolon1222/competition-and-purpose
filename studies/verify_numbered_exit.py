"""Check the CP161 prefix and replay the CP162–179 extension at its source."""

import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from studies.verify_numbered_h3 import LOCK_PATH as PREDECESSOR
from studies.verify_numbered_no_credit import check_checkout, lean_environment, sha


LOCK_PATH = Path(__file__).with_name("numbered-exit-lock.json")
RUNS = tuple(map(str, range(162, 180)))


def selected_rows(lock, prior, registry, verifier):
    if lock["schema"] != 1 or prior["schema"] != 1:
        raise ValueError("Unknown lock schema")
    if sha(verifier) != lock["source_verifier_sha256"]:
        raise ValueError("Wrong verifier digest")
    if sha(registry) != lock["source_registry_sha256"]:
        raise ValueError("Wrong registry digest")
    if lock["predecessor_commit"] != prior["source_commit"]:
        raise ValueError("Wrong CP161 revision")
    count = lock["predecessor_prefix_count"]
    rows = json.loads(registry)
    ids = tuple(row["run"] for row in rows)
    if count != prior["source_registry_count"] or count != 132 or ids[count - 1:count] != ("161",):
        raise ValueError("Wrong CP161 boundary")
    prefix = (json.dumps(rows[:count], indent=2, sort_keys=True) + "\n").encode()
    if sha(prefix) != prior["source_registry_sha256"]:
        raise ValueError("Rewritten CP161 prefix")
    if len(rows) != lock["source_registry_count"] or len(set(ids)) != len(ids) or ids[count:] != RUNS:
        raise ValueError("Wrong CP162–179 sequence")
    if rows[count:] != lock["archive_rows"]:
        raise ValueError("Changed archive metadata")
    return rows[count:]


def checked_source(source):
    lock = json.loads(LOCK_PATH.read_bytes())
    check_checkout(source, lock)
    script = source / "studies" / "verify.py"
    rows = selected_rows(lock, json.loads(PREDECESSOR.read_bytes()),
                         script.with_name("archives.json").read_bytes(), script.read_bytes())
    return script, rows


def replay(source):
    source = source.resolve()
    script, rows = checked_source(source)
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise ValueError("Archive checks require Python assertions")
    env = lean_environment(source, os.environ | {"PYTHONDONTWRITEBYTECODE": "1"})
    subprocess.run([sys.executable, "-B", str(script), "manifest"], cwd=source, env=env, check=True)
    spec = importlib.util.spec_from_file_location("numbered_exit_native", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    # Some native subprocesses inherit the parent environment directly.
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    for row in rows:
        with tempfile.TemporaryDirectory(prefix=f"cp{row['run']}-") as path:
            out = Path(path)
            native.unpack(row, out)
            native.python_checks(row["run"], out)
            native.lean_checks(row, out, env)
    checked_source(source)
    print(f"CP162–179 passed with {len(rows)} archives and "
          f"{sum(row['theorems'] for row in rows)} local Lean declarations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Clean CP179 checkout root")
    replay(parser.parse_args().source)
