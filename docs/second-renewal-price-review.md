# Independent prospective review: CP096 second-order price

**Design only.** I read the locked inputs and derived the seam
expectations and budgets by hand. I ran no ledger, strategy solver, or
new payoff comparison. The [protocol](second-renewal-price-protocol.md)
asks whether the fixed second order's posted margin matters when its
availability is preserved; it does not identify a buyer demand curve.
The [next prompt](../prompts/096-next-research-step.md) correctly limits
the next increment to literal checks.

## Reachability and account checks

These are constructive inputs, not executed results. Assume both
capabilities zero, tie ticket A, and no verification unless specified.
CP089 recipes 1 and 2 have no pilot add-on and respectively choose
base and prefer-add-on; 24, 25 and 26 buy the pilot add-on and choose
decline, base or prefer-add-on. One can reach the locked stage-3
seams without adding a liquidity injection or selecting an out-of-menu
recipe:

| Hand seam | One feasible input witness before any repricing |
| --- | --- |
| Default, disabled, true positive | Cash 5, cost 2, early, accurate; A25/B26. Both have 3 before renewal. |
| No first offer | Cash 5, cost 2, late, accurate; A1/B2. Both finalized bits false, B has 3. |
| Other report false | Default setting and recipes, but accuracy 3/4 with only B flipped. B really delivered at pilot but has a negative record. |
| First declines | Default setting, A24/B25. The first offer is not an earned invoice. |
| Cash cutoff | Cash 4, cost 2, early, accurate; A25/B26. Both have exactly 2, so the first can pay base and the second cannot buy its add-on. |
| Base unfunded | Cash 5, cost 2, late, accuracy 3/4; A1/B26 with just A flipped. A's positive bit is noisy, and its cash 3 suffices for base. B really delivered at pilot but has only 1. |
| False-positive second | Cash 5, cost 1, late, accuracy 3/4; A25/B2 with only B flipped. A has 2 for base; B has 3 for base with add-on, but had no real pilot add-on. |
| Second declines | Default setting, A25/B24. There is an offer but no receipt. |

The default state is reused in the enabled true-positive and disabled
groups. The other seven groups are listed separately. Derive each trace, rather than
writing seam cash into an otherwise inconsistent ledger. Only a
cleared second invoice contributes `P2-cost` to the second seller.
For cost 2 this gives −1, 0 and +3 at prices 1, 2 and 5; for cost 3
it gives −2, 0 and +2 at prices 1, 3 and 5. A false-positive pilot can
lead to a real paid second add-on but not real repeat delivery.
The first-decline, no-offer, other-negative, unfunded and
second-decline rows leave the appropriate invoice absent.

The restricted buyer balance is 5 minus the cleared second price and
is never used in the ordinary account. The ordinary ending balance with
both pilots cleared is 5 minus the cleared first price; it is 5 when
the first declines and otherwise 0 in paid hand cases (first price 5).
Check the two balances, invoice IDs, settlement stages, ownership, and
amounts separately on each path. The next implementation should reject
all six invalid enabled prices before an invoice or any cash effect,
and not conflate `null` for disabled with an enabled zero price. All
18 registered traces and three scalar price cases agree with these
rules. The scalar prices produce 4, 5 and 6 against the constant 5;
the equality is not a proof of a best reply in the whole game.

## Receipt reduction and computation

The affine coefficient counts only tape mass where that role's
**second** invoice clears, including base-only. Both role slopes are
nonnegative integers at most 32 with sum at most 32, so two bytes per
pair suffice. Keep the cash expression signed until verification of its
exact reconstructed terminal amount; a negative incremental cash
change is not an invalid terminal balance. A different price of a
paid invoice changes both its earned and cleared face amount, seller
cash, and restricted buyer cash. A changed price with no invoice
does not change cash. Production and first-slot flows do not depend
on the new face amount for a fixed sealed plan.

The bounds check: 64 physical cells contain 115,200 held pairs and
921,600 weighted-tape slots; allocate one shared base path and one
equal-price continuation each, not five repeated sweeps. There are
320 enabled cells (64 equal-price, 256 changed), plus 64 one-slot
comparators, with 230,400 slope bytes, 276,480 support bytes, and
184,320 qualification bytes. The independent spot check budgets
3,072 base tapes and 15,360 literal repricings. The changed-price
qualifier selector has at most 512 rows and 4,096 additional base
tapes; preserve the distinction between unique base tapes and
repriced traces. Retain every tie, empty support, lost qualifier,
and membership change even when counts tie. The cash gap and joint
event must occur on the same pair. Check all allowed deviations,
not only B25 in the former CP095 pair.

I verified the retained CP095 ZIP and member pins, the hand-case SHA,
and the prose hash. The JSON now identifies the prose bytes by path
and hash, separately from its own transport or the upstream archive
member pins. No predeclared arithmetic or feasibility blocker was found.

**Strongest objection.** Even with a separately funded, always
posted second offer and equal opening wealth, price changes buyer
spending and changes which commitments sellers choose. The model
does not show that a real buyer would still post either price, that a
firm survives, or that a motive is identified by its choice. A
fixed-plan affine receipt identity is not a claim about optimized
behavior between tested prices.
