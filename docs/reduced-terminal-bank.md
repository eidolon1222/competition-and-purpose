# CP191: Verified physical settlement bank for symmetric early quotes

The model now has a complete, reproducible H5 physical bank for the
registered 95 exact terminal states. The original and amended day-five
engines ran all 1,457 funded witnesses and every dry action profile
at fees 0 and 1. A separate direct-ledger program matched **4,109
canonical receipts**, including a further interior fee of 1/6 on all
884 dry profiles. The replay used **13,159** counted ledger calls
against the 18,000-call cap. It did not compute bids' strategic payoffs
or equilibria.

## What was settled

| Physical scope | Exact cases |
|---|---:|
| Funded witnesses: paid / selected refund / no award | 976 / 386 / 95 |
| Dry state/action profiles checked at 0, 1 and 1/6 | 884 |
| Additional funded full-row composition controls | 243 |
| Distinct public histories preserved | 1,104 |

The [prospective registration](../configs/reduced-terminal-bank.json)
pins the prior source, exact named CP189 witness lists and CP190 state
map. CP190's actual prefix setup, prior diagnostics, and amended starting
wallets replay byte-for-byte before this run's new checks. When the
intermediate charge is zero, the original and amended **isolated** H5
loops start from the same real amended state; the two whole histories
are not treated as identical. The unmodified original source does not
supply the dry fee, so endpoint comparisons use the same recorded fee
amendment in both day-five engines.

A funded witness records all ordered transfers and the full physical
row. The bank retains each buyer branch and each of the four sellers'
settled components. Whether the named nominee delivers or fails
determines which recipe costs, wholesale payment or refund are booked. A further 243 named-ticket
checks outside the cover test composition when a higher quote loses,
a later seller in a tie fails, or a seller buys a kit but nobody gets
an award. All 766,368 **logical funded tickets** are reconstructable
from the actual funded rosters and covered components over the 1,104
public histories. The legal roster checks are not 766,368 literal
ledger calls. The 373,020 selected refund tickets are counts of
possibilities, not observed rates or necessarily equally likely events.

## Worked case and dry fee rule

Take the early offers (3, base at 3, 4), first seller paid, charge 0,
and all earlier sellers retired before H5. The fresh seller has 3.
When it delivers a kit-based extra order at quote 4, the ledger posts
one unit each for kit, base and extra, and transfers the four units
held in escrow to the seller. If the same seller is nominated but
fails, escrow returns 4 to the buyer, no extra or base work is posted,
and the previously bought kit is still a real cost.

If the date is dry and that fresh seller retires, service first takes
1. At fee 1/6, the fee gets 1/6 and the owner gets 11/6. More generally
the post-service remainder is a nonnegative integer. If it is zero
the clipped levy is zero; if positive, any admissible fee in [0,1] is
fully collectible from it. Terminal status and the other deal terms
do not change with this fee. Endpoints therefore determine all exact
dry fee and exit-payout amounts within the registered interval. The
interior probe tested this rule against native and independent ledgers,
not as linear interpolation of a strategy or equilibrium.

## Reproducibility and boundaries

The bank contains 95 class records, each with settled buyer/seat
components and exact dry endpoint records, and 1,104 separately indexed
prefix records. Reconstruction adds back the appropriate carried
credits of each prefix. Cash-alike histories are not collapsed; exits
and defaults, original public labels, individual payees and prior
receipts are preserved.

The 4,432,349-byte bank is regenerated, not stored in the archive.
The archived compact receipt pins the bank, both generator outputs,
all class and prefix digests, and the extra control group. Ten focused
Python checks and eight Lean declarations cover exact accounting and
arithmetic. Lean proves the scaled-integer fee rule, not the Python
ledger or its strategic behavior. The call total includes 5,582 repeated
CP190 setup/diagnostic calls, 6,450 dual funded/dry endpoint calls,
884 added rational-probe calls and 243 extra composition controls.
Separate native, direct and reconciliation counts total 1,483,578
explicit operations. No empirical, mixed-strategy or early-price
ranking follows from physical settlement.

[Next: solve the exact terminal strategic choices using this bank](../prompts/191-next-research-step.md).
