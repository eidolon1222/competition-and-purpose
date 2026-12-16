# CP310: Exact incumbent protection can prevent every refit

**Question.** Can a larger measurement budget produce a better fitted
pair without giving up any exact joint success of the incumbent on
training? Test the rule on all 46,084 linked synthetic selector
histories. These are modeled observations, not real measurement data.

[Registration](../configs/protected-offset-repair.json) fixes the same
two held omission structures, original four offsets in each, and 21
possible two-offset additions as [CP309](priced-offset-repair.md).
Each policy has exactly two new slots and cap 3; all 21 pairs are
affordable. The **locked** policy keeps the CP309 cap-2 joint pair,
the **unrestricted** policy uses the CP309 cap-3 joint pair, and the
**protected** policy scores only candidates retaining every exact
joint row-set hit of the locked policy on the opposite-structure
training histories. All pairs automatically retain hits already
covered by the four fixed offsets. The score is additional joint
repairs, with ties broken lexicographically by actual sorted offsets.
Nothing in selection uses the held hits.

## Exact synthetic results

**The protection filter left only the incumbent in all six cells.**
At either surcharge, protected and locked spent 2 and recovered
exactly the same histories; the unrestricted pair [6,9] spent 3.
With uniform costs all three policies spent 2 and were identical.
The two actual folds contain 22,320 paired and 23,764 separate held
histories. Each is the other fold's training structure.

| Held fold / surcharge | Protected training hits (incumbent) | Only retained pair | Protected / unrestricted exact held repairs | Unrestricted wins / losses vs protected |
| --- | ---: | --- | ---: | ---: |
| Paired / none | 23,674 | [6,9] | 456 / 456 | 0 / 0 |
| Paired / offset 6 | 23,396 | [9,12] | 224 / 456 | 264 / 32 |
| Paired / offset 9 | 23,488 | [6,12] | 300 / 456 | 194 / 38 |
| Separate / none | 22,270 | [6,9] | 566 / 566 | 0 / 0 |
| Separate / offset 6 | 22,042 | [9,24] | 308 / 566 | 328 / 70 |
| Separate / offset 9 | 22,120 | [6,24] | 396 / 566 | 236 / 66 |

Across the two held folds, the hard constraint retained 102 incumbent
hits that the unrestricted change would lose under surcharge 6, but
forwent 592 new hits. Under surcharge 9 the trade was 104 retained
against 430 forgone. Protected vs locked shows **no** held loss or
gain in any view; this is a consequence of choosing the same pair,
not evidence that a different protected pair would transfer. There
was no training tie between retained contenders; the lexicographic
rule was exercised with a separate tied fixture.

The unrestricted choice/joint/attained-hull win:loss counts are
256:40 / 264:32 / 268:32 (paired, offset 6);
192:42 / 194:38 / 194:38 (paired, offset 9);
322:32 / 328:70 / 334:46 (separate, offset 6); and
232:28 / 236:66 / 244:46 (separate, offset 9).
Every remaining matched history ties, and every sign-class comparison
ties. The archived report includes all three matched contrasts,
all four held views and counts by scoring basis and omission order.

A nondeployable oracle allowed to select a different affordable pair
for every held history could repair 512 paired and 648 separate
baseline misses. All price profiles have that same ceiling at cap 3.
This is not a fitted policy or an identification guarantee; neither
selected static pair reached it under any profile.

## Worked case and limits

In paired, with offset 9 surcharged, the held depth-zero screen
(`conditioned/odd_even/4`, empty prefix) misses two rows:
`(7,-10,2)` and `(13,-10,2)`. The incumbent [6,12] is the only
pair that recovers both. The larger cap does not remove that option;
unrestricted [6,9] simply fails it. Conversely, in the paired held
depth-four screen (`conditioned/block_complement/4`, prefix
[1,2,3,5]), the missing row `(10,-2,6)` requires offset 9, so [6,9]
wins and [6,12] fails. In training for the same price and fold, the
separate depth-zero screen with the same tag/prefix as the first
example also misses `(7,-10,2)` and `(13,-10,2)` with the paired
base, again requiring [6,12]. The archived witness identifies
both the training and held history; this does not establish
independent transfer to another generator.

**Lean:** the feasible incumbent survives its filter, and any policy
selected from the filter keeps the incumbent's hits on the declared
set. The archive's separate finite counterexample improves training
hits from one to two while losing an incumbent hit on a held row.
This is a proof about the stated predicate, not a refinement proof
about Python. **Model computation:** the filter collapses to the
incumbent in this registered census. **Empirical evidence:** none
added. The folds share a generator, prices are synthetic, exact
view preservation is not welfare, and the comparison does not provide
a new equilibrium or a direct adjudication of Land's broader claim.

The archive replays the CP309 report byte for byte and checks both
CP309 anchors, including all held view totals and cross-cap paired
comparisons. It checks all 126 candidate-cell training outcomes with
a separately implemented grouped calculation and audits every pair
on 384 predetermined histories: 8,064 held-view comparisons and
8,064 opposite-base training mask bits. No protected held loss was
available for the targeted diagnostic. The audit is a bounded
cross-check, not an external incidence estimate.

```sh
python3 studies/verify.py python --archive-shard latest-protected
python3 studies/verify.py lean
```

See [validation](validation.md),
[archive](../studies/archives/competition-purpose-cp310-protected-offset-repair.zip)
and the [next protocol](../prompts/310-next-research-step.md).
