# CP138: The later score makes final-tender response selection-sensitive

**Exact finite result.** [CP137](continuing-tender-late-response-design.md)
held the H3 market fixed and let both sellers choose for one of two
evaluation dates. Moving financed capacity from H3 to after the same
no-order upkeep/expiry date changes at least one supported opening in
every one of the 288 reached histories, at both weights. The previous
statement that the tagged seller B's supported score is unique is
not invariant to this scoring choice. No earlier strategy is solved.

| Exact quantity | Weight 0 | Weight 3 |
|---|---:|---:|
| Canonical opening memberships: H3 → after L | 280 → 416 | 184 → 288 |
| Canonical opening memberships added / removed | 304 / 168 | 200 / 96 |
| Literal history-opening memberships: H3 → after L | 1,808 → 3,932 | 1,448 → 2,164 |
| Histories with more than one supported B score: H3 → after L | 0 → 28 | 0 → 100 |
| Canonical keys with more than one supported B score after L | 12 of 40 | 16 of 40 |
| Canonical retained openings whose work correspondence changes | 64 | 40 |
| Canonical supported openings with D staying outside after L | 24 | 16 |

All tested histories still have some pure support. None of the
supported openings have no award, at either endpoint. Outside D is
not a no-award outcome: B can still bid and win the funded tender.
Nor is a funded award a completed purchase when selected work can
fail. The fixed kit/floor/base D policy with committed execution
continues to give exactly the **lower endpoint** of B's supported
score set at all histories and weights. That includes all singleton
cases; at the multiple-score histories it misses the upper endpoint.
No score interval is treated as a probability or used as an earlier
continuation value. Canonical and literal counts are not frequencies.

## One change you can check, plus an adverse control

Take fresh origin, cap 4, extra cost 1, B cash 4 with no carried
kit, and weight 0. When both bid base at 3 with kits, that opening
remains supported. On B's winning ticket, execution and failure both
give B capacity 2 at H3. B has cash 4 versus 2, so the common next
charge and kit expiry leave capacity 1 versus 0. At H4, B now
executes strictly on its ticket; D can still execute or fail on its
own ticket because its post-L capacity is zero either way. B scores
1/2 across the two fair tickets and D scores zero.

At this same history, B kit/floor/base vs D **waiting** was not
supported under H3 scoring but is supported under H4. B executes its
sole funded ticket and gets capacity 1 after L. With H3 scoring, D
can switch from waiting (capacity 0) to its kit floor bid (expected
capacity 3/2). With H4 scoring that deviation scores 0, and all
other legal deviations against B's bid also score 0. B's capacity
1 is the H4 maximum, so neither seller has a strict profitable
deviation. B's H4 score set here is {1/2, 1}; fixing D at the kit
floor with execution only gives 1/2. At weight 3, the same base vs
wait pair is not supported at either endpoint. An adverse **null
ticket** from both waiting was legal but unsupported at both
endpoints and weights: cash 3/2 goes to 2/1, both firms stay active,
both have capacity 0 after L, and there is no account of a sale.

**Strongest objection.** This is a joint accounting/evaluation-date
change, not an intervention that identifies the separate effects
of payment and kit expiration. With no order on L and no terminal
credit for retained owner cash, D can be indifferent among some
routes that would not be equivalent under another objective.
Support is an exact set of possible stable pure openings for this
criterion, not a forecast of reduced competition, supplier exit,
survival or a general conclusion about Land.

## What was checked

The full ledger path reconstructs 34,176 literal attempted openings,
14,496 legal openings, 16,640 tickets (2,848 null) and 30,432 physical
dispositions over 32 H2 roots. It pairs H3 and H3+L for every legal
branch, checks individual opening funding decisions, exact earlier
postings with only reserve prefunding normalized, every older firm
at L, and both endpoint scores of the nonselected seller on every
selected work toggle. The 248 repeated keys must match the complete
normalized physical and scored matrix, not just a headline.
80,832 calls and 434,304 dated rows are below the registered limits.
Legacy controls and replay are separate. CP130's 16 willingness
controls and CP136's nine boundary controls reproduce. The entire
CP134 H3 matrix and supported scores, ties and held D benchmarks
match, as do CP136's projection and literal posting digests.

The independent standard-library oracle imports no production
code. It reconstructs the earlier H2 edges, all complete H3
normalized matrices, the H4 accounts and every unilateral
capacity-score comparison, and matches 4,320 compact cells and
16,640 raw-rank bytes. Eight Lean 4 declarations check local score
scaling, a fair-ticket arithmetic identity, best-response conjunction,
charge threshold and hand cases only; they do not prove Python or a
market result. This study contains no new empirical evidence.

[Archive](../studies/archives/competition-purpose-cp138-late-response.zip) ·
[Registered lock](../configs/continuing-tender-late-response.json) ·
[Validation](validation.md) · [Next prompt](../prompts/138-next-research-step.md).
Reproduce with `python studies/verify.py python` and
`python studies/verify.py lean`. The archive contains the compact
format, source replay and complete receipt. No new date or retained
owner-cash tiebreak has been tested here.
