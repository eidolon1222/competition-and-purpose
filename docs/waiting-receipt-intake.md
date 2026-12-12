# Waiting and the identity of the earlier paid seller

This intake extends the [CP145–153 no-credit results](no-credit-response-intake.md)
with four completed studies. It uses their original source, not a merge of
the numbered history. It does not change the market rules, replace the
equipment-credit model or solve a new game.

| Study | What it changes | What it finds |
| --- | --- | --- |
| [CP154][154] | Holds the H3 receipt to f1 and both waits at L; changes only the low-date charge. | A unit charge leaves neither focal seller able to bid at H5. At zero charge one focal bidder can expect capacity 1 against the fresh bidder, but two focal bidders each expect only 2/3: there is one award, not two. At payout weights `[2/3,1]`, opposite pure bid/retire pairs are possible at the terminal tender. |
| [CP155][155] | Keeps the f1-paid H3 ticket; lets both focal firms wait or retire at L before H5 demand is revealed. | With zero L charge, both wait below `2p/(5+3p)`, opposite wait/retire pairs are supported between that and `3p/(5+3p)`, and both retire above the upper boundary. Adjacent supports coexist at equality. These sets agree across all compatible complete pure H5 selections in this comparison. With the unit L charge and positive payout weight both retire; ties at zero are retained. |
| [CP156][156] | Keeps the same three H3 floor/base bids but selects the actual payment to f2 rather than f1. | The named payment changes later funding. At zero L charge, a 1/2 chance of funding and payout weight 4/5, f2's material waiting score is 14/5 versus 16/5 from early retirement. Its purpose waiting score is 257/80, above early retirement by just 1/80. Both arms retire on the f1-paid ticket. |
| [CP157][157] | Adds the actual f3-paid ticket and combines all three fixed-profile H3 receipts. | The f3-paid state leaves f1 unable to fund H5. With zero L charge f2 can finance base but not the extra after that receipt. The calculation keeps joint allocations, owner distributions and complete strategy selections linked. |

In these tables `p` is the specified probability of a funded H5 tender.
Payout weight `λ` applies to cash actually distributed to the owner, not to
cash still held by the firm. The separate purpose weight applies to a paid
add-on.

## Worked case: why the extra work appears only one time in twelve

H1 paid f1, H2 paid f2, and all three sellers make the same H3 floor/base
offer. At zero L charge, `p=1/2` and `λ=4/5`, material f2 retires at L
regardless of the H3 recipient. Purpose-weighted f2 (weight 3) waits only
if it is paid at H3. It then retires if H5 is dry. If H5 is funded, it
ties the fresh bidder f5 and completes the paid extra when selected. The
joint probability is `(1/3) × (1/2) × (1/2) = 1/12`; material f2 never does
the extra. H5 payee probabilities for f2, f5 and no paid order are
`(1/12, 5/12, 1/2)` with purpose and `(0, 1/2, 1/2)` with material.

For f2, expected undiscounted owner distributions at L and H5 are
`(8/3, 0)` in the material arm and `(4/3, 1/2)` in the purpose arm. The
extra is not a cash advantage. Their own objective scores also do not
measure common welfare. There are 2,048 compatible complete pure
strategy selections for each worked arm and prior declaration and four
distinct detailed realized laws with the same displayed projection. The
count of strategies is not what determines the payment probabilities.

**Strongest remaining objection:** the H3 bids are held. If one seller
waits rather than bids, its absence invalidates the old roster, receipt
weights and potentially several later continuation states. The results
do not establish an H3 bid equilibrium, a mixed equilibrium, actual
motive/welfare, demand odds, or firm or population survival.

## Source and validation boundaries

- [Pinned CP157 numbered tree][source] and its [four hosted jobs][ci].
  The [lock](../studies/numbered-waiting-lock.json) pins the commit and
  tree, original verifier, full 128-entry registry, and four new archive
  records. It compares the first 124 records to the canonical digest of
  the complete [CP153 registry][old], including the CP140 prefix.
- The full source keeps its report, registration, prompt, source and ZIP
  dependencies. CP154 uses the previous ledger (CP127), CP153 and its
  inputs (including CP145–152); CP155, CP156 and CP157 extend that chain.
  The native manifest verifies all 128 archives. The new job selects
  only the four new packages: it replays their original traces, exact
  report bytes, independent oracles and focused Python checks. These
  packages can replay predecessor checks as part of their own runs.
- The 35 Lean 4.19.0 declarations check local thresholds, ledger
  arithmetic and named probability/score identities. They are not a
  proof of the simulator or a field claim. The earlier CP142–153 job,
  its 77 declarations, both historical Python shards and all core and
  equipment checks stay in place. See [validation](validation.md#waiting-receipt-intake).

From the integrated checkout, use a separate clean checkout at the full
CP157 commit, Python 3.11+, and Lean 4.19.0:

```sh
python -m unittest discover -s tests -p test_numbered_waiting_intake.py -v
timeout 810s python -B -m studies.verify_numbered_waiting "$NUMBERED"
```

[Historical CP157 handoff to test a genuine H3 deviation](../prompts/post-waiting-receipt-intake.md). [Current task](../prompts/README.md).

[154]: https://github.com/eidolon1222/competition-and-purpose/blob/c69b7995f5ce55e3ea540d17b5d8561dea905a57/docs/shared-h5-award.md
[155]: https://github.com/eidolon1222/competition-and-purpose/blob/c69b7995f5ce55e3ea540d17b5d8561dea905a57/docs/pre-demand-waiting.md
[156]: https://github.com/eidolon1222/competition-and-purpose/blob/c69b7995f5ce55e3ea540d17b5d8561dea905a57/docs/paid-recipient-waiting.md
[157]: https://github.com/eidolon1222/competition-and-purpose/blob/c69b7995f5ce55e3ea540d17b5d8561dea905a57/docs/three-paid-tickets.md
[source]: https://github.com/eidolon1222/competition-and-purpose/tree/c69b7995f5ce55e3ea540d17b5d8561dea905a57
[old]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/studies/archives.json
[ci]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48709550243
