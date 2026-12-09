"""Independent direct-balance enumeration for LR01, including all off-path decisions."""
from itertools import product
from pathlib import Path
import json
import sys


def histories(cost,early,first):
    """Each payoff is reconstructed once from the terminal action sequence."""
    tree = {}
    second = 1-first
    for first_action in ("base","addon","decline"):
        worked = first_action != "decline"
        opening = [3,3]
        opening[first] += 3*early*worked - 2*worked - cost*(first_action=="addon")
        live = [c >= 1 for c in opening]
        ready = [c-int(ok) for c,ok in zip(opening,live)]
        for u,v in product((0,1), repeat=2):
            invest = [None,None]
            invest[second], invest[first] = u,v
            if any(d and (not ok or c < 1) for c,d,ok in zip(ready,invest,live)):
                continue
            balance = [c-d for c,d in zip(ready,invest)]
            bill = [3-2*d for d in invest]
            accept = [ok and c >= n for ok,c,n in zip(live,balance,bill)]
            ranked = sorted((i for i in range(2) if accept[i]),key=lambda i:(-invest[i],i!=second))
            winner = ranked[0] if ranked else None
            actions = ("base","addon","decline") if ranked else (None,)
            for last in actions:
                end = balance.copy()
                extra = [0,0]
                extra[first] = int(first_action=="addon")
                paid = last in ("base","addon")
                if paid:
                    c = bill[winner]+cost*(last=="addon")
                    if c > end[winner]:
                        continue
                    end[winner] += 3-c
                    extra[winner] += last=="addon"
                end[first] += 3*worked*(not early)
                seq = (first_action,("retain","upgrade")[u],("retain","upgrade")[v])+((last,) if last else ())
                buyer = 6-3*(int(worked)+int(paid))
                tree[seq] = dict(cash=end,addon=extra,eligible=accept,upgrade=invest,deadline=ready,
                                 awards=[first,winner],buyer=buyer,inputs=12-buyer-sum(end),path=list(seq))
    return tree


def reduce(leaves,weight,first,fixed=None):
    outcomes = leaves.copy()
    nodes = {p[:i] for p in leaves for i in range(len(p))}
    trace = {}
    for h in sorted(nodes,key=lambda v:(-len(v),v)):
        endings = [p for p in outcomes if len(p)==len(h)+1 and p[:-1]==h]
        sample = outcomes[endings[0]]
        turn = [first,1-first,first,sample["awards"][1]][len(h)]
        order = ["retain","upgrade"] if len(h) in (1,2) else ["base","addon","decline"]
        endings.sort(key=lambda p:order.index(p[-1]))
        scores = {p[-1]:outcomes[p]["cash"][turn]+int(turn==0)*weight*outcomes[p]["addon"][turn] for p in endings}
        best = fixed[h][2] if fixed is not None and turn == 1 else max(scores,key=scores.get)
        trace[h] = (turn,scores,best)
        outcomes[h] = outcomes[(*h,best)]
    return outcomes[()],trace


def verify(rows):
    seen = set()
    count = 0
    for row in rows:
        v,c,early,first = row["setting"]
        key = (v,c,early,first)
        assert key not in seen
        seen.add(key)
        terminals = histories(c,early,first)
        physical,tree = reduce(terminals,v,first)
        assert row["outcome"] == physical
        stored = {tuple(h):(i,s,b) for h,i,s,b in row["decisions"]}
        assert tree == stored
        best,_ = reduce(terminals,0,first,fixed=tree)
        assert best["cash"][0] == row["copy_bound_best_cash"] >= physical["cash"][0]
        count += len(tree)
    assert seen == set(product((0,3),(0,1),(False,True),(0,1)))
    print(len(seen),"priority cases;",count,"decision nodes and fixed-response controls agree")


if __name__ == "__main__":
    verify(json.loads(Path(sys.argv[1]).read_bytes()))
