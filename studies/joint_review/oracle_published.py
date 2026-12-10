"""Verify the frozen CP124 encoding against the independently rebuilt games."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from itertools import product
import json
from zipfile import ZipFile

from oracle_joint import (WINDOW, TAPES, coin, digest, json_wire, lift, passes,
                          read_policy, require, target_windows)
from oracle_rational import ONE, ZERO, SQUARE, affine, qualification


ZIP_SHA = "6acc25c193c87558e7dcf432526e0b76aa50bf5fdd9488a880227484d38feaf1"
MEMBERS = {
    "JOINT.jsonl":"3f993ae4d7f0afd91029cd9a6e24275de39c843e201904ff171419335184183d",
    "REPORT.json":"dd07e2ddc5d778c04b218e4ca9acdbac5d3f0cf882a9c4218746a15c61c52490",
    "WORKED.json":"e9568e73cdf96ca8e59d4e3ab37daf0648f98d9629cefc0007278d88dbb9eeb0"}
PHYSICAL = (4,5,6,7,10,11,12,13)
EVENT_ORDER = (0,1,2,3,8,9,4,5,6,7,10,11,12,13)
CLASSES = ("none","some","all")
ARMS = ("true","placebo","neither")


def lower_max(a,b):
    """Maximum of present numbers, retaining an empty cash halfspace as null."""
    if a is None:
        return b
    return a if b is None else max(a,b)


def range_update(pair,vals):
    lo,hi=min(vals),max(vals)
    if pair:
        lo,hi=min(lo,pair[0]),max(hi,pair[1])
    return (lo,hi)


def at_nonnegative_cash(cash, metric):
    """Evaluate every retained box vertex and every cash=0 edge crossing."""
    attainable=[v for d,v in zip(cash,metric) if d>=0]
    for i, d in enumerate(cash):
        prev=cash[i-1]
        if prev*d<0:
            step=prev/(prev-d)
            attainable.append(metric[i-1]+step*(metric[i]-metric[i-1]))
    return max(attainable,default=None)


def wire(value):
    return json.loads(json_wire(value))


def numbers(value):
    """Single-tape records may encode an exact rational zero as the JSON integer 0."""
    if value is None:
        return None
    if isinstance(value,(tuple,list)):
        return [numbers(item) for item in value]
    return F(value)


def window_projection(g):
    windows=[None]*15
    physical=[None]*8
    cash_j = shared_q = None
    shared_violation=False
    credit=target_windows(g)["credit"]
    for word in product(*(g.cells[l] for l in g.active)):
        vertex=[g.metrics(lift(word,p)) for p in SQUARE]
        for i,k in enumerate(PHYSICAL):
            physical[i]=range_update(physical[i],[v[0][k] for v in vertex])
        for j in range(len(WINDOW)):
            if vertex[0][j] is None:
                continue
            vs=[v[j] for v in vertex]
            require(all(vs[0][k] is None or vs[0][k]+vs[2][k]==vs[1][k]+vs[3][k]
                        for k in range(len(vs[0]))),"four-corner affine identity")
            if g.role is None:
                windows[j]=[None,None,None,None,ZERO,ZERO,None,None,None,None]
                continue
            if windows[j] is None:
                windows[j]=[None,None,None,None,None,None]
            rec=windows[j]
            old=rec[1]
            for k in range(4):
                rec[2+k]=range_update(rec[2+k],[v[k] for v in vs])
            vals=[v[0] for v in vs]
            rec[1]=lower_max(old,at_nonnegative_cash(vals,[v[1] for v in vs]))
            if j==0:
                cash_j=lower_max(cash_j,at_nonnegative_cash(vals,[v[3] for v in vs]))
        if g.role is not None:
            ds=[affine([vertex[k][j][0] for k in (0,1,3)]) for j in credit]
            qs=[affine([vertex[k][j][1] for k in (0,1,3)]) for j in credit]
            optimum,_,bad=qualification(ds,qs)
            shared_q=lower_max(shared_q,optimum)
            shared_violation |= bad is not None
    shared=pure=pure_shared=None
    if g.role is not None:
        for j,rec in enumerate(windows):
            if rec is None:
                continue
            _,best,ds,qs,rs,js = rec
            cls=0 if best is None or best<=0 else 2 if ds[0]>=0 and qs[0]>0 else 1
            windows[j]=[cls,best,*ds,*qs,*rs,*js]
        shared=[0 if shared_q is None or shared_q<=0 else 1 if shared_violation else 2,shared_q]
        pure=0
        pure_shared=False
        for pp in g.pure_policies:
            vals=g.metrics(pp)
            pure |= sum(1<<j for j,v in enumerate(vals) if v is not None and passes(vals,[j]))
            pure_shared |= passes(vals,credit)
    return dict(w=windows,shared=shared,pure=pure,pure_shared=pure_shared,max_J_at_cash=cash_j,
                physical=physical)


def checked_policy(g,certificate,windows,kind,expected,cache):
    ids,raw,readouts=certificate
    p=read_policy(raw)
    require(len(ids)==len(g.active)==len(p),"witness origin length")
    for label,i,pair in zip(g.active,ids,p,strict=True):
        require(type(i) is int and 0<=i<len(g.cells[label]),"witness stratum index")
        _,_,a,b=g.cells[label][i]
        require(all(iv[0]<=x<=iv[1] for x,iv in zip(pair,(a,b))),"witness left its tagged closure")
    if p not in cache:
        cache[p]=g.metrics(p,with_trace=True)[0]
    v=cache[p]
    actual=[v[w][:4] for w in windows]
    require(actual==numbers(readouts),f"certificate D,Q,R,J {g.key} {kind} {windows}")
    if kind=="counter":
        require(not passes(v,windows),"counterexample qualifies in every target")
    else:
        require(all(v[w][0]>=0 for w in windows) and min(v[w][1] for w in windows)==expected,
                "claimed optimum differs on the recorded policy")
    return p


def packet_trace(g,policy):
    result=[]
    by_label=dict(zip(g.active,policy))
    for n,label in enumerate(g.labels):
        if label is None:
            result.append(None)
            continue
        z,s,t=TAPES[n]
        _,book,_,_,fee,entry,_,_=g.key
        result.append(dict(
            tape=[z,s,t], mass_over_eight=g.mass[n], cue=label,
            filing_joint_probability=list(coin(*by_label[label])),
            packet_keys=[[book,fee,entry,h,z,t,r[1]] for h,(_,r) in enumerate(g.tables[n])],
            packet_rows=[list(r) for _,r in g.tables[n]]))
    return wire(result)


class PublishedAudit:
    def __init__(self,path,keys):
        if path.is_file():
            raw=path.read_bytes()
            require(digest(raw)==ZIP_SHA,"CP124 source archive hash")
            with ZipFile(BytesIO(raw)) as z:
                blobs={n:z.read(n) for n in MEMBERS}
        else:
            blobs={n:(path/n).read_bytes() for n in MEMBERS}
        require(all(digest(v)==MEMBERS[n] for n,v in blobs.items()),"CP124 member hash")
        lines=[json.loads(line) for line in blobs["JOINT.jsonl"].splitlines()]
        require([tuple(r["key"]) for r in lines]==keys,"CP124 missing, extra or reordered rows")
        self.data=dict(zip(keys,lines))
        self.report=json.loads(blobs["REPORT.json"])
        self.worked=json.loads(blobs["WORKED.json"])
        self.projection=sha256()
        self.count=Counter()
        self.groups={}
        self.yes={}

    def check_row(self,g,labels,pure):
        raw=self.data[g.key]
        calc=window_projection(g)
        converted=wire(calc)
        for k in calc:
            require(converted[k]==raw[k],f"CP124 projection {g.key} {k}")
        w,shared=calc["w"],calc["shared"]
        self.projection.update(json_wire({"key":g.key,"w":w,"shared":shared}))
        stats=self.count
        stats["rows"]+=1
        stats["window_slots"]+=len(w)
        stats["inactive_window_slots"]+=sum(x is None for x in w)
        stats["physical_intervals"]+=len(calc["physical"])
        self.group_add(g,calc)
        if g.role is None:
            require(all(raw[k] is None for k in ("witness","counter","shared_witness","shared_counter"))
                    and all(v is None for v in labels.values()),"cash-only witness or qualifier")
            return
        require(labels["all"]==CLASSES[w[0][0]] and labels["credit"]==labels["joint"]==CLASSES[shared[0]],
                f"CP124 main target classification {g.key}")
        for z in range(2):
            require(labels[f"z{z}"]==(CLASSES[w[1+z][0]] if w[1+z] is not None else None),
                    f"CP124 individual credit classification {g.key}")
        require((pure["all"]!="none")==bool(calc["pure"]&1) and
                (pure["credit"]!="none")==calc["pure_shared"],"independent pure classifications")
        targets=target_windows(g)
        cache={}
        for tag,wins,cl in (("",[0],w[0]),("shared_",targets["credit"],shared)):
            for kind in ("witness","counter"):
                present = (cl[1] is not None) if kind=="witness" else cl[0]!=2
                cert=raw[tag+kind]
                require((cert is not None)==present,"CP124 missing or spurious certificate")
                if present:
                    checked_policy(g,cert,wins,kind,cl[1],cache)
                    stats[tag+kind]+=1
        stats["distinct_policies_within_rows"]+=len(cache)
        if tuple(self.worked["key"])==g.key:
            self.check_worked(g,raw,w,cache)

    def check_worked(self,g,raw,windows,cache):
        w=self.worked
        require(all(v==w[k] for k,v in raw.items()),"worked base row")
        require(w["conditional_mass_over_eight"]==[sum(g.mass[n] for n in ix) or None for ix in WINDOW],
                "worked conditional normalizers")
        require(w["events"]==["D","Q","R","J","cash_win","cash_tie","cash_A","cash_B",
                             "paid_add_on_A","paid_add_on_B","expected_filings","award_A","award_B","no_award"],
                "worked event order")
        for cert,source in zip(w["witness_paths"],
                               ("witness","shared_witness","counter","shared_counter"),strict=True):
            origin=w[source]
            expected=None if origin is None else packet_trace(g,read_policy(origin[1]))
            require(cert==expected,"worked policy source packet table")
        for j,(result,cert) in enumerate(zip(windows,w["window_witnesses"],strict=True)):
            best=result[1] if result is not None else None
            require((cert is not None)==(best is not None),"worked window missing optimum")
            if cert is not None:
                checked_policy(g,cert,[j],"witness",best,cache)
                self.count["worked_window_certificates"]+=1
        ids=list(product(*(range(len(g.cells[l])) for l in g.active)))
        require([tuple(img["strata"]) for img in w["image"]]==ids,"worked stratum tuple enumeration")
        for idword,img in zip(ids,w["image"]):
            cells=[g.cells[l][i] for l,i in zip(g.active,idword)]
            low=tuple((a[0],b[0]) for _,_,a,b in cells)
            free=[(i,j) for i,cell in enumerate(cells) for j,iv in enumerate(cell[2:]) if iv[0]<iv[1]]
            steps=[cells[i][2+j][1]-cells[i][2+j][0] for i,j in free]
            flags=[[[str(lo),str(hi),inc] for lo,hi,inc in cell[2:]] for cell in cells]
            require(img["flags"]==flags and img["lift_base"]==wire(low)
                    and img["free_cues"]==wire(free) and img["lift_step"]==wire(steps),
                    "worked inverse lift/endpoint flags")
            def policy(x):
                parameters=[ZERO]*len(cells)
                for (i,_),v in zip(free,x,strict=True):
                    parameters[i]=v
                return lift(cells,parameters)
            base=g.metrics(low)
            basis=[g.metrics(policy(tuple(F(j==i) for j in range(len(free)))))
                   for i in range(len(free))]
            coeffs=[None if v is None else [[v[k],*(point[j][k]-v[k] for point in basis)]
                                             for k in EVENT_ORDER] for j,v in enumerate(base)]
            require(numbers(img["affine_window_vector"])==coeffs,"worked 14-field tagged affine image")
            corners=[(x,packet_trace(g,policy(x))) for x in product((ZERO,ONE),repeat=len(free))]
            require(img["corner_profiles"]==wire(corners),"worked full Bernoulli and terminal packet traces")
            self.count["worked_tagged_images"]+=1

    def group_add(self,g,calc):
        block="balanced" if g.key[0]==0 else "endpoints"
        name=block+"/"+ARMS[g.key[-1]]
        c=self.groups.setdefault(name,Counter())
        c["physical_settings"]+=1
        windows=calc["w"]
        def good(w):
            return windows[w] is not None and bool(windows[w][0])
        if g.role is None:
            c["cash_only_controls"]+=1
            self.yes[g.key]=None
            return
        qualifying=good(0)
        self.yes[g.key]=qualifying
        cl,best,_,max_d,_,max_q,*_=windows[0]
        shared=calc["shared"][0]
        positive_j=calc["max_J_at_cash"] is not None and calc["max_J_at_cash"]>0
        bits=calc["pure"]
        c[CLASSES[cl]]+=1
        for key,event in dict(
            designated=True,qualifies=qualifying,pure_qualifies=bool(bits&1),
            mixed_only=qualifying and not bool(bits&1),marginals_but_not_joint=max_d>=0 and max_q>0 and not qualifying,
            some_paid_and_path_parity_at_cash=positive_j,
            qualified_but_no_paid_path_parity_at_cash=qualifying and not positive_j,
            shared_credit_qualifies=shared>0,shared_credit_all=shared==2,
            pure_shared_credit_qualifies=calc["pure_shared"],unconditional_only=qualifying and not shared,
            each_credit_separately_only=all(good(j) for j in target_windows(g)["credit"]) and not shared,
            at_least_one_joint_zs_window=any(map(good,range(3,7))),
            at_least_one_ticket_window=any(map(good,range(7,15)))).items():
            c[key]+=int(event)

    def finish(self,games):
        r=self.report
        require(self.count["rows"]==len(games) and r["independent_rows"]==len(games),"CP124 row count")
        require(self.projection.hexdigest()==r["independent_projection_sha256"],"CP124 independent projection digest")
        require(all(dict(v)==r["groups"][n] for n,v in self.groups.items())
                and set(self.groups)==set(r["groups"]),"CP124 group tallies")
        for name,expected in r["contrast"].items():
            block,and_arms=name.split("/")
            lhs,rhs=(ARMS.index(x) for x in and_arms.split("_vs_"))
            total=Counter(dict(added=0,lost=0,both=0,neither=0,cash_only=0))
            for k,exists in self.yes.items():
                if (k[0]==0)!=(block=="balanced") or k[-1]!=lhs:
                    continue
                other=self.yes[(*k[:-1],rhs)]
                outcome="cash_only" if exists is None else "both" if exists and other else "added" if exists else "lost" if other else "neither"
                total[outcome]+=1
            require(dict(total)==expected,f"CP124 matched contrast {name}")
        require(len(r["contrast"])==6 and len(self.groups)==6,"CP124 registered groups")
        require(r["body_sha256"]==MEMBERS["JOINT.jsonl"] and
                all(self.data[tuple(example["key"])]==example for example in r["examples"].values()),
                "CP124 cited examples or payload identity")
        require(self.count["worked_tagged_images"]>0,"worked case was never checked")
        self.count["all_and_credit_inferred_from_own_same_policy_partition"]=sum(g.role is not None for g in games.values())
        return dict(self.count,projection_sha256=self.projection.hexdigest(),groups=len(self.groups),
                    contrasts=len(r["contrast"]))
