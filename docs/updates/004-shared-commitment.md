# Increment 004: a useful contract does not identify a purpose

We gave both players the same chance to post a deposit before a joint
project. If they both opt in and can pay, a player who withholds help can
lose the deposit. We kept a separate choice: spend one unit on a public
delivery that brings the spender no material benefit in this control.
Neither the contract nor the delivery is reserved for a particular type.

## Exact finite result

Across **776** predeclared cells:

- **76** have a funded offer history where mutual contribution is a
  credible project continuation. Only **30** support mutual
  contribution with activation after checking the voluntary offers too.
- **62** support some funded activation in pure equilibrium. One
  must not mistake the remaining activated outcomes for mutual
  contribution. **128** cells admit both offering despite insufficient
  funds to activate.
- **Every** cell also has a pure no-offer outcome. No contract arm
  guarantees cooperation just because some equilibrium cooperates.
- Where detection is perfect, 21 cells support funded mutual
  contribution; at two-thirds detection with no false positives, nine
  do. Neither of the other two evidence settings supports it on this
  grid. These are counts of design cells, not population frequencies.

The [protocol](../shared-commitment-model.md) explains the distinct
offer and project checks and why off-path choices matter. The
[artifacts](../../examples/commitment/) retain ties, unfunded offers,
nonactivation and all distinct on-path outcomes without assigning
probabilities to equilibria.

## A worked example

Take two material types, a budget of 8 each, deposit 3, perfect
evidence and no fees. If the partner contributes, contributing yields
3; withholding earns 5 but forfeits 3, leaving 2. If the partner
withholds, contributing yields 0 while withholding earns 1 but
forfeits 3, leaving −2. So both contribute given an active contract.
Both declining still leads to the ordinary no-contract outcome,
withholding and earning 1; an offer by only one player doesn't buy
access to the contract.

Change just the activation fee to 3. Once it is paid, contributing is
still credible because both possible actions bear the fee. But
contributing under the contract now yields 0, worse than 1 from
declining to activate. Credible cooperation *after* acceptance does
not imply acceptance.

At zero fees, replace one material type with the type that values the
separate public delivery by 1.25 units. Both types can play exactly
the same contract/project choices. The delivery type then pays one
unit for the extra delivery; its partner can copy the cooperation and
keep the unit. This distinguishes a shared material incentive from a
separate purpose in this particular game.

A different objective matters if it changes **project** behavior.
With M/B, B values its own project contribution by 1.5 even without
escrow. If M withholds, B strictly prefers to contribute rather than
withhold, so M earns 5 without an agreement. With an active agreement
and mutual contribution, M can earn at most 3. That refusal option
eliminates funded mutual contribution as a pure equilibrium in **all
19** M/B cells that would have supported it after activation. In
contrast, switching from M/M to M/P changes only the separate delivery
choice: their offer/project supports coincide in all 194 paired cells,
including the no-contract controls. Neither comparison is an
evolutionary or moral ranking of objectives.

## Strongest remaining objection

The ledger assumes a funded and genuinely enforceable deposit. It
models neither who makes it enforceable nor how that institution is
sustained. The financial decoupling of public delivery is an explicit
negative control: it says nothing about whether real delivery earns
trust, renewal, or a market. The game has no survival dynamics,
empirical estimates or claim about motives from observed cooperation.

See [verification](../validation.md) for what was tested and
[formal scope](../../formal/README.md) for the arithmetic that Lean
checks. The [next detailed prompt](../../prompts/004-next-research-step.md)
asks whether voluntary partner renewal makes visible delivery
materially valuable enough for a resource-oriented actor to copy it.
