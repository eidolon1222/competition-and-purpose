"""Compare the canonical CP122 and separately published replication, using their exact bytes."""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
from zipfile import ZipFile
import json

PUBLISHED = "4014cb42cf6e01cd93f5c2ba520f1b2d2263dd98306e661e4929e1b225ddeba2"
REPLICATION = "9cd87274bfcc68a73e2b19a4380c1b7715b098005545d6c8e61269a97f721fca"


def main(canonical,independent):
    for path,expected in [(canonical,PUBLISHED),(independent,REPLICATION)]:
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"unrecognized ZIP: {path.name}")
    with ZipFile(canonical) as z:
        rows = [json.loads(line) for line in z.read("MIXED.jsonl").splitlines()]
    with ZipFile(independent) as z:
        data = json.loads(z.read("SUPPORT.json"))
    other = {tuple(key):(cues,u) for key,cues,u in data["rows"]}
    def projected(index):
        support = data["scalar_supports"][index][:5]
        assert all(bits==3 for col in support for _,_,bits in col)
        return [[[lo,hi] for lo,hi,_ in col] for col in support]
    visited = set()
    active = cells = corners = strict = 0
    for row in rows:
        _,k,q,_,f,e,w,arm = row["key"]
        key = (k,q,f,e,w,arm)
        assert key not in visited
        visited.add(key)
        cues,total = other[key]
        assert projected(total) == row["scalar"]
        policy_parts = []
        for cue,(label,mass,ref) in zip(row["cues"],cues,strict=True):
            d = data["descriptors"][ref]
            assert cue["label"] == label and Fraction(cue["mass"],8) == Fraction(mass)
            assert list(map(list,zip(*d["matrix"]))) == cue["matrix"]
            assert d["gaps"] == cue["gap"] and projected(d["projection"]) == cue["scalar"]
            assert [[i//3,i%3,*v] for i,v in enumerate(d["cells"]) if v] == cue["cells"]
            pure = [(a,b,2*a+b in d["strict"]) for a,b in product(range(2),repeat=2)
                    if d["cells"][6*a+2*b] is not None]
            policy_parts.append(pure)
            active += 1
            cells += len(cue["cells"])
        policy = sorted([sum(x[0]<<i for i,x in enumerate(v)),sum(x[1]<<i for i,x in enumerate(v)),
                         all(x[2] for x in v)] for v in product(*policy_parts))
        assert policy == sorted(row["pure"])
        corners += len(policy)
        strict += sum(v[2] for v in policy)
    assert visited == set(other) and len(visited)==1080
    print(f"{len(visited)} arms; {active} cue matrix pairs; {9*active} classified cells; "
          f"{cells} nonempty; {corners} weak and {strict} strict pure policies. "
          "All five registered scalar supports agree at both observation levels.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("replication",type=Path)
    args = cli.parse_args()
    main(Path(__file__).parent/"archives/competition-purpose-cp122-mixed-filing.zip",args.replication)
