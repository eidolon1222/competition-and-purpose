"""Named, dated cash settlement for a loan that buys a kit before bids."""
from dataclasses import dataclass
from functools import cache

from studies.funded_input_credit import Firm, Ledger, Plan, financed_capacity, inputs, legal_plans


@dataclass(frozen=True)
class Seller:
    cash: int
    kit: int = 0
    used: bool = False


@dataclass(frozen=True)
class EquipmentBank:
    cash: int
    debtor: str | None = None  # Any claim carried into an opening matures at its close.
    loss_to: str | None = None

    def check(self, enabled):
        if self.cash not in (0, 1) or self.cash + bool(self.debtor) + bool(self.loss_to) != int(enabled):
            raise ValueError("The original equipment unit is neither duplicated nor replenished")


@dataclass
class Outcome:
    firms: dict
    bank: EquipmentBank
    owner: dict
    exits: dict
    unpaid: dict
    sold: str | None
    addon: bool
    input_draw: int
    posts: tuple
    balances: dict


def allocations(firms, applicants, bank, demand):
    applicants = tuple(applicants)
    if len(set(applicants)) != len(applicants):
        raise ValueError("One application per named firm")
    for name in applicants:
        firm = firms[name]
        if demand != "H" or firm.used or firm.kit:
            raise ValueError("Ineligible application")
    return tuple(sorted(applicants)) if applicants and bank.cash else (None,)


@cache
def menu(firm, grant, demand, cost):
    at_bid = Firm(firm.cash, int(grant) or firm.kit)
    return tuple(legal_plans(at_bid, demand, True, cost))


def winners(plans):
    offers = {name: plan.bid for name, plan in plans.items() if plan.bid is not None}
    if not offers:
        return (None,)
    floor = min(offers.values())
    return tuple(sorted(name for name, price in offers.items() if price == floor))


def settle(firms, bank, plans, *, demand, cap, cost, enabled, applicants=(),
           grant=None, selected=None, complete=True, founder=None):
    """One resolution of the two public lotteries. Founder is (name, admitted)."""
    if cap not in (4, 8) or cost not in (0, 1) or demand not in ("H", "L") or set(firms) != set(plans):
        raise ValueError("Invalid market")
    bank.check(enabled)
    if bank.debtor is not None and (bank.debtor not in firms or not firms[bank.debtor].used):
        raise ValueError("Unattached carried claim")
    if (applicants and not enabled) or grant not in allocations(firms, applicants, bank, demand):
        raise ValueError("Invalid equipment ticket")
    if selected not in winners(plans):
        raise ValueError("Invalid tender ticket")
    initial = {"equipment bank": bank.cash, "input bank": 3, "buyer": 4, "household": 5}
    for name, firm in firms.items():
        if not 0 <= firm.cash <= cap or firm.kit not in (0, 1):
            raise ValueError("Invalid opening seller")
        if plans[name] not in menu(firm, name == grant, demand, cost):
            raise ValueError("Infeasible bid or purchase")
        initial["firm/" + name] = firm.cash
    if founder:
        born, admitted = founder
        if admitted != (born in firms) or (admitted and firms[born] != Seller(3)):
            raise ValueError("A new founder has one seed of three")
        initial["owner/" + born] = 3
        if admitted:
            initial["firm/" + born] = 0
    ledger = Ledger(initial)
    pay = ledger.pay
    bal = ledger.accounts
    if founder and founder[1]:
        pay("admission", "owner/" + born, "firm/" + born, 3)
    if demand == "H":
        pay("order fee", "household", "clerk", 1)
        pay("verification", "clerk", "verification provider", 1)
    debtor, loss = bank.debtor, bank.loss_to
    if grant is not None:
        pay("pre-award equipment for " + grant, "equipment bank", "kit vendor", 1)
        debtor = grant
    for name, plan in plans.items():
        wallet = "firm/" + name
        if plan.buy:
            pay("self-funded kit", wallet, "kit vendor", 1)
        if plan.reserve:
            pay("input reservation", wallet, "fee account", 1)
    draw = 0
    sold = selected if complete else None
    if selected is not None:
        price = plans[selected].bid
        wallet = "firm/" + selected
        pay("award", "buyer", "escrow", price)
        if complete:
            at_bid = Firm(firms[selected].cash, int(grant == selected) or firms[selected].kit)
            required = inputs(at_bid, plans[selected], cost)
            draw = max(0, required - bal[wallet])
            if draw > 3 * plans[selected].reserve:
                raise ValueError("Unfunded inputs")
            pay("direct input loan", "input bank", "input provider", draw)
            pay("own input", wallet, "input provider", required - draw)
            pay("verified demand", "household", "buyer", 4)
            pay("earned receipt", "escrow", wallet, price)
            pay("repay input principal", wallet, "input bank", draw)
            pay("buyer distribution", "buyer", "buyer owner", 4 - price)
        else:
            pay("failed delivery refund", "escrow", "buyer", price)
    bad_debt = None
    if debtor is not None:
        wallet = "firm/" + debtor
        if debtor == bank.debtor or plans[debtor].withdraw or bal[wallet] == 0:
            recovered = min(1, bal[wallet])
            pay("equipment principal", wallet, "equipment bank", recovered)
            if not recovered:
                bad_debt = loss = debtor
            debtor = None
    closing, exits, unpaid, payouts = {}, {}, {}, {}
    for name, firm in firms.items():
        wallet = "firm/" + name
        charged = min(1, bal[wallet])
        pay("upkeep", wallet, "upkeep provider", charged)
        unpaid[name] = 1 - charged
        if name == bad_debt or not charged or plans[name].withdraw:
            exits[name] = ("equipment default" if name == bad_debt else
                           "upkeep default" if not charged else "withdrawal")
            payouts[name] = bal[wallet]
        else:
            payouts[name] = max(0, bal[wallet] - cap)
            closing[name] = Seller(bal[wallet] - payouts[name], int(name == grant or plans[name].buy),
                                   firm.used or name == grant)
        pay("owner payout", wallet, "owner/" + name, payouts[name])
    pay("input fee distribution", "fee account", "input capital owner", bal["fee account"])
    after = EquipmentBank(bal["equipment bank"], debtor, loss)
    after.check(enabled)
    if sum(bal.values()) != ledger.initial_total or bal["input bank"] != 3 or bal["buyer"] != 4:
        raise AssertionError("Cash conservation or settlement failed")
    if any(bal[name] for name in ("escrow", "fee account", "clerk")):
        raise AssertionError("Clearing funds remained at close")
    if founder and not founder[1]:
        payouts[born] = 3
    return Outcome(closing, after, payouts, exits, unpaid, sold,
                   bool(sold and plans[sold].addon), draw, tuple(ledger.postings), dict(bal))


def capacity(firm):
    return financed_capacity(Firm(firm.cash, firm.kit)) if firm else 0
