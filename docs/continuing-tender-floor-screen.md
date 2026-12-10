# CP129: When a funded challenger prefers the floor

**H2, exact finite decision screen.** A newcomer can bid 3 and still
strictly prefer 4. In the same market, putting another feasible offer
at 4 makes 3 strictly better. The change comes from the probability of
getting paid now and the capacity that the extra unit funds later.
This is a best response for one decision maker over a three-date prefix
with the other firms' complete contingent behavior held fixed. No
rival best response is claimed, and a finite best response does not
settle the stationary market.

**Strongest objection.** Both the funded last-date rival bid and the
finite end of the score window are stipulated. Continuing owners may
care about additional dates, cash distributions, or other rivals'
responses enough to reverse the ordering.

## Work the three dates by hand

Use the [CP126 economics](continuing-tender-design.md) and the exact
[CP127 ledger](continuing-tender-ledger.md). The prefix begins on the
third H of the publicly recurring calendar: H3, L, H1. The focal
entrant has 3 cash, no kit and zero purpose weight; closing capacity
is discounted by 3/4 per date. On H3 the other firm either offers
nothing or buys a kit, offers 4 for base work and executes if chosen.
The fresh L entrant stays out; old rivals stay passive after H3.
On H1 another independently funded entrant buys a kit and bids 3 for
base work, delivering if selected under a fair tie. It has the same
menu as the focus; its action is held for comparison, not imposed as
a rule. The focus is free to exit, abstain, buy and wait, bid at either
price for either work package, and fail if selected.

| Focal H3 plan and award | H3 cash, capacity | L cash, capacity after kit expiry | Best expected H1 capacity | Discounted score |
| --- | --- | --- | ---: | ---: |
| Buy kit, bid 3, win, deliver base | 3, 2 | 2, 0 | 1 | 41/16 |
| Buy kit, bid 4, win, deliver base | 4, 2 | 3, 1 | 3/2 | 115/32 |
| Buy kit, lose (or buy and wait) | 1, 1 | 0, 0 | 0 | 1 |

Under the final-date floor rival, the first two paths can both buy a
new kit and tie at 3. They both finish with capacity 2 on a win. On a
loss, the charge leaves capacity 0 or 1, respectively. The extra cash
allows one nominal ordinary unit already on L despite no demand that
date, since the identical project objective measures capacity, not
realized use. If H3's premium offer has probability q of winning,
then the two displayed kit-and-base price plans compare as
floor 82/32 versus premium (32 + 83q)/32. The floor is strictly better
if q < 50/83, the two tie at 50/83, and the premium is better above
it. This inequality uses these physically attainable continuation
scores. It does not insert an arbitrary terminal bonus or assert this
cutoff for another state.

Without an H3 rival bid, q=1: the premium wins by 33/32, on the primary
score, over the otherwise identical floor plan. When the rival offers
4, q=1/2: the premium scores 147/64, below the floor's 164/64 by 17/64.
That rival does not get the same transaction across the two price
choices. The ledger retains that state difference and holds its
later policy fixed rather than asserting that its continuation value
or cash is unchanged. An H3 loss and buying and waiting match the
focal cash and kit, not necessarily everyone else's.

## Finite coverage and what is missing

The [exact archive](../studies/archives/competition-purpose-cp129-floor-screen.zip)
runs all opening and conditional closing actions in 16 arms, with
two cash caps (4/8), both actual add-on costs (1/0), two role
orientations and both initial rival choices. It preserves unfunded
attempts as infeasible, every uniform ticket, selected execution and
failure, and both staying and voluntary withdrawal on L whenever
applicable. Mirroring uses the initially funded original rather than
the fresh focus and swaps the equal-cash rival; the already-established
firm cannot choose non-entry. All matched participating actions retain
their values. Two all-low arms keep non-entry, idle and withdrawal tied
in primary capacity at zero. Free add-ons tie with base in the winning
price plan; nothing identifies preference from free delivery. Secondary
owner cash returns are not used to break primary ties. The price result
itself is strict in primary value.

In all costly arms, the best opening plan uniquely buys a kit and
offers base work at the price reported above; in free arms, its
zero-cost add-on version ties. Thus the reversal is not just between
two hand-selected alternatives. The active firm's first three dates
are not a complete recurrent class. The fixed floor action on H1 is
not derived from an optimum there for the other firm. We have no
support-robust lower bound on rivals choosing the floor or upper
bound on premiums, and cannot use this screen to tighten [CP128's
cycle cash inequality](continuing-tender-cycle-margin.md) into a
uniform exclusion or existence result. An absence of a full
reachability/deviation certificate is a no-go for a full solver, not
a proof of computational impossibility.

- **Machine-checked:** Lean verifies selected ledger arithmetic and
  the strict and tie versions of the threshold. It does not verify
  the exact finite optimization, solve other firms' decisions
  or refine the Python implementation.
- **Exact finite computation:** Retained plan and recourse scores use
  the pinned physical ledger, audited by an independent checker.
- **Empirical:** No new data. LR01 and E01 do not observe these
  continuing incentives. No empirical survival or conclusion about
  Land in general follows.

Reproduce with `python studies/verify.py python` and
`python studies/verify.py lean`. The [next prompt](../prompts/129-next-research-step.md)
asks whether the held H1 floor premise can survive a simultaneous
best-response check without pretending the prefix is the infinite game.
