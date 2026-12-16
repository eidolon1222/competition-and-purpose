# CP311: A little flexibility did not produce a middle policy

**Question.** How many incumbent successes must a refit be allowed
to lose in training before it finds a better pair? Start from
[CP310](protected-offset-repair.md), where losing zero training hits
left only the incumbent. Change only the permitted number of training
losses, and test the resulting choice on the same held omission
structures.

[Registration](../configs/offset-loss-allowance.json) fixes the 46,084
synthetic selector histories, the two entire held structures, four
sunk measurements and 21 possible two-offset additions. Train on the
other structure using the held fold's original four offsets. Loss
means an incumbent exact joint hit the candidate does not retain;
histories already hit by the base cost no losses or repairs. Select
the pair with most training repairs allowed by the integer loss cap,
breaking ties by the actual sorted offsets. The held histories never
choose the allowance or the pair. Every pair costs at most 3 units;
equal cap does not imply equal spend.

## Exact synthetic results

**The policy jumped from locked straight to [6,9] under both
surcharges in both folds.** Earlier allowances admitted alternatives,
but no intermediate pair earned enough training repairs to be chosen.
With uniform prices the incumbent [6,9] was already unrestricted:
every allowance gave the same pair and held outcomes.

| Held fold / surcharge | Locked pair below threshold | First allowance selecting [6,9] | Training repairs at switch | Held joint wins / losses vs locked |
| --- | --- | ---: | ---: | ---: |
| Paired / offset 6 | [9,12] | 46 of 282 incumbent training repairs | 282 → 560 | 264 / 32 |
| Paired / offset 9 | [6,12] | 52 of 374 | 374 → 560 | 194 / 38 |
| Separate / offset 6 | [9,24] | 40 of 234 | 234 → 462 | 328 / 70 |
| Separate / offset 9 | [6,24] | 42 of 312 | 312 → 462 | 236 / 66 |
| Paired / uniform | [6,9] at every allowance | 0 of 560 | 560 unchanged | 0 / 0 |
| Separate / uniform | [6,9] at every allowance | 0 of 462 | 462 unchanged | 0 / 0 |

At each nonzero switch, spend rises from 2 to 3, not from 2 to 2.
The first allowance reaching the unrestricted **score** always
equals the first allowing the unrestricted **pair** here; a separate
tie fixture shows why these need not agree. There were no training
top-score ties in the six registered cells. Each surcharge's training
frontier consists solely of the locked and unrestricted pairs
when comparing losses and repairs. Uniform costs give a singleton
training frontier. These are training criteria, not welfare or
price-normalized coverage.

The first new pairs in the four surcharge cells were [3,9] with
loss 14 or 36 for surcharge 6, and [3,6] with loss 22 or 36 for
surcharge 9 (paired, then separate). They repaired 268/198 and
352/276 training histories respectively, below their incumbents.
There were 60 feasible-menu phases but only 10 selected-pair
ranges across all six cells. The archive covers every allowance
including intervals with no policy change. Across the four
switches, choice and attained-hull totals rose, joint totals
rose but some prior hits were lost, and the sign-class view had
all ties, not cancellation between wins and losses. Exact
four-view totals, integer phases and match tables against locked
and hard-filter are in the archive. The held-best displayed range
is hindsight only; it is not an allowance recommendation.

## Worked case and limits

In paired with offset 6 surcharged, allowance 14 lets [3,9] enter,
but its 268 training repairs do not beat [9,12]'s 282. At 46 the
optimizer selects [6,9], which repairs 560 in training. In the held
depth-two screen `conditioned/odd_even/2` at prefix [21,2], the
missing row `(16,-2,0)` requires offset 12. The refit loses it;
[9,12] had it. In another held depth-two screen
`conditioned/block_complement/4` at prefix [1,2], only pairs
including offset 6 recover `(7,-2,6)`. The refit recovers it;
the incumbent did not. One budget can improve totals while harming
particular histories.

**Lean:** the incumbent is feasible at zero; loosening the allowance
adds choices, so an optimal training score cannot fall. The finite
counterexample improves the training optimum and loses a held hit.
This is not a proof of Python refinement. **Model computation:**
realized selection and changes in this finite synthetic census.
**Empirical evidence:** none added. Both structures share a generator;
loss is a count of histories, not real harm. A pooled allowance may
concentrate losses in one training subgroup. This neither measures
welfare or actual prices nor establishes or refutes Land's claim.

Exact CP310 replay byte-matched all three anchors. An independent
grouped calculation checked all 126 candidate scores/losses and
checked each of the 2,230 integer allowances across the six cells,
covering all 60 feasible-menu phases. The independent literal audit checked all
21 candidate views for 384 inherited histories (8,064 held
checks) and 8,064 opposite-base training mask bits. Every matched
switch keeps a deterministic first held joint win and loss witness.

```sh
python3 studies/verify.py python --archive-shard latest-protected
python3 studies/verify.py lean
```

See [validation](validation.md),
[archive](../studies/archives/competition-purpose-cp311-offset-loss-allowance.zip)
and the [next protocol](../prompts/311-next-research-step.md).
