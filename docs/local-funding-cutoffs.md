# CP166: when can the same paid seller afford to wait?

**Evidence type: exact finite results conditional on one named H3 paid
recipient.** At H3 the fresh firm quotes 3, f1 bids B, and f2 actually
gets the order, either on its base plan BB or its one-unit paid-extra
plan BA. The paid f2 seller closes with 4 or 3 cash respectively,
with no kit left. f1 closes with zero cash. Keep the two L charges
and both held H5 quotes. An L decision to wait or retire is made
*before* finding out whether H5 is funded. The funding probability
`p` is stipulated, not estimated, and both arms remain possible
throughout `0 < p < 1`.

## The full local result

Entries are the smallest funding odds for f2 to **weakly** prefer
waiting. Below each threshold it strictly retires, and above it
strictly waits. At a listed threshold it is indifferent. “Retire”
means strict retirement over the entire open probability domain.
f1's score is zero whether it selects wait or retire throughout
this experiment. That is a payoff tie, not physical survival; at
charge 1 the zero-cash seller defaults even if it selects retirement.

| Early paid plan | L charge | f2 extra weight | H5 fresh quote 3 | H5 fresh quote 4 |
|---|---:|---:|---:|---:|
| BB base | 0 | 0 | Retire | Retire |
| BB base | 0 | 3 | 16/33 | 8/39 |
| BB base | 1 | 0 | Retire | 2/3 |
| BB base | 1 | 3 | 4/21 | 4/51 |
| BA extra | 0 | 0 | Retire | 2/3 |
| BA extra | 0 | 3 | 4/21 | 4/51 |
| BA extra | 1 | 0 | Retire | Retire |
| BA extra | 1 | 3 | Retire | Retire |

Across the sixteen cases, 235 complete choices of H5 continuations
collapse to sixteen paired affine payoff assignments, one per case:
counting identical scores does not erase distinct dated choices.
There are eight cases with a root strictly inside the domain, five
distinct numerical roots, and 72 case-point checks. Every sampled
transition is a genuine local support change: both f1 actions combine
with just f2 retirement below, with either f2 action at the tie, and
with just f2 waiting above. There was no missing pure H5 arm or
empty pure L response. The count 235 is a combinatorial census,
not an estimated strategy frequency. No boundary claim at p=0 or
p=1 is required.

## Why the same quote change can matter or not

- **Purpose-weighted base winner, zero L charge.** f2 has 4 cash
  and can retire for score (16/5). Waiting earns current modeled
  capacity 1; dry H5 pays the owner 3 for continuation score (12/5).
  In funded H5 the same extra-delivery bid at 3 either ties fresh 3
  (f2 is paid half the time, expected paid extra (1/2), terminal
  score (7/2)) or beats fresh 4 (paid extra 1, terminal score 5).
  Expected terminal capacity is 2 in both funded arms. L wait-minus-
  retire is (-2/5 + 33p/40) and (-2/5 + 39p/20), respectively.
  The higher fresh quote lowers the cutoff from 16/33 to 8/39.
  At p=1/4 the exact margins are -31/160 and +7/80: the same
  already-paid seller retires against the cheaper rival and waits
  against the dearer one.
- **Material-only extra winner, zero L charge.** f2 can retire for
  (12/5) or wait with capacity 1 and dry terminal score (8/5).
  At fresh 4 it can achieve funded score 2, yielding margin
  (-1/5+3p/10). The checked midpoint margins are (-1/10) at
  (p=1/3), 0 at (2/3), and (1/20) at (5/6). Against fresh
  3 the best continuation score is (8/5) in both arms: the
  margin is the unchanged (-1/5). At fresh 4, extra and base
  H5 deliveries can tie in material score while differing in actual
  paid extra work. A material tie isn't evidence of purpose.
- **A charge can close off the choice.** The extra winner's 3 cash
  falls to 2 with L charge 1. This eliminates H5 extra bids even
  under weight 3, but a kit plus base bid at 3 is still feasible.
  The wait-minus-retire margins are (-1+3p/20) and
  (-1+9p/10). Neither switches within the domain: their algebraic
  roots are 20/3 and 10/9. Under otherwise matched cash at the base
  history with L charge 1, purpose-weighted f2 can still afford
  the later extra bid.

## Method and limits

A local score uses capacity plus owner payout weighted by (4/5) at L,
and (3/4) times the expected H5 score, which also includes the seller's
weighted **paid** extra. The fixed H3 score cancels in L unilateral
comparisons. The physical L and H5 paths come from the pinned CP161–165
archives, with no new bookings. For each of the four L action profiles,
we pair every conditional pure H5 reply in both dry and funded states.
We compare a player's two L actions holding one complete continuation
selector fixed on *all* four profiles. We retain all constant ties,
out-of-domain roots and non-switching comparisons, and evaluate exact
interior roots, adjacent interval midpoints and all forty-eight
CP165 local parity probes. The literal trace retains opening cash,
status, unpaid shortfall, feasible menus, dated payout and paid-recipient variants.
A separate implementation reconstructs the wallets from the pinned
direct CP165 engine and enumerates its own exact affine responses.

**Lean:** Eight small declarations certify worked rational identities,
integer numerator sign/equality and an out-of-domain bound under stated
inputs. They do not prove the correctness of the Python solver or give
a theorem over all modeled H3 histories.

**Strongest objection:** Both choices are conditional on f2 having
already won. A later cutoff need not change whether either player bids
at H3. A realistic fresh seller also might choose its own quote. The
result estimates no funding probability or procurement behavior,
says nothing about mixed equilibria or long-run persistence, and
does not by itself support or refute Land. See the [registered scope](../configs/local-funding-cutoffs.json)
and [next study](../prompts/166-next-research-step.md).
