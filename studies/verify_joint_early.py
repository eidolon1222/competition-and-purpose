"""Verify the bounded CP181–183 intake at the immutable numbered checkout."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from studies.verify_numbered_no_credit import check_checkout, git, lean_environment, sha


LOCK = Path(__file__).with_name("numbered-joint-early-lock.json")
PREDECESSOR = Path(__file__).with_name("numbered-choice-lock.json")
RUNS = ("181", "182", "183")


def need(ok, what):
    if not ok:
        raise ValueError(what)


def selected_rows(source, lock, predecessor):
    check_checkout(source, lock)
    chain = git(source, "rev-list", "--first-parent", "-4", "HEAD").splitlines()
    need(chain == lock["numbered_chain"]
         and chain[0] == lock["source_commit"]
         and chain[-1] == predecessor["source_commit"], "Wrong source lineage")
    for child, parent in zip(chain, chain[1:]):
        need(git(source, "show", "-s", "--format=%P", child) == parent,
             "Unexpected numbered source merge or parent")
    registry = source / "studies" / "archives.json"
    verifier = registry.with_name("verify.py")
    raw = registry.read_bytes()
    need(sha(raw) == lock["source_registry_sha256"] and
         sha(verifier.read_bytes()) == lock["source_verifier_sha256"], "Source registry or verifier drift")
    rows = json.loads(raw)
    prefix_count = predecessor["source_registry_count"]
    need(len(rows) == lock["source_registry_count"] == prefix_count + len(RUNS),
         "Unexpected numbered archive count")
    prefix = (json.dumps(rows[:prefix_count], sort_keys=True, indent=2) + "\n").encode()
    need(sha(prefix) == predecessor["source_registry_sha256"], "CP180 registry prefix drift")
    suffix = rows[prefix_count:]
    need(tuple(row["run"] for row in suffix) == RUNS and suffix == lock["archive_rows"],
         "CP181–183 intake suffix drift")
    for run, rev, row in zip(RUNS, reversed(chain[:-1]), suffix, strict=True):
        archive = "studies/archives/" + row["archive"]
        need(git(source, "rev-parse", f"{rev}:{archive}") ==
             git(source, "rev-parse", f"HEAD:{archive}") == lock["source_zip_blobs"][run],
             f"CP{run} archive is not the original immutable blob")
    return verifier, suffix


def replay(source):
    lock = json.loads(LOCK.read_bytes())
    original = json.loads(PREDECESSOR.read_bytes())
    need(lock["schema"] == original["schema"] == 1, "Unknown intake lock schema")
    script, rows = selected_rows(source, lock, original)
    env = lean_environment(source, os.environ | {"PYTHONDONTWRITEBYTECODE": "1"})
    subprocess.run([sys.executable, "-B", str(script), "manifest"],
                   cwd=source, env=env, check=True)
    spec = importlib.util.spec_from_file_location("numbered_joint_early_native", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    with tempfile.TemporaryDirectory(prefix="numbered-joint-early-") as work:
        for row in rows:
            run = row["run"]
            with tempfile.TemporaryDirectory(prefix=f"cp{run}-", dir=work) as out:
                dst = Path(out)
                native.unpack(row, dst)
                native.python_checks(run, dst)
                native.lean_checks(row, dst, env)
    check_checkout(source, lock)
    print("CP181–183 original archives, exact Python replays and 24 Lean declarations passed.",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbered_checkout", type=Path)
    replay(parser.parse_args().numbered_checkout.resolve())


if __name__ == "__main__":
    main()
