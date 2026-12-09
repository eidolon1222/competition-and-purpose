"""LR01. Enumerate funded decisions and solve every subgame in both priority calendars."""
from itertools import product
from pathlib import Path
import argparse
import json

WORK = ("base","addon","decline")


def pay(accounts, payer, recipient, amount):
    if amount < 0 or accounts[payer] < amount:
        raise ValueError("unfunded payment")
    accounts[payer] -= amount
    accounts[recipient] += amount


def node(key, history):
    """Replay the chosen actions from opening cash; return a decision or a terminal ledger."""
    weight,cost,early,first = key
    names = ("A","B")
    other = 1-first
    accounts = dict(A=3,B=3,buyer=6,inputs=0)
    delayed = [0,0]
    addons = [0,0]
    issued = [None,None]
    upgrades = [0,0]
    eligible = [False,False]
    deadline = None
    next_action = iter(history)

    def work_options(role,base):
        cash = accounts[names[role]]
        return [act for act in WORK if act == "decline" or base+cost*(act=="addon") <= cash]

    def produce(role,act,base,hold):
        if act != "decline":
            pay(accounts,names[role],"inputs",base+cost*(act=="addon"))
            addons[role] += act == "addon"
            if hold:
                delayed[role] += 3
            else:
                pay(accounts,"buyer",names[role],3)

    def take(role, options):
        action = next(next_action, None)
        if action is not None and action not in options:
            raise ValueError("illegal plan")
        return action

    issued[0] = first
    options = work_options(first,2)
    act = take(first,options)
    if act is None:
        return first,options
    produce(first,act,2,not early)
    for role in range(2):
        eligible[role] = accounts[names[role]] >= 1
        if eligible[role]:
            pay(accounts,names[role],"inputs",1)
    deadline = [accounts[n] for n in names]
    for role in (other,first):
        options = ["retain"]
        if eligible[role] and accounts[names[role]] >= 1:
            options.append("upgrade")
        act = take(role,options)
        if act is None:
            return role,options
        if act == "upgrade":
            pay(accounts,names[role],"inputs",1)
            upgrades[role] = 1
    eligible = [ok and accounts[names[i]] >= 3-2*upgrades[i] for i,ok in enumerate(eligible)]
    qualified = [i for i in (other,first) if eligible[i]]
    if qualified:
        winner = max(qualified,key=lambda i:upgrades[i])
        issued[1] = winner
        base = 3-2*upgrades[winner]
        options = work_options(winner,base)
        act = take(winner,options)
        if act is None:
            return winner,options
        produce(winner,act,base,False)
    if next(next_action,None) is not None:
        raise ValueError("extra action")
    for i,amount in enumerate(delayed):
        pay(accounts,"buyer",names[i],amount)
    assert sum(accounts.values()) == 12 and min(accounts.values()) >= 0
    return dict(cash=[accounts[n] for n in names],addon=addons,eligible=eligible,
                upgrade=upgrades,deadline=deadline,awards=issued,buyer=accounts["buyer"],
                inputs=accounts["inputs"],path=list(history))


def solve(key, frozen_b=None):
    policy, log = {}, {}
    def back(history):
        item = node(key,history)
        if isinstance(item,dict):
            return item
        who,options = item
        leaves = [back(history+(a,)) for a in options]
        values = [o["cash"][who]+(key[0] if who == 0 else 0)*o["addon"][who] for o in leaves]
        choice = options.index(frozen_b[history]) if frozen_b is not None and who == 1 else values.index(max(values))
        policy[history] = options[choice]
        log[history] = [who,dict(zip(options,values)),options[choice]]
        return leaves[choice]
    return back(()),policy,log


def study():
    rows = []
    for key in product((0,3),(0,1),(False,True),(0,1)):
        leaf,policy,log = solve(key)
        material_key = (0,*key[1:])
        best,_,_ = solve(material_key,policy)
        assert best["cash"][0] >= leaf["cash"][0]
        rows.append(dict(setting=key,outcome=leaf,copy_bound_best_cash=best["cash"][0],
                         decisions=[(list(h),*record) for h,record in sorted(log.items())]))
    return rows


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check",type=Path)
    cli.add_argument("--output",type=Path)
    args = cli.parse_args()
    body = (json.dumps(study(),sort_keys=True,separators=(",",":"))+"\n").encode()
    if args.check and args.check.read_bytes() != body:
        raise ValueError("LR01 replay differs")
    if args.output:
        args.output.write_bytes(body)
    print("16 priority-specific paths checked")
