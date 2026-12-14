# CP265: One menu transfer triggers the gap, another strands a fixed portfolio

**Question.** Moving a band edge in [CP264](price-band-edge-sensitivity.md)
moved six maximum-price-6 menus at once. Is all that movement
necessary to force an extra menu under paired omission?

**Design.** Test each of the 64 subsets of those six menu labels
under the same 36 report arms, five distinct positive rival-mask
families including common, and 40 labeled omission events. For
each subset move only its labels from B's low band to its middle
band. Keep A, the actual menu catalog and all reports fixed. The
empty and full transfers are CP264's two threshold partitions;
interior transfers divide equal maxima and are abstract policy
variants, not price thresholds. Both omission policies get exactly
the same menu and report opportunities under each variant.

## A unique trigger for the gap

Among the 24 no-quote arms and the common portfolio, the paired
formula is strictly stronger **if and only if [1,3,5,6] moves**.
In every one of those 32 variants, the paired minimum is exactly
one menu above the separate minimum. In the other 32, the two
feasible sets agree. In all 12 exact-D arms there is no split or
minimum change, and the same four menus remain sufficient. Across
the four non-exact-D raw families, each of the 192 one-move edges
was checked: 32 switch on both indicators and none switch them
off. The exact-D family has no switches. This is monotonicity of
the **gap in this cohort**, not of the optima themselves or of
portfolio cost under arbitrary menu changes.

| Transfer policy | Common separate minimum / ties | Common paired minimum / ties |
| --- | ---: | ---: |
| No change | 14 / 8 | 14 / 8 |
| Only [1,3,5,6] | 13 / 12 | 14 / 24 |
| Only [1,4,4,6] | 15 / 4 | 15 / 4 |
| Only [2,3,4,6] | 14 / 8 | 14 / 8 |
| All six | 14 / 6 | 15 / 6 |

The gap is measured between policies **under the same transfer**.
Moving only [1,3,5,6] creates a one-menu gap by lowering the
separate minimum, not by increasing the paired minimum above the
original 14. In the common worked case, A-family omission 4 and
middle-band B omission 11 leave only **[3,3,3,6] or [3,3,4,5]**.
The other 22 menus meet every separate clause but miss that
paired clause. With all six transferred, the same event leaves
only [3,3,4,5].

## Equality does not protect a stale portfolio

In the two pinned known/no-quote full-list arms, all 24 original
paired-robust reports remain paired-robust under the full menu set
across the entire grid. On the *unchanged* original common 14-menu
portfolio, however, all 24 are lost in 48 of the 64 policies. This
includes 16 policies where separate and paired still agree. For
example, moving only **[2,3,4,6]** leaves both minima at 14 and
eight common optima per policy, yet that formerly valid choice
no longer passes. The equal minimum counts do not guarantee that
the identity of feasible portfolios is preserved. In the weak
arm, the first trigger-only loss corresponds to a held trace
where C was paid 3; only event 23 eliminates all of the fixed
portfolio's surviving rivals there. No report or payment was
changed to produce that comparison.

## Verification and limits

Two implementations agree on all 320 family-by-transfer cases,
640 exact solves with every tie, and 960 family-edge comparisons.
The maximum per solve was 49 search nodes or 2,517 independently
enumerated subsets. Both CP264 endpoints match all exact optima
and 8,640 inherited per-label membership receipts; 588 distinct
literal replays independently refilter the outsider menus at the
preregistered endpoints and singletons in three arms. Sixteen
focused Python tests and eight Lean 4.19.0 declarations verify
replay and narrow support/chain lemmas. Lean does not prove the
numerical optima or that real prices follow these groupings.

The strongest objection: changing an abstract classification in
one fixed report model is not a measured risk, observed outage or
market intervention. Counting menus does not estimate money or
welfare, and does not settle Land's historical claim.

Reproduce from the repository root with Python 3.11+ and Lean 4.19:

```sh
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard latest
python3 studies/verify.py lean
```

[Config and source pins](../configs/partial-band-transfer.json) ·
[Reproducible archive](../studies/archives/competition-purpose-cp265-partial-band-transfer.zip) ·
[Next study](../prompts/265-next-research-step.md)
