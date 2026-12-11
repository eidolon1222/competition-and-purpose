"""Reachable full-history witnesses, including payment priority and actual losses."""
from studies.funded_input_credit import Plan
from studies.pre_award_equipment import EquipmentBank, Seller, capacity


def witnesses(counts, verify_resolution):
    def require(ok, message):
        if not ok:
            raise AssertionError(message)

    def go(firms, bank, plans, *, high=True, grant=None, applications=(), selected=None,
           complete=True, founder=None, enabled=True, cap=4, cost=1):
        return verify_resolution(firms, bank, plans, demand="H" if high else "L", cap=cap,
                                 cost=cost, enabled=enabled, applicants=applications, grant=grant,
                                 selected=selected, complete=complete, founder=founder, counts=counts)

    fresh = {"T": Seller(3), "R0": Seller(3)}
    bank = EquipmentBank(1)
    no_early = {}
    for phase in (0, 1, 2):
        floors = []
        for recipient in ("T", "R0"):
            bids = {"T": Plan(buy=recipient != "T"), "R0": Plan(buy=recipient != "R0", bid=3)}
            first = go(fresh, bank, bids, applications=("T", "R0"), grant=recipient,
                       selected="R0", founder=("T", True))
            require(first.bank == EquipmentBank(0, recipient) and first.sold == "R0", "Pre-award debit")
            second_high = phase != 2
            firms, plans = dict(first.firms), {"T": Plan(), "R0": Plan(withdraw=True)}
            if second_high:
                firms["R1"] = Seller(3)
                plans["R1"] = Plan(buy=True, bid=3)
            second = go(firms, first.bank, plans, high=second_high, founder=("R1", second_high),
                        applications=("R1",) if second_high else (),
                        selected="R1" if second_high else None)
            require(second.sold != "T" and second.bank == EquipmentBank(1), "Maturity or early receipt")
            floors.append(capacity(first.firms["T"]))
        require(floors == [2, 1], "Grant and denial capacity bounds")
        no_early[("H1", "H2", "H3")[phase]] = dict(first_capacities=floors,
                                                     guaranteed_first_score="3/2")

    # The L entrant retains a genuinely usable kit after two receipt-free dates.
    low = go(fresh, bank, {"T": Plan(), "R0": Plan(withdraw=True)}, high=False, founder=("T", True))
    firms = dict(low.firms, R1=Seller(3))
    second = go(firms, low.bank, {"T": Plan(), "R1": Plan(buy=True, bid=3)},
                applications=("T", "R1"), grant="T", selected="R1", founder=("R1", True))
    require(second.firms["T"] == Seller(1, 1, True), "Age two equipment after L")
    third = go(second.firms, second.bank, {"T": Plan(bid=4), "R1": Plan(withdraw=True)},
               selected="T", founder=("R2", False))
    fourth = go(third.firms, third.bank, {"T": Plan(buy=True, bid=3)},
                selected="T", founder=("R3", False))
    require((third.firms["T"], fourth.firms["T"]) ==
            (Seller(2, 0, True), Seller(2, 1, True)), "Feasible later self-financed bid")
    no_early["L"] = dict(close_two=[1, 1], third_cash=2, fourth_capacity=2)

    late = {}
    for phase in (0, 2):
        first = go(fresh, bank, {"T": Plan(), "R0": Plan(withdraw=True)}, founder=("T", True))
        second = go(first.firms, first.bank, {"T": Plan()}, high=phase == 0, founder=("R1", False))
        require(second.firms["T"] == Seller(1), "Seed and two charges")
        opening = dict(second.firms, R2=Seller(3))
        cases = {}
        for case in ("win", "lose", "fail", "no bid", "withdraw"):
            chosen = {"win": "T", "lose": "R2", "fail": "T", "no bid": None, "withdraw": None}[case]
            participating = case in ("win", "lose", "fail")
            plans = {"T": Plan(bid=4) if participating else Plan(withdraw=case == "withdraw"),
                     "R2": Plan(bid=4) if participating else Plan()}
            outcome = go(opening, second.bank, plans, grant="T", applications=("T", "R2"),
                         selected=chosen, complete=case != "fail", founder=("R2", True))
            ending = go(outcome.firms, outcome.bank, {n: Plan() for n in outcome.firms},
                        high=phase == 2, founder=("R3", False))
            tag = outcome.firms.get("T")
            cases[case] = dict(third_cash=tag.cash if tag else None, third_capacity=capacity(tag),
                               third_receipt=outcome.sold == "T", lender_at_maturity=ending.bank.cash,
                               loss_to=ending.bank.loss_to, exit=ending.exits.get("T", outcome.exits.get("T")),
                               grant_spend=sum(p.amount for p in outcome.posts
                                               if p.event == "pre-award equipment for T"))
            require(cases[case]["grant_spend"] == 1, "The bank must pay before every outcome")
        require(cases["win"]["third_cash"] == 3 and cases["win"]["third_capacity"] == 2 and
                cases["win"]["lender_at_maturity"] == 1, "Pre-award late sale")
        for case in ("lose", "fail", "no bid"):
            require(cases[case]["third_cash"] == 0 and cases[case]["loss_to"] == "T", "Unpaid principal")
        require(cases["withdraw"]["lender_at_maturity"] == 1, "Withdrawal accelerated a funded recovery")
        late[("H1", "H3")[phase // 2]] = cases

    matched = {}
    for borrower in ("T", "R0"):
        choices = {n: Plan(reserve=n == borrower, buy=n != borrower) for n in fresh}
        first = go(fresh, bank, choices, grant=borrower, applications=tuple(fresh), founder=("T", True))
        require(all((f.cash, f.kit) == (1, 1) for f in first.firms.values()) and
                first.bank == EquipmentBank(0, borrower), "Named maturity witness must be reachable")
        second = go(first.firms, first.bank, {"T": Plan(bid=4), "R0": Plan()},
                    selected="T", founder=("R1", False))
        tag = second.firms["T"]
        matched[borrower] = dict(tag_cash=tag.cash, tag_capacity=capacity(tag),
                                 rival_status=second.exits.get("R0", "live"), bank=second.bank.cash)
    require(matched["T"]["tag_cash"] == 2 and matched["R0"]["tag_cash"] == 3, "Named debt matters")

    baseline = go({"T": Seller(1)}, EquipmentBank(0), {"T": Plan(reserve=True, bid=4)},
                  selected="T", enabled=False)
    require(baseline.firms["T"] == Seller(0) and baseline.input_draw == 3, "PR 8 late receipt control")
    return dict(no_early=no_early, late=late, named_debtor=matched,
                input_only_late=dict(cash=0, input_draw=3, capacity=0))
