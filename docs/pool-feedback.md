# CP298: what changes when a bought report leaves the pool?

CP297 compared freezing an entire starting priority list to updating
the candidate pool and the score after each purchase. CP298 separates
those decisions. The new **pool-only** rule recomputes the scores on
the remaining candidate set but holds the original sampled maxima
fixed for ranking. Every purchase still discloses both actual losses
and those values do enter the certificate. Holding the ranking inputs
fixed is not withholding an observation from the interval estimator.

## Design

The registration fixes the exact CP297 base, inherited matched
minus-two roster, tiers, budgets and operation ceilings before the
main replay. Each policy starts with five identical reports and adds
1, 3 or 5 distinct report pairs, one charge per pair:

- **Frozen:** rank once with the starting pool and starting maxima.
- **Pool-only:** rerank the remaining candidates with starting maxima.
- **Full:** rerank the remaining candidates with current sampled maxima.

All three use the same potential-drop and cap-excess score. For each
schedule the drop is the positive part of the candidate cap minus the
largest of the scoring floor and other remaining caps. The excess is
the positive part of the candidate cap minus that floor alone. Prioritize
larger maximum drop, total drop, maximum excess and total excess, in
that order; finish with lower report index. The old index and raw cap
policies remain matched controls. Compare report-conditioned caps
(`screen`) and uniform support caps (`support`) separately.

Certification uses exact sampled losses to set each schedule's lower
bound, and the maximum of that bound and the remaining caps as the
upper bound. Subtract the other schedule's bounds in opposite order,
then shift by the difference in known baseline maxima. Exact identity
at zero weight is a structural control, not a discovery. Full census
truth is used to evaluate the certificates, not to choose extra reports,
except that the supplied conditioned caps already depend on modeled
information. The paired intervals use rectangular bounds; their
corners need not describe jointly attainable worlds.

## Exact finite results

All 63,840 matched pairs ran in both cap tiers, giving 127,680 case-tier
inputs, 638,400 paid selections, 11,491,200 nominal candidate scores
and 383,040 budget cases per contrast. The predecessor result bytes
matched exactly; the literal scorer and its independently computed box
corners matched on all 2,880 predetermined case-tier inputs. Full census
truth contained 624 negative, 460 positive and 62,756 zero effects;
51,072 pairs had positive weights.

**Removing purchased candidates from ranking explained all the observed
changes.** Pool-only and full chose the same five reports in the same
order on every input, and their intervals also matched at every tested
budget. Freezing the whole order did not always match:

| Conditioned tier, pool-only vs frozen | +1 | +3 | +5 |
|---|---:|---:|---:|
| Different ordered prefix | 0 | 32 | 32 |
| Different purchased set | 0 | 32 | 16 |
| Strictly narrower interval | 0 | 32 | 0 |
| Crossing intervals of equal width | 0 | 0 | 16 |
| Different zero/unknown/sign classification | 0 | 0 | 0 |

At +5, the other 16 reordered prefixes bought the same final set.
At +3, all 32 strict improvements raised the lower endpoint without
changing the upper endpoint. At +5 the 16 crossings raised both
endpoints, so neither interval contained the other. The uniform-cap
tier matched the original index order in all three policies and both
controls. None of the observed differences made a strict sign
identifiable.

| New exact zeros vs initial panel, conditioned tier | +1 | +3 | +5 |
|---|---:|---:|---:|
| Index control | 0 | 0 | 0 |
| Raw cap control | 64 | 168 | 376 |
| Each same-score policy | 192 | 376 | 508 |

At +5 each same-score policy still left 9,764 cases in the screen
tier unknown. In that tier, every policy missed a realized maximum
on at least one schedule in 136 pairs: 128 on the conditioned basis
(96 positive-weight and 32 zero-weight) and eight on the raw basis
(all zero-weight). A miss means no purchased report attained that
schedule's peak. The new zero counts are not nonzero certifications.

### Worked case

In the conditioned lower/upper split with weight one-half and exact
key `[[0,"separate",0],1049088,1768031,16,512,0,-2]`, the shared initial
reports are 0, 1, 2, 3 and 12; the starting interval is [−8, 6]. All three
policies first buy 20 and then 21. Pool-only next buys 18, while frozen
buys 4. At +3 their intervals are [0, 6] and [−4, 6]; both include the
true zero without certifying it. At +5 the pool-only and full panels
buy 4 and 5 after 18, while frozen adds 5 and 7 after 4. The resulting
intervals [0, 6] and [−4, 2] both have width six. A tighter lower bound
is not a uniformly more informative certificate.

## Lean, model results, evidence

Lean 4.19 verifies eight conditional facts about common first picks,
fresh insertion, equal charges for one extra pick per side, removal
and identical choices under identical remaining pools and held scores.
One abstract example shows that changing a score need not change a
choice, but sometimes can. Three compile-time examples exercise the
statements. Lean does not prove that the matched paths agree without
their premises or that this scoring rule is optimal. Equality of the
tested paths is an exact finite observation, not a general theorem.

The strongest limitation is the conditioned caps: ranking uses bounds
built from the modeled losses, so this is not a blinded trial of a
real acquisition policy. The uniform support control produced no
gain, and the roster and deterministic tie-break can mask ways that
feedback would matter elsewhere. These path contrasts are not an
additive decomposition on common later histories. No new use of
human data, real prices, participant outcomes or empirical causal
evidence. The result supports no claim about neurotypes or their
economic prospects.
