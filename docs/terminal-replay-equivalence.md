# CP190: Replay the same terminal state without merging histories

The symmetric-quote game has **95 exact H5 state classes** across
1,104 distinct public prefixes. There are 91 classes among the 768
new prefixes alone. Reusing the exact day-five transition within a
class reduces the new funded witness plan from 10,040 to 1,397 cases.
The forecast for **all** classes, including both dry fee endpoints,
is **8,731 calls** with setup, below the 18,000-call ceiling. This run
tested the reduction with full-path diagnostics; it did not yet book the
complete reduced audit or compute any strategic scores.

## What must be the same

Keep the named actors, every existing seller's status, kit and spendable
cash, the buyer's opening cash, household, clerk, escrow and the two
outside funding balances. Also hold fixed the ledger code, H5 date, seller
cap and technology, founder/tag mapping, demand, action labels,
nomination index, failure flag and applicable fee. In this registered
domain the tag is already defaulted, f4 is declined, and f5 joins on
day five with 3. With the five-day horizon, one household allotment of 5
and one founder allotment of 3 remain in their source accounts. Changing
those source balances is not a permitted alias.

CP127 uses last entry/payment dates in an age guard, not as prices or
productive inputs. At day five with cap four, an active numbered
founder born on day one or later passes the guard even if never paid
since entry. The day-zero tag is inactive. This lets the replay use the
birth-date bound **only for this terminal cohort**. The first-tag-exit
record and the earlier cash receipts belong to each prefix, not to the
terminal class.

## Why some opening balances can be carried separately

For a fixed state and action, the pinned day-five code reads opening
debit balances for funding and transfers, reads seller state and capital
for feasibility, and reads operations determined by the orders and
nominee. Recipient-only accounts (such as prior owner receipts and the
provider) are never debited at H5. Their previous balances do not select
an action or fund a payment. Adding a carried credit changes each
recipient's final absolute balance and the conservation total by the same
amount, not the new transfer. Induction over the ordered postings gives
the same H5 events and ending operating state; reconstruct the full
closing balance by adding the actual carry of **each** prefix to the
canonical closing row. Do not copy one prefix's full row into another.

The code executes the final-day loop extracted from the pinned ledger
source, including the dry liquidation-fee patch. The charge amendment
changes day four only. Charge-1 whole histories can be compared under
both implementations. At charge 0 the original whole history may have
different wallets; only the extracted terminal loops are compared with
the **same** actual amended starting state. A fee-zero subset also
matches unpatched original full histories.

### Worked cases

When f2 was paid for base at 3 rather than extra at 4, the early buyer
sweep and the earlier input spending differed. The H5 operating state
could still match, as it does in the two archived all-wait low histories
with seller cash (0, 4, 1). The same H5 fresh paid-extra action produces
the same new transfers. The full ending balances are different after
reinstating the two different carries. A losing quote of 4 versus a
losing tied quote of 3 also gives distinct public early offers even when
the same terminal state and carried cash happen to match.

By contrast, one history has f1 defaulted and another has f1 withdrawn
with the same cash and the same available H5 actions. The terminal events
can match, but the full seller status row does not. This happened in
14 equal-menu groups, so menu equality is not a safe key. Cash and kit
alone produce only 51 groups, with 23 hiding distinct status vectors.
The perturbation controls preserve canonical output when only earlier
owner/provider credits change, but reject insufficient escrow or founder
funding.

## Audited scope and budget

| Scope | Physical state classes | Funded witnesses | Dry cases at 0 and 1 | Forecast incl. setup |
|---|---:|---:|---:|---:|
| All 1,104 prefixes | 95 | 1,457 | 1,768 | 8,731 |
| New 768 prefixes | 91 | 1,397 | 1,640 | 8,355 |

The forecast charges two calls per representative wet or dry case plus
the registered 2,281 setup calls. It includes every dry action profile
at both endpoints, not just one control per prefix. Preserve the exact
named witness identities and both demand branches for all original
public prefixes. A separate program verified those associations and the
counts using opening wallets and actual eligible nomination rules.

The diagnostic run used 5,582 counted calls, including 861 full amended
H5 paths, 396 original paths with the fee rule, 317 fee-zero unpatched
controls, 1,727 extracted day loops, and 2,281 setup calls. Tests
covered no award, refunded attempts, paid extra, both dry endpoints and
the boundary controls above. This is not a full terminal settlement bank.
Lean checks transfer-offset arithmetic, the conditional age bound and
the forecast, not the Python source-to-state reasoning. No strategic,
mixed-equilibrium, price, or empirical conclusion follows.

[Next: build and independently compare the complete reduced terminal bank](../prompts/190-next-research-step.md).
