# Independent design review: CP087 renewal

**Prospective only.** I reviewed the [design](dynamic-renewal-design.md)
and [continuation](../prompts/086-next-research-step.md), not a solver,
payoff matrix, proof, or empirical estimate. The design is a useful
finite test if the claims and mechanically testable gates below are
locked before any outcome run.

## Strongest objection: the clock does not model renewal-funded growth

Only the **pilot** invoice can finance the pre-award upgrade. A renewal
invoice enters terminal cash, after the last investment and production
decision. The two dates therefore test whether pilot liquidity can alter
capacity, award and paid renewal, not whether renewal finances subsequent
growth or vendors survive repeated competition. Renewal is one short-run
competitive opportunity, not firm survival. Name the experiment
accordingly. A renewal-funded growth claim would need a later decision
at which cleared renewal cash could affect a new opportunity; that is
outside this design.

## Minimal gates before implementation

1. **Copy and swap.** Fix a rival's *same plan*, common physical input,
   own and rival ordered reports, and tie draw. Run the exact purpose
   plan with the material objective, changing only the evaluator. Demand
   equality of the complete material ledger on every draw, including
   zero-weight draws and off-path reason codes; compare expected
   terminal cash only after that test. Interchanging vendor labels must
   exchange both noise positions and invert the winner encoded by the
   fair tie ticket. It must not merely leave one ticket favoring the same
   position. For M/M versus M/P comparisons use the same labeled role and
   show ranges or paired endpoint support rather than equating distinct
   best responses or favoring one equilibrium.
2. **No information from internal state.** Freeze a buyer function of
   only the two final bits, verified capability levels, and tie ticket.
   Feed equal inputs through runs that differ in objective, audit
   purchase, private balance or sealed plan; awards must be identical.
   State explicitly that a paid check replaces the report before the
   vendor's upgrade rule is called. Guards may inspect that vendor's own
   opening and current balance, never rival cash or latent rival record.
   The accurate-record control must make paying for verification change
   no report for a fixed draw; the fee still changes cash and can change
   downstream funding. Do not silently drop duplicate plans whose
   differences occur only on unreachable histories.
3. **Ledger and eligibility.** Record each vendor's cash immediately
   before and after the pilot debit, any stage-2 clearance, any upgrade
   debit, renewal operating debit, and each final clearance. Lock the
   late stage-5 event order, even though it cannot affect choices
   there. Compare an affordable equality case and a just-unaffordable
   case at each spending boundary. Reconcile buyer and supplier cash
   transfers by invoice ID; costs are separate own debits, not transfers
   to the other player. Assert at most one award and one paid renewal,
   and no reoffer. Refusal, no award and inability are distinct even
   if they all produce zero paid renewal. No replay may fund a cost with
   an award, an uncleared invoice or negative cash.
4. **Freeze the mediation estimand.** Under the same plans and draw,
   report record, upgrade, ordinal rank, award, base and add-on
   affordability, and actual paid production, in that order. The
   policy-relevant timing arm changes **both** vendors' clearance; it
   can change rival rank as well as a focal vendor's cash and capability.
   Also specify a diagnostic focal-only clearance replay holding the
   rival's realized state unchanged, and an investment-off replay with
   otherwise identical inputs. A shift in paid renewal when capability
   is held flat is not attributable entirely to an upgrade. An ordinal
   switch with unchanged award or with unfunded production is not an
   observed production effect. These are controlled model comparisons,
   not an identified natural mediation effect or a strategic response
   to an unannounced timing intervention.
5. **Lock quantifiers.** For the recurrence witness, test the probability
   within **one** mutually optimal M/P pair of the joint event
   `P pilot add-on AND P completed renewal AND P renewal add-on`.
   Require `E[C5_P] >= E[C5_M]` in that same pair, separating
   expected material payoff from any statewise dominance claim. Publish
   raw joint probabilities and cash gaps per supported pair (or exact
   support with their coupling intact), and compute the worst-case
   probability on the full declared support. For each frozen rival,
   specify whether the reported maximum uses only purpose best
   responses or all feasible plans; use best responses for a
   behavioral claim, and label an all-plan maximum as feasibility.
   Do not combine a favorable recurrence event from one pair with a
   favorable payoff from another.

## What the proof could establish

With a common finite plan menu and fixed rival plan and draw law, a
copied purpose plan yields identical material cash to its material
copy. Thus the maximum material expected cash over that menu weakly
bounds the expected cash of the purpose plan. This is a candidate
statement for verification, **not** a theorem about equilibrium
selection, altered rivals, role asymmetry, or future investment. Greater
cash in a different M/P equilibrium is compatible with the bound.
Equally, an award shift can arise because the buyer rewards its own
ranking input even if it would not do so under another allocation rule.
An alternative buyer rule can be a later prospective sensitivity, not
an opportunistic reanalysis of an unfavorable result.

A null failure with the identical frozen rival signals a missing action,
an information leak, or a numerical/accounting bug. A failed
mediation witness retires the specified possibility for this grid. If the paid-renewal shift
persists in the investment-off replay, capability cannot be the whole
explanation; disappearance there does not by itself establish
mediation. A failed
recurrence-and-payoff conjunction retires the specified pure-plan
possibility only; empty pure support remains unresolved rather than
negative evidence about mixed alternatives.

## Finite execution and interpretation

The declared recipes have at most 48 plans each, 2,304 ordered plan
pairs and eight draws per physical recipe pair. Of the 128 hazard and
preference cells, 64 unique physical cells exclude the purpose weight.
Reuse the type-blind ledger on those cells: at most 1,179,648
state-ledger evaluations before opening-feasibility reductions, then
re-score for the objectives and mirrored profiles. Retain the
recipe-to-support mapping if identical trajectories are compressed.
Predeclare how to report ties and empty supports without inventing a
cause for their emptiness.

The sealed plans describe restricted pure normal-form commitments to a
vendor's own recipe, not persuasive promises to the buyer. Checking
mutual best responses in that menu does not verify sequential
rationality, renegotiation, buyer optimization, learning, unrestricted
feedback policies or mixed support. Linked pilot delivery, invoice and
clearance dates, cash available at deadlines, actual upgrades, renewal
awards and paid production would be needed to confront the proposed
links with data. This review supplies none of those observations.
