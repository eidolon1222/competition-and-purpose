"""Reproduce the curated no-credit sequence from its original numbered source."""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


LOCK_PATH = Path(__file__).with_name("numbered-no-credit-lock.json")
RUNS = tuple(str(i) for i in range(142, 154))


def sha(body):
    return hashlib.sha256(body).hexdigest()


def canonical(rows):
    return json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()


def selected_rows(lock, registry_body, verifier_body):
    if lock["schema"] != 1:
        raise ValueError("Unsupported no-credit lock schema")
    if sha(verifier_body) != lock["source_verifier_sha256"]:
        raise ValueError("Numbered verifier digest changed")
    if sha(registry_body) != lock["source_registry_sha256"]:
        raise ValueError("Numbered registry digest changed")
    registry = json.loads(registry_body)
    count = lock["historical_prefix_count"]
    if len(registry) != lock["source_registry_count"]:
        raise ValueError("Numbered registry count changed")
    ids = tuple(row["run"] for row in registry)
    if len(set(ids)) != len(ids):
        raise ValueError("Numbered registry contains duplicate IDs")
    if not 0 < count < len(registry) or ids[count - 1] != "140":
        raise ValueError("The CP140 historical boundary changed")
    if sha(canonical(registry[:count])) != lock["historical_prefix_sha256"]:
        raise ValueError("The CP140 historical registry prefix changed")
    # CP141 concerns a separate reporting mechanism, not the no-credit sequence.
    if ids[count:] != ("141",) + RUNS:
        raise ValueError("Unexpected numbered suffix or no-credit replay scope")
    selected = registry[count + 1 :]
    if selected != lock["archive_rows"]:
        raise ValueError("No-credit archive records do not match the main lock")
    return selected


def git(source, *args):
    return subprocess.check_output(
        ["git", "-C", str(source), *args], text=True
    ).strip()


def check_checkout(source, lock):
    # A descendant or a subdirectory of the correct checkout is not the pin.
    if Path(git(source, "rev-parse", "--show-toplevel")).resolve() != source:
        raise ValueError("Pass the numbered checkout root")
    if git(source, "rev-parse", "HEAD") != lock["source_commit"]:
        raise ValueError("Wrong numbered checkout revision")
    if git(source, "rev-parse", "HEAD^{tree}") != lock["source_tree"]:
        raise ValueError("Wrong numbered checkout tree")
    if git(source, "status", "--porcelain", "--untracked-files=normal"):
        raise ValueError("Numbered checkout is not clean")


def lean_environment(source, env):
    # Native proofs run outside the formal directory, so Elan needs an
    # explicit selection even when setup has already installed the toolchain.
    toolchain = (source / "formal" / "lean-toolchain").read_text().strip()
    if toolchain != "leanprover/lean4:v4.19.0":
        raise ValueError("Unexpected numbered Lean toolchain")
    lean_env = env | {"ELAN_TOOLCHAIN": toolchain}
    version = subprocess.check_output(["lean", "--version"], cwd=source, env=lean_env)
    if b"version 4.19.0," not in version:
        raise ValueError("Lean 4.19.0 required for numbered proofs")
    return lean_env


def replay(source, mode):
    source = source.resolve()
    lock = json.loads(LOCK_PATH.read_bytes())
    check_checkout(source, lock)
    script = source / "studies" / "verify.py"
    registry_body = (script.parent / "archives.json").read_bytes()
    selected = selected_rows(lock, registry_body, script.read_bytes())

    env = os.environ | {"PYTHONDONTWRITEBYTECODE": "1"}
    if mode in ("lean", "all"):
        env = lean_environment(source, env)
    # The published verifier checks the full registry, all ZIP and member pins,
    # and CP009's patch. Execute only the selected experiment/proof replays.
    subprocess.run(
        [sys.executable, "-B", str(script), "manifest"],
        cwd=source, env=env, check=True,
    )
    spec = importlib.util.spec_from_file_location("numbered_no_credit_native", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    with tempfile.TemporaryDirectory(prefix="no-credit-replay-") as work:
        for row in selected:
            run = row["run"]
            with tempfile.TemporaryDirectory(prefix=f"cp{run}-", dir=work) as extracted:
                out = Path(extracted)
                native.unpack(row, out)
                if mode in ("python", "all"):
                    native.python_checks(run, out)
                    print(f"CP{run}: native Python replay passed", flush=True)
                if mode in ("lean", "all"):
                    native.lean_checks(row, out, env)

    print(
        f"No-credit {mode}: {len(selected)} archives (CP{RUNS[0]}–CP{RUNS[-1]}) "
        f"from {lock['source_commit']}; "
        f"{sum(row['theorems'] for row in selected)} Lean declarations in scope.",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Clean checkout at the locked numbered commit")
    parser.add_argument("--mode", choices=("python", "lean", "all"), default="all")
    args = parser.parse_args()
    # Do not leave an import artifact in the pinned checkout.
    sys.dont_write_bytecode = True
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    replay(args.source, args.mode)
