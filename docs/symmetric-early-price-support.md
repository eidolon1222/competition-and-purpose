# CP194: Early pricing with the same continuation rules

This post-release study executes the [CP193 continuation](../prompts/193-next-research-step.md).
It compares all registered early offers when sellers can choose price 3 or
4 before the winner is known. The question is whether competition to set
a price changes the fixed-price distinction between base and costly
extra work.

## Exact finite result

All **12** registered early-game arms have exactly one pure supported
joint profile, and in each one all three sellers strictly lose from
every unilateral change. An arm is one of three paired fee/funding
probes, one of two service charges, and one of two objectives.

| Objective for middle seller f2 | Unique supported early offers in every tested arm | Actual early winner |
| --- | --- | --- |
| Material | f1 bids 3; f2 offers base at 3; f3 bids 3 | Each wins with probability 1/3 |
| Purpose, value 3 for a paid extra | f1 bids 3; f2 offers extra at 3; f3 bids 3 | Each wins with probability 1/3 |

In the purpose arm, the extra is therefore actually delivered with
probability 1/3 conditional on this early supported profile, not
every time it is offered. In the material arm, this probability is zero.
No price-4 offer or early abstention is supported at these probes.
The smallest loss from any of the **96** changes away from a supported
profile is **7/40**. It is the material seller's loss from substituting
an extra for base, at full funding, fee zero and no L charge. All 528
non-supported candidates have a named profitable deviation certificate.

The earlier fixed-price result did not need to be overturned: all
144 archived CP186 price-3 profile values, 576 directed gains and 12
restricted pure sets match. Adding price 4 preserves each old pure set
at these probes; it does not mean every pairwise preference is invariant.
At purpose weight 3 and service charge one, two off-support comparisons
reverse between the full-funding and other probes (four directed edges
including the reverse directions). For example, with one rival waiting
and the other bidding 4, changing f2 from base at 3 to extra at 4
has gain 563/5120 at partial funding and fee 1/6, −31/1280 at full
funding and fee zero, and 2/5 at zero funding and fee one. These are
paired fee/funding changes, not isolated causal effects.

## Worked mechanisms

**Purpose changes what is offered, without changing price.** With both
rivals fixed at 3, at 75% later funding, fee 1/6 and no L charge, the
gain from replacing base at 3 with extra at 3 is −1/5 under the material
objective and +1097/1280 under the purpose objective. The three
seller tickets still have equal odds. If the purposeful seller raises its
extra offer to 4, it loses its nomination to the two cheaper rivals and
its total expected score falls by 13261/7680.

**A higher price can still pay.** In that same physical arm, the material
seller alone, with both rivals waiting, can raise base from 3 to 4.
It wins for certain either way: its total score rises from 17/5 to
21/5, while the buyer's immediate dividend falls from 1 to 0.
Each arm has four profitable same-product increases from price 3
to 4 away from the pure outcome. Nothing in the result rules out
a high price when cheaper competitors are absent. The 69 physical
early receipt records include 48 price-3 records, 20 price-4 records
and one no-award record; those are counts, not receipt frequencies.

## Scope, method and verification

- [Registration](../configs/symmetric-early-price-support.json) fixes
  the common price access, three probes, both charges, and shared
  no-credit physical rules. The sellers keep distinct wallets, kits and
  product menus. Early decisions cannot react to the
  actual payee. If nobody bids, there is one null award of weight
  one; a price-4 offer does not create another nominal ticket
  behind a cheaper bid. CP188's exact named receipts and wallet
  records are independently validated.
- CP193 already supplies the H3-origin three-seller score conditional
  on the named receipt. The replay verifies all 828 continuation
  rows, 906 compatible terminal selectors and 1,799 named supported
  intermediate memberships against CP192 and the physical H3 data.
  It does not book the H3 score or discount the whole vector again,
  or turn counts of supported actions into probabilities.
- Scaled integer and independent rational evaluation agree on each
  of 540 expected payoff triples, 4,320 directed gains and all
  pure masks. All excluded candidates retain their strict witnesses.
  A single canonical replay uses 177,131 counted operations:
  12,840 scaled, 75,434 independent rational, and 88,857 compatibility,
  controls and reconciliation; zero new native ledger calls.
- **Machine-checked:** eight Lean statements establish local gain,
  minimum-quote, lottery and arithmetic identities, not the whole
  solver or a result over unmodeled prices. **Empirical evidence:**
  none added. No between-probe, mixed-equilibrium, long-run survival
  or general competitive-selection conclusion follows.

**Strongest objection.** The registration has just two prices and
stipulates a reward for completed extra work. Finding that purpose
survives that competition in this finite design does not establish that
a real reward exists, that sellers cannot undercut below 3, or that the
result would hold with repeated entry. The observed off-support
reversals also show why the full sign pattern should not be assumed
constant between the probes.

## Reproduce

From the repository root in an authorized cloud checkout:

~~~bash
ROOT=$PWD
WORK=$(mktemp -d)
unzip -q studies/archives/competition-purpose-cp194-symmetric-early-price-support.zip -d "$WORK"
cd "$WORK"
PYTHONDONTWRITEBYTECODE=1 python3 review194.py "$ROOT" --outcomes outcomes.actual > report.actual
cmp REPORT-194.json report.actual
cmp OUTCOMES-194.json outcomes.actual
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_early_quote_support194
cd "$ROOT"
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard recent
python3 studies/verify.py lean
~~~

See [validation](validation.md) and [the next task](../prompts/194-next-research-step.md).
