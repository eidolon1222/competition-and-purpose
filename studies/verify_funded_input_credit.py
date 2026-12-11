"""Verify the funded-credit bounds by an independent exact state recurrence."""
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import product
import json

from studies import check_continuing_receipts as baseline
from studies.funded_input_credit import Firm, Plan, clear_tender, financed_capacity, legal_plans

PHASES = "HHHL"
DISCOUNT = Fraction(3, 4)
LIMIT = 500_000


def require(condition, message):
    if not condition:
        raise AssertionError(message)


@dataclass(frozen=True)
class Step:
    end: tuple[int, int] | None
    paid: bool = False
    addon: bool = False
    premium: bool = False
    fee: int = 0
    draw: int = 0


def capacity(state):
    if state is None:
        return 0
    cash, kit = state
    return min(cash, 2) if kit else int(cash >= 3)


def closed_state(cash_before_charge, kit, cap):
    if cash_before_charge == 0:
        return None
    require(cash_before_charge > 0, "Negative pre-charge cash")
    return min(cash_before_charge - 1, cap), int(kit == 2)


@cache
def steps(state, demand, cap, extra_cost, credit):
    """Eliminate borrowing and repayment algebraically. No transaction-ledger calls."""
    if state is None:
        return frozenset({Step(None)})
    cash, old_kit = state
    choices = {Step(None)}
    for kit_cost in range(1 + int(demand == "H" and old_kit == 0 and cash >= 1)):
        life = 2 if kit_cost else old_kit
        for fee in range(1 + int(credit and demand == "H" and cash > kit_cost)):
            available = cash - kit_cost - fee
            choices.add(Step(closed_state(available, life, cap), fee=fee))
            if fee and not kit_cost:
                choices.add(Step(None, fee=1))
            if demand == "L":
                continue
            for extra in (False, True):
                cost = (1 if life else 3) + int(extra) * extra_cost
                shortage = max(0, cost - available)
                if shortage > 3 * fee:
                    continue
                for price in (3, 4):
                    end = closed_state(available + price - cost, life, cap)
                    choices.add(Step(end, True, extra, price == 4, fee, shortage))
    return frozenset(choices)


def from_ledger(result, plan):
    actor = result.firms["actor"]
    end = None if actor is None else (actor.cash, actor.kit)
    own_sale = result.sale and result.selected == "actor"
    return Step(end, own_sale, own_sale and plan.addon, own_sale and plan.bid == 4,
                int(plan.reserve), result.draw if own_sale else 0)


def compare_all_one_date_states():
    markets = 0
    one_date_classes = 0
    for cap, extra_cost, credit, demand in product((4, 8), (0, 1), (False, True), "HL"):
        options = dict(demand=demand, cap=cap, extra_cost=extra_cost, credit=credit)
        for cash, kit in product(range(cap + 1), (0, 1)):
            actor = Firm(cash, kit)
            found = set()
            for plan in legal_plans(actor, demand, credit, extra_cost):
                firms, plans = {"actor": actor}, {"actor": plan}
                results = [clear_tender(firms, plans, **options)]
                if plan.bid is not None:
                    results.append(clear_tender(firms, plans, complete=False, **options))
                    # An equally priced, self-funded rival realizes the other fair ticket.
                    results.append(clear_tender(dict(firms, other=Firm(3)),
                                                 dict(plans, other=Plan(bid=plan.bid)),
                                                 ticket=1, **options))
                markets += len(results)
                found.update(from_ledger(result, plan) for result in results)
            expected = steps((cash, kit), demand, cap, extra_cost, credit)
            require(found == expected, f"Closed-form and posted transitions differ at {options}, {actor}")
            require(all(x.end is None or x.paid or x.end[0] <= cash - 1 for x in found),
                    "A firm without an own receipt received working cash")
            if not credit:
                legacy = baseline.outcomes((cash, kit), demand, cap, extra_cost)
                reduced = {(x.end, x.paid, int(x.premium), extra_cost * x.addon) for x in found}
                require(set(legacy) == reduced, "No-credit transition differs from PR 6")
            one_date_classes += 1
    return markets, one_date_classes


def founder_envelope(phase, cap, cost, credit, weight):
    # Histories with the same own cash and kit have the same possible next steps.
    # Retain the largest accrued score for each state for this pathwise upper bound.
    first_dates = set()
    never_paid = {None, (3, 0)}
    no_early = {None: Fraction(0), (3, 0): Fraction(0)}
    examined = 0
    for age in range(1, 5):
        d = PHASES[(phase + age - 1) % 4]
        pending = set()
        for state in never_paid:
            for step in steps(state, d, cap, cost, credit):
                examined += 1
                if step.paid:
                    first_dates.add(age)
                else:
                    pending.add(step.end)
        never_paid = pending
        frontier = {}
        for state, earlier in no_early.items():
            for step in steps(state, d, cap, cost, credit):
                examined += 1
                if age <= 2 and step.paid:
                    continue
                reward = capacity(step.end) + weight * step.addon
                total = earlier + DISCOUNT ** (age - 1) * reward
                if step.end not in frontier or total > frontier[step.end]:
                    frontier[step.end] = total
        no_early = frontier
    require(never_paid == {None} and set(no_early) == {None}, "A relevant path survives age four")
    require(max(first_dates) <= 2 + int(credit), "First receipt past the registered horizon")
    return sorted(first_dates), no_early[None], examined


def tag_budget(opening, cap, cost, credit):
    # A tag starts just after L with no kit. For the same cash, kit and number of
    # receipts, only the largest sum of sunk fees is needed to check the worst bound.
    frontier = {((opening, 0), 0): 0}
    examined = 0
    for d in PHASES:
        nxt = {}
        for (state, sales), fees in frontier.items():
            for step in steps(state, d, cap, cost, credit):
                examined += 1
                total_sales = sales + int(step.paid)
                if step.end is None or total_sales > 1:
                    continue
                key = (step.end, total_sales)
                nxt[key] = max(nxt.get(key, -1), fees + step.fee)
        frontier = nxt
    for ((cash, kit), sales), fees in frontier.items():
        require(kit == 0 and cash + 4 + fees <= opening + 2 * sales,
                "Adverse-block cash bound is violated")
    return examined


def simultaneous_commitments():
    options = dict(demand="H", cap=4, extra_cost=1, credit=True)
    names = ("original", "founder", "other")
    firms = dict.fromkeys(names, Firm(1))
    plans = dict.fromkeys(names, Plan(reserve=True, bid=4))
    for ticket, winner in enumerate(names):
        r = clear_tender(firms, plans, ticket=ticket, **options)
        require(r.selected == winner and r.sale, "Mirrored fair ticket")
        require((r.reservation_face_total, r.maximum_payable_principal, r.draw) == (9, 3, 3),
                "Contingent promises exceed available principal")
        require(r.balances["capital owner"] == 3 and r.balances["bank"] == 3, "Fee or principal lost")
        require(r.firms[winner] == Firm(0) and all(r.firms[n] is None for n in names if n != winner),
                "Failed to pay upkeep in the right accounts")
    failed = clear_tender(firms, plans, complete=False, **options)
    require(failed.draw == 0 and not failed.sale and all(x is None for x in failed.firms.values()),
            "Escrow failure became seller liquidity")
    require(failed.balances["capital owner"] == 3 and failed.balances["buyer"] == 4,
            "Failure refund or sunk fees differ")
    return {"reservers": 3, "face": 9, "max_draw": 3, "funded_principal": 3}


def deviation(cap, cost, credit, weight):
    # Price 3 cannot be underbid. Compute both tickets with a same-price rival.
    # The upper payoff bound also covers all off-path continuations.
    use_addon = bool(weight and cost == 0)
    plans = {"actor": Plan(buy=True, bid=3, addon=use_addon), "rival": Plan(bid=3)}
    firms = dict.fromkeys(plans, Firm(3))
    values = []
    for ticket in (0, 1):
        r = clear_tender(firms, plans, cap=cap, extra_cost=cost, credit=credit,
                         demand="H", ticket=ticket)
        value = financed_capacity(r.firms["actor"]) + weight * (r.selected == "actor" and use_addon)
        values.append(value)
    require(values == [2 + weight * use_addon, 1], "Current self-funded deviation payoffs changed")
    bidders = 2 * (cap + 1) + 2
    return 1 + Fraction(values[0] - values[1], bidders)


def worked_ledgers():
    options = dict(cap=4, extra_cost=1, credit=True)
    firm = Firm(3)
    path = []
    for d, plan in [("H", Plan()), ("H", Plan()), ("H", Plan(reserve=True, bid=4)), ("L", Plan())]:
        r = clear_tender({"actor": firm}, {"actor": plan}, demand=d, **options)
        firm = r.firms["actor"]
        path.append({"demand": d, "cash_after": None if firm is None else firm.cash,
                     "draw": r.draw, "paid": r.sale, "capacity": financed_capacity(firm),
                     "unpaid_charge": r.unpaid_upkeep["actor"]})
    require([d["cash_after"] for d in path] == [2, 1, 0, None], "Late premium ledger changed")
    require([d["draw"] for d in path] == [0, 0, 3, 0], "Approval mistaken for a draw")
    poor = {"actor": Firm(1)}
    plan = {"actor": Plan(reserve=True, bid=3)}
    floor = clear_tender(poor, plan, demand="H", **options)
    require(floor.sale and floor.draw == 3 and floor.firms["actor"] is None,
            "Late floor receipt falsely paid upkeep")
    # Actual approval and a selected failure consume the fee but produce no receipt.
    failure = clear_tender(poor, plan, demand="H", complete=False, **options)
    require(not failure.sale and failure.draw == 0 and failure.unpaid_upkeep["actor"] == 1,
            "Failed work received finance")
    return path


def verify():
    markets, classes = compare_all_one_date_states()
    bank = simultaneous_commitments()
    worked = worked_ledgers()
    checks = markets
    records = []
    for cap, cost, credit in product((4, 8), (0, 1), (False, True)):
        for opening in range(cap + 1):
            checks += tag_budget(opening, cap, cost, credit)
        for phase, weight in product(range(4), (0, 3)):
            dates, ceiling, examined = founder_envelope(phase, cap, cost, credit, weight)
            checks += examined
            possible_late_value = 3 in dates and weight and cost == 0
            expected_ceiling = Fraction(1 if PHASES[phase] == "H" else 0)
            if possible_late_value:
                expected_ceiling = max(expected_ceiling, DISCOUNT ** 2 * weight)
            require(ceiling == expected_ceiling, "Independent score bound differs")
            early_floor = None
            if PHASES[phase] == "H":
                lower = deviation(cap, cost, credit, weight)
                upper = Fraction(2 + weight) / (1 - DISCOUNT)
                if lower > ceiling:
                    early_floor = str((lower - ceiling) / (upper - ceiling))
            records.append(dict(cap=cap, extra_cost=cost, credit=credit, weight=weight,
                                phase=("H1", "H2", "H3", "L")[phase], first_dates=dates,
                                no_early_primary=str(ceiling), early_floor=early_floor))
    for cap in (4, 8):
        for cash, kit in product(range(cap + 1), (0, 1)):
            live = {(cash, kit)}
            for _ in range(cap + 1):
                nxt = set()
                for state in live:
                    possibilities = steps(state, "L", cap, 1, True)
                    checks += len(possibilities)
                    nxt.update(s.end for s in possibilities if s.end is not None)
                live = nxt
            require(not live, "A no-demand firm survived beyond its funds")
    require(checks <= LIMIT, "Registered transition ceiling exceeded")
    return {"one_date_classes": classes, "posted_market_cases": markets,
            "enumerated_transitions_including_posted_cases": checks,
            "simultaneous": bank, "worked_premium_path": worked, "founder_cases": records}


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True, separators=(",", ":")))
