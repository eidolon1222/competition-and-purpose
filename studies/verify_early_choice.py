"""Audit CP180 against earlier tickets, feasible menus and CP179 support.

The archive rebuilds full settlements. This review instead prices a unilateral
move using only its own resources and the cheapest rival quote and tie count.
It enumerates the supported L combinations without grouping by f2 score.
"""

import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import importlib.util
from itertools import product
import json
from math import prod
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from studies.verify_numbered_exit import LOCK_PATH as PREDECESSOR
from studies.verify_numbered_no_credit import check_checkout, lean_environment, sha


LOCK = Path(__file__).with_name("numbered-choice-lock.json")
SELLERS = ("f1", "f2", "f3")
HISTORIES = tuple(product(("BB", "BA"), SELLERS))
LOW = tuple(product(("wait", "retire"), repeat=3))
PROBES = (("3/4", "0"), ("3/4", "1/6"), ("3/4", "1/4"), ("3/4", "1"), ("1/4", "85/288"))
CELLS = tuple((p, x, c, w) for (p, x), c, w in product(PROBES, (0, 1), (0, 3)))
PAYOUT, DISCOUNT = Q(4, 5), Q(3, 4)


def need(ok, what):
    if not ok:
        raise ValueError(what)


def inputs(source):
    lock = json.loads(LOCK.read_bytes())
    prior = json.loads(PREDECESSOR.read_bytes())
    check_checkout(source, lock)
    path = source / "studies"
    data = (path / "archives.json").read_bytes()
    script = path / "verify.py"
    need(sha(script.read_bytes()) == lock["source_verifier_sha256"] and
         sha(data) == lock["source_registry_sha256"], "CP180 registry or verifier")
    rows = json.loads(data)
    prefix = (json.dumps(rows[:-1], indent=2, sort_keys=True) + "\n").encode()
    need(lock["schema"] == prior["schema"] == 1 and
         prior["source_commit"] == lock["predecessor_commit"] and
         prior["source_registry_count"] == lock["predecessor_prefix_count"] == 150 and
         sha(prefix) == prior["source_registry_sha256"], "CP179 prefix")
    need(len(rows) == lock["source_registry_count"] == 151 and
         rows[-1]["run"] == "180" and rows[-1:] == lock["archive_rows"], "CP180 suffix")
    archives = {int(r["run"]): path / "archives" / r["archive"] for r in rows}
    return script, archives, rows[-1]


def read(archives, run, name):
    with ZipFile(archives[run]) as z:
        return json.loads(z.read(f"{name}-{run}.json"))


def held(law, p, x):
    # Both p values are CP179 anchors. Sign changes at an anchor are
    # fee cuts, so the stratum midpoint certifies the mask, never the score.
    cuts = list(map(Q, law["cuts"]))
    if x not in cuts:
        (x,) = [(a + b) / 2 for a, b in zip(cuts, cuts[1:]) if a < x < b]
    (point,) = [s for s in law["slices"] if Q(s["x"]) == x]
    ((mask, n),) = dict(point["points"])[p]
    need(0 < mask < 256 and n == point["assignments"] > 0, "missing held support")
    return mask, n


def census(laws, physical):
    need(len(laws) == 24 and len(physical["cases"]) == 192, "scope")
    plan = {}
    for p, x, c, w in CELLS:
        plan[p, x, c, w] = [held(laws[a, r, c, w // 3], p, Q(x)) for a, r in HISTORIES]
    joins = sum(prod(mask.bit_count() for mask, _ in h) for h in plan.values())
    funded = [v for v in physical["cases"] if v["case"][-1]]
    profiles = sum(prod(map(len, v["menus"])) for v in funded)
    need((len(funded), profiles, joins) == (96, 31200, 3408), "review preflight")
    # Two objectives, four seats. A reply table per seat has at most
    # seven rival states (no offer, or one to three offers at 3 or 4).
    # Reserve 128 operations per L node for dry wallets, labels and deviations.
    # Each complete L join takes at most 16 score, count and witness operations.
    bound = (308028 + 8 * profiles + 96 * 2 * 4 * 7 * 19
             + 120 * 8 * 128 + joins * 16 + 10000)
    need(bound <= 2_000_000, "operation cap")
    print(f"Preflight: {joins} L combinations, {profiles} funded profiles, "
          f"at most {bound} counted operations including source replay.", flush=True)
    return plan


def check_early(tickets, h3):
    need([tuple(row[:2]) for row in h3] == list(HISTORIES), "six named histories")
    selected = [r for r in tickets if r["profile"] in ("BB", "BA")]
    need(len(selected) == 6, "ticket count")
    for bid, payee, states, extra in h3:
        (t,) = [r for r in selected if (r["profile"], r["recipient"]) == (bid, payee)]
        need(t["roster"] == list(SELLERS) and Q(t["weight"]) == Q(1, 3), "unfair ticket")
        won = int(payee == "f2")
        need(extra == (bid == "BA" and won == 1) and t["f2_inputs"] == [won, int(extra)]
             and t["h3_extra"] == [0, int(extra)], "delivery cost")
        # Opening balances (2,3,3), kit purchases (1,0,1), one service
        # unit each, and 3 received minus 1 for base only on delivery.
        cash = [2 * int(payee == "f1"), 2 + 2 * won - int(extra), 1 + 2 * int(payee == "f3")]
        expected = [["active", v, int(i != 1), min(2, v) if i != 1 else int(v >= 3), 0, 0]
                    for i, v in enumerate(cash)]
        need(t["states"] == expected[:2] and states == expected, "H3 balances")


def low_wallet(state, action, charge):
    cash = state[1]
    if cash < charge:
        return ["defaulted", 0, 0, 0, 0, charge - cash]
    left = cash - charge
    if action == "retire":
        return ["withdrew", 0, 0, 0, left, 0]
    return ["active", left, 0, int(left >= 3), 0, 0]


def dry(opening, fee):
    if opening is None:
        return {"inactive": Q(0)}
    left = max(0, opening - 1)
    return {"wait": int(left >= 3) + Q(left, 4), "retire": PAYOUT * max(0, left - fee)}


def menu(cash):
    if cash is None:
        return ("inactive",)
    options = ["wait", "retire"]
    if cash:
        options.append("kit-only")
    for kit, price, extra in product((False, True), (3, 4), (False, True)):
        if cash >= (2 if kit else 3) + extra:
            prefix = ("kit-" if kit else "") + str(price) + ("-add" if extra else "")
            options.extend((prefix + "-deliver", prefix + "-fail"))
    return tuple(sorted(options))


def price(action):
    if action.endswith(("-deliver", "-fail")):
        return int(action.removeprefix("kit-")[0])
    return 5  # outside the feasible quote range


def return_on_move(cash, action, w, rival, tied):
    if cash is None:
        return Q(0)
    if action == "retire":
        return PAYOUT * max(0, cash - 1)
    kit = int(action.startswith("kit-"))
    left = cash - kit
    quote = price(action)

    def closing(balance):
        after = max(0, balance - 1)
        kept = min(4, after)
        capacity = min(2, kept) if kit else int(kept >= 3)
        return capacity + Q(kept, 4) + PAYOUT * (after - kept)

    losing = closing(left)
    # A selected failure refunds the buyer, with no production or reassignment.
    if not action.endswith("-deliver") or quote > rival:
        return losing
    extra = int("-add-" in action)
    production = (1 if kit else 3) + extra
    need(left >= production, "inputs must be affordable before the award")
    winning = closing(left - production + quote) + w * extra
    return losing + (winning - losing) / (1 + tied if quote == rival else 1)


@lru_cache(maxsize=2048)
def replies(cash, weight, rival, tied):
    scores = {a: return_on_move(cash, a, weight, rival, tied) for a in menu(cash)}
    best = max(scores.values())
    return {a: s for a, s in scores.items() if s == best}


def funded(openings, menus, w):
    options = [menu(cash) for cash in openings]
    need([list(m) for m in options] == menus, "funded menu mismatch")
    result = []
    for actions in product(*options):
        quotes = tuple(map(price, actions))
        scores = []
        for i, (cash, act) in enumerate(zip(openings, actions, strict=True)):
            others = quotes[:i] + quotes[i+1:]
            cheapest = min(others)
            best = replies(cash, w if i == 1 else 0, cheapest, others.count(cheapest))
            if act not in best:
                break
            scores.append(best[act])
        else:
            result.append((actions, tuple(scores[:3])))
    labels = [a for a, _ in result]
    values = {s for _, s in result}
    need(len(values) == 1, "empty or score-dependent funded selection")
    return labels, values.pop()


def terminal_bank(physical, early):
    # Reconstruct the two funded games once per physical prefix. Neither
    # the funding probability nor a dry exit fee enters a funded reply.
    menus = {}
    for case in physical["cases"]:
        a, r, c, moves, wet = case["case"]
        menus[a, r, c, tuple(moves), wet] = case["menus"]
    need(len(menus) == 192, "repeated H5 case")
    bank = {}
    for a, r, c, moves, states, debits in physical["low"]:
        k = a, r, c, tuple(moves)
        h = early[a, r][0]
        need([low_wallet(s, move, c) for s, move in zip(h, moves, strict=True)] == states
             and [min(s[1], c) for s in h] == debits, "L cash or payout")
        cash = [s[1] if s[0] == "active" else None for s in states] + [3]
        need([sorted(dry(v, Q(0))) for v in cash] == menus[*k, False], "dry menu")
        for w in (0, 3):
            labels, scores = funded(cash, menus[*k, True], w)
            bank[*k, w] = (states, cash, labels, scores)
    need(len(bank) == 192, "incomplete funded bank")
    return bank


def history(bank, key, w, p, x):
    nodes, domains = [], []
    for moves in LOW:
        states, cash, wet_labels, wet = bank[*key, moves, w]
        menus = [dry(v, x) for v in cash]
        best = [max(m.values()) for m in menus]
        dry_labels = sorted(product(*([a for a in m if m[a] == v]
                                      for m, v in zip(menus, best, strict=True))))
        domains.append([dry_labels, wet_labels])
        nodes.append([s[3] + PAYOUT * s[4] + DISCOUNT * (p * wet[i] + (1 - p) * best[i])
                      for i, s in enumerate(states)])
    valid = [j for j in range(8) if all(nodes[j][i] >= nodes[j ^ (4 >> i)][i] for i in range(3))]
    counts = [[len(d), len(f)] for d, f in domains]
    digest = sha((json.dumps(domains, separators=(",", ":")) + "\n").encode())
    return nodes, counts, digest, valid


def compare(values, multiplicity):
    # Each tuple is one plan for BOTH alternatives and all actual winners.
    # A tuple fixes six L choices and represents exactly 'multiplicity'
    # off-path-complete H5 label assignments. Only the award is random.
    margins, witness = Counter(), {}
    need(len(values) == 6 and all(values) and multiplicity > 0, "incomplete selector")
    for indices in product(*values):
        v = [table[i] for table, i in zip(values, indices, strict=True)]
        gap = (sum(v[3:]) - sum(v[:3])) / 3
        margins[gap] += multiplicity
        witness.setdefault(gap, list(indices))
    return [[str(g), margins[g], witness[g]] for g in sorted(margins)]


def audit_row(row, plan, bank, early):
    p, x, c, w = key = row["p"], row["x"], row["c"], row["w"]
    values = []
    for (a, r), (mask, n), item in zip(HISTORIES, plan[key], row["conditional"], strict=True):
        nodes, counts, digest, valid = history(bank, (a, r, c), w, Q(p), Q(x))
        need(item["id"] == [a, r] and item["terminal"] == counts
             and item["terminal_sha256"] == digest, "off-path label domain")
        need(item["nodes"] == [list(map(str, v)) for v in nodes], "dated node scores")
        need(item["mask"] == sum(1 << j for j in valid) == mask and
             item["assignments"] == prod(d*f for d, f in counts) == n, "CP179 held parity")
        states, extra = early[a, r]
        f2 = states[1]
        now = f2[3] + w * extra + PAYOUT * f2[4]
        table = {i: now + DISCOUNT * nodes[i][1] for i in valid}
        groups = []
        for v in sorted(set(table.values())):
            indices = [i for i in valid if table[i] == v]
            groups.append([str(v), n * len(indices), indices])
        need(item["groups"] == groups, "incorrect score projection")
        values.append(table)
    count = prod(n for _, n in plan[key])
    answer = compare(values, count)
    need(row["total"] == sum(t[1] for t in answer) and
         row["preflight"] == prod(len(set(t.values())) for t in values)
         and row["join"] == answer, "incompatible selector or witness")
    return [Q(t[0]) for t in answer]


def review(archives, plan, physical):
    report = read(archives, 180, "REPORT")
    direct = read(archives, 180, "DIRECT")
    need(report["native_calls"] == 5972 and report["operations"] + direct["operations"] == 308028,
         "source budget")
    h3 = read(archives, 172, "REPORT")["h3"]
    check_early(read(archives, 161, "REPORT")["h3"], h3)
    need(report["h3"] == h3 and report["weights"] == ["1/3"] * 3, "H3 ticket mismatch")
    early = {(a, r): (states, extra) for a, r, states, extra in h3}
    bank = terminal_bank(physical, early)
    need([(r["p"], r["x"], r["c"], r["w"]) for r in report["rows"]] == list(CELLS),
         "unregistered or missing probe")
    for row in report["rows"]:
        gaps = audit_row(row, plan, bank, early)
        need(len(gaps) == 1 and (gaps[0] > 0 if row["w"] else gaps[0] < 0), "ranking changed")
        print(f"p={row['p']} x={row['x']} charge={row['c']} w={row['w']} BA-BB={gaps[0]}")


def replay(source):
    source = source.resolve()
    script, archives, row = inputs(source)
    need(__debug__ and not os.environ.get("PYTHONOPTIMIZE"), "Python assertions required")
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    env = lean_environment(source, os.environ.copy())
    subprocess.run([sys.executable, "-B", str(script), "manifest"], cwd=source, env=env, check=True)
    with ZipFile(archives[180]) as z:
        need(row["bytes"] <= 100000 and sum(f.file_size for f in z.infolist()) <= 1200000,
             "CP180 archive cap")
    laws = {tuple(r["id"]): r for r in read(archives, 179, "DIRECT-STRATEGY")["law"]}
    physical = read(archives, 176, "DIRECT-PHYSICAL")
    plan = census(laws, physical)
    spec = importlib.util.spec_from_file_location("choice_native", script)
    native = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(native)
    with tempfile.TemporaryDirectory() as work:
        native.unpack(row, Path(work))
        native.python_checks("180", Path(work))
        native.lean_checks(row, Path(work), env)
    review(archives, plan, physical)
    inputs(source)
    print("CP180 verified on 20 comparisons and 120 conditional histories.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Pristine CP180 checkout")
    replay(parser.parse_args().source)
