# No-credit bidder responses and the option to wait

This intake connects the readable report and a new verification lane to the
original CP145–153 results. CP142–144 are replayed as predecessors. It does
not merge the numbered branch or replace the equipment-credit experiment.

## What changes when rivals can afford to return?

| Study | Finding in the registered model | Boundary |
| --- | --- | --- |
| [CP145][145] | With common future opportunities and award law, the floor quote's expected capacity advantage is at least 1/2, including H1. Making later opponents depend on the actual H1 recipient takes the floor-minus-premium gap from +7/512 with one H2 rival to −29/256 with two. | Handwritten policy-copy argument under common future law; the reversal compares two specified bids with stipulated rivals, not an H1 equilibrium. |
| [CP146][146], [CP147][147] | With one cash and a last-date kit, the H1 loser strictly wants the H2 base sale under the tested funded H3 continuations. Letting it return only after an actual H2 payment changes the H1 gap from −29/256 to −37/256. | The H2 action is a conditional best response. A selected refund is not a payment, and other later bids are still prescribed. |
| [CP148][148], [CP149][149] | After receiving the H2 payment, the second entrant prefers the H3 floor to the retirement imposed earlier. Giving both entrants H3 choices shrinks the first entrant's 1/3 advantage across two paid-recipient histories to a support range of 0–1/6. | Ties are retained. The cash tiebreak selects the 1/6 case. Other rivals remain held, and the calculation does not re-rank H1. |
| [CP150][150], [CP151][151] | After the add-on is paid, 2 cash and zero measured capacity at the end of L can still finance a kit and base work. Under scalarized actual owner payout, waiting after that paid add-on is weakly optimal at L exactly when `λ ≤ 3p/(5+3p)`. | Here `p` is the assumed H5 funding probability and `λ` the weight per unit actually distributed. H3 is held; H5 demand is revealed after L. |
| [CP152][152], [CP153][153] | A costly-purpose seller can choose the extra work yet retire at L after being paid. When both entrants choose at H3, the same parameters can support either being the only one of those two that bids. | These are one- or two-entrant response calculations in a bounded history, not market-wide or mixed equilibrium. |

**Worked example (CP153):** Fix a 1/2 chance of funding at H5 and owner
payout weight 19/20. The first entrant can score 217/160 by bidding
when the second retires, but only 217/240 when both bid, against 19/20
by retiring. The second entrant with the material objective likewise
scores 77/40 as the only bidding entrant of the two, but 73/48 when both
bid, against 19/10 by retiring. Both opposite bid/retire pairs are
supported. If the second entrant values its paid add-on at weight 3,
only the pair with the second entrant bidding remains supported. A
third, prescribed bidder still offers the floor in all these comparisons.

The result depends on the named history: the first entrant received H1,
the second received H2, the old incumbent stays out at H3 and the third
entrant supplies a floor bid. Each entrant’s feasible moves are unchanged
when its goal weight changes. They share the later award mechanism, but
after L the first entrant cannot fund a bid: it has at most one cash and
no kit, versus two cash needed for the kit and base inputs. Combining
separately optimized later payoffs in another history without checking
that cash guard could count two winners for one order.

## Exact source and reproduction

- **Intake base:** [main after PRs 6–10][base] and its [five hosted jobs][base-ci].
- **Numbered source:** [c10ddc78][source], with its [four hosted jobs][source-ci].
  This full checkout supplies the original code, prospective registrations,
  ZIPs with manifests, reports and Lean proof sources. The
  [intake lock](../studies/numbered-no-credit-lock.json) pins its commit/tree,
  verifier and registry bytes, and exact CP142–153 archive records.
- **Historical preservation:** the first 111 registry records in the pinned
  source equal the full registry at [CP140][cp140]. Their original replay
  and all main/equipment checks stay in place. CP127 (the posted ledger)
  already exists in both trees with identical bytes. CP142–144 connect the
  no-credit branch back to CP127; CP141's separate reporting audit is not
  a dependency of this replay. No archive is counted as a second study.
- **Native execution:** the original verifier checks all 124 archive
  manifests in the CP153 tree. The new job then executes the native
  experiment, oracle and Lean checks for CP142–153, not the unrelated
  post-CP140 CP141 replay. The 77 Lean declarations are local checked
  statements, not a proof of the simulator or the whole continuum game.
  The original full Python and Lean archive jobs remain available at
  the numbered source. See [validation](validation.md#no-credit-response-intake).

Use two separate checkouts (Linux, Python 3.11+, Lean 4.19.0):

```sh
# From the integrated checkout, set NUMBERED to a separate clean checkout
# detached at c10ddc78d6ee5355238b22d145c559b7c1f73f43.
python -m unittest discover -s tests -p test_numbered_no_credit_intake.py -v
python studies/verify_numbered_no_credit.py "$NUMBERED"
```

This is exact finite evidence about the stipulated market, supplemented by
handwritten boundary arguments and machine-checked local arithmetic. It
does not estimate the funding probability, motive, owner payout weight,
welfare, long-run firm survival or population-wide persistence of purpose.
The [next no-credit test](../prompts/post-no-credit-response-intake.md)
asks whether the shared H5 award still permits separate continuation
optimization with a different L charge. That task is now completed and
curated in the [CP154–157 waiting intake](waiting-receipt-intake.md). The separately registered
[equipment-credit question](../prompts/post-pre-award-equipment.md) does
not use this payout scalarization.

[base]: https://github.com/eidolon1222/competition-and-purpose/commit/2d2d232b833e0ca737384c6a690a84135941a45a
[base-ci]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48682785926
[source]: https://github.com/eidolon1222/competition-and-purpose/tree/c10ddc78d6ee5355238b22d145c559b7c1f73f43
[source-ci]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48686113613
[cp140]: https://github.com/eidolon1222/competition-and-purpose/blob/7fee5f7ed7478ad6576b1c4858199620c009bdc2/studies/archives.json
[145]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/h1-continuation-coupling.md
[146]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/incumbent-reentry-incentive.md
[147]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/h3-return-reversal.md
[148]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/h3-founder-response.md
[149]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/h3-mutual-response.md
[150]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/next-funded-tender.md
[151]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/uncertain-tender-payout.md
[152]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/early-purpose-reoptimization.md
[153]: https://github.com/eidolon1222/competition-and-purpose/blob/c10ddc78d6ee5355238b22d145c559b7c1f73f43/docs/joint-entry-cash-response.md
