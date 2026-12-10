"""Verify the frozen sources for the joint cash and paid-purpose comparison."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
DESIGN = "docs/delivery-finance-joint-paid-purpose-design.json"
DESIGN_SHA = "c672ae2cd4c63d6e0f920f5ceffd411df346d44b872b5c8cf4cbb79b0584922a"
PARENTS = ("118", "119", "120", "122")


def verify_bytes(data, expected, label):
    if len(data) != expected["bytes"] or sha256(data).hexdigest() != expected["sha256"]:
        raise ValueError(f"Incorrect source size or SHA-256 for {label}")


def registry(root):
    records = json.loads((root / "studies/archives.json").read_bytes())
    by_run = {record["run"]: record for record in records}
    if len(records) != len(by_run):
        raise ValueError("A study number appears twice in the archive registry")
    return by_run


def verify_sources(numbered=None):
    frozen = (ROOT / DESIGN).read_bytes()
    if sha256(frozen).hexdigest() != DESIGN_SHA:
        raise ValueError("The CP123 registration differs from its published bytes")
    parent = json.loads(frozen)["parent"]
    records = registry(ROOT)
    if numbered is not None:
        source = registry(numbered)
        if (numbered / DESIGN).read_bytes() != frozen:
            raise ValueError("The numbered source has a different CP123 design")
        if any(records[n] != source[n] for n in (*PARENTS, "124")):
            raise ValueError("An integrated archive differs from its numbered registry entry")

    for key in ("continuation", "cp121_design"):
        pin = parent[key]
        verify_bytes((ROOT / pin["path"]).read_bytes(), pin, pin["path"])

    for n in PARENTS:
        pin = parent[f"cp{n}"]
        record = records[n]
        path = ROOT / pin["path"]
        if (record["sha256"], record["bytes"], record["archive"]) != (
            pin["sha256"], pin["bytes"], path.name
        ):
            raise ValueError(f"CP{n} does not match the preregistered archive record")
        verify_bytes(path.read_bytes(), pin, pin["path"])
        with ZipFile(path) as archive:
            for name, spec in pin["members"].items():
                verify_bytes(archive.read(name), spec, f"CP{n}/{name}")
    return ROOT / parent["cp122"]["path"]


def replay_mixed(path):
    """Run the registered CP122 commands against the integrated inputs."""
    env = dict(os.environ, PYTHONUTF8="1")
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        # verify_sources checked this ZIP against the immutable CP123 outer hash.
        with ZipFile(path) as archive:
            archive.extractall(folder)
        for relative in ("docs/delivery-finance-mixed-filing.md", "prompts/122-next-research-step.md"):
            if (folder / relative).read_bytes() != (ROOT / relative).read_bytes():
                raise ValueError(f"Integrated copy differs from the CP122 archive: {relative}")
        subprocess.run([sys.executable, "hydrate122.py", str(ROOT)], cwd=folder, env=env, check=True)
        tests = subprocess.run(
            [sys.executable, "-m", "unittest", "-v"], cwd=folder, env=env,
            check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        count = re.search(rb"Ran ([1-9][0-9]*) tests?", tests.stdout)
        if count is None:
            raise ValueError("No CP122 archive tests discovered")
        for script, receipt in (("solve122.py", "REPLAY.txt"), ("oracle122.py", "INDEPENDENT.json")):
            produced = subprocess.run(
                [sys.executable, script], cwd=folder, env=env, check=True, stdout=subprocess.PIPE
            ).stdout
            # The registered console receipts use the POSIX line terminator.
            if produced.replace(b"\r\n", b"\n") != (folder / receipt).read_bytes():
                raise ValueError(f"CP122 {script} disagrees with {receipt}")
        print(f"CP122: {int(count[1])} archive tests and both registered console receipts passed.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--numbered", type=Path, help="Checkout of the pinned numbered registration")
    cli.add_argument("--replay-mixed", action="store_true", help="Run the local CP122 solver and oracle")
    args = cli.parse_args()
    archive_path = verify_sources(args.numbered)
    print("CP123 design, CP121 lock, predecessor registry and four ZIP/member pins agree.")
    if args.replay_mixed:
        replay_mixed(archive_path)
