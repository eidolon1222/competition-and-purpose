"""Replay one complete partition using the registered CP140 validation code."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def partition(registry):
    runs = [row["run"] for row in registry]
    if len(set(runs)) != len(runs) or "062" not in runs:
        raise ValueError("The CP062 boundary must be unique in the numbered registry")
    end = runs.index("062") + 1
    if not 1 < end < len(runs):
        raise ValueError("Both archive partitions must contain studies")
    return {"early": registry[:end], "late": registry[end:]}


def replay(source, group):
    source = source.resolve()
    script = source / "studies" / "verify.py"
    # This original entry point checks registry order, every ZIP and CP009's patch.
    subprocess.run([sys.executable, str(script), "manifest"], cwd=source, check=True)
    spec = importlib.util.spec_from_file_location("pinned_archive_checks", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    registry = json.loads((script.parent / "archives.json").read_bytes())
    selected = partition(registry)[group]
    with tempfile.TemporaryDirectory() as work:
        for row in selected:
            run = row["run"]
            destination = Path(work) / run
            destination.mkdir()
            native.unpack(row, destination)
            if run != "009":
                native.python_checks(run, destination)
    print(f"{group}: {len(selected)} of {len(registry)} pinned archives passed, "
          f"CP{selected[0]['run']} through CP{selected[-1]['run']}.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("group", choices=("early", "late"))
    options = parser.parse_args()
    replay(options.source, options.group)
