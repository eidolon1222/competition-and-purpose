"""Two-date strategic entrant best responses and interruption bounds under pre-award equipment credit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from studies.equipment_credit_oracle import bid_menu, direct
from studies.funded_input_credit import Plan
from studies.pre_award_equipment import EquipmentBank, Seller, allocations, capacity, menu, settle, winners

DISCOUNT = F(3, 4)
LIMIT = 500_000
PHASES = ("H1", "H2", "H3")
UNIT = 576  # Divisible by 2 (date-1 grants) * 2 (date-1 tickets) * 4 (3/4 discount) * 6 (date-2 grants) * 6 (date-2 tickets)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


class CheckedResolver:
    """Caches unique one-date resolutions while verifying every distinct settlement against both ledgers."""

    def __init__(self, counts: Counter):
        self.counts = counts
        self._cache = {}

    def resolve(self, firms_items, bank, plans_items, *, demand, cap, cost, applicants,
                grant, selected, complete, founder):
        firms = dict(firms_items)
        require(grant in allocations(firms, applicants, bank, demand), "Invalid equipment ticket")
        for n, p in plans_items:
            require(p in menu(firms[n], n == grant, demand, cost), "Infeasible bid or purchase")
        sold_name = selected if complete else None
        canon_plans = tuple(
            (n, p if (n == sold_name or not p.addon) else Plan(p.buy, p.reserve, p.bid, False, p.withdraw))
            for n, p in plans_items
        )
        eff_cost = cost if (sold_name is not None and dict(canon_plans)[sold_name].addon) else 0
        key = (firms_items, bank, canon_plans, demand, cap, eff_cost, grant, selected, complete, founder)
        if key in self._cache:
            return self._cache[key]
        self.counts["ledger"] += 1
        self.counts["formula"] += 1
        require(sum(self.counts.values()) <= LIMIT, "Registered transition ceiling exceeded")
        plans = dict(canon_plans)
        out = settle(firms, bank, plans, demand=demand, cap=cap, cost=eff_cost, enabled=True,
                     applicants=applicants, grant=grant, selected=selected, complete=complete, founder=founder)
        exp = direct(firms, bank, plans, grant, selected, complete, cap, eff_cost)
        require((out.firms, out.bank, {n: out.owner[n] for n in firms}, out.exits,
                 out.unpaid, out.sold, out.input_draw) == exp,
                "Posted settlement disagrees with algebraic equations")
        for name, end in out.firms.items():
            if out.sold != name:
                require(end.cash + 1 <= firms[name].cash, "Live receipt-free firm failed to drain by 1")
        res = (
            out.firms.get("T"),
            out.firms.get("R"),
            out.bank,
            out.owner.get("T", 0),
            out.owner.get("R", 0),
            out.sold,
            out.addon,
            dict(out.exits),
        )
        self._cache[key] = res
        return res


def legal_decisions(firm, grant_flag, demand, cost):
    acts = menu(firm, grant_flag, demand, cost)
    require(set(acts) == bid_menu(firm, grant_flag, demand == "H", cost), "Menu mismatch with inequality oracle")
    return tuple((p, d) for p in acts for d in ((True, False) if p.bid is not None else (True,)))


def opening_bank_states(tag: Seller):
    states = [
        (EquipmentBank(1, None, None), None),
        (EquipmentBank(0, None, "old"), None),
        (EquipmentBank(0, "P", None), Seller(1, 1, True)),
    ]
    if tag.used and tag.kit == 1:
        states.append((EquipmentBank(0, "T", None), None))
    return tuple(states)


def default_tag_floor_plan(tag: Seller | None, grant_flag: bool, demand: str, cost: int):
    if tag is None:
        return Plan(), True
    acts = menu(tag, grant_flag, demand, cost)
    floors = [p for p in acts if p.bid == 3 and not p.addon]
    return (floors[0], True) if floors else (Plan(), True)


class TwoStageSubgame:
    """Evaluates fresh entrant R across date 1 (arrival H) and date 2 (loan maturity)."""

    def __init__(self, resolver: CheckedResolver, *, cap: int, cost: int, weight_r: int,
                 horizon: int = 2, compulsory_withdraw: bool = False, r2_present: bool = True):
        self.resolver = resolver
        self.cap = cap
        self.cost = cost
        self.weight_r = weight_r
        self.horizon = horizon
        self.compulsory_withdraw = compulsory_withdraw
        self.r2_present = r2_present
        self._d2_cache = {}
        self._pg_cache = {}

    def date2_value(self, t2, r2, bank2, demand2):
        """Returns ((pri_frac, own_frac), (pri_int144, own_int144)) for R at maturity date 2."""
        if self.horizon == 1 or r2 is None:
            return (F(0), F(0)), (0, 0)
        key = (t2, r2, bank2, demand2)
        if key in self._d2_cache:
            return self._d2_cache[key]

        firms = [("R", r2)]
        if t2 is not None:
            firms.append(("T", t2))
        if demand2 == "H" and self.r2_present:
            firms.append(("R2", Seller(3)))
        firms_items = tuple(firms)
        founder2 = ("R2", True) if (demand2 == "H" and self.r2_present) else None

        r_can = bool(not self.compulsory_withdraw and demand2 == "H" and bank2.cash and not r2.used and not r2.kit)
        t_can = bool(t2 is not None and demand2 == "H" and bank2.cash and not t2.used and not t2.kit)
        r2_can = bool(demand2 == "H" and self.r2_present and bank2.cash)

        best_frac = None
        best_int = None
        firms_dict = dict(firms_items)
        for ra in ((False, True) if r_can else (False,)):
            apps = tuple(sorted((["R"] if ra else []) + (["T"] if t_can else []) + (["R2"] if r2_can else [])))
            grants = allocations(firms_dict, apps, bank2, demand2)
            ep_f, eo_f = F(0), F(0)
            ep_i, eo_i = 0, 0
            assert 36 % len(grants) == 0
            g_weight = 36 // len(grants)
            for g in grants:
                tp2, td2 = default_tag_floor_plan(t2, g == "T", demand2, self.cost)
                r_acts = ((Plan(withdraw=True), True),) if self.compulsory_withdraw else legal_decisions(r2, g == "R", demand2, self.cost)
                bg_f, bg_i = None, None
                for rp2, rd2 in r_acts:
                    plans = [("R", rp2)]
                    if t2 is not None:
                        plans.append(("T", tp2))
                    if demand2 == "H" and self.r2_present:
                        plans.append(("R2", Plan(buy=(g != "R2"), bid=3)))
                    plans_items = tuple(plans)
                    ws = winners(dict(plans_items))
                    assert 6 % len(ws) == 0
                    # Each grant branch scales by 6 for ticket lottery; total date-2 unit = 36
                    w_unit = 6 // len(ws)
                    ps_f, os_f = F(0), F(0)
                    ps_i, os_i = 0, 0
                    for w in ws:
                        comp = (td2 if (t2 is not None and w == "T") else (rd2 if w == "R" else True))
                        _, r_end, _, _, ow_r, sold2, addon2, _ = self.resolver.resolve(
                            firms_items, bank2, plans_items, demand=demand2, cap=self.cap,
                            cost=self.cost, applicants=apps, grant=g, selected=w,
                            complete=comp, founder=founder2,
                        )
                        pri2 = capacity(r_end) + self.weight_r * int(sold2 == "R" and addon2)
                        ps_f += pri2
                        os_f += ow_r
                        ps_i += pri2 * w_unit
                        os_i += ow_r * w_unit
                    vf = (ps_f / len(ws), os_f / len(ws))
                    vi = (ps_i, os_i)  # scaled by 6
                    if bg_f is None or vf > bg_f:
                        bg_f = vf
                    if bg_i is None or vi > bg_i:
                        bg_i = vi
                ep_f += bg_f[0] / len(grants)
                eo_f += bg_f[1] / len(grants)
                ep_i += bg_i[0] * (g_weight // 6)  # wait: g_weight = 36 // len(grants), so bg_i * (6 // len(grants)) -> unit 36!
                eo_i += bg_i[1] * (g_weight // 6)
            require((ep_f, eo_f) == (F(ep_i, 36), F(eo_i, 36)), "Date-2 integer scale mismatch")
            if best_frac is None or (ep_f, eo_f) > best_frac:
                best_frac = (ep_f, eo_f)
            if best_int is None or (ep_i, eo_i) > best_int:
                best_int = (ep_i, eo_i)
        require(best_frac == (F(best_int[0], 36), F(best_int[1], 36)), "Date-2 optimum mismatch")
        self._d2_cache[key] = (best_frac, best_int)
        return best_frac, best_int

    def post_grant_branch(self, tag, p_firm, bank, demand2, apps1, g1, t_decision):
        """Given realized date-1 grant g1 and T's decision (tp, td), return R's optimal
        branch score and [min_interrupt, max_interrupt] in both Fraction and UNIT=576 integers."""
        pg_key = (tag, p_firm, bank, demand2, g1, t_decision)
        if pg_key in self._pg_cache:
            return self._pg_cache[pg_key]
        tp1, td1 = t_decision
        firms = [("T", tag), ("R", Seller(3))]
        if p_firm is not None:
            firms.append(("P", p_firm))
        firms_items = tuple(firms)

        ropts_f = []
        ropts_i = []
        for rp1, rd1 in legal_decisions(Seller(3), g1 == "R", "H", self.cost):
            plans = [("T", tp1), ("R", rp1)]
            if p_firm is not None:
                plans.append(("P", Plan(withdraw=True)))
            plans_items = tuple(plans)
            ws = winners(dict(plans_items))
            assert len(ws) in (1, 2)
            # Total unit = 576. After 2-way grant split, each grant branch has unit 288.
            # Within a grant branch, ticket split of size len(ws) in {1, 2} uses ticket weight 2 // len(ws) times 144!
            t_mult = 2 // len(ws)
            ps_f, os_f, int_f = F(0), F(0), F(0)
            ps_i, os_i, int_i = 0, 0, 0
            for w in ws:
                comp = (td1 if w == "T" else (rd1 if w == "R" else True))
                t2, r2, b2, _, ow_r, sold1, addon1, _ = self.resolver.resolve(
                    firms_items, bank, plans_items, demand="H", cap=self.cap, cost=self.cost,
                    applicants=apps1, grant=g1, selected=w, complete=comp, founder=("R", True),
                )
                v2_f, v2_i = self.date2_value(t2, r2, b2, demand2)
                pri1 = capacity(r2) + self.weight_r * int(sold1 == "R" and addon1)
                ps_f += pri1 + DISCOUNT * v2_f[0]
                os_f += ow_r + DISCOUNT * v2_f[1]
                int_f += int(sold1 != "T")
                # v2_i is scaled by 36; DISCOUNT * v2_f = (3/4) * (v2_i / 36) = (3 * v2_i) / 144!
                ps_i += t_mult * (144 * pri1 + 3 * v2_i[0])
                os_i += t_mult * (144 * ow_r + 3 * v2_i[1])
                int_i += t_mult * (144 * int(sold1 != "T"))
            ropts_f.append(((ps_f / len(ws), os_f / len(ws)), int_f / len(ws)))
            ropts_i.append(((ps_i, os_i), int_i))  # scaled by 288

        top_f = max(x[0] for x in ropts_f)
        tied_f = [x[1] for x in ropts_f if x[0] == top_f]
        res_f = (top_f, min(tied_f), max(tied_f))

        top_i = max(x[0] for x in ropts_i)
        tied_i = [x[1] for x in ropts_i if x[0] == top_i]
        res_i = (top_i, min(tied_i), max(tied_i))

        require(res_f[0] == (F(res_i[0][0], 288), F(res_i[0][1], 288)) and
                res_f[1] == F(res_i[1], 288) and res_f[2] == F(res_i[2], 288),
                "Post-grant integer check disagreed with rational evaluation")
        self._pg_cache[pg_key] = (res_f, res_i)
        return res_f, res_i

    def decline_outcome(self, tag, p_firm, bank, t_req, tp0, tp1):
        firms = [("T", tag)]
        if p_firm is not None:
            firms.append(("P", p_firm))
        firms_items = tuple(firms)
        apps0 = ("T",) if (t_req and bank.cash) else ()
        g0 = allocations(dict(firms_items), apps0, bank, "H")[0]
        tp, td = tp1 if g0 == "T" else tp0
        plans = [("T", tp)]
        if p_firm is not None:
            plans.append(("P", Plan(withdraw=True)))
        w0 = winners(dict(plans))[0]
        _, _, _, _, _, sold0, _, _ = self.resolver.resolve(
            firms_items, bank, tuple(plans), demand="H", cap=self.cap, cost=self.cost,
            applicants=apps0, grant=g0, selected=w0, complete=(td if w0 == "T" else True),
            founder=("R", False),
        )
        intr = int(sold0 != "T")
        return ((F(0), F(3)), F(intr), F(intr)), ((0, 3 * UNIT), intr * UNIT, intr * UNIT)

    def summarize_all_openings(self):
        min_overall = F(1)
        max_overall = F(0)
        zero_count = 0
        contingent_pairs = 0
        by_phase = {}

        for phase_idx, phase_name in enumerate(PHASES):
            demand2 = "L" if phase_idx == 2 else "H"
            phase_min = F(1)
            phase_max = F(0)
            phase_zeros = 0
            phase_pairs = 0

            for t_cash, t_kit, t_used in product(range(1, self.cap + 1), (0, 1), (False, True)):
                tag = Seller(t_cash, t_kit, t_used)
                tm0 = legal_decisions(tag, False, "H", self.cost)
                tm1 = legal_decisions(tag, True, "H", self.cost)
                for bank, p_firm in opening_bank_states(tag):
                    t_can = bool(bank.cash and not tag.used and not tag.kit)
                    for t_req in ((False, True) if t_can else (False,)):
                        # Precompute branch tables for all R application options so cartesian combine is O(1)
                        r_apps = (False, True) if bank.cash else (False,)
                        branch_tables = {}
                        f_dict = {"T": tag, "R": Seller(3)}
                        if p_firm is not None:
                            f_dict["P"] = p_firm
                        for r_req in r_apps:
                            apps1 = tuple(sorted((["R"] if r_req else []) + (["T"] if t_req else [])))
                            grants1 = allocations(f_dict, apps1, bank, "H")
                            table_g = {}
                            for g1 in grants1:
                                menu_t = tm1 if g1 == "T" else tm0
                                table_g[g1] = {
                                    td_choice: self.post_grant_branch(tag, p_firm, bank, demand2, apps1, g1, td_choice)
                                    for td_choice in menu_t
                                }
                            branch_tables[r_req] = (grants1, table_g)

                        t_grant_list = tm1 if t_req else (None,)
                        for tp0 in tm0:
                            for tp1_opt in t_grant_list:
                                tp1 = tp0 if tp1_opt is None else tp1_opt
                                phase_pairs += 1
                                contingent_pairs += 1

                                dec_f, dec_i = self.decline_outcome(tag, p_firm, bank, t_req, tp0, tp1)
                                cands_f = [dec_f]
                                cands_i = [dec_i]

                                for r_req in r_apps:
                                    grants1, table_g = branch_tables[r_req]
                                    assert len(grants1) in (1, 2)
                                    g_mult = 2 // len(grants1)
                                    pf, of, minf, maxf = F(0), F(0), F(0), F(0)
                                    pi, oi, mini, maxi = 0, 0, 0, 0
                                    for g1 in grants1:
                                        key_t = tp1 if g1 == "T" else tp0
                                        bf, bi = table_g[g1][key_t]
                                        pf += bf[0][0] / len(grants1)
                                        of += bf[0][1] / len(grants1)
                                        minf += bf[1] / len(grants1)
                                        maxf += bf[2] / len(grants1)
                                        pi += g_mult * bi[0][0]
                                        oi += g_mult * bi[0][1]
                                        mini += g_mult * bi[1]
                                        maxi += g_mult * bi[2]
                                    cands_f.append(((pf, of), minf, maxf))
                                    cands_i.append(((pi, oi), mini, maxi))

                                best_f = max(x[0] for x in cands_f)
                                tied_f = [x for x in cands_f if x[0] == best_f]
                                lo_f = min(x[1] for x in tied_f)
                                hi_f = max(x[2] for x in tied_f)

                                best_i = max(x[0] for x in cands_i)
                                tied_i = [x for x in cands_i if x[0] == best_i]
                                lo_i = min(x[1] for x in tied_i)
                                hi_i = max(x[2] for x in tied_i)

                                require(best_f == (F(best_i[0], UNIT), F(best_i[1], UNIT)) and
                                        lo_f == F(lo_i, UNIT) and hi_f == F(hi_i, UNIT),
                                        "Root rational vs 576-integer Bellman mismatch")

                                if lo_f < phase_min:
                                    phase_min = lo_f
                                if hi_f > phase_max:
                                    phase_max = hi_f
                                if lo_f == 0:
                                    phase_zeros += 1
                                    zero_count += 1

            if phase_min < min_overall:
                min_overall = phase_min
            if phase_max > max_overall:
                max_overall = phase_max
            by_phase[phase_name] = {
                "min_interruption": str(phase_min),
                "max_interruption": str(phase_max),
                "zero_interruption_pairs": phase_zeros,
                "contingent_pairs": phase_pairs,
            }

        return {
            "cap": self.cap,
            "cost": self.cost,
            "weight_r": self.weight_r,
            "horizon": self.horizon,
            "compulsory_withdraw": self.compulsory_withdraw,
            "r2_present": self.r2_present,
            "min_interruption": str(min_overall),
            "max_interruption": str(max_overall),
            "zero_interruption_pairs": zero_count,
            "contingent_pairs": contingent_pairs,
            "by_phase": by_phase,
        }
