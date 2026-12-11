"""Exact three-date tagged best responses under the preregistered held rival policy."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import json

from studies.equipment_credit_oracle import bid_menu, direct, integer_root
from studies.funded_input_credit import Firm, Plan, clear_tender
from studies.pre_award_equipment import EquipmentBank, Seller, allocations, capacity, menu, settle, winners

DISCOUNT = F(3, 4)
HORIZON = 3
LIMIT = 500_000
PHASE = ("H1", "H2", "H3", "L")
ZERO = (0,) * 8


@dataclass(frozen=True)
class Node:
    age: int
    tag: Seller | None
    prior: Seller | None
    bank: EquipmentBank


@dataclass(frozen=True)
class Edge:
    next: Node
    capacity: int
    payout: int
    receipt: int
    extra: int


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def verify_resolution(firms, bank, plans, *, demand, cap, cost, enabled, applicants,
                      grant, selected, complete, founder, counts):
    counts["ledger"] += 1
    counts["formula"] += 1
    counts["baseline"] += int(not enabled)
    require(sum(counts.values()) <= LIMIT, "Registered study transition budget")
    o = settle(firms, bank, plans, demand=demand, cap=cap, cost=cost, enabled=enabled,
               applicants=applicants, grant=grant, selected=selected, complete=complete, founder=founder)
    expected = direct(firms, bank, plans, grant, selected, complete, cap, cost)
    require((o.firms, o.bank, {n: o.owner[n] for n in firms}, o.exits, o.unpaid, o.sold,
             o.input_draw) == expected, "Posted accounts disagree with independent balances")
    for name, end in o.firms.items():
        if o.sold != name:
            require(end.cash + 1 <= firms[name].cash, "Live receipt-free cash must fall by one")
    if not enabled:
        invited = {} if founder is None else {founder[0]: founder[1]}
        old = {n: Firm(f.cash, f.kit) for n, f in firms.items() if n not in invited}
        order = list(old) + [n for n, active in invited.items() if active]
        tied = [n for n in order if selected and plans[n].bid == plans[selected].bid]
        prior = clear_tender(old, plans, demand=demand, cap=cap, extra_cost=cost, credit=True,
                             founders=invited, ticket=tied.index(selected) if selected else 0,
                             complete=complete)
        projected = {n: Firm(f.cash, f.kit) for n, f in o.firms.items()}
        require(projected == {n: f for n, f in prior.firms.items() if f is not None} and
                (o.sold, o.input_draw, o.unpaid) ==
                (prior.selected if prior.sale else None, prior.draw, prior.unpaid_upkeep),
                "Equipment-off replay differs from PR 8")
    return o


def build(phase, cap, cost, enabled, counts):
    root = Node(0, Seller(3), None, EquipmentBank(int(enabled)))
    pending, graph = [root], {}
    while pending:
        state = pending.pop()
        if state in graph:
            continue
        age, tag, bank = state.age, state.tag, state.bank
        high = (phase + age) % 4 != 3
        demand = "H" if high else "L"
        current = f"R{age}"
        firms = {"T": tag}
        fixed = {}
        if state.prior is not None:
            firms[f"R{age-1}"] = state.prior
            fixed[f"R{age-1}"] = Plan(withdraw=True)
        if high or age == 0:
            firms[current] = Seller(3)
            fixed[current] = Plan(withdraw=True)
        founder = ("T", True) if age == 0 else (current, high)
        may_apply = enabled and high and bank.cash and not tag.used and not tag.kit
        choices = {}
        # A refused application at zero cash has no effect on fixed future behavior.
        for request in ((False, True) if may_apply else (False,)):
            applicants = ([current] if enabled and high else []) + (["T"] if request else [])
            conditional = []
            for grant in allocations(firms, applicants, bank, demand):
                bids = []
                plans = dict(fixed)
                if high:
                    plans[current] = Plan(buy=(grant != current), bid=3)
                actions = menu(tag, grant == "T", demand, cost)
                require(set(actions) == bid_menu(tag, grant == "T", high, cost), "Tag menu incomplete")
                for plan in actions:
                    plans["T"] = plan
                    tickets = winners(plans)
                    alternatives = (True, False) if "T" in tickets else (True,)
                    for deliver in alternatives:
                        edges = []
                        for winner in tickets:
                            outcome = verify_resolution(
                                firms, bank, plans, demand=demand, cap=cap, cost=cost, enabled=enabled,
                                applicants=applicants, grant=grant, selected=winner,
                                complete=winner != "T" or deliver, founder=founder, counts=counts)
                            tag_end = outcome.firms.get("T")
                            nxt = Node(age + 1, tag_end, outcome.firms.get(current), outcome.bank)
                            own = int(outcome.sold == "T")
                            edges.append(Edge(nxt, capacity(tag_end), outcome.owner["T"], own,
                                              int(own and outcome.addon)))
                            if tag_end is not None and nxt.age < HORIZON and nxt not in graph:
                                pending.append(nxt)
                        bids.append(tuple(edges))
                conditional.append(bids)
            choices[request] = conditional
        graph[state] = choices
    return graph, root


def mean(vectors):
    if len(vectors) == 1:
        return vectors[0]
    return tuple(F(sum(entries), len(vectors)) for entries in zip(*vectors))


def best(values):
    score, owner = max(v[:2] for v in values)
    ties = [v for v in values if v[:2] == (score, owner)]
    return (score, owner, min(v[2] for v in ties), max(v[3] for v in ties),
            min(v[4] for v in ties), max(v[5] for v in ties),
            min(v[6] for v in ties), max(v[7] for v in ties))


def solve(graph, root, weight):
    memo = {}

    def visit(node):
        if node not in graph:
            live = int(node.tag is not None)
            return (0, 0, 0, 0, live, live, 0, 0)
        if node in memo:
            return memo[node]
        applications = []
        for grants in graph[node].values():
            conditional = []
            for actions in grants:
                bids = []
                for edges in actions:
                    lottery = []
                    for e in edges:
                        v = visit(e.next)
                        early = (1, 1) if node.age < 2 and e.receipt else v[2:4]
                        lottery.append((e.capacity + weight * e.extra + DISCOUNT * v[0],
                                        e.payout + DISCOUNT * v[1], *early, *v[4:6],
                                        e.extra + DISCOUNT * v[6], e.extra + DISCOUNT * v[7]))
                    bids.append(mean(lottery))
                conditional.append(best(bids))
            applications.append(mean(conditional))
        memo[node] = best(applications)
        return memo[node]

    v = best([visit(root), (0, 3, *ZERO[2:])])
    scaled, unit = integer_root(graph, root, weight, HORIZON)
    require(v == tuple(F(n, unit) for n in scaled),
            "Independent integer Bellman score or tied outcome interval disagrees")
    return dict(primary=str(v[0]), net_owner=str(v[1] - 3),
                early=list(map(str, v[2:4])), live=list(map(str, v[4:6])),
                paid_addons=list(map(str, v[6:8])))


def calculate():
    from studies.equipment_credit_witnesses import witnesses
    counts = Counter()
    worked = witnesses(counts, verify_resolution)
    cells = []
    states = 0
    for phase, cap, cost, enabled in product(range(4), (4, 8), (0, 1), (False, True)):
        graph, root = build(phase, cap, cost, enabled, counts)
        states += len(graph)
        for weight in (0, 3):
            cells.append(dict(phase=PHASE[phase], cap=cap, cost=cost, equipment=enabled,
                              weight=weight, **solve(graph, root, weight)))
    return dict(witnesses=worked, transitions=dict(counts), total=sum(counts.values()),
                states=states, cells=cells)


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, help="Compare the full exact output with this frozen result")
    options = parser.parse_args()
    result = calculate()
    if options.check:
        require(result == json.loads(options.check.read_text()), "Frozen equipment output differs")
    print("EQUIPMENT_RESULT " + json.dumps(result, sort_keys=True, separators=(",", ":")))
