# CP181: The before-award ranking between every fee and funding probe

**Exact finite-model result over continuous parameters.** The material
seller strictly prefers base work and the purpose seller strictly
prefers the paid extra at every fee and funding probability in the
registered closed square, including zero and one. The ranking holds
for both intermediate charges and every complete pure continuation
allowed by this model. Downstream ties can still change who waits or
wins without tying the early offer choice.

## The same early choice, with no gaps between probes

[CP180](preaward-paid-extra.md) checks five exact fee and funding pairs.
The second seller f2 chooses base (BB) or extra (BA) at the same price 3
before knowing the winner or later demand. The other two H3 offers
remain fixed. Each named H3 award still has probability 1/3; only the
winning f2 in BA buys the extra input and earns its purpose weight
(0 or 3). The public offers and named payee determine the later
history. The discount, owner payouts, retained-cash term, and
loan-free cash constraints are unchanged.

The [prospective registration](../configs/continuous-early-ranking.json)
extends both the dry fee x and funding probability p to all of
[0,1] × [0,1]. It keeps all six offer/payee histories, all eight
intermediate action profiles in each, and both dry and funded H5
subgames even when one has zero probability. The simultaneous L
decision is still made before the funding draw. The calculation
never weights a continuation by how many action labels produce it.

## Why the sign check covers the entire square

For each open dry-fee band, the [CP179](joint-fee-funding-boundaries.md)
cash and payoff audit lets us write every continuation advantage as
`A(x)(1−p) + Bp`, with affine A and constant B. At a dry-fee boundary
we recompute the available labels and scores exactly, including all
ties. The first pass arranges all 72 wait-versus-retire comparisons
from the six histories together. A root can hit p=0 at A=0, lose
its p-slope at A=B, or swap order with another root where
`A_i B_j − A_j B_i = 0`. Arrival at p=1 is governed by the constant
B=0. These equations are affine in x, so exact fee cuts and one sample
per interval or boundary suffice for the order. The p endpoints,
interior roots and intervals between them are each checked. This
covers events between histories as well as within a history.

This first sweep gives every compatible six-history vector of
supported L choices. We census its strategy groups before computing
joined comparisons, merging only equal score coefficients within a
fee band and retaining exact label multiplicities and witnesses.
The early paired extra-minus-base score has the same affine/constant
form, because it is a fixed H3 term plus the discounted one-in-three
average from each offer's three actual award histories. The second
pass adds every potentially supported joined margin to the root
arrangement, including crossings with other margins and L cuts.
For fixed order, no checked sign can change inside a cell: a zero
of a relevant expression would lie on a recorded boundary. The
verification also evaluates boundary ties separately. The complete
pure plans allow different public-history responses but require
one response at each history, including after an unchosen offer.

The four charge/objective comparisons have 28 dry bands or faces,
198 exact sign-cell representatives (55 and 35 for material; 63 and
45 for purpose), and 147 projected compatible joins in the preflight
across distinct six-mask cases per band. No empty support, early tie,
or sign disagreement between supported selectors occurred. Adding
the H3 curves introduces two harmless fee cuts: 87/106 for material
at charge 0 and 49/225 for purpose at charge 1. Neither changes the
early ranking. Counts refer to cell representatives or compatible
strategies, not areas, frequencies, or forecasts.

## Worked case: an apparent tie on a branch the seller cannot use

Take material f2, intermediate charge 1 and fee x=1. In one continuation
piece the extra-minus-base score is `−(9/40)p`. Blindly substituting
p=0 would report a tie. That piece requires waiting after BB and an
actual award to f2. At p=0 that wait fails the L best-response test;
only the alternative piece with margin **−1/5** is supported. At
p=8/9 both continuations are supported after BB/paid-f2 and both
give **−1/5**. At p=17/18 only the waiting piece gives **−17/80**,
and at p=1 it gives **−9/40**. This is why a corner test that ignores
which later choices are actually compatible cannot certify strictness.

An interior check at x=p=1/2 and zero charge gives **−1/5** for
material and **+547/640** for purpose. The latter follows because
the two unpaid histories both give 6/5 under either offer, while
the paid-f2 history gives 889/256 for base and 7727/1280 for extra.
Only that one-in-three branch changes the score.

## Reproduction and limits

The archive stores the entire canonical sign-cell trace, runnable
native and independent direct-wallet implementations, exact source
pins, and both reports. They reproduce the same 198 records and all
1,188 held CP179 support/label checks across the six histories, plus
all 20 CP180 rows, their 960 L node vectors, H5 labels and witnesses.
The new comparable calculation used 5,972 native calls and 432,866
combined counted operations. Eight focused Python tests and eight
Lean 4.19.0 declarations check exact identities and boundaries.
Lean does not verify the whole arrangement program. See
[validation](validation.md#cp181-complete-fee-and-funding-ranking).

**Strongest objection.** Nothing here lets either rival change its
H3 offer, or identifies a real fee, valuation, award probability or
equilibrium selection mechanism. The continuous result is a pure,
finite-horizon unilateral comparison in this fixed environment,
not a simultaneous H3 equilibrium, a survival claim, empirical
evidence, or a conclusion about Land's broader argument.
[Next: let the third seller choose whether to bid](../prompts/181-next-research-step.md).
