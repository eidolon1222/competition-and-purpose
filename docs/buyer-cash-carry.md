# CP201: A buyer can afford one price but not the next

**Question.** Does a buyer have the cash to clear an actual final
order, rather than merely qualifying for one under a funding rule?

**Result.** With cash 3, a final price-3 quote can clear and a
price-4 quote cannot. With cash 1 there is no affordable quote in
the registered menu, but a willing buyer's tender can still incur
verification and a seller can buy a kit. Neither case is the same
as the older binary funded/dry switch. This study checks settlement
only; it does not rank strategies or update early equilibrium.

## Which cash is carried

[CP200](buyer-reserve-funding.md) used 4 minus the H3 wholesale
payment as an eligibility signal. **That was not the old ledger's
final buyer balance.** A completed price-3 purchase first leaves 1
of the opening 4, then the retail receipt adds 4 and the dividend
takes 1. The buyer finishes H3 with 4. A price-4 purchase also
finishes with 4 (retail replenishment, no dividend). With no award
there is no payment and 4 remains throughout. All 69 old receipt
tuples reconcile; this interpretation does not change CP200's
numerical results.

CP201 explicitly locks the portion of those four units equal to
the prior payment. The other portion is spendable own cash R.
An outside grant is authorized for G=0 or 3. Draw only the lesser
of G and 4−R; keep undrawn authorization with the outside source.
The resulting opening budget is B=R+min(G,4−R). Spendable, locked
and undrawn units account for the original 4 plus authorization.
This is a new restriction on which cash may be spent, not tracing
fungible dollars or an empirical funding claim.

| Actual H3 receipt | Spendable without grant | Spendable with grant |
| --- | ---: | ---: |
| Paid 3 | 1 | 4 |
| Paid 4 | 0 | 3 |
| No award | 4 | 4 |

For settlement, B>0 opens the tender, even at B=1; B=0 uses the
dry rules. Public B is the same for all sellers. The registered
seller-feasible plans, including kit costs, remain available on
an open tender. Above-budget offers are recorded as buyer-blocked
before choosing from the cheapest affordable offers. If a
selected seller fails, escrow is refunded; a blocked bid never
gets escrow in the first place. A sweep takes the positive
excess over 4 only. This avoids two old-engine failures under
new cash inputs: an unfunded escrow and a negative buyer sweep.

## Verified physical scope

Both grant branches of all 552 charge-1 public prefixes are
retained. At the two new budgets there are 79 full class-budget
states and 25,458 possible named tickets before accounting
compression. A full literal replay on two engines would take
50,916 calls; the registered cap is 18,000. The reduced replay
books 679 component witnesses and 121 held-out controls on each
engine, including cases with a sunk kit, a blocked rival
quote, and a refund after a named tie. Independent literal
accounting matches every booked row's events and balances.
Event-free quote and tie details are reconstructed from the
actual action labels; no public prefix is aliased by an
accidentally equal score. An independent histogram census
verifies the entire named roster count. With 45 old-funded and 35
old-dry controls, worked rows and two intentional old-engine
rejections, the run used **1,856 native calls**. The report
separates reconstructed roster possibilities from actual
literal bookings; neither count is an observed frequency.

| New budget | Physical classes | Named tickets | Paid | Refunded | No award |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 44 | 11,445 | 0 | 0 | 11,445 |
| 3 | 35 | 14,013 | 4,617 | 4,617 | 4,779 |

## Worked transition

After a price-4 H3 award, the grant makes 3 available. At H5,
a fresh seller buying a kit and delivering extra at price 3
receives 3, the household pays 4 to the buyer after delivery,
and the buyer ends with 4 and no dividend. If that chosen
seller fails, escrow returns the original 3; the kit remains
spent, and there is no retail payment. Asking 4 instead is
blocked before escrow, not recorded as a refund. With opening
cash 4, completing the same price-3 work leaves the buyer cash
4 **and** a dividend of 1. Ending cash alone hides that difference.

With grant odds 1/2, a preceding price-4 purchase therefore
leaves a 1/2 chance of being able to afford a later price 3,
but zero chance of affording 4; these are budget thresholds,
not sale probabilities. With neither a grant nor prior
payment, the buyer can open at 4 without outside money.

## Evidence and limits

- **Exact physical model:** reconciled opening sources,
  affordability, escrow, fees, payment and seller custody for
  the stated scope. No H5 pure support, L rescore or H3
  equilibrium was computed. Charge 0 was not rerun here.
- **Lean 4.19.0:** eight audited local claims about cash
  conservation, the cap, refunds and arithmetic; not a proof
  of the ledger program or market equilibrium.
- **Strongest objection:** tying a willing tender to positive
  available cash and locking proceeds are chosen rules. B=1
  still incurs verification even when no permitted bid can be
  paid. The explicitly dry B=1 check keeps buyer cash 1 but
  avoids verification and kit purchase. The rules, funding and
  realized sale rates are not empirically estimated.

[Registration](../configs/buyer-cash-carry.json) ·
[Validation](validation.md) ·
[Replay archive](../studies/archives/competition-purpose-cp201-buyer-cash-carry.zip) ·
[Next experiment](../prompts/201-next-research-step.md)
