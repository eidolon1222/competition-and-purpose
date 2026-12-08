# Prompt 093: implement and independently verify the second-renewal ledger

Use only SofiyaGithub, authenticated as eidolon1222, for
eidolon1222/competition-and-purpose. Verify exact current head and
hosted Python/Lean checks, and neither project actively running.
Do not overwrite concurrent work, update main or the open parallel
PRs, change access, or contact anyone. Follow
[CP093's design](../docs/second-renewal-protocol.md),
[config](../docs/second-renewal-protocol.json),
[hand fixture expectations](../docs/second-renewal-fixtures.json)
and [independent review](../docs/second-renewal-review.md).

1. Pin CP092's archive, exact baseline source, recipe IDs and all
   predecessor tests and trial receipts. Use
   `python studies/verify.py manifest` to validate the registry.
   Replay the bounded CP092 Python and Lean artefacts without
   generating its complete physical sweep again.
2. Implement a literal, type-blind stage ledger or explicitly checked
   extension with separate ordinary and restricted buyer accounts.
   Lock opening balances, report and eligibility, acceptance, available
   supplier cash, delivered service, and earned versus cleared
   invoices by stage. Keep old paths, costs and timestamps unchanged.
   Pay only for delivered bases. No duplicate keys, second offer to
   the first recipient, fallback, cross-reserve borrowing or second
   payment financing an earlier action.
3. Run **only the ten pinned fixtures in both arms**. With the extra
   slot off, remove the extra reserve and second-slot fields and
   compare the complete legacy state/event record to the old ledger.
   Under both-slot operation, compare invariant ordinary flows,
   offers and first service, without requiring the other vendor's
   final cash or service to remain unchanged. Preserve both failed
   and affordable openings, zero and one/two paid renewals, and noisy
   false positives separately from true pilot delivery. Validate
   side swaps including the changed tie ticket. Do not repair a fixture
   by quietly changing the frozen rules if its initial expectation
   is wrong; document and independently review any correction first.
4. Use a separate literal chronology or isolated hand-derived
   oracle, and reproduce exact traces and guards independently.
   Add Lean 4.19.0 checks for restricted funding, single-recipient
   assignment and accounting conservation only, not a purported
   full code refinement proof. Run exact local Python and Lean
   checks, obtain immutable review, and nonforce-push the verified
   research update. Confirm exact hosted checks.
5. Explain the buyer reserve and one-slot placebo, one worked
   path and the strongest objection; save a precise continuation
   prompt for the predeclared matched strategic comparison and
   update the prompt index.

**No payoff matrix, best-response calculation or broader physical
sweep in this increment.** The fixture outcomes and scoped Lean
facts do not demonstrate equilibrium, order prevalence, long-run
growth, or empirical survival.
