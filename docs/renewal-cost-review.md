# Independent prospective design review: CP091

**Scope reviewed:** registration, formulas, exact predecessor recipe
order and declared anchors. No new ledger path, payoff table,
best-response support, or empirical data was generated in this review.

1. **Opening mask verified.** In the pinned CP089 order, IDs 36–47
   select both pilot add-on and verification; the last two binary
   upgrade choices and three renewal choices account for these 12 IDs.
   At opening cash 4 their cost rises from 4 to 5; every ID 0–35
   remains available. At cash 5 all 48 fit both costs. The 36-ID mask
   is `000fffffffff`; the 48-ID mask is `ffffffffffff`. Both roles
   and objectives use the same mask in each arm.
2. **Menu and costs are separated correctly.** At the higher cost the
   natural feasible menu is already the intersection, so H2 is F2
   at all settings. H1 equals F1 at cash 5, not at cash 4. At cash 4
   remaximization is necessary for both roles: removing a possible
   deviation can create a best reply even when the remaining payoffs
   are unchanged. Comparing the old support restricted to remaining
   IDs with the new support would not suffice.
3. **Anchors pass the opening guard at both costs.** ID 29 requests
   the pilot add-on without verification, goes to the up1 branch
   when eligible, and prefers the renewal add-on (debit 4 at cash
   4). ID 40 requests pilot add-on plus verification, goes to the
   up1 branch when eligible, and chooses base renewal (debit 5
   at cash 5). B uses ID 1 (no pilot add-on or verification, base
   renewal) and owes 2 at opening in both anchors. This does not
   say either supplier can afford later decisions.
4. **Budget and storage verified.** 57,600 fresh records and 460,800
   base paths at cost two; 691,200 matrix bytes; 144 distinct new pure
   support rows and 96 new qualifying rows; 41,472 and 27,648 bytes
   with the fixed row width. The 384 logical rows represent 240
   distinct rows including CP090 F1. The independent physical budgets
   are 1,536 spot, up to 768 first-qualifier and 96 full anchor paths.
   The 32 extra focal calls reuse the two symmetric arms from the
   base pass. Preserve changed IDs by exact XOR of the full bit rows
   instead of relying on an aggregate count or duplicating the archive.
5. **No stronger inference licensed.** The higher-cost comparison
   changes both spendable cash and what can be done at later dates.
   Even a held opening menu does not fix those mechanisms. Apart
   from the two retained anchors, baseline CP090 moments cannot
   supply linked cross-cost latent paths. New H1 qualifiers, if any,
   require bounded spot replay against the pinned cost-one ledger;
   no cost-one sweep. Empty pure support remains unresolved rather
   than coded as absence of all viable behavior.

The design is ready for its bounded execution. The strongest remaining
objection is the sealed menu plus fixed buyer's one terminal order:
later production, bargaining, substitution and strategic buying are
not identified by this comparison.
