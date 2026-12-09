# CP118: a true notice and a placebo use the same physical ledger

**Exact finite replay of forced choices, not a strategy solve.**
The [CP117 design](delivery-finance-public-signal.md) asks whether
a true credit notice helps through knowledge of funding, through a
shared prompt to coordinate filing, or both. This run checks a
necessary condition for that comparison: a matched entrant set,
award ticket, credit state and attempted action always have the
same cash postings. It does not choose who files or what a winner does.

## What was replayed

The single-buyer, two-vendor contract is unchanged from
[CP115](delivery-finance-disclosure-ledger.md). Application reserves
cannot pay for work. The fee is retained from every filer, including
a loser. A solitary filer wins regardless of the hidden priority
ticket; two filers use that ticket. An award is not reassigned after
decline or rejection. From a 4-unit face amount, an actual advance
is repaid with its fee before the seller is paid. An unfunded
request releases the escrow back to the buyer. It posts no draw,
work cost, repayment or seller receipt.

The production ledger accepts only opening cash, advance fee,
filing fee, a forced entrant set, actual finance availability,
priority, and the attempted action. It cannot consume the placebo,
an announcement arm, the prior, or preference weights. Those
fields belong to the separate information and design layer.
Before filing both vendors see either `z`, `s`, or no realized
bit. At work every winner has the same `(z,s)`, without seeing
the priority ticket or whether the losing vendor filed. Already
known bits are retained. The buyer and settlement code do not
use either announcement. Zero-mass tapes keep identifying
labels and do not enter active outcome counts.

| Pass | Settings | Matched entrant/tape contexts | All arm path views | Active arm path views |
|---|---:|---:|---:|---:|
| Fair availability and fair placebo | 120 | 3,840 | 28,800 | 28,800 |
| Availability endpoints, fair placebo | 240 | 7,680 | 57,600 | 28,800 |
| Constant placebo, all old priors | 360 | 11,520 | 86,400 | 28,800 |

A path view includes the no-award case once, and all three
attempts if an award exists. In particular, a rejected add-on
remains in the ledger instead of disappearing as an inconvenient
history. The views share 960 monetary rows; these are not
independent simulations. Among the 960, 72 reject for unavailable
finance, 72 draw and 288 retain a losing application fee.

Every packed financial row matched both corresponding CP115
early and late rows. The independent forward oracle also rebuilt
all 2,880 original rows, including the no-credit rows. On the
constant-placebo pass, removing the constant cue gives CP116
early, late and late **context keys**, with the common winner
information reduced to role and `z`. This checks 1,080 context
key references (720 distinct old rows) and 8,640 positive-mass
award/work key references, not CP116 strategy masks or outcome
support. The old no-credit arm remains a distinct control.

## A transaction you can check by hand

Hold both filers, priority A, opening work cash 2, filing fee
9/4 and advance fee 1/2. If A requests the 3-unit add-on and
credit is available, the bank advances 1. The buyer's 4-unit
escrow pays 1.5 to the bank and 2.5 to A. B has paid 9/4 to file
and receives nothing. Flip only the placebo or switch the
disclosure rule and nothing on the ledger changes. Flip actual
credit availability and the same request is rejected: both
filing fees remain paid but the 4-unit escrow is returned.

That is a cash and admissibility comparison, not a behavioral
prediction. In the fully liquid CP117 tie hand, the same base
and add-on paths still have cash of 6.50 and 5.50 for the sole
filer versus 6 for the abstainer. The replay stores both paths
for both mirrored roles. It never uses the placebo to pick one
or averages different work paths into a claim of parity.

## Checks and strongest objection

The archive contains 14,400 bytes of monetary packets, 432 bytes
of exact tape and disclosure records, deterministic full phase and
view receipts, and an independent arithmetic implementation. It
runs seven focused Python tests and audits nine Lean statements
about the stipulated tape masses, known information and held
award/work rules. The Lean statements do not prove Python
equivalence or external information security.

A real buyer or bidder might treat a salient cue differently,
communicate, observe who filed, or revise terms; none of those
channels is built into this comparison. The ledger isolates the
published model's information timing but does not estimate an
actual coordination effect, take-up, adoption, or competitive
survival. Nothing here confirms or refutes Land's broader claim.

Replay with `python studies/verify.py python` and
`python studies/verify.py lean` (Lean 4.19.0). See the
[executable archive](../studies/archives/competition-purpose-cp118-public-signal-ledger.zip)
and [Prompt 118](../prompts/118-next-research-step.md).
