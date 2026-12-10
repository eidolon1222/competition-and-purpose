"""Replay the canonical CP124 study and the independent review from this checkout."""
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

from verify_joint_sources import ROOT, registry, verify_bytes, verify_sources


ZIP_SHA = "6acc25c193c87558e7dcf432526e0b76aa50bf5fdd9488a880227484d38feaf1"
PUBLIC_FILES = ("docs/delivery-finance-joint-paid-purpose.md", "prompts/124-next-research-step.md")


def unpack_checked(folder):
    verify_sources()
    record = registry(ROOT)["124"]
    path = ROOT / "studies/archives" / record["archive"]
    if record["sha256"] != ZIP_SHA:
        raise ValueError("The CP124 registry differs from the published result")
    verify_bytes(path.read_bytes(), record, path.name)
    with ZipFile(path) as archive:
        members = archive.infolist()
        names = {m.filename for m in members}
        if len(names) != len(members) or sum(m.file_size for m in members) >= 1_600_000:
            raise ValueError("Duplicate member or oversized CP124 archive")
        # The outer published hash fixes the trusted ZIP, including the checksum file.
        archive.extractall(folder)
    listed = set()
    for line in (folder / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        if name in listed or sha256((folder / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Incorrect CP124 member {name}")
        listed.add(name)
    if listed != names - {"SHA256SUMS"}:
        raise ValueError("Incomplete CP124 checksum list")
    for label in PUBLIC_FILES:
        if (ROOT / label).read_bytes() != (folder / label).read_bytes():
            raise ValueError(f"Public archival text drift: {label}")
    return record


def console(command, folder, env):
    result = subprocess.run(command, cwd=folder, env=env, stdout=subprocess.PIPE, check=True)
    return result.stdout.replace(b"\r\n", b"\n")


def python_checks(folder, record, env):
    py = sys.executable
    subprocess.run([py, "-m", "unittest", "-v"], cwd=folder, env=env, check=True)
    for options, receipt in ((["--out", "replayed"], "REPLAY.txt"),
                             (["--detail", "0,2,1,1,0,6,2,0"], "WORKED.json")):
        output = console([py, "solve124.py", str(ROOT), *options], folder, env)
        if output != (folder / receipt).read_bytes():
            raise ValueError(f"CP124 command differs from {receipt}")
    for name in ("JOINT.jsonl", "REPORT.json"):
        if (folder / "replayed" / name).read_bytes() != (folder / name).read_bytes():
            raise ValueError(f"Reproduced {name} differs from the published bytes")
    oracle = ROOT / "studies/joint_review/oracle_joint.py"
    archive = ROOT / "studies/archives" / record["archive"]
    subprocess.run([py, str(oracle.with_name("test_oracle_joint.py"))], env=env, check=True)
    subprocess.run([py, str(oracle), "--repo", str(ROOT), "--published", str(archive)],
                   env=env, check=True)
    print("CP124 matched the archived rows, report and worked path. Independent review passed.")


def lean_checks(folder, record, env):
    version = console(["lean", "--version"], folder, env)
    if b"version 4.19.0," not in version:
        raise ValueError(f"Expected Lean 4.19.0, received {version!r}")
    name = record["lean_source"]
    source = (folder / f"{name}.lean").read_text(encoding="utf-8")
    declared = re.findall(r"^theorem\s+(\w+)", source, re.MULTILINE)
    if (len(declared) != len(set(declared)) or len(declared) != record["theorems"]
            or re.search(r"^\s*(?:axiom|unsafe)\b|\b(?:sorry|admit|native_decide)\b", source, re.MULTILINE)):
        raise ValueError("CP124 theorem coverage or disallowed proof shortcut")
    console(["lean", "-DwarningAsError=true", "-o", name + ".olean", name + ".lean"], folder, env)
    audit = console(["lean", "-DwarningAsError=true", record["lean_audit"] + ".lean"],
                    folder, env | {"LEAN_PATH": str(folder)})
    if audit != (folder / "LEAN-AUDIT.txt").read_bytes() or {
        n.decode() for n in re.findall(rb"^'DeliveryFinanceJointPurpose\.(\w+)'", audit, re.MULTILINE)
    } != set(declared):
        raise ValueError("CP124 compiled axiom audit differs from the full registered audit")
    print(f"Lean {version.decode().strip()}: {len(declared)} CP124 declarations matched.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=("python", "lean"))
    args = cli.parse_args()
    env = os.environ | {"CP124_CHECKOUT": str(ROOT), "PYTHONUTF8": "1",
                        "ELAN_TOOLCHAIN": (ROOT / "formal/lean-toolchain").read_text().strip()}
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        record = unpack_checked(folder)
        if args.mode == "python":
            python_checks(folder, record, env)
        else:
            lean_checks(folder, record, env)


if __name__ == "__main__":
    main()
