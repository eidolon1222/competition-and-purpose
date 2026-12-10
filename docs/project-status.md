# Project status and source snapshots

## Research locations checked on 10 December 2026

| Location | Content and status |
| --- | --- |
| [Main at 93586b6](https://github.com/eidolon1222/competition-and-purpose/commit/93586b6e5474801bfb7ae10b06cf9af0b3d10244) | PRs 3, 4 and 5 are merged. Both identification studies are present. PR 5’s two parents are the preceding main and its approved head. [Main CI](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48583873907) passed 145 Python tests, 13 CLI checks, the 90-declaration core Lean audit and the 101-archive replay. |
| [PR 5](https://github.com/eidolon1222/competition-and-purpose/pull/5) | Joint-outcome integration merged from [cc9cba7](https://github.com/eidolon1222/competition-and-purpose/commit/cc9cba7a288241125393b66af8bea496be2ce002). Its source branch continues to support PR 6. |
| [Numbered CP140](https://github.com/eidolon1222/competition-and-purpose/commit/7fee5f7ed7478ad6576b1c4858199620c009bdc2) | The registered cash experiment is complete. Its predecessor and full 111-archive registry are pinned. [source CI](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48562949827) |
| [PR 6](https://github.com/eidolon1222/competition-and-purpose/pull/6) | Main-based review built on PR 5. It adds a curated 15-entry registry, an independent owner-cash audit, and the [continuing-market theorem](continuing-market-receipt-bound.md). [hosted implementation checks](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48567281327) |
| [PR 7, supplier pilot](https://github.com/eidolon1222/competition-and-purpose/pull/7) | Separately registered public acquisition, descriptive invoice timing and an audit of whether finance and subsequent output can be linked. |
| [Working-credit review](https://github.com/eidolon1222/competition-and-purpose/tree/research/funded-tender-input-credit) | New study based on [PR 6 at e612ae5](https://github.com/eidolon1222/competition-and-purpose/commit/e612ae5282075210595eba236938a4ce771aa225). [Result and controls](funded-input-credit.md) · [hosted results](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48589017278/job/149303407553) |

## Integration on 9 December 2026

| Location | Verified scope |
| --- | --- |
| [Main at 8e473fb](https://github.com/eidolon1222/competition-and-purpose/commit/8e473fbde7f1bf278914b6ef570ae5e284908674) | PR 3 integrated the documentation and PR 4 integrated both identification studies. Original PRs [1][pr1] and [2][pr2] retain their original heads and review histories. |
| [Numbered result at 1ce2890](https://github.com/eidolon1222/competition-and-purpose/commit/1ce2890edf45948e3dbe45d94fa104c274b92864) | CP123 registered the joint comparison. CP124 delivered the canonical result, archive and local proofs. |
| [Curated integration, PR 5](https://github.com/eidolon1222/competition-and-purpose/pull/5) | CP118, CP119, CP120, canonical CP122 and CP124 appear once in the curated registry. The review brings in LR01 and E01, independent checks and the [current report](current-results.md). See the [integration matrix](joint-outcome-integration.md) and [handoff](execution/joint-outcomes.md). |

## Historical snapshot

**Consolidation cutoff: 8 December 2026, 10:20 UTC.** This is a fixed
research citation cutoff, not a live tally or a merge of development histories.
For the argument and its evidence boundaries, read the
[research synthesis](research-synthesis.md). For what was checked, see the
[verification record](validation.md#synthesis-and-formatting-review).

| Track | Exact source revision used | Scope at cutoff |
| --- | --- | --- |
| Main | [`b83447b`][main] | Core through CP008, costly verification. |
| Numbered research | [`7d66ce0`][numbered] | CP009–CP084, separately registered in the [pinned archive manifest][manifest]. |
| Objective identification | [`892e917`][id1] ([PR 1][pr1]) | CP-ID01; open at cutoff, not main. |
| Robust identification | [`945c075`][id2] ([PR 2][pr2]) | CP-ID02 plus overlapping CP-ID01 history; open at cutoff, not main. |
| Historical project audit | [`701d6c4`][audit] | Dated review of earlier snapshots, including research through CP022. |

The research registry gives exact file hashes, sizes and Lean audit membership.
The [recorded formal report](../formal/verification/report.json) is authoritative
for the main theorem count. Do not combine counts across overlapping
histories. The [research studies landing page](../studies/README.md)
points to the pinned index without importing any archives into main.

## Earlier review on 9 December, before the identification merge

The [current synthesis](current-results.md) updates the historical cutoff above. The numbered branch's [canonical CP122](https://github.com/eidolon1222/competition-and-purpose/commit/e98ac0c88e372fb8b23f17c1c27bdbe2fc6b0330) and the [research review branch](https://github.com/eidolon1222/competition-and-purpose/commit/1656cd5e5ca4e8928d666a66a34264080d489e43) are separate from main. The review includes the complete [replication comparison](https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/mixed-filing-replication.md), finite eligibility and four observed payer-quarters.

PRs 1, 2 and 3 were open at this review. CP-ID01's head is an ancestor of CP-ID02. Integrate their unique work once and retain the protected original. The [current prompt](../prompts/post-consolidation-review.md) asks whether a funded long-run test is justified.

[main]: https://github.com/eidolon1222/competition-and-purpose/tree/b83447ba007d94e6e3aaf129c17ebe61d222c54b
[numbered]: https://github.com/eidolon1222/competition-and-purpose/tree/7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726
[manifest]: https://github.com/eidolon1222/competition-and-purpose/blob/7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726/studies/archives.json
[id1]: https://github.com/eidolon1222/competition-and-purpose/tree/892e917e54d5466247a321c2eb995392969bebd9
[id2]: https://github.com/eidolon1222/competition-and-purpose/tree/945c075b2615de33dd3f38788cf18d1b81554dd9
[pr1]: https://github.com/eidolon1222/competition-and-purpose/pull/1
[pr2]: https://github.com/eidolon1222/competition-and-purpose/pull/2
[audit]: https://github.com/eidolon1222/competition-and-purpose/tree/701d6c41b5660264de6f73ca5fd9f982c279972f
