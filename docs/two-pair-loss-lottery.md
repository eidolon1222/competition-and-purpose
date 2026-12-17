# CP313: Expected subgroup protection is not protection on each draw

**Finite synthetic result.** A two-pair lottery interpolates between
the incumbent and the pooled refit, but only by accepting a chance of
exceeding a subgroup loss limit. The prespecified simple lottery
already gives the same selected policy as the best two-point lottery
at all 24 registered cell-allowances. Searching other supports did not
improve on it here.

## Design

[Registration](../configs/two-pair-loss-lottery.json) retains the
four sunk measurement offsets in each fold, the same 21 two-offset
additions, six training strata and two held structures from
[CP312](subgroup-loss-guard.md). Each pair costs at most 3 units. One
distribution per cell and allowance chooses a fixed pair independently
of histories. Fit on the opposite structure to the held fold; never
use held data to select a distribution or allowance.

For pooled allowance `K`, stratum `g` has cutoff `ceil(K I_g/I)`,
where `I_g` counts its incumbent repairs and `I` sums them. The
condition is imposed on the mean over the draw, not on both supported
pairs separately. Enumerate supports, intersect their seven linear
conditions over weight in [0,1], and maximize expected extra training
joint repairs at the interval endpoints. Collapse endpoints to singletons
and break remaining score ties by support size, lexicographic offsets,
then second-pair weight. The simple policy restricts support to the
incumbent and the unrestricted refit's [6, 9]. We compare the same
locked, pooled and local deterministic policies and the same cap,
not an equal actual-spend intervention.

## What changed in held evaluation?

At the eight allowances that separate the selected locked/local policy
from the pooled refit, randomizing increased expected total held joint
recoveries and reduced expected recoveries in the binding held
conditioned/lower-upper subgroup relative to the local policy.
Choice and hull recovery improved in aggregate; sign-class recovery
did not change. At the other 16 allowances the lottery collapses
to the deterministic local choice. In the two uniform-cost cells,
both zero and full allowance retain [6, 9] at cost 2.

| Fold and surcharge | Allowance | Any subgroup breach on draw | Expected held joint delta vs local | Binding held subgroup delta vs local |
|---|---:|---:|---:|---:|
| Paired, 6 | 46 | 13/42 | +1508/21 | -104/21 |
| Paired, 6 | 152 | 41/42 | +4756/21 | -328/21 |
| Paired, 9 | 52 | 11/42 | +286/7 | -55/21 |
| Paired, 9 | 207 | 41/42 | +1066/7 | -205/21 |
| Separate, 6 | 40 | 5/18 | +215/3 | -25/3 |
| Separate, 6 | 146 | 35/36 | +1505/6 | -175/6 |
| Separate, 9 | 42 | 7/36 | +595/18 | -77/18 |
| Separate, 9 | 218 | 35/36 | +2975/18 | -385/18 |

**Worked example.** Paired surcharge 6 at `K = 46` allows 13
training losses in the binding subgroup, with 76 of the incumbent's
282 repairs there. [6, 9] loses 42 in that subgroup; [9, 12]
loses zero. The lottery buys [6, 9] on 13/42 of draws and [9, 12]
otherwise. It meets the expected allowance exactly, yet the same
13/42 of draws exceed the subgroup limit. Their pooled losses are
46 and zero, so neither draw exceeds the pooled cap. Expected spend
is 97/42, against 2 for the local policy and 3 for the pooled policy.
Overall the lottery gains 1508/21 (about 72) expected held joint
recoveries versus local, but loses 104/21 (about 5) in the binding
held subgroup.

## Verification and limits

A literal rational boundary enumeration independently checked 5,544
support/cell-allowance intervals and all endpoint/tie selections:
2,298 nonempty intervals and 1,834 distinct-pair intervals permitting
a strictly positive mass on both supports. All CP312 deterministic
comparators and numerical anchors reproduce. A 384-history audit
matched 8,064 held pair views and 8,064 opposite-base training fit
bits, including nonsupported pairs. The archived report contains all
five arms, six held subgroup numerators in view order, expected
spend, and pooled, subgroup and union breach probabilities.

Lean proves scaled affine expectations, valid support weights,
endpoint dominance, and that per-draw compliance implies mean
compliance but not the reverse. It does not prove a refinement of
the Python enumerator or establish the synthetic results. The
strongest objection is that the optimizer uses averages and counts
incumbent losses only in this constructed training population. A
draw probability refers to a loss-vector breach under those
training cutoffs, not to the frequency a real individual or held
history is harmed. The cohorts and costs are synthetic, unequal
actual spend can move results, and two-point optimality is not
many-point optimality or an empirical, welfare or causal claim.

[Reproducible archive](../studies/archives/competition-purpose-cp313-two-pair-loss-lottery.zip) ·
[Next: place a limit on per-draw breach probability](../prompts/313-next-research-step.md).
