"""Reconstruct the CP123 cash/paid-service readout independently from pinned ZIPs."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from struct import iter_unpack
from zipfile import ZipFile

from oracle_rational import (ONE, ZERO, SQUARE, affine, aggregate_ranges,
                             at, qualification, scalar_ranges, status)


LOCK_HASH = "c672ae2cd4c63d6e0f920f5ceffd411df346d44b872b5c8cf4cbb79b0584922a"
TAPES = tuple(product(range(2), repeat=3))
ROLE_WEIGHTS = ((0,0), (1,0), (3,0), (0,1), (0,3))
FLIP_ROLE = (0,3,4,1,2)
PROFILES = ((0,0), (1,0), (0,1), (1,1))
WINDOW = [tuple(range(8)),tuple(range(4)),tuple(range(4,8))]
WINDOW += [tuple(range(i,i+2)) for i in range(0,8,2)]
WINDOW += [(i,) for i in range(8)]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def json_wire(value):
    return (json.dumps(value, separators=(",", ":"), sort_keys=True, default=str) + "\n").encode("ascii")


def digest(b):
    return sha256(b).hexdigest()


def read_sources(repo, design_path):
    candidates = [design_path] if design_path else [
        repo / "docs/delivery-finance-joint-paid-purpose-design.json",
        Path(__file__).with_name("DESIGN.json"), Path(__file__).with_name("CP123.json")]
    lock_file = next((p for p in candidates if p.is_file()), None)
    require(lock_file is not None, "pass the registered CP123 lock with --design")
    raw = lock_file.read_bytes()
    require(digest(raw) == LOCK_HASH, "CP123 design hash")
    lock = json.loads(raw)
    members = {}
    for level in ("cp118", "cp119", "cp120", "cp122"):
        pin = lock["parent"][level]
        name = Path(pin["path"]).name
        location = next((p for p in (repo/pin["path"], repo/"archives"/name, repo/name)
                         if p.is_file()), None)
        require(location is not None, f"missing {name}")
        data = location.read_bytes()
        require(len(data) == pin["bytes"] and digest(data) == pin["sha256"], name)
        with ZipFile(location) as z:
            for fn, rec in pin["members"].items():
                b = z.read(fn)
                require(len(b) == rec["bytes"] and digest(b) == rec["sha256"], fn)
                members[level,fn] = b
    require(digest(members["cp122","DESIGN.json"]) == lock["parent"]["cp121_design"]["sha256"],
            "CP121 registered input")
    return lock, members


def rows(b, key):
    data = {}
    for line in b.splitlines():
        r = json.loads(line)
        k = tuple(key(r))
        require(k not in data, f"duplicate row {k}")
        data[k] = r
    return data


def winner(h, ticket):
    return (0, 1, 2, ticket+1)[h]


def physical(raw):
    """Decode packet IDs from the complete CP118 ordering and check cash balances."""
    ks = [(book,fee,entry,profile,z,ticket,act)
          for book,fee,entry,profile,z,ticket in product(
              (2,3),(0,2,4),(2,6,9,12),range(4),range(2),range(2))
          for act in ((1,2,3) if profile else (0,))]
    held = {}
    for number,(key,r) in enumerate(zip(ks,iter_unpack("<15B",raw),strict=True)):
        book,fee,entry,h,z,t,act = key
        who = winner(h,t)
        paid = r[2] == 2
        bits = PROFILES[h]
        cost = (0,0,8,12)[act]
        draw = max(cost-4*book,0)
        feasible = not draw or z == 1
        state = 0 if not who else 1 if act == 1 else 2 if feasible else 3
        require(r[:3] == (who,act,state), "work/settlement/award differs")
        require(r[7:9] == tuple(entry*b for b in bits), "losing and winning filing fees")
        require(r[5:7] == tuple(12-v for v in r[7:9]), "reserve wallets")
        expected = [4*book,4*book]
        if paid:
            # The lender's advance and principal repayment cancel in terminal wealth.
            expected[who-1] += 16-cost-(fee if draw else 0)
        require(r[3:5] == tuple(expected), "terminal work wallets")
        require(r[9:12] == (cost*paid,draw*paid,fee*bool(draw and paid)), "operating costs")
        repayment=draw+(fee if draw else 0)
        escrow=(16-repayment,repayment,0) if paid else (0,0,16)
        require(r[12:15]==escrow, "seller receipt, lender repayment and buyer refund")
        held[key] = number,r
    require(len(held)==960,"CP118 packet cardinality")
    return held


def signal_table(raw):
    masses = {}
    for q,p,z,s,t,m,visible_z,visible_s,missing in iter_unpack("<9B",raw):
        require((z,s,255)==(visible_z,visible_s,missing), "cue visibility")
        require(m==(q if z else 2-q)*(p if s else 2-p), "conditional tape mass")
        sub = masses.setdefault((q,p),{})
        require((z,s,t) not in sub, "duplicate signal row")
        sub[z,s,t]=m
    require(len(masses)==6 and all(set(sub)==set(TAPES) and sum(sub.values())==8
                                 for sub in masses.values()), "CP118 signal cardinality")
    return masses


def projection_fields(h,r):
    """The CP119 order, retaining the original quarter-unit cash and transfer columns."""
    who,act,state = r[:3]
    return (*PROFILES[h],int(who==1),int(who==2),int(who==1 and state==2),
            int(who==2 and state==2),int(state==1),int(state==3),
            r[3]+r[5],r[4]+r[6],int((who,act,state)==(1,3,2)),
            int((who,act,state)==(2,3,2)),r[7],r[8],
            r[8] if who==1 else r[7] if who==2 else 0,
            r[10],r[11],r[12],r[13],r[14],r[9])


def outcomes(r, designated):
    a,b = r[3]+r[5],r[4]+r[6]
    paid = (int(r[:3]==(1,3,2)),int(r[:3]==(2,3,2)))
    if designated is None:
        return (None,0,None,None,a,b,*paid,None,None)
    delta = (a-b) if designated==0 else (b-a)
    q=paid[designated]
    return F(delta,4),q,int(delta>=0),int(q and delta>=0),a,b,*paid,int(delta>0),int(delta==0)


def best_at(p, d):
    # Compare directly with both endpoint deviations.
    return p*d >= 0 and (p-1)*d >= 0


def equilibrium(gap,pair):
    a,b=pair
    da,db=gap
    return (0<=a<=1 and 0<=b<=1 and
            best_at(a,da[0]+b*(da[1]-da[0])) and best_at(b,db[0]+a*(db[1]-db[0])))


def coin(a,b):
    return (1-a)*(1-b),a*(1-b),(1-a)*b,a*b


def active_stratum(p):
    return 0 if p==0 else 2 if p==1 else 1


def breakpoints(gap, intervals):
    points = {ZERO,ONE}
    if gap[0]!=gap[1]:
        r = gap[0]/(gap[0]-gap[1])
        if 0<r<1:
            points.add(r)
    for lo,hi,flags in intervals:
        require(0<=lo<=hi<=1 and flags in (0,1,2,3) and (lo!=hi or flags==3),
                "invalid held interval")
        points.update((lo,hi))
    knots=sorted(points)
    return sorted(points|{(lo+hi)/2 for lo,hi in zip(knots,knots[1:])})


def inside(interval,p):
    lo,hi,flags=interval
    return (lo < p or lo == p and bool(flags&1)) and (p<hi or p==hi and bool(flags&2))


def geometry(gap, descriptors):
    cells = []
    for i,j,ra,rb in descriptors:
        a=(F(ra[0]),F(ra[1]),ra[2])
        b=(F(rb[0]),F(rb[1]),rb[2])
        require(int(a[0]!=a[1])+int(b[0]!=b[1])<=1,"two free coordinates in held cell")
        cells.append((i,j,a,b))
    # Cut at every true root and every reported boundary. The Nash sign and
    # membership predicate are constant inside each elementary open interval.
    pa=breakpoints(gap[1],[a for _,_,a,_ in cells])
    pb=breakpoints(gap[0],[b for _,_,_,b in cells])
    for a,b in product(pa,pb):
        held = sum(i==active_stratum(a) and j==active_stratum(b) and inside(aa,a) and inside(bb,b)
                   for i,j,aa,bb in cells)
        require(held==int(equilibrium(gap,(a,b))),"held strata differ from Nash inequalities")
    for _,_,a,b in cells:
        require(all(equilibrium(gap,p) for p in product(a[:2],b[:2])),
                "closure violates original Nash inequalities")
    return cells


def as_wire(ranges):
    return [[[str(a),str(b)] for a,b in column] for column in ranges]


def scalar(cells):
    projected=[]
    for _,_,aa,bb in cells:
        at_corner=[]
        for a,b in product(aa[:2],bb[:2]):
            n,x,y,t=coin(a,b)
            at_corner.append((a+b,n,x+y,t,n))
        projected.append([(min(col),max(col)) for col in zip(*at_corner)])
    return scalar_ranges(projected)


class PhysicalRow:
    def __init__(self,key,row,prior119,prior120,ledger,signal):
        self.key=key
        _,k,q,p,fee,entry,wi,arm=key
        self.weights=ROLE_WEIGHTS[wi]
        self.role=next((i for i,w in enumerate(self.weights) if w),None)
        self.mass=tuple(signal[q,p][tape] for tape in TAPES)
        self.labels=tuple((t[arm] if arm<2 else 0) if m else None
                          for t,m in zip(TAPES,self.mass))
        require(list(self.mass)==row["tape_mass"] and list(self.labels)==row["tape_cue"],
                "CP122 tape or cue differs")
        self.active=sorted(set(self.labels)-{None})
        require(self.active==[s["label"] for s in row["cues"]],"active cues")
        self.tables=[]
        self.selections={}
        for n,((z,s,t),label) in enumerate(zip(TAPES,self.labels)):
            if label is None:
                self.tables.append(None)
                continue
            table=[]
            for h,(a,b) in enumerate(PROFILES):
                who=winner(h,t)
                if not who:
                    act=0
                else:
                    scored=[]
                    for proposal in (1,2,3):
                        _,r=ledger[k,fee,entry,h,z,t,proposal]
                        if r[2]==3:
                            continue
                        cash=r[2+who]+r[4+who]
                        extra=int(r[:3]==(who,3,2))
                        scored.append((cash+4*self.weights[who-1]*extra,cash,-proposal))
                    v=max(item[0] for item in scored)
                    maxes=sum(1<<(-neg) for value,_,neg in scored if value==v)
                    act=-max(scored)[2]
                    idx=(who-1)*4+2*z+s
                    require(maxes==prior119[8][idx]==prior120[8][0][idx]
                            and (1<<act)==prior120[8][1][idx] and bool(maxes&(1<<act)),
                            "maximum-cash or objective-maximizer membership")
                    require(row["work"][idx]==act,"CP122 hidden-information continuation")
                    require(self.selections.setdefault(idx,act)==act,"work sees a hidden filing/ticket")
                packet_id,r=ledger[k,fee,entry,h,z,t,act]
                table.append((packet_id,r))
            self.tables.append(table)
        require(all(work is None for i,work in enumerate(row["work"]) if i not in self.selections),
                "unexpected active work information set")
        self.gaps={}
        self.cells={}
        ranges=[]
        for stored in row["cues"]:
            label=stored["label"]
            tapes=[n for n,l in enumerate(self.labels) if l==label]
            weight=sum(self.mass[n] for n in tapes)
            require(weight==stored["mass"] and weight>0,"cue mass")
            matrix=[]
            for i in range(2):
                elements=[]
                for h in range(4):
                    total=0
                    for n in tapes:
                        _,r=self.tables[n][h]
                        cash=r[3+i]+r[5+i]
                        actual=int(r[:3]==(i+1,3,2))
                        total+=self.mass[n]*(cash+4*self.weights[i]*actual)
                    elements.append(F(total,4*weight))
                matrix.append(elements)
            require([[str(v) for v in m] for m in matrix]==stored["matrix"],"literal payoff matrix")
            a,b=matrix
            gap=((a[1]-a[0], a[3]-a[2]),(b[2]-b[0],b[3]-b[1]))
            require([[str(v) for v in g] for g in gap]==stored["gap"],"filing gains")
            cells=geometry(gap,stored["cells"])
            projection=scalar(cells)
            require(as_wire(projection)==stored["scalar"],"cue scalar support")
            self.gaps[label]=gap
            self.cells[label]=cells
            ranges.append((F(weight,8),projection))
        require(as_wire(aggregate_ranges(ranges))==row["scalar"],"unconditional scalar support")
        self.pure_policies=[]
        checked_pure=[]
        for ma,mb in product(range(1<<len(self.active)),repeat=2):
            policy=tuple((F(ma>>j&1),F(mb>>j&1)) for j in range(len(self.active)))
            if not self.supported(policy):
                continue
            is_strict=all(self.gaps[label][0][int(b)]!=0 and self.gaps[label][1][int(a)]!=0
                          for label,(a,b) in zip(self.active,policy))
            checked_pure.append([ma,mb,is_strict])
            self.pure_policies.append(policy)
        require(checked_pure==row["pure"],"CP122 pure policies and strict flags")
        require([v[:2] for v in prior119[-1]]==[v[:2] for v in checked_pure],
                "CP119 pure filing masks")
        require([v[:2] for v in prior120[-1]]==[v[:2] for v in checked_pure],
                "CP120 pure filing masks")
        for held_pair,(_,_,is_strict),policy in zip(prior120[-1],checked_pure,self.pure_policies,strict=True):
            require(is_strict==all(min(m[2:])>0 for m in held_pair[4]), "CP120 strict flag")
            self.verify_pure_receipt(policy,held_pair[5][1])
        self.pure_count=len(checked_pure)
        self.strict_count=sum(r[2] for r in checked_pure)
        self.evals={}

    def supported(self, policy):
        return (len(policy)==len(self.active) and all(equilibrium(self.gaps[l],p)
                for l,p in zip(self.active,policy)))

    def verify_pure_receipt(self, policy, expected):
        path=[]
        mapping=dict(zip(self.active,policy))
        for n,label in enumerate(self.labels):
            if label is None:
                path.append(None)
                continue
            a,b=mapping[label]
            h=int(a+2*b)
            path.append(projection_fields(h,self.tables[n][h][1]))
        data=[]
        paid_mask=parity_mask=0
        for w,indices in enumerate(WINDOW):
            active=[n for n in indices if self.mass[n]]
            denom=sum(self.mass[n] for n in active)
            if denom==0:
                data.append(None)
                continue
            total=[sum(self.mass[n]*path[n][j] for n in active) for j in range(21)]
            data.append([denom,*total])
            if self.role is not None and total[10+self.role]>0:
                paid_mask |= 1<<w
                if total[8+self.role]>=total[9-self.role]:
                    parity_mask |= 1<<w
        require([1,paid_mask,parity_mask,digest(json_wire([data]))]==expected,
                "CP120 15-window maximum-cash receipt")

    def metrics(self,policy,with_trace=False):
        require(self.supported(policy),"proposed witness outside original equilibrium")
        if not with_trace and policy in self.evals:
            return self.evals[policy]
        probs={l:coin(*p) for l,p in zip(self.active,policy)}
        by_tape=[]
        trace=[]
        for n,label in enumerate(self.labels):
            vector=[ZERO]*14
            if label is not None:
                for h,f in enumerate(probs[label]):
                    if not f:
                        continue
                    addr,r=self.tables[n][h]
                    cols=(*outcomes(r,self.role),sum(PROFILES[h]),int(r[0]==1),int(r[0]==2),int(r[0]==0))
                    for j,v in enumerate(cols):
                        if v is not None:
                            vector[j]+=f*v
                    if with_trace:
                        trace.append([n,label,h,addr,str(F(self.mass[n],8)*f),*r[:3]])
            by_tape.append(vector)
        values=[]
        for indices in WINDOW:
            den=sum(self.mass[n] for n in indices)
            combined=None
            if den:
                combined=[sum(v*self.mass[n] for n,v in zip(indices,col))/den
                          for col in zip(*(by_tape[n] for n in indices))]
                if self.role is None:
                    for j in (0,2,3,8,9):
                        combined[j]=None
                # Cash is exported in currency units, not wallet quarters.
                for j in (4,5):
                    combined[j]/=4
                if self.role is not None:
                    d,q,r,joint,ca,cb,pa,pb,strict,tie=combined[:10]
                    require(d==(ca-cb if self.role==0 else cb-ca) and
                            q==(pa,pb)[self.role] and r==strict+tie and
                            max(ZERO,q+r-1)<=joint<=min(q,r),
                            "terminal readouts violate cash or event identities")
                else:
                    require(combined[1]==0,"cash-only designated paid mass")
                require(sum(combined[11:14])==1,"one-slot award conservation")
            values.append(combined)
        active_z=[(j,sum(self.mass[n] for n in WINDOW[j])) for j in (1,2)
                  if values[j] is not None]
        for column,total in enumerate(values[0]):
            if total is not None:
                require(sum(m*values[j][column] for j,m in active_z)==8*total,
                        "credit partition does not reconstruct the unconditional readout")
        self.evals[policy]=values
        if with_trace:
            require(sum(F(t[4]) for t in trace)==1,"terminal trace lost mass")
            return values,trace
        return values


def target_windows(row):
    credit=[1+i for i in range(2) if sum(row.mass[4*i:4*i+4])]
    targets={"all":[0],"credit":credit,"joint":[0,*credit]}
    for j in credit:
        targets["z"+str(j-1)]=[j]
    return targets


def lift(word, parameters):
    policy=[]
    for (_,_,a,b),t in zip(word,parameters):
        policy.append((a[0]+t*(a[1]-a[0]),b[0]+t*(b[1]-b[0])))
    return tuple(policy)


def passes(metrics, ids):
    return all(metrics[j][0]>=0 and metrics[j][1]>0 for j in ids)


def classify(row):
    targets=target_windows(row)
    if row.role is None:
        return {k:None for k in ("all","credit","joint","z0","z1")},{},{},{}
    plus,minus={},{}
    marginal={name:dict(positive_D=False,zero_D=False,negative_D=False,positive_Q=False)
              for name in targets if len(targets[name])==1 and name not in ("credit","joint")}
    for word in product(*(row.cells[k] for k in row.active)):
        vertices=[row.metrics(lift(word,p)) for p in (SQUARE[0],SQUARE[1],SQUARE[3],SQUARE[2])]
        for j in range(len(WINDOW)):
            if vertices[0][j] is not None:
                # The two policy coordinates apply to distinct positive-mass cues.
                for k in range(len(vertices[0][j])):
                    require(vertices[0][j][k]+vertices[3][j][k]==vertices[1][j][k]+vertices[2][j][k],
                            "non-affine diagnostic or target readout")
        for name,flags in marginal.items():
            j=targets[name][0]
            low,high=min(v[j][0] for v in vertices),max(v[j][0] for v in vertices)
            flags["positive_D"] |= high>0
            flags["negative_D"] |= low<0
            flags["zero_D"] |= low<=0<=high
            flags["positive_Q"] |= any(v[j][1]>0 for v in vertices)
        for name,ids in targets.items():
            ds=[affine([x[j][0] for x in vertices[:3]]) for j in ids]
            qs=[affine([x[j][1] for x in vertices[:3]]) for j in ids]
            opt,point,counter=qualification(ds,qs)
            if opt is not None and opt>0 and name not in plus:
                p=lift(word,point)
                values,trace=row.metrics(p,with_trace=True)
                require(passes(values,ids) and opt==min(values[j][1] for j in ids),"positive witness")
                plus[name]=p
            if counter is not None and name not in minus:
                p=lift(word,counter)
                values,trace=row.metrics(p,with_trace=True)
                require(not passes(values,ids),"negative witness")
                minus[name]=p
    labels={name:status(name in plus,name in minus) for name in targets}
    require(labels["credit"]==labels["joint"],"credit partition equivalence")
    if len(targets["credit"])==1:
        require(labels["credit"]==labels["all"],"degenerate credit interval equivalence")
    pure={}
    for name,ids in targets.items():
        answer=[passes(row.metrics(p),ids) for p in row.pure_policies]
        pure[name]=status(any(answer),not all(answer))
        require(not any(answer) or name in plus,"pure qualification disappeared")
    for name in ("z0","z1"):
        labels.setdefault(name,None)
        pure.setdefault(name,None)
    certs={name:{"yes":plus.get(name),"no":minus.get(name)} for name in targets}
    for name,flags in marginal.items():
        flags["separate_but_not_joint"] = ((flags["positive_D"] or flags["zero_D"])
                                            and flags["positive_Q"] and labels[name]=="none")
    return labels,pure,certs,marginal


def controls(lock):
    by_name={r["id"]:r for r in lock["controls"]}
    def summarize(paths,masses):
        d=q=r=j=0
        for path,m in zip(paths,masses,strict=True):
            delta=F(path["cash_p"])-F(path["cash_c"])
            paid=path["paid"]
            d+=m*delta
            q+=m*paid
            r+=m*(delta>=0)
            j+=m*(delta>=0)*paid
        return dict(zip(("D","Q","R","J"), map(str,(d,q,r,j))))
    sample=by_name["same_policy_expected_not_pathwise"]
    mass=list(map(F,sample["mass"]))
    require(all(x>0 for x in mass) and sum(mass)==1,"synthetic event masses")
    expected=summarize(sample["paths"],mass)
    require(all(sample["want"][k]==v for k,v in expected.items()),"expected/pathwise control")
    individually=[F(p["cash_p"])>=F(p["cash_c"]) and bool(p["paid"]) for p in sample["paths"]]
    require((F(expected["D"])>=0 and F(expected["Q"])>0)==sample["want"]["all_qualifies"]
            and all(individually)==sample["want"]["each_z_shared_qualifies"] and F(expected["J"])==0,
            "expected cash tie without pathwise jointly paid service")
    constants=lambda x:(F(x),ZERO,ZERO)
    disjoint=by_name["marginals_and_global_hull_fail"]
    pairs=[tuple(map(F,p)) for p in disjoint["support"]]
    qualify=lambda ds,qs: (lambda m: m is not None and m>0)(
        qualification([constants(d) for d in ds],[constants(q) for q in qs])[0])
    require(any(d>=0 for d,_ in pairs) and any(q>0 for _,q in pairs)
            and not any(qualify([d],[q]) for d,q in pairs),"disconnected alternatives control")
    mean=tuple(sum(v)/len(v) for v in zip(*pairs))
    require(tuple(map(F,disjoint["point_in_hull_not_supported"]))==mean and mean not in pairs,
            "spurious global-hull policy")
    two=by_name["slice_policy_switch_fails"]
    plans=[[tuple(map(F,pt)) for pt in policy] for policy in two["policies"]]
    require(all(any(qualify([d],[q]) for d,q in branch) for branch in zip(*plans))
            and not any(qualify(*zip(*p)) for p in plans), "incompatible credit policies")
    none=by_name["zero_purpose_tie"]
    measured=summarize([none["path"]],[ONE])
    require(all(none["want"][k]==v for k,v in measured.items())
            and not qualify([measured["D"]],[measured["Q"]]), "all-abstain strict control")
    mirror=by_name["mirror"]
    for side in ("before","after"):
        s=mirror[side]
        a=s["purpose"]
        b="B" if a=="A" else "A"
        data=[dict(cash_p=x,cash_c=y,paid=z) for x,y,z in zip(s["cash_"+a],s["cash_"+b],s["paid_"+a])]
        require(summarize(data,mass)==mirror["want"],"synthetic role mirror")
    require(mirror["after"]["t"]==[1-v for v in mirror["before"]["t"]],"synthetic hidden ticket")
    for who,opposite in (("A","B"),("B","A")):
        require(all(mirror["before"][field+who]==mirror["after"][field+opposite]
                    for field in ("cash_","paid_")),"synthetic physical seller swap")
    hull=by_name["bilinear_tripwire"]
    u,v=map(F,hull["false_corner_hull_point"])
    # For x+y=2u, xy=u^2-(x-y)^2/4. The diagonal attains the upper bound.
    require(u==F(1,2) and u*u==F(hull["max_second_at_first_half"])<v
            and (u,v)==(F(0+1,2),F(0+1,2)), "bilinear corner-hull tripwire")
    return sorted(by_name)


def verify_symmetries(games):
    mirrors=endpoints=0
    for key,g in games.items():
        block,k,q,p,f,e,wi,arm=key
        other=games[block,k,q,p,f,e,FLIP_ROLE[wi],arm]
        for n,table in enumerate(g.tables):
            require((table is None)==(other.tables[n^1] is None),"role swap active windows")
            if table is None:
                continue
            for h,(_,r) in enumerate(table):
                flipped=(3-r[0] if r[0] else 0,*r[1:3],r[4],r[3],r[6],r[5],r[8],r[7],*r[9:])
                require(flipped==other.tables[n^1][(0,2,1,3)[h]][1],"physical seller/priority symmetry")
        require(g.active==other.active and all(
            {(j,i,b,a) for i,j,a,b in g.cells[l]}==set(other.cells[l]) for l in g.active),
            "mirrored original cells")
        mirrors+=1
        if block==1 and arm==0:
            blind=games[(*key[:7],2)]
            require(len(g.active)==len(blind.active)==1 and
                    g.cells[g.active[0]]==blind.cells[blind.active[0]] and
                    g.tables==blind.tables and g.mass==blind.mass,
                    "constant true-cue versus blind outcomes for every policy")
            endpoints+=1
    require(mirrors==1080 and endpoints==240,"symmetry coverage")
    return mirrors,endpoints


def read_payload(path):
    text=path.read_text(encoding="utf-8-sig")
    try:
        value=json.loads(text)
    except json.JSONDecodeError:
        value=[json.loads(line) for line in text.splitlines() if line.strip()]
    if isinstance(value,dict):
        return value["rows"]
    return value


def read_policy(raw):
    return tuple(tuple(map(F,pair)) for pair in raw)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo",type=Path,required=True,help="Repository or archive directory")
    cli.add_argument("--design",type=Path,help="Original CP123 JSON design")
    cli.add_argument("--check",type=Path,help="JSON/JSONL production rows with key, all, credit, joint")
    cli.add_argument("--published",type=Path,help="CP124 ZIP or extracted member directory to audit")
    cli.add_argument("--witnesses",type=Path,help="Production key, target, qualifies, active cue policy")
    cli.add_argument("--output",type=Path,help="Emit all oracle classifications and compact witnesses")
    cli.add_argument("--trace",help="Eight comma-separated row key integers")
    cli.add_argument("--target",default="all",choices=("all","credit","joint","z0","z1"))
    cli.add_argument("--side",default="yes",choices=("yes","no"))
    args=cli.parse_args()
    lock,inputs=read_sources(args.repo,args.design)
    require(len(controls(lock))==6,"six preregistered controls")
    ledger=physical(inputs["cp118","HELD.bin"])
    signal=signal_table(inputs["cp118","SIGNALS.bin"])
    prior=rows(inputs["cp122","MIXED.jsonl"],lambda r:r["key"])
    old119=rows(inputs["cp119","ROWS.jsonl"],lambda r:r[:8])
    old120=rows(inputs["cp120","SENSITIVITY.jsonl"],lambda r:r[:8])
    require(set(prior)==set(old120) and set(prior)<=set(old119),"registered row keys")
    games={k:PhysicalRow(k,row,old119[k],old120[k],ledger,signal) for k,row in prior.items()}
    # Stop before every new cash/service projection if any prior check or geometry failed.
    counts=dict(rows=len(games),cues=sum(len(g.active) for g in games.values()),
                strata=sum(len(cs) for g in games.values() for cs in g.cells.values()),
                pure=sum(g.pure_count for g in games.values()),strict=sum(g.strict_count for g in games.values()),
                designated=sum(g.role is not None for g in games.values()))
    require(tuple(counts.values())==(1080,1560,2176,1480,1426,864),"locked predecessor counts")
    mirrors,endpoints=verify_symmetries(games)
    if args.published:
        from oracle_published import PublishedAudit
        published=PublishedAudit(args.published, list(games))
    out=[]
    totals=Counter()
    for k,g in games.items():
        labels,pure,certs,marginal=classify(g)
        if args.published:
            published.check_row(g,labels,pure)
        out.append({"key":list(k),**labels,"pure":pure,"witnesses":certs,"marginal":marginal})
        for name in ("all","credit","joint"):
            totals[f"{k[0]}/{k[-1]}/{name}/{labels[name]}"]+=1
        g.evals.clear()
    by_key={tuple(r["key"]):r for r in out}
    for k,r in by_key.items():
        mirror=by_key[(*k[:6],FLIP_ROLE[k[6]],k[7])]
        for name in ("all","credit","joint","z0","z1","pure","marginal"):
            require(r[name]==mirror[name],"oriented classification")
        if k[0]==1 and k[7]==0:
            blind=by_key[(*k[:7],2)]
            require(all(r[n]==blind[n] for n in ("all","credit","joint","z0","z1","pure","marginal")),
                    "endpoint classifications")
    free=sum(a[0]!=a[1] or b[0]!=b[1] for g in games.values() for cs in g.cells.values() for _,_,a,b in cs)
    evidence=dict(**counts,mirror_rows=mirrors,endpoint_pairs=endpoints,controls=6,
                  free_coordinate_cells=free,two_free_cells=0,closure_corner_checks=4*counts["strata"],
                  pure_receipts=counts["pure"],categories=dict(sorted(totals.items())),
                  row_class_sha256=digest(b"".join(json_wire([r["key"],r["all"],r["credit"],r["joint"]]) for r in out)))
    if args.published:
        evidence["published"]=published.finish(games)
    if args.check:
        other=read_payload(args.check)
        require(len(other)==len(out) and {tuple(r["key"]) for r in other}==set(by_key),
                "comparison coverage")
        for actual in other:
            own=by_key[tuple(actual["key"])]
            for n in ("all","credit","joint"):
                require(own[n]==actual[n],f"production classification {actual['key']} {n}")
        evidence["compared_rows"]=len(other)
    if args.witnesses:
        entries=read_payload(args.witnesses)
        require(bool(entries),"empty witness comparison")
        for ref in entries:
            g=games[tuple(ref["key"])]
            windows=target_windows(g)[ref["target"]]
            val,trace=g.metrics(read_policy(ref["policy"]),with_trace=True)
            require(type(ref["qualifies"]) is bool and ref["qualifies"]==passes(val,windows),
                    "replayed production witness")
        evidence["compared_policy_replays"]=len(entries)
    if args.trace:
        k=tuple(map(int,args.trace.split(",")))
        p=by_key[k]["witnesses"][args.target][args.side]
        require(p is not None,"requested witness does not exist")
        values,events=games[k].metrics(p,with_trace=True)
        evidence["trace"]=dict(key=k,policy=p,windows=values,events=events)
    if args.output:
        args.output.write_bytes(json_wire({"rows":out,"evidence":evidence}))
    print(json_wire(evidence).decode("ascii").strip())


if __name__=="__main__":
    main()
