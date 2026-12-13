# CP230: payment order changes who gets paid, not necessarily how many

[CP229](prefix-cash-ledger.md) stops an already spent credit from paying a
second bill. CP230 holds the cash and claims fixed and changes only which
claim is tried first. It also checks whether counting paid claims instead
of identifying them hides the difference.

**Worked example.** With 100 units available, both claims cost 60. Urgency
pays A, worth 9 material units and 2 purpose units. Ranking by the fixed
sum of those values pays B, worth 5 material and 11 purpose. The combined
score rises from 11 to 16, while material value falls from 9 to 5. Both
orders spend 60, pay one claim and leave 40. They differ in who gets paid
and in the two measured objectives, not in how much they spend.

## Matched design and finite result

Each of 64 settings holds the menu, credit timing and usable amount, and
arrival slots fixed. Replay arrival order, descending declared urgency,
and descending fixed material-plus-purpose score on that same setting.
Both claims are tried at the day-2 deadline, including after a failed
first attempt; ties use arrival order. The retrospective trace can record
a later credit, but it does not fund either overdue claim. There is no
deferral or optimization over subsets.

Across all 192 policy evaluations, each policy pays neither claim in 24
settings, one claim in 32 and both in 8. Despite those identical counts,
at least one policy changes the paid set in 11 of the 64 matched settings.
Arrival differs from urgency in 8 and from score in 8; urgency differs from
score in 6. In those six, score raises the stipulated combined value but
lowers material value relative to urgency. Counts are for this registered
grid, not estimates of population rates or the optimal policy.

The fully funded settings pay both claims in all orders. With equal
urgency and equal score, both rankings follow the arrival slot: reversing
the slot can change the recipient without creating a score difference.
At 40 available in the unequal-cost case, the scored first claim costs
80 and fails; the second costs 40 and is still attempted and paid. A
credit arriving after the deadline changes the retrospective balance, not
that day's settlements. The public and private signals are held throughout.

## Verification and limits

The adapter uses the archived CP229 accounting code unchanged. An
independent literal oracle matches all 504 prefix events. Fourteen
focused Python tests and ten audited Lean 4.19.0 declarations check
deadline admission, remaining balance, equal opportunities, and concrete
order examples. Lean proves conservation and expenditure bounds for the
two-step debit model; it does not verify equivalence to the Python adapter
or the declared values and urgency.

The result assumes exactly two indivisible requests at a fixed deadline
and uses stipulated payoffs, not actual supplier benefits. A real queue
can include contractual priority, missed-deadline costs, unknown values,
partial payment or mutually exclusive opportunities. A score that improves
the sum in these cases need not maximize it elsewhere, especially when
several lower-ranked claims could fit together. No new empirical observations,
financing or game changes; the observed register fixture is unchanged.

[Registration](../configs/matched-cash-payment-order.json) ·
[Offline source, Lean and exact report](../studies/archives/competition-purpose-cp230-matched-cash-payment-order.zip) ·
[Next study](../prompts/230-next-research-step.md)
