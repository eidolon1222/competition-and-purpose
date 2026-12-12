# CP192: Exact final bidding and retirement

This post-release study runs the [CP191 continuation](../prompts/191-next-research-step.md).
It asks whether sellers with options to change price, delivery or retirement
actually do so in the funded and dry H5 terminal games. This is a local
competitive-selection mechanism, not a result about whether purpose survives
earlier price competition, much less a general claim about markets.

**Exact finite computation.** There is at least one pure supported joint
action in every one of the 95 physical classes in both funded objective
arms and at all three dry fees. Every one of the 1,104 distinct actual
public H3/L prefixes retains its own named class dispatch. A joint action
is supported if no seller can strictly improve its own expected terminal
value by changing action unilaterally.

| Terminal treatment | Named pure labels summed across classes | Distinct four-seller payoff vectors summed across classes |
| --- | ---: | ---: |
| Funded, material f2 | 343 | 98 |
| Funded, purposeful f2 | 343 | 98 |
| Dry, fee 0 | 221 | 95 |
| Dry, fee 1/6 | 221 | 95 |
| Dry, fee 1 | 221 | 95 |

Equal counts hide different actions. Setting f2's paid-extra weight to
3 rather than 0 changes funded labels in **23 classes, reached by 172
named prefixes**. In these classes f2 replaces a same-price base
delivery with the extra; matching the labels before/after that
replacement preserves the other three sellers' values in all 95 classes.
No supported material label includes a paid f2 extra; 72 purposeful
labels include at least one named paid-extra ticket. Within every
class that probability is identical across supported profiles: 1/2
in 17 classes, 1/3 in six, and zero in the other 72. In each funded arm,
141 labels clear at 4 and 202 at 3. No supported action has a refund or
no-award outcome, although these are legal off-support and affect best
responses. Two classes in each objective have genuinely different
supported payoff vectors: class 24 has 3, class 26 has 2, covering 8
named prefixes. The other classes each have one vector per objective.
Neither these multiplicities nor the number of named prefixes is an
outcome probability.

The dry fees change selected payoffs in every class between fees 0
and 1. Fee 1/6 preserves all fee-0 supported actions; fee 1 changes
the supported labels in **54 classes, reached by 441 named prefixes**,
even though there are still 221 labels in aggregate.

## What changes in a worked example

Class 65 has only f2 and fresh f5 active, with three units of cash
each. They both buy a kit and quote 3 in the unique funded support;
the buyer selects each seller with probability 1/2. F2's losing
cash/capacity valuation is 5/4. Paid base is worth 11/4, so the
material average is 2. A paid extra costs another unit, leaving a
material valuation of 5/2. With the stipulated award of 3 for
actually completing that extra, its average becomes 27/8. The
winner's identity lottery, quote and f5's score of 2 all stay
the same. An alternative f2 low offer that fails is still a real
nominee: at 3 it can block f5's offer at 4, refund the buyer, and
earn no extra value. There is no re-award.

In class 24 all three earlier firms have two units. Exactly one
withdraws in the funded support. Whoever withdraws gets 4/5,
while each other earlier firm gets 5/6 and f5 gets 7/4. Hence
the three payoff vectors cannot be collapsed; each names a
different seller who gives up a bid. In a dry example (class 1),
f3 enters with two units and pays a unit of service. A fee of 1/6
leaves retirement worth 2/3, above the 1/4 from waiting with one
unit of retained cash. A fee of 1 leaves retirement worth zero,
so f3 waits. The number of supported joint labels in this class
stays four.

## Scope, method and verification

- The [registered scope](../configs/final-bid-and-retirement-support.json)
  pins the full exact CP191 replay, the 104,790 funded joint labels
  and all 884 dry class profiles. At H5 the seller's valuation is
  capacity plus 4/5 of current owner credit plus 1/4 of retained cash.
  Only f2 gets 0 or 3 for a *paid* extra. Funds credited at earlier
  dates are not counted again. The earlier-stage discount of 3/4
  does not multiply the stored local H5 values. Funded and dry
  arms are kept even at funding probabilities zero and one.
- Fixed buyer rules, admissible kit/offer/retirement menus and exact
  physical cash remain CP191's. A quote box records each seller's
  actual price or no quote. An action's paid probability depends
  on the minimum rival price, number of rivals at that price and
  whether the candidate can deliver. A failed minimum offer still
  occupies one named lottery seat; the buyer does not proceed to a
  second seller. A different full-label solver uses literal
  rational wallet equations, actual named nominations, and scans
  every joint label. It checks banked closing states and current
  owner receipts and matches every supported label and all four
  associated values. Product separability for dry actions is checked
  against all literal dry endpoints and a clipped fractional rule.
- The previous CP186 price-3 early experiment matches in all 80
  funded and 240 dry terminal controls, including every named
  label and the original first three payoff coordinates at both
  objectives. These are precisely its five newly opened H3
  histories, not a re-solution of CP186's entire game. Separately,
  class 65 materializes 297 actual named funded tickets over 225
  profiles, with 144 refunding tickets, 144 tied tickets, 48 paid
  extras, 9 no-award tickets, and 14,400 direct comparisons (including
  unchanged actions). The literal support agrees at both objectives.
- One canonical combined replay uses 13,159 native calls, all
  inherited from digest-checked CP191 regeneration. Explicit
  operations: 1,292,308 inherited, 103,884 scaled, 404,067 independent
  rational, 51,667 preflight/controls/reconciliation: **1,851,926**.
  The compact archive retains the exact 169,402-byte support bank
  and report, including each named label, full vector and prefix
  dispatch. A replay verifies both byte-for-byte, not just totals.
- **Machine-checked:** nine Lean declarations check local objective,
  lottery/fee arithmetic, the stated quotient congruence and
  separability identities, and the prospective budget. They do not
  prove the solver, empirical fit or equilibrium outside this finite
  model. There is no new empirical evidence here.

**Strongest objection.** Once the model gives extra completion a payoff
of 3, some purposeful sellers choosing it is unsurprising. The substantive
results are exactly where their response changes, why it is absent under
the material setting, and where identical support counts hide meaningful
settlement or exit differences. Terminal pure support does not determine
which continuation will follow a changed earlier price. Propagating
different but admissible continuations is necessary before claiming
that paid purpose is preserved or displaced by early competition.
There are no mixed-strategy, long-run survival, or whole-square claims.

## Reproduce

From the repository root in an authorized cloud checkout, use:

~~~bash
ROOT=$PWD
WORK=$(mktemp -d)
unzip -q studies/archives/competition-purpose-cp192-final-bid-and-retirement-support.zip -d "$WORK"
cd "$WORK"
PYTHONDONTWRITEBYTECODE=1 python3 review192.py "$ROOT" --support support.actual --physical bank.actual > report.actual
cmp REPORT-192.json report.actual
cmp SUPPORT-192.json support.actual
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_terminal_support192
cd "$ROOT"
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard recent
python3 studies/verify.py lean
~~~

See the [verification record](validation.md) and [next task](../prompts/192-next-research-step.md).
