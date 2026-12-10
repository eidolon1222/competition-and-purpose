# CP143: A real premium opportunity need not rescue costly purpose

**H2, fixed-rival timing sensitivity.** [CP142](floor-offer-exit-timing.md)
held every new bid at the floor. Change one quote: the funded rival now
offers 4 instead of 3 on H1, the first willing date after the low date.
On H2 and H3 it still offers 3; on L there is no tender. All other
[CP126 controls](continuing-tender-design.md) and feasible tag actions are
unchanged. A tag can certainly win by undercutting the H1 quote or can
contest the premium with one fair ticket. The new option improves the
material tag's late survival in all eight matched costly cases. It does
not reverse the comparison with the purpose-weighted tag.

## A genuine premium can fund a costly add-on

Open H1 with 3, no kit. The new rival buys a kit, offers 4 for base, and
would deliver if selected. The tag also buys a kit, offers 4 with the
one-unit add-on and gets the winning ticket. It spends 1 for the kit,
1 for equipped base and 1 for the add-on. Receipt 4 and charge 1 leave
3 with a usable kit. Win H2 at the floor using that kit; buy another
for H3 and win another floor tie. Cash closes **3,4,4,3** through L.
A second prescribed block makes the same actual costly premium and
ends with the same tag and cash. No subsidy, lender, replacement or
absent bidder. Each prescribed three-win block has probability 1/8
from its opening; a finite path is not a surviving recurrent class.
Losing the premium tie leaves 1. Offering the same add-on at price 3
guarantees selection and, on completion, leaves 2. A funded undercut
that fails earns zero and leaves 1; there is no reoffer to the rival.

## Exact choice and exit timing

The [registration](../configs/premium-phase-exit-timing.json) fixed H1
before checking outputs. Both arms use identical seed 3, caps 4/8,
starting phases H1/H2/H3/L, add-on costs 0/1, purpose weights 0/3
and discount 3/4. Among all 32-date responses, the tag maximizes
discounted financed capacity plus weighted paid add-ons, with discounted
actual owner cash breaking primary ties, no terminal liquidation and
no value after the horizon. Both stage objectives retain all remaining
ties; bounds are pointwise across optimal policies, not a simultaneous
joint envelope. Older entrants withdraw and cannot affect later offers.
The full state of the tagged optimization reduces to date/phase, cash
and usable kit or absorbing exit because the fresh rival quote and exit
rule are fixed. The same funded actions are present under both motives.
Fresh entrants are not optimizing in this assay.

At unit cost with H1 start, both caps give:

| Held rival path | Weight 0, alive at 8 | Weight 3, alive at 8 | Weight 0, alive at 32 | Weight 3, alive at 32 |
| --- | ---: | ---: | ---: | ---: |
| Floor on each H | 1/64 | 0 | 1/16,777,216 | 0 |
| Premium quote on H1 | 1/16 | 0 | 1/65,536 | 0 |

All eight costly pairs separate at both late dates in both arms. With
the premium quote, both H1-start types optimally **undercut**, not bid 4:
a material tag offers base, a purpose tag offers the costly add-on.
The H1 costly purpose tag's discounted expected paid add-ons rise from
11/16 to **11/8** even though its date-8 survival remains zero. The
new opportunity improves work delivery in that cell without rescuing
the identity. The solved H1 optimum is distinct from the feasible
break-even premium loop above.

Free add-ons do **not** make the objectives equivalent. With the
premium quote, cap 4 or 8, H1 start, material survival at day 8 is
1/16 and the purpose interval is **[1/8,1/4]**. At day 32 the interval
[0,1/32,768] includes the material observation 1/65,536. With H2
start the free purpose point is higher at both late dates; H3/L free
survival bounds coincide across motives at all three readouts. These
are cases where valuing free delivery changes the selected policies.
They are not costly-purpose reversals or uniform survival dominance.

## Why certain underbidding does not remove all exit risk

A cap-plus-one receipt-free streak cannot simply be imported from the
all-floor model: the tag may certainly win on H1. Use a different
event. At the two floor dates in one H1-aligned quartet, conditional on
each public live history, there is at least one-half probability that
the tag does **not** receive that order because the always-funded
rival gets the award. Earlier exits count as exits, not excluded paths.
By iterated conditioning there is at least **1/4** probability of
earlier exit or both floor receipts going to rivals, irrespective
of what the tag does at H1.

The tag enters H1 with no carried kit because L aged the last possible
purchase. A surviving tag on that event has at most one sale (H1)
worth at most 4. Paying for the usable kit and base input costs at
least 2, or ordinary base costs 3. No sale gives zero receipt.
Four upkeep charges, any extra inputs and any sweeps therefore
reduce its retained cash by **at least 2**. After a settled L cash is
at most cap−1. Two such quartets force exit at cap 4 and four at cap 8.
A conditional exit floor over those respective windows is **1/16**
or **1/256**. Iterating over fresh aligned windows gives probability
zero of indefinite survival for either tag under the held rival.
This is a non-calibrated probability bound, not an estimate of exit
dates or an assumption of independent strategies. The all-wins loop
does not contradict it.

## Verification and limits

- All 32 all-floor cells reproduce CP142, including optimal root actions,
  values, separate extrema and reachability counts. A separately built
  import-free oracle reconstructs all 64 cases and matches the exact
  probabilities, funded work and pointwise supports. The main solver
  checks 15,004 date/states, 101,156 choices and 134,156 ticket rows.
- The [CP127 ledger](continuing-tender-ledger.md) independently checks
  10,352 literal projected branches from 1,100 reachable phase/state
  records, plus the eight-date paid premium loop and three H1 controls.
  Five focused tests include the adverse-block cash bound over all
  feasible tag actions. Eight Lean declarations audit exact ticket,
  cash and integer denominator statements. Lean does not prove the
  Bellman implementation, the probabilistic iteration or the timing
  ranking. No new empirical observations.
- **Strongest objection:** fresh entrants' prices and withdrawals
  are assumed, not supported as strategies. The first quote was
  deliberately favorable to early cash, but is one fixed schedule.
  The known prior [responsive no-credit argument][work] uses different
  premises and does not inherit these rankings. Work's [state audit][review]
  shows why a reduced state that is exact here is not generally exact
  when rival cash or named debts affect offers. Historic [industry
  dynamics][ep] models explicitly endogenize entry and investment; no
  novelty or policy claim is inferred from this stress test.

Reproduce with `python3 studies/verify.py python --archive-shard late`
and `python3 studies/verify.py lean`; see the [archive][zip] and
[follow-on design][next].

[work]: https://github.com/eidolon1222/competition-and-purpose/blob/e612ae5282075210595eba236938a4ce771aa225/docs/continuing-market-receipt-bound.md
[review]: https://github.com/eidolon1222/competition-and-purpose/blob/120c99b835cce8081694aa067e7e5bc5098aff12/docs/reviews/credit-state-projection.md
[ep]: https://doi.org/10.2307/2297841
[zip]: ../studies/archives/competition-purpose-cp143-premium-phase-timing.zip
[next]: ../prompts/143-next-research-step.md
