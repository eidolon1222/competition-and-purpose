# When the third-tender bids can change

This intake links and replays four completed no-credit studies after the
[CP154–157 waiting intake](waiting-receipt-intake.md). It neither merges
the divergent numbered history nor changes the loan or market rules on main.

| Study | What changes | Exact finite result |
| --- | --- | --- |
| [CP158][158] | The second focal seller can bid with its existing kit or wait; the first and fresh sellers keep their bids. | The ordinary floor bid beats waiting in all 60 matched cases and every compatible pure continuation; the smallest gap is 7/12. Waiting changes the named H3 roster from three tickets to two. |
| [CP159][159] | The first seller must buy a kit before bidding and pays for it even if it loses. | With no low-date charge and high payout weight, the bid-minus-wait difference is `2/3 − λ/4` on the registered high-weight segment. It is zero at 8/3; at λ=3 waiting beats bidding by 1/12. A unit charge reverses the worked high-payout comparison. |
| [CP160][160] | Both focal sellers can independently bid or wait; if both wait the fresh f3 actually wins the order. | The second seller strictly prefers the ordinary bid. With zero low-date charge and λ=3, f1 waits and f2 bids; at λ=8/3 f1's two choices are both supported. At a unit charge both bid throughout the tested grid. |
| [CP161][161] | f2 can also offer an extra with the same floor quote, paying an additional input only on its own delivered ticket. | In all registered settings and complete pure selections, f2 prefers ordinary bidding under the material score and the extra with purpose weight 3. f1's supported choices are unchanged. The extra leaves 3 cash instead of 4 on f2’s paid ticket, but no cash is spent on that extra if another seller is paid. |

## Worked comparison: the same price does not mean the same cash

At low-date charge 0, stipulated funded-H5 chance 1/2, payout weight
λ=4/5 and f1 bidding, the H3 floor has three named, equally weighted
tickets. f2 earns the same wholesale receipt of 3 with or without the
extra. On f2's winning ticket, the extra costs one additional input;
on the other two tickets it costs nothing. Under the material score,
f2 retires at L on its paid branch, so its expected L payout drops
from 8/3 to 7/3. The discounted score falls from 29/15 to 26/15.

Under the purpose score, f2 gets 3 score units for a paid extra, or
1 in expectation at H3. Some later capacity and owner payout are lost.
The total score goes from 1859/960 to 1351/480, a gain of 281/320.
This is not a gain in cash, and a delivered extra does not reveal the
seller’s true motive. The [full worked result][161] separates later
capacity, payout and named paid receipts.

At each public history the comparisons respect the same joint choices
for legal deviations. They do not rank deviations using maxima drawn
from incompatible continuation strategies. Multiplicities count those
strategies, not probabilities over them.

**Strongest remaining objection.** f3 and f5 are prescribed floor
bidders in the paired comparison. Changing just the fresh H3 quote may
change who gets paid, the effect of f2’s ability to provide the extra,
and later finance. These tested pure-response sets cover the specified
menus, not a full price game, optimizing-rival survival or empirical
behavior. The separate [equipment-credit research](pre-award-equipment-credit.md)
keeps its own incentives and score definition.

## Validation boundary

- [Pinned CP161 source][source] passed [five numbered jobs][ci].
  The [lock](../studies/numbered-h3-lock.json) checks its exact commit,
  tree, verifier and 132-entry manifest. It also reproduces the exact
  128-record CP157 prefix against the digest already preserved by the
  [waiting lock](../studies/numbered-waiting-lock.json).
- The additional main workflow lane runs the native manifest across
  all 132 archives, then executes reports, literal traces, independent
  oracles and seven focused checks per new package in CP158–161. Their
  Lean counts are 8, 9, 8, and 9: **34 local declarations** in all.
  The historical and equipment jobs are retained unchanged. Lean's
  assertions concern local rules/identities and do not prove the
  finite market implementation or its external validity.

From this main-based checkout, with a separate pristine checkout of
the full CP161 source, Python 3.11+ and Lean 4.19.0:

```sh
python -m unittest discover -s tests -p test_numbered_h3_intake.py -v
timeout 810s python -B -m studies.verify_numbered_h3 "$NUMBERED"
```

[Historical CP161 handoff to relax the fixed floor quote](../prompts/post-h3-strategy-intake.md). [Current task](../prompts/README.md).

[158]: https://github.com/eidolon1222/competition-and-purpose/blob/325198b817cfe7a2f37a91ef3925a89e806a98de/docs/h3-bid-or-wait.md
[159]: https://github.com/eidolon1222/competition-and-purpose/blob/325198b817cfe7a2f37a91ef3925a89e806a98de/docs/h3-kit-at-risk.md
[160]: https://github.com/eidolon1222/competition-and-purpose/blob/325198b817cfe7a2f37a91ef3925a89e806a98de/docs/joint-h3-bid-or-wait.md
[161]: https://github.com/eidolon1222/competition-and-purpose/blob/325198b817cfe7a2f37a91ef3925a89e806a98de/docs/h3-paid-extra.md
[source]: https://github.com/eidolon1222/competition-and-purpose/tree/325198b817cfe7a2f37a91ef3925a89e806a98de
[ci]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48737076583
