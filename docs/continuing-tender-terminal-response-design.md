# CP133: Let the last rival respond without choosing an equilibrium

**Registration only.** [CP132](continuing-tender-continuation-value.md)
found a material cost of the first costly add-on even when the seller chose
its next two actions optimally. Its later entrants, however, always made
funded kit/base offers at 3 and executed when selected. The new question is
whether that fixed final rival matters in states not already covered by
[CP130](continuing-tender-terminal-support.md). The [machine registration](../configs/continuing-tender-terminal-response.json)
pins the inputs, scoring rules and budgets. No new response matrices, pure
supports or selection bounds were computed here.

**Strongest objection.** Even if the final rival responds, the second tender
still holds C and other earlier firms to fixed actions. Multiple pure
outcomes could leave the first choice unresolved. The last-date test does not
choose an equilibrium, solve a continuing game, measure empirical behavior or
test population survival. A new cash state matters only if it can change an
outcome relevant to the question.

## History frame and common physical menu

Use the identical [CP127 ledger](continuing-tender-ledger.md) and CP132
history for each seller cap 4/8, A-origin orientation and cost 0/1. Before
H1 A has 2 cash and no kit; B joins with its sole 3 cash seed. Both hold a
kit/floor offer, A base and B base versus add. Each fair H1 ticket executes.
At H2 C still joins with its own seed and posts kit/floor/base, executing
when selected. Recover every legal CP132 H2 B action, every fair ticket,
and every B disposition if selected, including deliberate failure. Keep
every resulting withdrawal and default. Preserve all history IDs
but do not assign a distribution over opening actions. CP132's 320 H2/H3
nodes minus its 32 H2 roots imply 288 H3 inputs; check that coverage, not
that there are 288 distinct strategic games or observed paths.

At H3, B and newly arriving D see the conditional opening public history,
including both sellers' cash, kit and status. This is a complete-information
assumption, not an observation. Neither sees the other's simultaneous
choice or the subsequent ticket. Both have wait, withdraw, kit-wait, and
3 or 4 offers for base or add-on service with or without a kit purchase,
subject to equal physical gates. D alone can stay outside before it joins;
joining then withdrawing spends the dated charge, staying outside leaves
the seed with its owner. A defaulted or withdrawn B has no new funding or
choice except the absent marker. A live B with zero cash is distinct
and still owes a charge. An already usable kit cannot be bought again.
Record invalid and unfunded attempts separately from losses. With no
funded offer there is one deterministic no-award outcome; each actual tie
has equal mass per tied seller. The selected firm executes or fails with
no reoffer. All older firms wait if active and otherwise take no action;
their dated charges still occur.

## Conditional support and exact overlap

Use only the terminal-capacity normalization and B weights 0 and 3 from
CP132. At H3 B scores closing capacity plus (9/16) times its stated weight
per newly paid B add-on; D maximizes own closing capacity, still with the
same capacity to offer costly or free add-ons. Earlier paid points are
sunk for H3; add them back only when assessing H1. No payout tiebreak in
the new game; log actual net payout, capacity, cash, entry/seed, customer
delivery and buyer settlement separately. Keep every selected-work tie and
every weak pure mutual best response. Taking one tied selected disposition
to compute expected scores is allowed only after checking the other
seller's score is invariant; otherwise stop. Distinct supported physical
outcomes are never collapsed just because their scores agree.

Audit the key (cap, cost, origin, B status and, while active, B cash and
usable kit bit) under fixed willing demand, D's seed and earlier firms'
wait rule. Require equal projected legal offers, ticket multiset, B/D
closing balances/status/capacity/payout, delivery and buyer settlement for
identical keys through the literal ledger. Keep actual ticket identities
and history provenance after role normalization. A payoff-relevant
difference invalidates the reduction. Reusing the matrix does not require
two histories to choose the same supported pair.

**Mandatory overlap first.** With active B cash 2 or 3 and kit 0, and a
fresh D with 3, compare every CP130 cell, fair ticket, disposition, expected
score and pure support under the role mapping and both CP130 orientations.
Reproduce capacity-only and CP130's payout tiebreak; the latter is a
check only. Preserve invalid cells, translating action/identity labels
rather than inventing bids. The purpose-weighted counterpart is not a
CP130 equality claim and must not be presented as a result about new
physical states. Identify other reachable cash (e.g. 0/1/4), usable kits
or absent states from the full registered replay, not an optimized-path
sample or a fabricated Cartesian product. Record identical singleton,
changed singleton, interval and empty support separately, comparing B
scores to the CP132 optimized score with held D.

## Worked case and first-decision gate

On the CP132 path where B wins H1 and loses H2, B can reach H3 with 2
cash after base or 1 after the earlier costly add-on, without a usable kit.
At fixed kit-floor offers, cash 2 pays for kit and base input. On a
winning ticket and execution, closing cash is 2 with a usable kit;
on a losing ticket the common charge leaves zero and B is still active.
Expected capacity is 1 at those held actions. At cash 1 the kit is
affordable but kit plus production is not. Kit-wait would leave nothing
to pay the charge and defaults; waiting pays the charge and closes active
at zero. The first state is a CP130 overlap check; if the second changes
a value, check whether D's response actually explains it. These are
hand calculations at fixed behavior, not inferred equilibria.

Compute an H1 bound only if every required H3 child has nonempty verified
pure support. For each child's B score take its minimum and maximum over
all supported pairs. Add the H2 paid term, take max over B dispositions
within each ticket, average fair tickets, then maximize over legal opening
actions. This holds C at the registered H2 plan throughout. Add each H1
path's paid term and average its two tickets. These operators are
monotone, so propagating lower and upper endpoints gives an outer interval
for each commitment. The add-minus-base interval is
[L_add − U_base, U_add − L_base]. Endpoints need not be jointly attainable
under a shared selector, so not sharp in general. No fill-in for empty
support, no conditioning away histories or default, and no new simultaneous
H2 solution. A difference confined to old overlap or immaterial to H1 at
both registered weights warrants stopping rather than enlarging the grid.

## Reproduction and bounded execution

Run the four manifest and structural checks:
```sh
python -m unittest discover -s tests -p test_terminal_response_registration.py -v
```

At most (5+9) × 2 kit states × 2 costs × 2 origins = 112 active keys.
Two absent statuses × 2 caps × 2 costs × 2 origins give 16 absent keys.
Before funding gates the ceiling is 112 × 11 × 12 + 16 × 12 = 14,976
canonical attempts and 288 × 132 = 38,016 literal-prefix attempts. Add
2,112 from the 16 CP130 willing controls. The ceiling 56,000 physical
pairs covers all three, with at most 224,000 ticket/disposition branches.
The next run must use four workers at most, 810 seconds per local cold
lane and 1,600,000 uncompressed archive bytes. Store matrices by
regenerable checksums with a readable support and failure report; don't
drop controls to fit. A budget violation calls for an amended prospective
design or an explicit no-go. See the [execution prompt](../prompts/133-next-research-step.md).
