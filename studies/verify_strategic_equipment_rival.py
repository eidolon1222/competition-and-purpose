"""Reproduce and audit the strategic entrant interruption study under pre-award equipment credit."""
from collections import Counter
from fractions import Fraction as F
import json

from studies.funded_input_credit import Plan
from studies.pre_award_equipment import EquipmentBank, Seller, capacity
from studies.strategic_equipment_rival import CheckedResolver, LIMIT, TwoStageSubgame, require


def worked_strategic_witnesses(resolver: CheckedResolver):
    """Explicit reachable hand-traceable witnesses separating myopic ties, uncontested
    monopoly ties, maturity breaks, named-debtor sensitivity, and lost-bank controls."""

    # 1. Grant tie on date 1 vs maturity break on date 2 (both H2 with R2 floor and L dry date):
    tag_floor = Seller(3, 1, False)
    firms_h = (("T", tag_floor), ("R", Seller(3)))
    # Date 1: R receives sole grant; compare R abstaining vs R bidding 3 (winning vs losing ticket)
    abstain_d1 = resolver.resolve(
        firms_h, EquipmentBank(1), (("T", Plan(bid=3)), ("R", Plan())),
        demand="H", cap=4, cost=1, applicants=("R",), grant="R",
        selected="T", complete=True, founder=("R", True),
    )
    win3_d1 = resolver.resolve(
        firms_h, EquipmentBank(1), (("T", Plan(bid=3)), ("R", Plan(bid=3))),
        demand="H", cap=4, cost=1, applicants=("R",), grant="R",
        selected="R", complete=True, founder=("R", True),
    )
    lose3_d1 = resolver.resolve(
        firms_h, EquipmentBank(1), (("T", Plan(bid=3)), ("R", Plan(bid=3))),
        demand="H", cap=4, cost=1, applicants=("R",), grant="R",
        selected="T", complete=True, founder=("R", True),
    )
    require(abstain_d1[1] == Seller(2, 1, True) and capacity(abstain_d1[1]) == 2 and abstain_d1[4] == 0,
            "Date-1 abstain witness")
    require(win3_d1[1] == Seller(4, 1, True) and capacity(win3_d1[1]) == 2 and win3_d1[4] == 0,
            "Date-1 floor-win witness ties on date-1 score (2, 0)")
    require(lose3_d1[1] == Seller(2, 1, True), "Date-1 floor-loss witness")

    # Follow both R closing states (cash 2 vs cash 4, debtor="R") into L maturity (H3 -> L):
    dry_from_2 = resolver.resolve(
        (("T", abstain_d1[0]), ("R", abstain_d1[1])), abstain_d1[2],
        (("T", Plan()), ("R", Plan())), demand="L", cap=4, cost=1,
        applicants=(), grant=None, selected=None, complete=True, founder=None,
    )
    dry_from_4 = resolver.resolve(
        (("T", win3_d1[0]), ("R", win3_d1[1])), win3_d1[2],
        (("T", Plan()), ("R", Plan())), demand="L", cap=4, cost=1,
        applicants=(), grant=None, selected=None, complete=True, founder=None,
    )
    require(dry_from_2[1] == Seller(0, 0, True) and capacity(dry_from_2[1]) == 0 and dry_from_2[2] == EquipmentBank(1),
            "Cash-2 borrower repays principal and upkeep on L, closing with zero cash and zero capacity")
    require(dry_from_4[1] == Seller(2, 0, True) and dry_from_4[2] == EquipmentBank(1),
            "Cash-4 borrower repays principal and survives L with 2 cash")

    # Follow cash 2 vs cash 4 into contested H2 maturity (R2 bidding floor 3):
    h2_win_from_2 = resolver.resolve(
        (("R", Seller(2, 1, True)), ("R2", Seller(3))), EquipmentBank(0, "R", None),
        (("R", Plan(bid=3)), ("R2", Plan(buy=True, bid=3))), demand="H", cap=4, cost=1,
        applicants=(), grant=None, selected="R", complete=True, founder=("R2", True),
    )
    h2_win_from_4 = resolver.resolve(
        (("R", Seller(4, 1, True)), ("R2", Seller(3))), EquipmentBank(0, "R", None),
        (("R", Plan(bid=3)), ("R2", Plan(buy=True, bid=3))), demand="H", cap=4, cost=1,
        applicants=(), grant=None, selected="R", complete=True, founder=("R2", True),
    )
    require(h2_win_from_2[1] == Seller(2, 0, True) and capacity(h2_win_from_2[1]) == 0,
            "From cash 2, even a date-2 floor win leaves 2 cash and 0 unequipped capacity")
    require(h2_win_from_4[1] == Seller(4, 0, True) and capacity(h2_win_from_4[1]) == 1,
            "From cash 4, a date-2 floor win leaves 4 cash and 1 unequipped capacity")

    # Uncontested date-2 monopoly control (no R2 and T exited): cash 2 wins at 4 and reaches cash 3 (capacity 1)
    h2_monopoly_from_2 = resolver.resolve(
        (("R", Seller(2, 1, True)),), EquipmentBank(0, "R", None),
        (("R", Plan(bid=4)),), demand="H", cap=8, cost=1,
        applicants=(), grant=None, selected="R", complete=True, founder=None,
    )
    require(h2_monopoly_from_2[1] == Seller(3, 0, True) and capacity(h2_monopoly_from_2[1]) == 1,
            "Uncontested date-2 sale at 4 reaches capacity 1 from cash 2")

    # Reachable named-debtor pair from common seed (T cash 2 vs 3):
    named = {}
    for debtor in ("T", "P"):
        d1 = resolver.resolve(
            (("T", Seller(3)), ("P", Seller(3))), EquipmentBank(1),
            (("T", Plan(reserve=(debtor == "T"), buy=(debtor != "T"))),
             ("P", Plan(reserve=(debtor == "P"), buy=(debtor != "P")))),
            demand="H", cap=4, cost=1, applicants=("P", "T"), grant=debtor,
            selected=None, complete=True, founder=("T", True),
        )
        d2 = resolver.resolve(
            (("T", d1[0]), ("P", Seller(1, 1, True))), d1[2],
            (("T", Plan(bid=4)), ("P", Plan())), demand="H", cap=4, cost=1,
            applicants=(), grant=None, selected="T", complete=True, founder=None,
        )
        named[debtor] = {"tag_cash": d2[0].cash, "tag_capacity": capacity(d2[0]), "bank_cash": d2[2].cash}
    require(named["T"]["tag_cash"] == 2 and named["P"]["tag_cash"] == 3, "Named debtor sensitivity")

    return {
        "date1_grant_tie": {
            "abstain": {"cash": 2, "capacity": 2, "owner": 0},
            "win_floor": {"cash": 4, "capacity": 2, "owner": 0},
        },
        "dry_maturity": {
            "from_cash_2": {"cash": dry_from_2[1].cash, "capacity": capacity(dry_from_2[1])},
            "from_cash_4": {"cash": dry_from_4[1].cash, "capacity": capacity(dry_from_4[1])},
        },
        "contested_h_maturity": {
            "from_cash_2_win_floor": {"cash": h2_win_from_2[1].cash, "capacity": capacity(h2_win_from_2[1])},
            "from_cash_4_win_floor": {"cash": h2_win_from_4[1].cash, "capacity": capacity(h2_win_from_4[1])},
        },
        "uncontested_monopoly_control": {
            "from_cash_2_win_premium": {"cash": h2_monopoly_from_2[1].cash, "capacity": capacity(h2_monopoly_from_2[1])},
        },
        "named_debtor": named,
        "window_exit_lower_bounds": {
            "cap_4_five_dates": str(F(1, 2) ** 4),
            "cap_8_nine_dates": str(F(1, 2) ** 7),
        },
    }


def calculate():
    counts = Counter()
    resolver = CheckedResolver(counts)
    witnesses = worked_strategic_witnesses(resolver)

    arms = []
    arm_specs = (
        (4, 1, 0),
        (4, 1, 3),
        (4, 0, 3),
        (8, 1, 0),
        (8, 1, 3),
    )
    for cap, cost, weight_r in arm_specs:
        for compulsory_withdraw in (True, False):
            sub = TwoStageSubgame(
                resolver, cap=cap, cost=cost, weight_r=weight_r,
                horizon=2, compulsory_withdraw=compulsory_withdraw, r2_present=True,
            )
            summary = sub.summarize_all_openings()
            require(F(summary["min_interruption"]) == F(1, 2) and summary["zero_interruption_pairs"] == 0,
                    f"Uniform 1/2 interruption bound failed in registered arm: {summary}")
            arms.append(summary)

    controls = []
    # Control 1: Myopic 1-date horizon exhibits zero-interruption ties (min_interruption == 0)
    myopic = TwoStageSubgame(resolver, cap=4, cost=1, weight_r=0, horizon=1,
                             compulsory_withdraw=False, r2_present=False).summarize_all_openings()
    require(myopic["min_interruption"] == "0" and myopic["zero_interruption_pairs"] > 0,
            "Myopic 1-date control must exhibit zero-interruption grant ties")
    controls.append({"control": "myopic_one_date", **myopic})

    # Control 2: Uncontested date-2 continuation (no R2 entrant on H2/H3) exhibits zero-interruption ties on H1/H2, while H3 -> L stays at 1/2
    uncontested = TwoStageSubgame(resolver, cap=4, cost=1, weight_r=0, horizon=2,
                                  compulsory_withdraw=False, r2_present=False).summarize_all_openings()
    require(uncontested["by_phase"]["H1"]["min_interruption"] == "0" and
            uncontested["by_phase"]["H2"]["min_interruption"] == "0" and
            uncontested["by_phase"]["H3"]["min_interruption"] == "1/2",
            "Uncontested date-2 control must separate H1/H2 monopoly ties from H3->L maturity")
    controls.append({"control": "uncontested_date2", **uncontested})

    total = sum(counts.values())
    require(total <= LIMIT, "Registered transition budget exceeded")
    return {
        "arms": arms,
        "controls": controls,
        "witnesses": witnesses,
        "transitions": dict(counts),
        "total": total,
    }


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, help="Compare exact output against frozen JSON")
    opts = parser.parse_args()
    result = calculate()
    if opts.check:
        require(result == json.loads(opts.check.read_text(encoding="utf-8")),
                "Frozen strategic equipment-rival output differs")
    print("STRATEGIC_EQUIPMENT_RESULT " + json.dumps(result, sort_keys=True, separators=(",", ":")))
