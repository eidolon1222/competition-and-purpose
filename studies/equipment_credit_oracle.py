"""Closed-form settlement and integer-valued Bellman check for the equipment assay."""
from itertools import product

from studies.funded_input_credit import Plan
from studies.pre_award_equipment import EquipmentBank, Seller


def bid_menu(firm, grant, high, extra):
    """Generate bids by inequalities without using the posted ledger's menu."""
    choices = {Plan(withdraw=True)}
    for buy, line in product((False, True), repeat=2):
        if (buy and (not high or firm.kit or grant)) or (line and not high):
            continue
        liquid = firm.cash - buy - line
        if liquid < 0:
            continue
        choices.add(Plan(buy=buy, reserve=line))
        if line and not buy:
            choices.add(Plan(reserve=True, withdraw=True))
        if high:
            unit = 1 if firm.kit or grant or buy else 3
            for price, addon in product((3, 4), (False, True)):
                if unit + extra * addon <= liquid + 3 * line:
                    choices.add(Plan(buy=buy, reserve=line, bid=price, addon=addon))
    return choices


def direct(firms, bank, plans, grant, winner, complete, cap, extra):
    """Eliminate input draw/repayment algebraically; keep equipment claims explicit."""
    creditor = grant if grant is not None else bank.debtor
    lender_cash = bank.cash - int(grant is not None)
    loss = bank.loss_to
    after, owners, exits, unpaid = {}, {}, {}, {}
    sold = winner if complete else None
    draw = 0
    for name, f in firms.items():
        p = plans[name]
        invested = p.buy or name == grant
        liquid = f.cash - p.buy - p.reserve
        if name == sold:
            unit = 1 if invested or f.kit else 3
            total_cost = unit + extra * p.addon
            draw = max(0, total_cost - liquid)
            liquid += p.bid - total_cost
        bad = False
        if name == creditor and (name == bank.debtor or p.withdraw or not liquid):
            repayment = int(liquid > 0)
            lender_cash += repayment
            liquid -= repayment
            creditor = None
            if not repayment:
                bad, loss = True, name
        unpaid[name] = int(liquid == 0)
        net = max(0, liquid - 1)
        if bad or unpaid[name] or p.withdraw:
            exits[name] = "equipment default" if bad else "upkeep default" if unpaid[name] else "withdrawal"
            owners[name] = net
        else:
            owners[name] = max(0, net - cap)
            after[name] = Seller(min(net, cap), int(invested), f.used or name == grant)
    return after, EquipmentBank(lender_cash, creditor, loss), owners, exits, unpaid, sold, draw


def integer_root(graph, root, weight, horizon):
    """Two uniform tickets per stage; scale values by 16 to each remaining date."""
    values = {}
    for state in sorted(graph, key=lambda x: -x.age):
        scale = 16 ** (horizon - state.age)
        applications = []
        for grants in graph[state].values():
            conditional = []
            for actions in grants:
                bids = []
                for edges in actions:
                    scores = []
                    for e in edges:
                        future = values.get(e.next, (0, 0))
                        scores.append(((e.capacity + weight * e.extra) * scale + 12 * future[0],
                                       e.payout * scale + 12 * future[1]))
                    bids.append(mean_pair(scores))
                conditional.append(max(bids))
            applications.append(mean_pair(conditional))
        values[state] = max(applications)
    scale = 16 ** horizon
    a, b = max(values[root], (0, 3 * scale))
    return a, b - 3 * scale, scale


def mean_pair(pairs):
    p, q = map(sum, zip(*pairs))
    n = len(pairs)
    if n not in (1, 2) or p % n or q % n:
        raise AssertionError("Unexpected lottery denominator")
    return p // n, q // n
