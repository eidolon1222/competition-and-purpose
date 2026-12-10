# CP140: breaking final-tender ties with cash

**Question.** Does CP138's set of pure best-response openings depend
on treating equal end-of-window capacity/paid-purpose scores as a
complete tie? [CP139](continuing-tender-owner-cash-design.md) registered
one symmetric lexicographic sensitivity before the solve. There is no
change to the market, physical cash flows or either primary objective.

**Result (exact finite computation).** Both sellers use the same
second coordinate: closing operating cash plus their own net owner
postings in H3 and the held L, minus opening operating cash and the
new allowance. It neither values old distributions nor attributes a
liability for unpaid recorded shortfall. For each physical fair ticket,
the selected seller first maximizes its own lexicographic work score.
We average the resulting two coordinates over the original tickets,
then test every legal unilateral opening deviation. Conditions where
no pure pair satisfies both best responses remain empty, not zero.

| Among 288 literal histories (40 distinct keys) | Weight 0 | Weight 3 |
| --- | ---: | ---: |
| Supported openings, before → after | 3,932 → 940 | 2,164 → 500 |
| Histories with changed openings | 140 | 140 |
| Histories with empty pure support, before → after | 0 → 20 | 0 → 100 |
| B primary bounds changed, including empty sets | 28 | 100 |
| Of those, still nonempty | 8 | 0 |
| D primary bounds changed | 140 | 140 |
| D stays out / enters and waits / withdraws, before → after (each) | 220 → 0 | 136 → 0 |
| Supported work dispositions with paid B add-on, before → after | 1,224 → 144 | 1,184 → 0 |
| Supported work dispositions with paid D add-on, before → after | 908 → 344 | 360 → 128 |

Every new pure pair was already supported by H4 capacity/paid-purpose
alone within this grid. The cash rule also removes some work ties
inside surviving pairs. At the canonical level there are 84 and 56
surviving openings and 8 and 16 empty keys respectively. Each history
is an equally counted literal fixture, not a population or likelihood
weight; the payoffs within one cell use the original fair tickets.
Counts of supported dispositions are not incidence or service rates.
At w3 paid B add-ons disappear from this **pure correspondence**, not
from feasible actions. Separately holding D to kit/floor/base with
committed execution leaves B's best *primary* unchanged across all
histories. All held cash-optimal B choices and their jointly evaluated
payoffs are kept, separately from mutual support.

**Worked effect.** Cap 4, fresh B cash 3 with no kit, add-on cost 1,
weight 0: the old B primary set was {0, 1/2}. With cash secondary
only the pair in which both buy kits, bid 4 and offer base service
survives. Each has one winning ticket (capacity 1, net cash 0) and one
losing ticket (capacity 0, net cash −3), hence each expects
(capacity 1/2, net cash −3/2). Waiting is removed but the upper score
does not fall. The fixed floor/base D comparator instead gives B
primary 0; it is not the selected D strategy. At opening B cash 4
under the same cap/cost, D has capacity zero against B kit/floor/base
whether outside, waiting or withdrawing, with net cash 0, −2 and −1.
Outside beats those two choices but B prefers its kit/base bid of 4
over bid 3 against outside at equal primary (net 0 vs −1). The whole
pure set at this key is empty at both weights. Against D wait at
weight 3, B's executed kit/floor/add still beats kit/floor/base in
primary score (27/16 vs 1), even though it pays more net cash (−2
vs −1). These last comparisons are local deviations, not support
witnesses.

**Strongest objection.** The score values only this cash window, and
only as a tie preference; it assumes a unit of operating cash and a
unit in the personal wallet are interchangeable at the endpoint. It
does not identify firms' actual preferences or encode asset resale,
risk, debts, strategic lenders, other horizons or the next tender.
Empty pure support does not mean no simultaneous mixed response or
a market shutdown. This study does not demonstrate extinction,
survival, a causal liquidity effect, or a verdict on Land. The
outside/held options, failed work, and active states with zero
capacity remain explicit in the receipt. No new empirical observations
are used.

**Reproduction.** The [archive](../studies/archives/competition-purpose-cp140-owner-cash.zip)
includes exact paired scores, exhaustive masks, fully dated ledger
checks, independent cash/component reconstruction and standalone Lean
arithmetic. All 4,320 canonical candidate cells, 34,176 literal
attempts, 16,640 literal tickets and 30,432 physical dispositions are
checked, with no second ledger call per objective. The 80,832 paired
calls/434,304 dated rows stay within the registered scope. Run
`python studies/verify.py python` and `python studies/verify.py lean`;
the 42-byte format and direct commands are in the archive's execution
note. Lean proves local accounting cancellation, signed expectation
scale and ordering; it does not prove the enumerated game or an
empirical claim. CP138's complete binary placebo, earlier comparisons,
and raw dated ledger digests reproduced before interpretation.

**Decision.** Close this endpoint comparison without another
preference, horizon or mixed-strategy expansion. The next question is
whether a distinct primary source makes the timing-to-liquidity
measurement observable. [Next prompt](../prompts/140-next-research-step.md).
