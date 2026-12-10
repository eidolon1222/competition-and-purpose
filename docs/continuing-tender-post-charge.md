# CP136: One more ordinary charge breaks some final-tender ties

**Exact finite result, not a new game solve.** In [CP134](continuing-tender-terminal-response.md)
a seller could sometimes deliver or fail on the same winning ticket and
still finish with two financed units of capacity. The preregistered
[CP135 hold](continuing-tender-post-charge-design.md) leaves every bid,
ticket, and disposition exactly as recorded, then appends the existing
low-demand date L. On L, all active sellers wait, the founder stays
outside, and there is no tender, new kit, draw, or paid purpose point.
Sellers pay one when they can, then the remaining kit life expires.

At weight 0, **40 same-ticket comparisons split with the paid-add-on
indicator held fixed**, covering 20 distinct histories. Every such split
favors execution in the selected seller B's post-L financed capacity,
1 versus 0. Another 32 split but change the paid indicator, and eight
change that indicator without splitting capacity. All 80 old tied work
comparisons leave the executing seller with more cash, but eight still
tie on financed capacity. At weight 3, every previously supported ticket
contains just one work disposition, so there is no paired split to
measure; this is not a robustness result for preferences at weight 3.

**Strongest objection.** This is a deliberately different evaluation
date on a prescribed path. The H3 support was computed for the old score,
not for behavior chosen in anticipation of L. A selected-work choice can
become strictly worse on its fixed ticket without telling us what people
would bid, whether a new supported opening exists, or how often a real
seller survives. Nothing here changes H2's held rival or advances a
long-run or causal claim.

## Same-ticket result and a case you can check

| Retained ticket comparison | Weight 0 | Weight 3 |
| --- | ---: | ---: |
| Single work disposition | 2,208 | 1,728 |
| Capacity splits; same paid B indicator | 40 | 0 |
| Capacity splits; different paid B indicator | 32 | 0 |
| Capacity still ties; different paid B indicator | 8 | 0 |
| Capacity still ties; same paid B indicator | 0 | 0 |
| No award | 0 | 0 |

Counts are literal history × supported opening × ticket memberships,
not frequencies or weights over reachable histories. At weight 0, 16
canonical tickets split with the indicator held; the 40 literal
memberships include 32 at zero extra input cost and eight at unit cost.
They appear under both caps and both origins. The 32 split comparisons
that change the paid indicator have zero extra input cost; the eight
remaining ties changing the indicator have unit cost. No supported no-award
or outside D is invented to complete the grid.

In the cost-one hand case, B begins H3 with four cash and both sellers
make kit-backed base bids at price 3. On B's winning ticket, executing
ends with four cash, while failing ends with two. Both have a remaining
kit date and capacity two; only execution serves the buyer. After the L
charge of one and kit expiry, the two still-active cash balances are
three and one. Ordinary work costs three, so financed capacity is one
versus zero. Neither outcome makes an L sale. Check the full identity,
raw rank, and source matrix hash in the [registration](../configs/continuing-tender-post-charge.json).

Separately, on L a seller with zero cash defaults and makes no payment;
its shortfall is recorded, not transferred. A seller with one cash pays
and stays active at zero cash. Nine labelled controls retain these cases,
kit expiration, earlier withdrawal/default and an outside founder.
Among literal B paths there are 480/336 new L defaults at weights 0/3
and 760/304 still-active zero-capacity branches. These are projections
from repeated support memberships, not default rates or displacement.

## Reproduction and bounded decision

Reconstructed all 288 literal H3 histories from the CP131 anchor and
CP132/134 dated bridge. The 40 pinned keys contribute 280/184 canonical
supported openings, lifting to 1,808/1,448 history memberships. All
2,368/1,728 retained dispositions reproduce the exact CP134 H3
projection, including the sorted physical rank. Compared all pre-L
postings and normalized balances (the longer replay pre-funds one more
outside date), then checked the exact L postings and state of *every*
older firm. At L even the new founder's allowance goes only to its
outside owner account. The separate arithmetic oracle agrees on all
4,096 normalized B/D projections and all ticket classes. The [archive](../studies/archives/competition-purpose-cp136-held-post-charge.zip)
has both hashes, complete split IDs and a separate control ledger.
The CP136 paired replay uses 8,210 replay calls and 45,095 dated rows,
well inside the registered bound. Normal archive gates separately
reproduce the old CP134 matrices; there is no new response matrix here.

**Lean 4** verifies paid-versus-recorded shortfall, expiry, the sharp
integer threshold of four *before* L for one ordinary unit *after* L,
and the worked split without exit. It does not certify Python, a market
game or empirical evidence. [CP128](continuing-tender-cycle-margin.md)
bounds surviving-cycle cash and [CP131](continuing-tender-matched-liquidity.md)
projects held ageing before more tenders; neither is this same-ticket
comparison. There is no new finding about actual suppliers or Land's
general argument.

The registered gate opens a design review of one reoptimized H3 only:
a formerly tied failure is now strictly worse at those fixed tickets
under CP135's held-L material score. That fact alone does not determine
pure support, let alone survival. [Next executable prompt](../prompts/136-next-research-step.md).
Reproduce with `python studies/verify.py python` and
`python studies/verify.py lean`; see [validation](validation.md).
