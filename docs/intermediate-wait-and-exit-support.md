# CP193: Intermediate waiting and exit with compatible final choices

This post-release study executes the [CP192 continuation](../prompts/192-next-research-step.md).
It asks whether multiple admissible final choices make the earlier decision
to wait or retire ambiguous. It also checks whether an objective that rewards
paid extra work affects that earlier decision. Early bids and the observed
winner are conditioned on, not chosen again in this study.

## Exact finite result

All 69 named H3 award observations are retained, including the no-award
case. Each has two service charges and all eight L wait/retire profiles:
1,104 distinct actual public keys. Solve each of these 138 history/charge
scopes at both objectives and all three registered probes of funding
probability p and dry exit fee x.

| Funding p | Fee x | Scopes whose L mask changes with purpose weight (of 138) | Histories whose L mask changes with service charge (of 69), material / purpose |
| --- | --- | ---: | ---: |
| 3/4 | 1/6 | 43 | 64 / 60 |
| 1 | 0 | 17 | 64 / 60 |
| 0 | 1 | 0 | 42 / 42 |

A mask records every pure L profile with no profitable unilateral
deviation. Each arm has 151 distinct complete H5 vector selectors. Across all six
arms there are 10,872 paired edge differences (each edge checks both
directions). There is **no empty L mask**. In the eight
scopes with genuinely different funded H5 vectors, the choice of H5
vector changes 21 of the L edge margins at each positive-funding arm,
but changes **none** of the L masks. At zero funding those different
funded receipts remain specified even though their L weights are zero.

Within each of the **828** scope/probe/objective combinations, all
supported L actions under all compatible H5 selectors have the same
three-seller payoff vector. That does not make the actions unique. At the
partial-funding probe, for example, 104 material and 101 purpose scopes
contain an exact tied edge somewhere in their full L cube. Different
objectives or different probe conditions can still change actions and
values. Comparing (p=1,x=0) with (p=0,x=1) changes masks in 53 material
and 70 purpose scopes; that comparison changes two parameters, so
neither effect can be ascribed to the fee alone.

## Worked mechanisms

**Purpose changes the intermediate decision.** Take three early base
offers at price 3, with f2 paid, zero L service charge, and the 3/4
funding probe. Holding the other L actions fixed, f2's wait-minus-retire
margin is −73/320 for the material objective and +349/640 when paid
extra work is worth 3. Retirement gives 16/5 in both cases; waiting
changes from 951/320 to 2397/640. The gain comes from future funded
production, not an earlier extra receipt: f2 delivered base work at H3,
and the model credits purpose only when it actually delivers the extra.

**Different H5 identities need not flip L choices.** When f1 wins at
3 against f2's base offer, f3 waits at H3, and L has no charge, the
all-wait L path leads to an H5 class in which any one of the three older
sellers may retire. If f1 is the one who later retires, its earlier wait
score is 23/40; if another seller later retires, it is 19/32. Both lose
to f1's L retirement score of 8/5. The corresponding gaps, −41/40 and
−161/160, differ without changing the support: all retire at L for
every admissible H5 selector in this scope.

**A genuine fee switch belongs to H5.** The literal dry control uses the
public path in which f3 was paid at H3, the L charge was one, and all
three stayed at L. F3 opens H5 with two cash units, pays one for
service, and can retire or wait. The exact booked receipt gives
retirement scores 4/5, 2/3 and 0 at fees 0, 1/6 and 1, versus 1/4
for waiting at all three fees. Thus retirement changes to waiting at
the full fee. This is a fixed-state H5 comparison, not a fee-only
effect on tested L outcomes.

## Method and evidence boundary

- [Registration](../configs/intermediate-wait-and-exit-support.json)
  pins the regenerated CP191 receipts and immutable CP192 terminal
  support. Every prospective L deviation uses the same complete
  selector, including outcomes it does not choose. No averaging of
  separately optimized extremes. F5 genuinely chooses at H5 but
  has no L move. Exact H5 four-vectors, their labels and current bank
  ownership are retained through state dispatch.
- At H3 and L, score capacity and current owner credits at 4/5;
  retained cash is valued at 1/4 only at H5. At L add 3/4 times
  the funded/dry expected H5 value. An H3-origin continuation adds the
  actual H3 receipt and 3/4 of that L score. Paid extra is credited
  only at the date it occurs. Capacity and owner payments are not
  carried forward as a second credit. A whole selector's raw
  multiplicity counts named strategy labels, not plausible behavioral
  frequencies or market probabilities.
- Scaled integer recursion and an independent exact-rational wallet
  and directed edge checker agree on every score, selector, edge and
  mask. All 252 archived CP186 fixed-price L scopes reproduce both
  archived payoffs and multiplicities, including 192 held CP184
  controls. Six zero-funding controls merge score-identical groups
  in the old direct solver, but this study keeps the same original
  full H5 alternatives. Reproduction includes both versions of the census.
- The archive carries the exact compact L continuation bank with the
  138 public scopes, all six arms, each selector's mask/multiplicity
  and a reconstruction witness for every payoff. A full trace with
  every terminal vector, L score and edge can be independently
  regenerated and hash-checked. No live or hidden data is required.
- Canonical replay counted 1,808,994 operations: 1,292,308 for
  digest-pinned native CP191 regeneration, 161,754 scaled, 149,694
  independent rational, and 205,238 preflight/control/reconciliation.
  All 13,159 native calls are the recorded CP191 regeneration; the
  intermediate solve does not book new transactions.
- **Machine-checked:** eight Lean statements establish sign/tie
  identities, exact local arithmetic and the prospective budget.
  They do not prove the entire solver or strategic generality.
  **Empirical evidence:** none added. These three probes do not cover
  the whole fee/funding domain, determine early price competition,
  model mixed equilibrium, or establish long-run survival.

**Strongest objection.** A purpose reward of 3 is an assumption, not
evidence that real sellers get that value. Nor can the observed
invariance to terminal selection be generalized beyond these finite
states and probes. The result is useful because it removes one
selection ambiguity *within* this design, without hiding legitimate
alternative actions or eliminating off-path margins. The next test
lets sellers choose their early price using this exact continuation bank.

## Reproduce

From the repository root in an authorized cloud checkout:

~~~bash
ROOT=$PWD
WORK=$(mktemp -d)
unzip -q studies/archives/competition-purpose-cp193-intermediate-wait-and-exit-support.zip -d "$WORK"
cd "$WORK"
PYTHONDONTWRITEBYTECODE=1 python3 review193.py "$ROOT" --intermediate intermediate.actual --trace trace.actual > report.actual
cmp REPORT-193.json report.actual
cmp L-BANK-193.json intermediate.actual
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_intermediate_support193
cd "$ROOT"
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard recent
python3 studies/verify.py lean
~~~

See [validation](validation.md) and [the next task](../prompts/193-next-research-step.md).
