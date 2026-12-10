"""Dated cash ledger for the registered single-order input-credit experiment."""
from collections import defaultdict
from dataclasses import dataclass
from itertools import product

RESERVE = 3
FEE = 1
PRICES = (3, 4)
CALENDAR = "HHHL"


@dataclass(frozen=True)
class Firm:
    cash: int
    kit: int = 0


@dataclass(frozen=True)
class Plan:
    buy: bool = False
    reserve: bool = False
    bid: int | None = None
    addon: bool = False
    withdraw: bool = False


@dataclass(frozen=True)
class Posting:
    event: str
    payer: str
    payee: str
    amount: int


@dataclass
class Settlement:
    firms: dict[str, Firm | None]
    selected: str | None
    sale: bool
    draw: int
    reservation_face_total: int
    maximum_payable_principal: int
    paid_fees: int
    unpaid_upkeep: dict[str, int]
    balances: dict[str, int]
    postings: list[Posting]


class Ledger:
    def __init__(self, balances):
        self.accounts = defaultdict(int, balances)
        self.initial_total = sum(balances.values())
        self.postings = []

    def pay(self, event, payer, payee, amount):
        if amount < 0 or self.accounts[payer] < amount:
            raise ValueError(f"Unfunded {event}: {payer}, {amount}")
        if amount:
            self.accounts[payer] -= amount
            self.accounts[payee] += amount
            self.postings.append(Posting(event, payer, payee, amount))


def financed_capacity(firm):
    if firm is None:
        return 0
    return min(firm.cash, 2) if firm.kit else int(firm.cash >= 3)


def inputs(firm, plan, extra_cost):
    return (1 if firm.kit or plan.buy else 3) + extra_cost * plan.addon


def legal_plans(firm, demand, credit, extra_cost):
    """Eligible bids are decided before any winner or completion is known."""
    yield Plan(withdraw=True)
    for buy, reserve in product((False, True), repeat=2):
        if buy and (demand == "L" or firm.kit):
            continue
        if reserve and (demand == "L" or not credit):
            continue
        liquid = firm.cash - int(buy) - FEE * reserve
        if liquid < 0:
            continue
        yield Plan(buy=buy, reserve=reserve)
        if reserve and not buy:
            yield Plan(reserve=True, withdraw=True)
        if demand == "H":
            for bid, addon in product(PRICES, (False, True)):
                plan = Plan(buy, reserve, bid, addon)
                if inputs(firm, plan, extra_cost) <= liquid + RESERVE * reserve:
                    yield plan


def clear_tender(firms, plans, *, demand, cap, extra_cost, credit, ticket=0,
                 complete=True, founders=None):
    """Resolve one CP126 tender. List order determines only the fair ticket labels."""
    founders = {} if founders is None else founders
    if len(founders) > 1 or set(founders).intersection(firms):
        raise ValueError("One distinct founder invitation is available per date")
    firms = dict(firms)
    for name, admitted in founders.items():
        if admitted:
            firms[name] = Firm(3)
    if set(plans) != set(firms) or demand not in ("H", "L") or cap not in (4, 8):
        raise ValueError("Invalid market state")
    if extra_cost not in (0, 1):
        raise ValueError("Invalid add-on cost")
    accounts = {"bank": RESERVE if credit else 0, "buyer": 4, "household": 5}
    for name, firm in firms.items():
        if not (0 <= firm.cash <= cap and firm.kit in (0, 1)):
            raise ValueError(f"Invalid opening state for {name}")
        accounts["firm/" + name] = 0 if name in founders else firm.cash
    for name in founders:
        accounts["owner/" + name] = 3
    ledger = Ledger(accounts)
    for name, admitted in founders.items():
        if admitted:
            ledger.pay("founder capital", "owner/" + name, "firm/" + name, 3)
    if demand == "H":
        ledger.pay("order fee", "household", "clerk", 1)
        ledger.pay("verification", "clerk", "verification provider", 1)

    funded = {}
    shortfalls = {}
    for name, firm in firms.items():
        plan = plans[name]
        if plan not in legal_plans(firm, demand, credit, extra_cost):
            raise ValueError(f"Unfunded or inadmissible plan for {name}")
        seller = "firm/" + name
        if plan.buy:
            ledger.pay("kit purchase", seller, "equipment provider", 1)
        if plan.reserve:
            ledger.pay("reservation fee", seller, "fee account", FEE)
        if plan.bid is not None:
            funded[name] = plan.bid
            shortfalls[name] = max(0, inputs(firm, plan, extra_cost) - ledger.accounts[seller])

    selected = None
    maximum_payable = 0
    if funded:
        lowest = min(funded.values())
        tied = [name for name, price in funded.items() if price == lowest]
        if not 0 <= ticket < len(tied):
            raise ValueError("Ticket outside tied bids")
        maximum_payable = max(shortfalls[name] for name in tied)
        selected = tied[ticket]
    elif ticket != 0:
        raise ValueError("Ticket without any eligible bid")

    sale = selected is not None and complete
    draw = 0
    if selected is not None:
        seller = "firm/" + selected
        plan = plans[selected]
        price = plan.bid
        ledger.pay("escrow award", "buyer", "escrow", price)
        if sale:
            cost = inputs(firms[selected], plan, extra_cost)
            draw = max(0, cost - ledger.accounts[seller])
            if draw > RESERVE * plan.reserve:
                raise ValueError("Award exceeds the reserved principal")
            ledger.pay("input draw", "bank", "input provider", draw)
            ledger.pay("own input payment", seller, "input provider", cost - draw)
            ledger.pay("verified demand", "household", "buyer", 4)
            ledger.pay("seller receipt", "escrow", seller, price)
            ledger.pay("principal repayment", seller, "bank", draw)
            ledger.pay("buyer distribution", "buyer", "buyer owner", 4 - price)
        else:
            ledger.pay("escrow refund", "escrow", "buyer", price)

    closing = {}
    unpaid = {}
    for name, firm in firms.items():
        seller = "firm/" + name
        charge = min(1, ledger.accounts[seller])
        unpaid[name] = 1 - charge
        ledger.pay("upkeep", seller, "upkeep provider", charge)
        if plans[name].withdraw or not charge:
            ledger.pay("exit payout", seller, "owner/" + name, ledger.accounts[seller])
            closing[name] = None
        else:
            excess = max(0, ledger.accounts[seller] - cap)
            ledger.pay("owner sweep", seller, "owner/" + name, excess)
            life = 2 if plans[name].buy else firm.kit
            closing[name] = Firm(ledger.accounts[seller], max(0, life - 1))

    paid_fees = ledger.accounts["fee account"]
    ledger.pay("capital owner fee", "fee account", "capital owner", paid_fees)
    if ledger.accounts["bank"] != accounts["bank"] or ledger.accounts["buyer"] != 4:
        raise ValueError("Lender principal or buyer float failed to settle")
    if ledger.accounts["escrow"] or ledger.accounts["clerk"] or ledger.accounts["fee account"]:
        raise ValueError("Clearing account did not close")
    if sum(ledger.accounts.values()) != ledger.initial_total:
        raise ValueError("Account totals failed to reconcile")
    face_total = RESERVE * sum(p.reserve for p in plans.values())
    if maximum_payable > accounts["bank"] or draw > maximum_payable:
        raise ValueError("Conditional commitments exceed the lender's cash")
    return Settlement(closing, selected, sale, draw, face_total, maximum_payable,
                      paid_fees, unpaid, dict(ledger.accounts), ledger.postings)
