# CP160: which sellers bid when both can choose?

**Exact finite model, 11 December 2026.** The second seller bids
against either action of its rival in all 24 registered settings.
With no low-date upkeep, both bid at the two lower payout weights.
At weight **8/3** the first seller can bid or wait; at weight **3** it
waits. With ordinary unit upkeep both bid at every tested weight.
The supported H3 pairs do not depend on which admissible complete
pure continuation is used here. They are not an unrestricted H3
equilibrium or evidence about actual markets.

## One actual market with four action profiles

[CP158](h3-bid-or-wait.md) and [CP159](h3-kit-at-risk.md) compared one
seller's bid against waiting while holding the other seller's bid.
This [prospective registration](../configs/joint-h3-bid-or-wait.json)
keeps the same named history: H1 pays f1, H2 pays f2, the old
incumbent withdraws at H3 and f3 offers kit/floor/base. The two
focal firms now independently choose B (floor/base) or W (wait).
The first seller buys a kit before offering and pays that cost
even on an H3 loss. The second seller has a usable kit already.

| H3 choice of f1/f2 | Actual named H3 payees | Probability of each |
| --- | --- | ---: |
| BB | f1, f2, f3 | 1/3 |
| BW | f1, f3 | 1/2 |
| WB | f2, f3 | 1/2 |
| WW | f3 | 1 |

Under WW the original buyer still receives base work from f3. After
H3 upkeep and kit aging, f1 has 1 cash and f2 has 2 cash, neither
with a kit. No one borrows. The original 112 cells of the other
three H5 banks reproduce their prior named histories. The new
WW bank is booked from its actual sole receipt, not formed by
dropping the focal sellers from a three-way award without
renormalizing.

## One selection for both unilateral deviations

After the public H3 action profile and named receipt, both sellers
choose wait or attempt retirement at L, before H5 funding is
revealed. H5 keeps the original fixed fresh f5 if funded, and the
single-award/refund rule. For each observable L/demand state, choose
one **joint** pure H5 best response, including off-path states.
Use the same complete selection to test both L deviations and keep
every supported L pair. Weight actual H3 receipts by the table above.

A complete H3 comparison assigns one such continuation to **each**
of the four H3 profiles and its observed receipts. At each H3 pair,
both unilateral deviations refer to this same selection. For these
payoff comparisons, two continuations with the same **paired**
score can be grouped: replacing one by the other leaves both
scores used in every H3 comparison unchanged. Raw multiplicities
are preserved with trace witnesses; they never become probabilities
of actions or selection. The solver would retain an empty pure
support set. None occurs in the registered cases.

Scoring uses feasible productive capacity, own paid-extra value
and payout weight `λ` times actual owner distributions, with 3/4
discount to L and 9/16 to H5. The grid holds funding probability
at 1/2, L charge at 0 or 1, `λ` at 1/5, 4/5, 8/3 or 3, and own
extra weights at (0,0), (3,0) or (0,3). The support below holds for
all three weight arms under every complete pure selection:

| L charge | λ = 1/5 | λ = 4/5 | λ = 8/3 | λ = 3 |
| --- | --- | --- | --- | --- |
| 0 | BB | BB | BB and WB | WB |
| 1 | BB | BB | BB | BB |

The smallest registered advantage of f2 bidding is **683/960**
against f1's bid and **683/640** against f1's wait. Hence within
this game f2's wait is never a best response. The two actions for
f1 may tie when f2 bids; the model does not resolve that tie by
choosing the option with better payout or paid-extra frequency.
The purpose weights do not change this support table; that is not
a claim that the weights never change a score or path.

## Worked case: no low-date charge and payout weight 3

For the material objectives the paired model scores are:

| f1/f2 | f1 score | f2 score |
| --- | ---: | ---: |
| BB | 13/6 | 19/3 |
| BW | 13/4 | 9/2 |
| WB | 9/4 | 29/4 |
| WW | 9/4 | 9/2 |

At WB, f1 could bid against f2's bid but would score only 13/6
instead of 9/4. The kit cost makes waiting worth an extra **1/12**
under this payout weight. f2 could wait against f1's wait but
would fall from 29/4 to 9/2, a loss of **11/4**. Hence WB is a
mutual response within one and the same payoff table. CP159's
focal deviation supplied just the first of these two comparisons.
The new WW case supplies the second. Scores are not cash or
welfare. In this example the first seller's undiscounted L payout
is one if it waits, compared with an expected 2/3 if it bids
against f2's bid; neither policy buys its own paid extra.

## Verification and limits

The complete CP159 report and transitively CP158 replay. Eight
named H3 receipts give 2,032 booked calls, 128 terminal cells, 667 action pairs, 845
award/no-order tickets and 89 selected refunds. There are 56,320
explicitly visited conditional H5 selections and 33 compressed
H3 payoff combinations across the 24 rows. The reported counts of
full selections are derived by exact products of receipt and
history multiplicities, not a random sample. An import-free
direct-wallet oracle reproduces the normalized whole bank, all
joint payoff groups and all support histograms. Seven focused
Python checks include a synthetic empty pure outcome and eight
Lean 4.19.0 declarations check the local response logic, masses,
wallet arithmetic and worked margins. Lean does not verify the
whole Python game or the finite-grid enumeration.

**Strongest objection.** f3's bid is fixed and only two H3 actions
per focal seller are available. This result leaves out strategic
quotes, mixed choices, broader demand/credit environments, actual
motive, owner preferences and indefinite survival. The [next test](../prompts/160-next-research-step.md)
adds one feasible paid-extra action, not all omitted choices.

Run `python3 studies/verify.py manifest`, both Python archive shards,
then `python3 formal/verify.py` and `python3 studies/verify.py lean`.
