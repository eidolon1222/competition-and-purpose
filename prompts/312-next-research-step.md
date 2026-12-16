# CP313: Can an expected-loss lottery interpolate safely?

Use only SofiyaGithub authenticated as eidolon1222, the authorized
cloud, and the existing safe fast-forward research branch of
eidolon1222/competition-and-purpose. Read all reservations and current
refs and Actions before work. Read AGENTS.md and the advisory agreement.
Reproduce [CP312](../docs/subgroup-loss-guard.md):

    python3 studies/verify.py python --archive-shard latest-protected

CP312 found a local training guard delayed the same all-or-nothing
refit. It won in the binding held subgroup at a cost in total held hits.
Examine whether randomizing once per independent draw over two fixed
pairs can improve the expected tradeoff without hiding realized risk.

Preregister the same two held folds, six training strata, four sunk
offsets and 21 possible two-offset additions, same cap 3 and prices.
Use the exact CP312 locked and two deterministic policies at matched
allowances. In the four surcharge cells use K=0, K=first pooled switch,
K=last allowance before the local switch, K=first local switch, and K=I,
deduplicated and all fixed from training. Include uniform no-change
controls at zero and the endpoint. Choose one common lottery per
cell and allowance using training only; its public or unpredictable
draw is independent of every history and chooses a pair of exactly
two slots affordable at cap 3. Compare deterministic and expected cap
rules; don't compare equal cap as though it implied equal spend.

First enumerate all two-point supports (including singleton pairs).
For each support, solve the exact rational interval for mixing weight
from the pooled and all six subgroup expected-loss inequalities at
that K, maximize expected training repairs at its endpoints, and
tie-break deterministically. Compare incumbent-plus-unrestricted
as a prespecified simple lottery, and the best two-point lottery.
Do not claim global optimality over arbitrary many-point lotteries
unless separately proved. Independently validate the intervals,
endpoints and ties by explicit rational constraints. Preserve empty,
zero-score-gain and deterministic controls and verify exact CP312
anchors. Report both expected global/subgroup held results and
probability of a drawn pair exceeding its realized pooled or any
subgroup allowance. Expected compliance is not per-draw compliance.
Do not use held outcomes to pick supports, allowances or draw weights.

In Lean state affine expected loss and score, endpoint monotonicity on
an interval, bounds on support weights and an explicit finite example
where expected compliance holds but a draw violates a cap. Distinguish
formal math from finite synthetic results and no empirical evidence.
Keep 300-second standalone and 810-second lane caps, original
selectors and coverage. Earn exact-tree independent review, all
local checks and exact hosted receipts before reporting verified
publication; no non-fast-forward or unrelated changes.
