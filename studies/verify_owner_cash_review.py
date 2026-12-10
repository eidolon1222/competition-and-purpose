"""Reprice the complete CP138 physical table and check all CP140 best responses."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
P140 = "831a0c4ddf024a1433f74fb7b75eae33b4fb19c589a454b233f790d1966bba45"
P138 = "474177f4d0dd2b45af87db0c320c4c817bd67b5a2a95f43ddb85410200a21e7f"

def require(ok, label):
    if not ok:
        raise ValueError(label)

def bundle(root, run, pin):
    path, = (root / "studies/archives").glob(f"competition-purpose-cp{run}-*.zip")
    require(sha256(path.read_bytes()).hexdigest() == pin, path.name)
    return ZipFile(path)

def wallet(opening, role, action, won, paid, cost, cap, carry=0):
    """Opening operating cash, owner change and actual charges on H and L."""
    seed = 3 if role == 1 else 0
    if action == "outside":
        return 0, (0, 0, seed, seed)
    if action == "absent":
        return 0, (0, 0, 0, 0)
    cash = opening + seed
    bought = action.startswith("kit_")
    cash -= int(bought)
    offer = action.removeprefix("kit_")
    if won and paid:
        price = int(offer[1])
        work = (1 if bought or carry else 3) + cost * offer.endswith("_add")
        require(cash >= work, "unfunded winning offer")
        cash += price - work
    h_charge = min(1, cash)
    cash -= h_charge
    owner = 0
    if action == "withdraw":
        owner, cash = cash, 0
    else:
        owner = max(0, cash - cap)
        cash -= owner
        cash -= min(1, cash)
    return cash + owner - opening - seed, (opening, cash, owner, seed)

def outcome(cell, actions, key, weight, fixed=False):
    """Reconstruct signed payoffs from ticket bytes with explicit owner balances."""
    cap, _, cost, _, opening, carry = key
    expected = [0]*4
    keep_mask = 0
    for ticket in range(cell[2]):
        offset = 4+12*ticket
        who, n = cell[offset:offset+2]
        options = []
        for disposition in range(n):
            pos = offset+2+5*disposition
            h4, paid_extra = cell[pos+2:pos+4], cell[pos+4]
            values = []
            for side, action in enumerate(actions):
                won = who == side+1
                paid = won and disposition == 0
                net, parts = wallet(opening if side==0 else 0, side, action, won, paid, cost, cap,
                                    carry if side == 0 else 0)
                cash_byte = cell[32+4*ticket+2*disposition+side]
                signed = cash_byte if cash_byte<128 else cash_byte-256
                require(net==signed, f"secondary wallet {key} {actions} {parts}")
                state = h4[side]
                require((state&15)==parts[1], "held L operating balance")
                require((state&16)==0, "kit must have expired on L")
                capacity = int((state>>5)==0 and (state&15)>=3)
                primary = 32*capacity + 18*weight*int(side==0 and won and paid_extra)
                values.extend((primary,2*net))
            options.append(tuple(values))
        if who==0 or (fixed and who==2):
            selected = [0]
        else:
            lo = 2*(who-1)
            best = max(v[lo:lo+2] for v in options)
            selected = [i for i,v in enumerate(options) if v[lo:lo+2]==best]
        require(len({options[i] for i in selected})==1, "own tie changes another payoff")
        for i in selected:
            keep_mask |= 1 << (1+2*ticket+i)
        expected = [a+b for a,b in zip(expected,options[selected[0]],strict=True)]
    tickets = cell[2]
    require(tickets in (1,2) and all(v%tickets==0 for v in expected), "ticket average")
    return tuple(v//tickets for v in expected), keep_mask

def check_tables(root):
    with bundle(root,"138",P138) as old, bundle(root,"140",P140) as new:
        legacy, table = old.read("CELLS.bin"), new.read("CP140-CELLS.bin")
        report = json.loads(new.read("REPORT.json"))
        baseline = json.loads(old.read("REPORT.json"))
        require(new.read("RAW-RANKS.bin")==old.read("RAW-RANKS.bin"),"physical ticket ranks")
    require(len(legacy)==32*4320 and len(table)==42*4320,"complete candidate set")
    require(b"".join(table[i:i+32] for i in range(0,len(table),42))==legacy,"CP138 placebo")
    fields=("id","key_id","raw_start","raw_count")
    require([tuple(h[k] for k in fields) for h in report["histories"]]==
            [tuple(h[k] for k in fields) for h in baseline["histories"]], "literal history map")
    multiplicity=Counter(h["key_id"] for h in report["histories"])
    require(sum(multiplicity.values())==288 and len(multiplicity)==40,"repeated-key coverage")
    counts={w: Counter() for w in (0,3)}
    for gidx,game in enumerate(report["games"]):
        left,right=game["actions"]
        for setting in game["settings"]:
            w=setting["weight"]
            values, masks, fixed = {}, {}, {}
            for i,a in enumerate(left):
                for j,b in enumerate(right):
                    start=42*(game["cell_start"]+i*len(right)+j)
                    cell=table[start:start+42]
                    if any(cell[:2]):
                        require(not any(cell[32:]),"rejected action gained a payoff")
                        continue
                    v, work=outcome(cell,(a,b),game["key"],w)
                    values[a,b]=v
                    masks[a,b]=(work,cell[40+int(w!=0)])
                    if b=="kit_p3_base":
                        fixed[a]=outcome(cell,(a,b),game["key"],w,fixed=True)[0]
            supported=set()
            for (a,b),v in values.items():
                b_ok=all(v[:2]>=z[:2] for (x,y),z in values.items() if y==b)
                d_ok=all(v[2:]>=z[2:] for (x,y),z in values.items() if x==a)
                work, actual=masks[a,b]
                expected=work | (32*int(b_ok)) | (64*int(d_ok)) | int(b_ok and d_ok)
                require(actual==expected, f"raw lexicographic best responses {gidx} {(a,b)}")
                if b_ok and d_ok:
                    supported.add(v)
                    counts[w]["openings"]+=multiplicity[gidx]
            require(sorted(supported)==[tuple(x) for x in setting["joint"]],"complete paired set")
            if not supported:
                counts[w]["empty"]+=multiplicity[gidx]
            highest=max(z[:2] for z in fixed.values())
            require(sorted((a,z) for a,z in fixed.items() if z[:2]==highest)==
                    sorted((a,tuple(z)) for a,z in setting["held"]), "held rival response")
    for w,c in counts.items():
        literal=report["summary"][str(w)]["literal"]
        require((c["openings"],c["empty"])==(literal["new_pairs"],literal["new_empty"]),
                "lifted supports disagree")
    return counts

def replay(root):
    with bundle(root,"140",P140) as archive, TemporaryDirectory() as tmp:
        folder=Path(tmp)
        archive.extractall(folder)
        def run(*args, capture=False):
            return subprocess.run([sys.executable,*args],cwd=folder,check=True,
                                  stdout=subprocess.PIPE if capture else None).stdout
        run("-m","unittest","-v","test_cash140.py")
        run("cash140.py","--root",str(root),"--out-dir","primary")
        receipt=run("oracle140.py","--root",str(root),"--out-dir","independent",capture=True)
        require(receipt==archive.read("ORACLE.txt"),"independent signed-wallet receipt")
        for output, original in (
            ("primary/REPORT.json","REPORT.json"),("primary/CP140-CELLS.bin","CP140-CELLS.bin"),
            ("primary/RAW-RANKS.bin","RAW-RANKS.bin"),("independent/ORACLE-CELLS.bin","CP140-CELLS.bin"),
            ("independent/ORACLE-RANKS.bin","RAW-RANKS.bin"),("independent/ORACLE-SUMMARY.json","ORACLE-SUMMARY.json")
        ):
            require((folder/output).read_bytes()==archive.read(original),output)


def source_identity(numbered, previous):
    """Check complete immutable registry records and byte identities across both checkouts."""
    def records(path):
        return json.loads((path/"studies/archives.json").read_bytes())
    all_new=records(numbered)
    old=records(previous)
    require(len(old)==101 and all_new[:len(old)]==old, "101 prior registry records changed")
    by_run={entry["run"]:entry for entry in all_new}
    current=records(ROOT)
    require(len(all_new)==111 and len(current)==15 and len({r["run"] for r in current})==len(current),
            "numbered or curated registry cardinality")
    for item in current:
        require(item==by_run[item["run"]],"curated registry row differs")
        rel=Path("studies/archives")/item["archive"]
        data=(ROOT/rel).read_bytes()
        require(data==(numbered/rel).read_bytes() and len(data)==item["bytes"]
                and sha256(data).hexdigest()==item["sha256"],str(rel))
    for pat in ("configs/continuing-tender*.json","docs/continuing-tender*.md",
                "docs/funded-entry-displacement-bound.md","tests/test_*registration.py"):
        for path in numbered.glob(pat):
            rel=path.relative_to(numbered)
            if str(rel).startswith("tests/") and path.name not in {
                "test_owner_cash_registration.py","test_late_response_registration.py",
                "test_post_charge_registration.py","test_terminal_response_registration.py"}:
                continue
            require((ROOT/rel).read_bytes()==path.read_bytes(),str(rel))
    for n in range(125,141):
        rel=Path(f"prompts/{n}-next-research-step.md")
        require((numbered/rel).read_bytes()==(ROOT/rel).read_bytes(),str(rel))
    print("All 101 predecessor records, 111 numbered entries and the 15 curated artifacts checked.")

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--native",action="store_true",help="also replay both original implementations")
    cli.add_argument("--sources",nargs=2,type=Path,metavar=("NUMBERED","AT_CP124"))
    opts=cli.parse_args()
    if opts.sources:
        source_identity(*opts.sources)
    print("Reviewed all 4,320 candidate cells and 288 literal histories:",check_tables(ROOT),flush=True)
    if opts.native:
        replay(ROOT)
        print("Both native CP140 implementations matched the original bytes.")
