# CP099: can a buyer's opt-out change the second-order comparison?

CP098 let vendors reoptimize at a posted second price. It held a
funded second offer fixed whenever there was an eligible second
vendor. Here we preregister a single change: the buyer can withhold
that offer before either vendor has to spend on renewal delivery.
This increment is a design, not a ledger run, game solve, theorem,
market estimate, or finding about competitive survival.

## Comparison

Keep the CP098 first-slot award rule, 48 global sealed-plan labels,
held affordable menu in each physical cell, objective profiles, and
eight common weighted tapes. A buyer policy and both prices are
announced before vendors seal their plans. Both vendors have the
same strategy menu and information model, not access to each
other's plan. The buyer policy is an exogenous public cutoff, not
a third player's strategic equilibrium. It can condition only on
whether there is a second candidate, that candidate's already
public capability \(k\in\{0,1\}\), the posted second price, and
the specified belief schedule. The eligibility rule keeps its
existing finalized positive report bits, including possible false
positives, and the first award; candidate identity is
needed for routing but not for scoring. No new signals are made
public. No private motive, plan, vendor balance, raw tape, future payment,
latent production, or first delivery result is an input.

Evaluate eligibility and, if applicable, participation just after
the first-award selection in phase 4, using the end-of-phase-3
state and before any renewal action. First award, first charges,
and phase-5 invoice settlement do not change. If the second
slot is disabled or a second candidate does not exist, do not call the
buyer rule. If the buyer
withholds, do not consult the vendor's mode or budget, reoffer,
substitute work, or move money between accounts. An issued offer
can still be declined or fail the vendor's upfront cash guard;
neither is a buyer withholding. An accepted contract pays only on
base delivery, exactly as CP098; no ex post veto or extra fee.

## Declared buyer rule, not inferred demand

Normalize the incremental outside option to zero. For eligible
offers use \(\hat s=1/2\) for the buyer's stipulated probability of
base delivery if offered. Conditional on base delivery, set the
stipulated chance of an add-on to \(r_k\). Use CP098's **gross**
service values 3 (base) and 2 (add-on), with no value or payment
when delivery fails. Thus the buyer's expected incremental net
value is \(\hat s(3+2r_k-P_2)\). A positive score yields an offer,
a negative score withholds, and exact zero is carried under both
prespecified uniform tie policies (offer at every reached tie,
or withhold at every reached tie). These are two whole public rules;
do not select ties after seeing future events. Arbitrary mixtures
or history-specific choices at ties are outside this first domain.

| Belief schedule | \(r_0\) | \(r_1\) |
| --- | ---: | ---: |
| low | 0 | 0 |
| middle | 1/2 | 1/2 |
| high | 1 | 1 |
| rising | 0 | 1 |
| falling | 1 | 0 |

Rising and falling both matter: capability lowers the vendor's base
cost, but its signal about an add-on is unmeasured. At price 4, a
candidate with \(k=0\) receives an offer under high/falling, is
withheld under low/rising, and is tied under middle. Without a
belief choice there is no unique prediction even at the same
public state. Since failures cost the buyer nothing and
\(\hat s>0\), changing \(\hat s\) alone would not change the
sign. The rule has no rational-expectations or adoption claim.
A realized shortfall is allowed even under a positive score.

## Frozen subset, controls, and reporting

Use the CP098 zero-based physical IDs. The eight core cells are
the full cross of both pilot add-on costs, early/late clearance,
and both first prices at opening vendor cash 4, noisy reports
\(q=3/4\), and upgrades available. This holds a cash constraint
in view and makes public capability potentially vary. IDs are
2, 3, 10, 11, 34, 35, 42, 43. The known CP098 old-witness
settings 61 and 63 are separately reported continuity controls,
not evidence about representativeness. All three profiles are
retained at second prices 3, 4 and 5, which bracket the base
value plus an add-on; prices 1 and 2 are outside this increment.
Preserve existing mirror convention and do not condition on
which cells had qualifying pairs. The profiles are vendor
objectives, not buyer preference classes.

Every optional setup has a paired CP098 fixed-offer comparator
at the **same** \(P_1,P_2\), and a reference disabled-slot
comparator with no \(P_2\), reused across the price comparisons.
Opening buyer cash is 9 ordinary + 5 restricted in every setup.
Never treat this as equal ex-post spending. Show openings,
invoices earned and cleared, seller work costs, actual buyer
outlay by account, gross buyer service, realized incremental
buyer net value, and unused reserves separately. For any true
second clearance at phase 5, the restricted account ends at
\(5-P_2\); otherwise it stays 5. On valid openings, the ordinary
account ends at \(5-P_1\mathbf 1[\mathrm{slot1\ paid}]\).
At fixed plans and tape, the first-slot trace and funding source are
identical across arms. If vendors later change their plans in response
to a publicly announced rule, first-slot outcomes can change
indirectly; report that separately.

Retain fixed-plan comparisons and vendor reoptimization separately
in a later strategic study. Retain all weak best replies, empty pure
support, ties, losses and infeasible actions. Report candidate
unavailable, withheld, offered/declined, offered/cash-short, and
cleared distinctly. Any recurring add-on and cash-parity claim must
hold on the same pair; no averaging between selected equilibria.
Reuse disabled/fixed physical traces if their calculations are
exact, never discard named rule/price rows because some coincide.
No bargaining, displacement of a fixed order, selection among two
second-slot candidates, third order, or endogenized reserve.

## Hand controls and strongest objection

For the pinned CP098 cell 8, plans A0/B35, tape 4, A has the first
offer and declines; B has 3 before renewal. At \(P_2=4\), a
low-belief buyer withholds: B ends at 3 and the reserve stays 5.
A high-belief buyer offers: B can spend 3, receive 4 at clearance,
and end at 4; reserve falls to 1. This is a hand expectation for
the future replay, not an observed buyer response. In the
preregistered upgraded case (core cell 10, A3/B35, tape 4), B has
only 1 after upgrading and can supply base but not the add-on.
The rising rule offers at price 4, so the stipulated forecast is
positive although realized incremental net service is \(3-4=-1\).
The falling rule withholds under the same public history. That
is a safeguard against substituting expected buyer value for
realized value.

The strongest objection is that the cutoff is driven by assumed
beliefs. Actual buyers might incur search or setup costs, bargain,
choose a different supplier, replace an existing order, or buy
more work. To tell those mechanisms apart would require offered
and withheld opportunities, contemporaneous observable signal
quality, posted prices, available budgets, actual outlay, supplier
delivery and liquidity, and evidence about whether unissued orders
were substituted. Conditional exercises like this are not buyer
adoption, empirical calibration, welfare analysis, or a verdict on
Land. [Frozen controls](buyer-participation-protocol.json),
[hand cases](buyer-participation-fixtures.json), and [Prompt 099](../prompts/099-next-research-step.md)
specify the independent literal next step before any payoff calculation.
