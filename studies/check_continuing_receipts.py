"""Finite accounting checks used by the regular-calendar entrant-receipt proof.

All paths are for one fixed operating identity. Rivals determine which admissible
awards occur. The exact proof supplies their strategic probability bound.
"""
from functools import lru_cache
from fractions import Fraction
from hashlib import sha256
import importlib.util
import itertools
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PHASES = "HHHL"
PIN = "666323895f5ab0df2aacb6d1fd79b9d91ae621a3a033144392fdfe6473cef9ee"
DEAD = None

def check(ok, label):
    if not ok:
        raise ValueError(label)

def capacity(state):
    if state is DEAD:
        return 0
    cash, life = state
    return min(2, cash) if life else int(cash>=3)

def settle(state, cap, buy, price, extra_cost, paid, withdraw=False):
    """Project the transaction onto the original seller's spendable account."""
    cash, life = state
    cash -= int(buy)
    life = 2 if buy else life
    if paid:
        inputs=(1 if life else 3)+extra_cost
        check(cash>=inputs and price in (3,4), "award before funding")
        cash += price-inputs
    if cash<1 or withdraw:
        return DEAD
    return min(cap,cash-1), max(0,life-1)

@lru_cache(maxsize=None)
def outcomes(state, demand, cap, cost):
    if state is DEAD:
        return ((DEAD,False,0,0),)
    cash, life=state
    physical={(DEAD,False,0,0)}  # voluntary retirement
    for buy in (False,True):
        if buy and (demand=="L" or cash<1 or life):
            continue
        balance=cash-int(buy)
        equipped=bool(life or buy)
        # Idle, a lost offer, and selected failure have the same own cash and kit.
        physical.add((settle(state,cap,buy,0,0,False),False,0,0))
        if demand=="L":
            continue
        for price,addon in itertools.product((3,4),(False,True)):
            spend=int(addon)*cost
            if (1 if equipped else 3)+spend<=balance:
                end=settle(state,cap,buy,price,spend,True)
                physical.add((end,True,int(price==4),spend))
    return tuple(physical)

def first_receipt(phase,cap,cost):
    # The value retained per account state is the maximum discounted capacity
    # earned on a path still waiting for its first paid sale.
    frontier={(3,0):Fraction(0)}
    first_dates=set()
    maximum=Fraction(0)
    examined=0
    for t in range(5):
        nxt={}
        for st,v in frontier.items():
            for end,paid,_,_ in outcomes(st,PHASES[(phase+t)%4],cap,cost):
                examined+=1
                if paid:
                    first_dates.add(t+1)
                    continue
                total=v+Fraction(3,4)**t*capacity(end)
                maximum=max(maximum,total)
                nxt[end]=max(nxt.get(end,Fraction(0)),total)
        frontier=nxt
    check(set(frontier)=={DEAD}, "receipt-free founder can remain open beyond its seed")
    check(all(t<=2 for t in first_dates) and maximum<=1,"first-receipt/value envelope")
    return first_dates,maximum,examined

def block_budget(cap,cost,opening):
    frontier={((opening,0),0,0,0)}
    examined=0
    survivors=[]
    for i,d in enumerate(PHASES):
        nxt=set()
        for state,mask,premiums,spend in frontier:
            for end,paid,p,q in outcomes(state,d,cap,cost):
                examined+=1
                if end is not DEAD:
                    nxt.add((end,mask|((1<<i) if paid else 0),premiums+p,spend+q))
        frontier=nxt
    for (cash,life),mask,premiums,spend in frontier:
        sales=mask.bit_count()
        adjacent=int(bool(mask & (mask>>1)))
        check(life==0,"kit carried past L")
        check(cash+spend+(3-sales)+(1-adjacent)<=opening+premiums,"CP128 budget")
        if sales<=1:
            check(cash+2<=opening,"two rival receipts did not consume two units")
            survivors.append(cash)
    return examined,len(frontier),max(survivors,default=None)

def verify_source_ledger():
    path=ROOT/"studies/archives/competition-purpose-cp127-continuing-tender-ledger.zip"
    check(sha256(path.read_bytes()).hexdigest()==PIN,"CP127 archive drift")
    with ZipFile(path) as archive, TemporaryDirectory() as tmp:
        module_path=Path(tmp)/"ledger127.py"
        module_path.write_bytes(archive.read("ledger127.py"))
        spec=importlib.util.spec_from_file_location("receipt_comparison_ledger127",module_path)
        module=importlib.util.module_from_spec(spec)
        sys.modules[spec.name]=module
        spec.loader.exec_module(module)
        config=json.loads(archive.read("registration.json"))
        fixed=json.loads(archive.read("fixtures.json"))["cases"]
        # The second-day first receipt is a counterexample to a one-date deadline.
        wait_then_sell={"name":"delay_one_date","days":[{"d":"H","join":True},
          {"d":"H","plans":{"f1":{"kit":True,"bid":3}}}]}
        tie_days=[{"d":"H","join":True,"plans":{"tag":{"kit":True,"bid":3},
                   "new":{"kit":True,"bid":3}},"tie":ticket} for ticket in (0,1)]
        extras=[wait_then_sell]
        for cap,cost,mirror in itertools.product((4,8),(0,1),(False,True)):
            for ticket,day in enumerate(tie_days):
                extras.append({"name":f"funded_tie_{cap}_{cost}_{mirror}_{ticket}","cap":cap,
                               "addon_cost":cost,"mirror":mirror,"days":[day]})
        readings=dates=0
        for case in fixed+extras:
            record=module.replay(config,case)
            tag=record["tag_id"]; pre={tag:(3,0)}
            for day,row in zip(case["days"],record["rows"],strict=True):
                dates+=1
                founder=row["founder"]
                pre[founder]=(3,0) if day.get("join",False) else DEAD
                normalized={ {"tag":tag,"new":founder}.get(n,n):p for n,p in day.get("plans",{}).items() }
                for n,st in list(pre.items()):
                    plan=normalized.get(n,{})
                    if st is not DEAD:
                        spend=record["addon_cost"]*bool(plan.get("addon"))
                        paid=row["completed"] and row["selected"]==n
                        end=settle(st,record["cap"],bool(plan.get("kit")),plan.get("bid",0),
                                   spend,paid,plan.get("withdraw",False))
                    else:
                        end=DEAD
                    snap=row["firms"][n]
                    expected=(snap["cash"],snap["kit"]) if snap["status"]=="active" else DEAD
                    check(end==expected and capacity(end)==snap["capacity"],f"native transition {case['name']} {n}")
                    pre[n]=end; readings+=1
            if case["name"]=="delay_one_date":
                check(record["rows"][1]["selected"]=="f1" and record["rows"][1]["completed"],"later first sale")
            if case["name"].startswith("funded_tie_"):
                row=record["rows"][0]
                check(row["contested"] and row["completed"] and len(row["ties"])==2,"fair floor control")
                check(sorted(row["firms"][n]["capacity"] for n in row["ties"])==[1,2],"deviation payoffs")
        return {"fixtures":len(fixed),"additional":len(extras),"dates":dates,"firm_snapshots":readings}

def verify():
    receipt={"caps":{},"native":verify_source_ledger()}
    examined=0
    for cap in (4,8):
        for cost in (0,1):
            for phase in range(4):
                first,_,n=first_receipt(phase,cap,cost); examined+=n
                if phase==0: check(first=={1,2},"H1 entrant can defer one H")
                if phase==2: check(first=={1},"H3 founder must earn its first sale today")
            for opening in range(cap+1):
                n,_,_=block_budget(cap,cost,opening); examined+=n
            states={(cap,0)}
            for _ in range(cap+1):
                states={end for st in states for end,_,_,_ in outcomes(st,"L",cap,cost)}
            check(states=={DEAD},"no-demand boundary")
        bidders=2*(cap+1)+2
        k=(cap+1)//2  # follows a settled L, hence at most cap-1 at the boundary
        bounds={}
        for founder_weight in (0,3):
            ceiling=Fraction(2+founder_weight,1-Fraction(3,4))
            r=1/(bidders*(ceiling-1))
            for n in range(1,bidders+1):
                guarantee=(2+(n-1)*Fraction(1))/n
                check(guarantee>=1+Fraction(1,bidders),"all fair-tie counts")
            check(cap-1-2*k<0,"forced exit after successive adverse blocks")
            bounds[str(founder_weight)]={"receipt_floor":str(r),"exit_floor":str(r**(2*k))}
        receipt["caps"][str(cap)]={"bidders_bound":bidders,"blocks_after_L":k,"bounds":bounds}
    check(examined<500000,"registered distinct-projection work budget")
    receipt["finite_transitions_examined"]=examined
    return receipt

if __name__=="__main__":
    print(json.dumps(verify(),sort_keys=True))
