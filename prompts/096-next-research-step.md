# Prompt 096: verify the literal second-price ledger before solving

Use only SofiyaGithub, authenticated eidolon1222, and only the
eidolon1222/competition-and-purpose research branch already in use.
Inspect current remote and unfinished work, verify exact previous
hosted Python and Lean, and avoid duplicate execution. No force
pushes, main or parallel PR changes, access changes, purchases,
or external outreach. Read AGENTS.md and the advisory/validation
documents.

Read the [CP096 design](../docs/second-renewal-price-protocol.md),
[machine-readable freeze](../docs/second-renewal-price-protocol.json),
[hand cases](../docs/second-renewal-price-fixtures.json), and [review](../docs/second-renewal-price-review.md).
The [CP095 archive](../studies/README.md#cp095-slot-comparison) is
the pinned predecessor, with strategic results only for the
one-slot control and same-price two-slot treatment. Reproduce
its bounded certificate, verifier and standalone Lean audit as
specified by its archive README. CP096 has no new results or ZIP.

## One task: literal chronology and separate account only

1. Keep CP088 and CP094 byte-identical as immutable comparators.
   Add a separately priced CP096 sidecar with an explicit positive
   integer second face amount in 1–5 only when enabled. Use no price
   for the disabled slot. Verify validation before committing a
   priced receipt. Do not accept booleans, fractional or excess
   prices; a price below production cost is a valid loss control.
   Preserve information, award rules, clocks, reserves, and sealed
   vendor actions. No willingness filter or use of future cash.
2. Execute only the 9 preregistered hand chronology groups at
   their 18 locked setting/price combinations, 6 bad-price
   checks, and 3 scalar tie checks. Hand rows specify stage-3 seam
   expectations rather than observed or generated probabilities.
   Derive valid legacy paths for the hand states, document how each
   is realized, and fail closed on inconsistency. Also compare
   the 10 original CP094 legacy fixture pairs byte-for-byte at
   equal price/disabled state in both arms (20 comparator traces).
   If a seam and a valid trace require different state representations,
   ensure the end-to-end account guard and first-order projections
   are covered, without injecting an unreachable value silently.
3. Two immutable comparators: at enabled P2=P1 the full legacy
   CP094 output projects exactly, and at disabled the one-slot
   trace projects exactly. Across valid second prices, compare the
   full trace after removing only the observed second-price fields,
   not unrelated timing or receipt state. Check separate balances,
   no price-financed spend, true and false positives, base and
   add-on status, distinct invoice amounts and batch clearance,
   no fallback, loss-making and break-even cases, all weak ties,
   and role-swapped outputs where a hand/comparator path already
   contains the counterpart. No out-of-grid search.
4. Independent oracle and scoped Lean: recompute the literal
   hand expectations against actual events, verify separate cash
   identities and the affine paid-indicator update, and preserve
   unchanged first-slot decisions on every replay. Formal checks
   are local arithmetic/accounting, not semantic refinement,
   forecast, or new economic data. Include failure tests.
5. Freeze a bounded archive, run full local tests and have an
   independent reviewer certify the exact staged object. Publish to
   the expected remote parent without force; verify required hosted
   jobs on the shipped commit. Explain one negative (loss or
   blocked add-on) and one no-order control with exact cash. Record
   the next prompt and scope for a later affine strategy evaluation.

Stop if the model requires an unregistered resampling, affordability
test, buyer choice, extra case search or any strategic computation
now. The price design concerns a committed buyer and no
empirical prevalence or long-run competitive selection.
