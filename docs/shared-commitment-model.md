# Shared commitment: contract access is not purpose

**Claim ID CP-G01.** A voluntary, shared escrow can make cooperation
credible in a finite project. Does a resource-oriented actor copy the
useful cooperation without buying a separate public-purpose output?
And can nonactivation remain credible even when a funded contract
would support cooperation?

**Strongest objection before outcomes.** We supply credible escrow
custody, observable terms, and a stipulated monitoring technology.
They may not be available in the real world. The public delivery arm
has no material return by construction and is deliberately only a
control for copying cooperation without copying an independent goal.
It cannot show that real public delivery never pays.

## Timing and feasible actions

Two players have equal liquid project budgets B and face the same
material game:

| Row action / column action | C | D |
| --- | --- | --- |
| C | (3, 3) | (0, 5) |
| D | (5, 0) | (1, 1) |

1. **Offer or decline.** Both make their offers simultaneously, then the
   offer choices become public. An offer is feasible when its author can
   pay the nonrefundable reservation fee r. Without a contract on the
   menu only Decline is available. If just one offers, or either cannot
   finance the reservation, activation fee c and full refundable
   deposit L, the contract does not activate. Reservation payments are
   still charged to their authors. Project profit cannot fund these
   upfront obligations.
2. **Contribute C or withhold D.** Actions are simultaneous after the
   public offer record. Under an active contract, each pays c and loses
   the deposit with probability p after D or false-positive probability
   f after C. The net expected loss is respectively pL or fL; remaining
   principal is returned. Forfeitures leave the player ledger and are
   never the rival's revenue. Without activation there is no activation
   fee or forfeiture. A joint distribution for the two evidence
   signals is unnecessary for these separate risk-neutral expectations;
   the model does not estimate risk, correlation, or social loss.
3. **Optional public delivery.** Each has a separate one-unit reserve
   not usable for the escrow. Either can spend it on public delivery
   or keep it. The material payoff counts this as a one-unit expense,
   with no payoff to the partner, renewal, marketing, or contract
   effect. Objective utility may value own contribution by b and own
   delivery by w. These terms never enter the cash ledger.

Complete information includes these objective weights and costs.
There is no type misreporting, entry or population dynamics. A material
profit figure is a change relative to endowment, not the endowment
or a measure of societal welfare.

## Deviations and what is counted

With active escrow the expected material difference between own C and
D against C is (p−f)L−2, and against D it is (p−f)L−1. Add b for the
objective difference. When inactive, substitute zero for (p−f)L.
A player is indifferent at zero. Available funds only determine
whether the contract can be funded; they do not prove that offering is
optimal. For example, with p=1, f=0 and L=2, against a contributor a
material player is indifferent. The exact same deposit at p=3/4,
f=1/4 gives an effective difference of 1, not 1.5.

At each feasible offer history, retain every pure project Nash
continuation. For each combination, retain each offer profile such
that no player gains by changing only that offer and taking the
credible continuation at the resulting history. This is backward
induction over pure strategies, including off-path outcomes. At the
delivery stage, w>1 selects delivery, w<1 selects retention, and w=1
admits both. Delivery is separable, so its optimal utility never changes
which project deviation wins. The report distinguishes full public-offer
continuation witnesses from unique on-path offer/project/delivery
records. It does not count invisible ways to fill out utility-indifferent
off-path deliveries, and does not claim to characterize mixed equilibria.

## Design locked before results

Cross deposits L in {0,1,2,3}, activation fees c in {0,2,3}, monitoring
(p,f) in {(1,0),(2/3,0),(3/4,1/4),(1/2,1/2)}, reservation r in {0,1},
and project budgets B in {2,8}. Compare four ordered objective
pairings: two material types M/M, material and delivery type M/P, two
delivery types P/P, and material with a contribution-motivated type M/B.
The weights (b,w) are M=(0,0), P=(0,5/4), B=(3/2,1).
There are 768 contract-offer cases and eight no-contract controls at
the same budgets/objective pairings. Counts are finite design cells,
not frequency estimates or independent populations. At B=2 both players
are still permitted to offer when r is affordable, even if the contract
cannot come into force.

## Literature and evidence boundary

[Tennenholtz's program equilibrium](https://doi.org/10.1016/j.geb.2004.02.002)
uses inspectable programs as strategy commitments. Our ledger instead
specifies costly financing and imperfect evidence, without inspection of
a rival's program. [Fehr, Klein and Schmidt](https://epub.ub.uni-muenchen.de/20618/)
experimentally vary contract forms in a moral-hazard game; their setup
does not calibrate these budgets, preferences or monitoring rates.
The toy result is not a new general commitment theorem or evidence
about whether one objective gains market share. Do not equate giving a
contract as a feasible action with explaining the institution that
makes it enforceable.

Design locked 2026-12-06 at 11:31 UTC, parent
00873a226ece9500a9e49d597f34d40173c03141, design-text SHA-256
7dc6d662a4bed170a364616fea908e07e312172bbe4d07a7d536261fcb18415f.
