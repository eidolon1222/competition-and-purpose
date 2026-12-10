# Integration review for the joint cash and paid-purpose study

The candidate starts at the main revision that merged the two identification studies. It brings the registered monetary inputs, their verified CP122 support, the joint-outcome calculation and the bounded timing evidence into the same checkout. The source revisions below distinguish the registration from its subsequent execution.

| Source | Shared history and unique evidence | Integration decision | Source checks |
| --- | --- | --- | --- |
| [Main, 8e473fb][main] | PRs 3 and 4 brought the CP084 synthesis, the later claim map, CP-ID01 and CP-ID02 onto main. Main and the numbered source share [b83447b][common]. From that ancestor, the compared heads have six main-only commits and 112 numbered-only commits. | Keep main's corrected guides, 13 CLI commands, core test suite, identification oracles and 90-declaration core Lean package. Preserve the two original identification branches and their open review records. | [Main push][main-run] |
| [Numbered registration, 9d9422f][numbered] | CP123 freezes the shared-policy comparison after [canonical CP122, e98ac0c][canonical]. Its 100-entry registry also contains earlier studies outside this comparison. | Keep the exact CP123 machine lock, prose and prompt, CP121's registration, CP120's tie selection and CP122's canonical result. Select four predecessor ZIPs by their published hashes. Replay the complete historical registry from a separately pinned checkout. | [Registration push][number-run] |
| [Numbered result, 1ce2890][published] | CP124 adds one commit to the CP123 design. Its 101-entry registry includes the exact published joint outcome. | Adopt the original ZIP and its source text. Compare its rows, monetary paths and policy witnesses using independently written code. | [Result push][result-run] |
| [Two-tender and payment review, 1656cd5][review] | This head and the numbered registration each have one commit beyond canonical CP122. It adds the cross-implementation comparison, two-tender solver and separate tree checker, payment source/transcription and two regression tests. | Bring those programs, protocols, evidence files and tests into this checkout, using the identical canonical CP122 ZIP. Retain the original prospective LR01/E01 revision [9adb1c6][plans]. | [Review push][review-run] |
| [Independent CP122, 485e2d0][replica] | Its common ancestor with the numbered registration is [CP121, b114daa][cp121]. Ninety-nine archive blobs match the canonical predecessor registry. The two CP122 ZIPs have different source, layout and hashes. | Preserve the independent implementation under its published SHA. CI checks out its single ZIP and runs the comparator. The integrated registry has precisely one CP122 entry. Count the two implementations as a replication of one experiment. | [Replication push][rep-run] |

## What readers can reproduce

| Question | Report, inputs and executable evidence |
| --- | --- |
| Does one equilibrium combine expected cash parity with a positive chance of actual paid purpose? | The [registered protocol](delivery-finance-joint-paid-purpose-design.md) and [machine lock](delivery-finance-joint-paid-purpose-design.json) specify an eligible paid event: the designated vendor must win, perform the add-on and have it paid in the same terminal packet. Both work and reserve wallets enter cash. The independent coins are conditional on the public cue. All positive-mass credit slices must share one filing policy for the stronger target. |
| Is the earlier equilibrium support preserved? | The [canonical mixed-filing result](delivery-finance-mixed-filing.md) and [two-implementation comparison](mixed-filing-replication.md) identify 1,480 pure policy pairs and 1,426 strict flags. The [canonical CP122 ZIP](../studies/archives/competition-purpose-cp122-mixed-filing.zip) provides the Nash strata for the new calculation. The published comparator also checks the five registered scalar supports and all 14,040 candidate cells. |
| How does payment affect eligibility at the next tender? | [LR01 protocol](reinvestment-entry-design.md), [results](reinvestment-entry-results.md) and [all decision records](../studies/two-tenders-results.json). |
| Which payment timings are observable? | [E01 plan](payment-timing-plan.md), [four-quarter description](payment-timing-evidence.md), [source transcription](../studies/payment-timing.csv) and [complete original Q2 release](../studies/dsit-jul-sep-2024.csv). |

## Source integrity

The [integrated registry](../studies/archives.json) contains the five original CP118, CP119, CP120, CP122 and CP124 records. Their compressed ZIPs total 249,577 bytes. The four predecessor ZIPs account for 186,624 bytes. The [source verifier](../studies/verify_joint_sources.py) checks the frozen CP123 design hash first. It then verifies file sizes and SHA-256 digests of the four ZIPs, the monetary packets and other named internal members, CP121's machine lock and the exact CP122 continuation. When given the historical checkout, it compares all five complete registry records. CP122's own hydrator independently checks CP121's prose and CP120's prompt. The archive members are the signed-off historical bytes; extraction, hydration and output regeneration take place in temporary directories.

The two CP122 SHA-256 digests are `4014cb42cf6e01cd93f5c2ba520f1b2d2263dd98306e661e4929e1b225ddeba2` (canonical) and `9cd87274bfcc68a73e2b19a4380c1b7715b098005545d6c8e61269a97f721fca` (independent). The [comparison program](../studies/compare_mixed_replays.py) rejects a mismatched input. The original source reports and downloadable archives retain their separate provenance. The source branch's historical limitations, including CP020's one-pass iterator edge case, remain documented in the [pinned validation record][old-validation].

## Integrated verification

The [workflow](../.github/workflows/research-checks.yml) keeps main's checkout as the execution root for its core Python suite, all 13 CLI checks and the core Lean build and axiom audit. The included LR01 and E01 regression tests run during ordinary test discovery. The integrated Python job rehydrates CP122 using the files in this candidate, checks its tests plus its two registered console receipts, compares the independent replica and runs the new joint verification. The Lean job also compiles and audits the new joint study's local theorems.

Two historical lanes use the numbered source at its exact CP124 result SHA. Its original Python verifier replays the full 101-item historical registry, and the Lean job runs its original core and standalone archive audits. A failed historical Python replay fails the integrated Python gate. This arrangement preserves the original dependency chain and the independent reviewer's ability to reproduce it without adding 96 unrelated historical ZIPs to main. The complete historical source runs linked above describe their respective source revisions. The candidate's own pull request records checks on the assembled tree.

From the candidate checkout with Python 3.11+ and Lean 4.19.0:

```sh
python studies/verify_joint_sources.py --replay-mixed
python studies/verify_joint_outcomes.py python
python studies/verify_joint_outcomes.py lean
python -m unittest discover -s tests -v
python formal/verify.py
```

For the inter-branch check, point the first command's optional `--numbered` argument at a checkout of [1ce2890][published]. Run `python studies/compare_mixed_replays.py PATH/TO/REPLICATION.zip` with the [independent ZIP][rep-zip]. In the exact numbered checkout, `python studies/verify.py python` and `python studies/verify.py lean` replay the two complete historical lanes. Published fixture bytes use POSIX line endings and paths. Linux is the reference environment for that historical replay.

[main]: https://github.com/eidolon1222/competition-and-purpose/commit/8e473fbde7f1bf278914b6ef570ae5e284908674
[common]: https://github.com/eidolon1222/competition-and-purpose/commit/b83447ba007d94e6e3aaf129c17ebe61d222c54b
[numbered]: https://github.com/eidolon1222/competition-and-purpose/commit/9d9422fa7ca463ec68ef04d3d22ef329f25abd0a
[canonical]: https://github.com/eidolon1222/competition-and-purpose/commit/e98ac0c88e372fb8b23f17c1c27bdbe2fc6b0330
[review]: https://github.com/eidolon1222/competition-and-purpose/commit/1656cd5e5ca4e8928d666a66a34264080d489e43
[replica]: https://github.com/eidolon1222/competition-and-purpose/commit/485e2d033c06a5fe6d71cada4b5a7e4e4a3b2e44
[cp121]: https://github.com/eidolon1222/competition-and-purpose/commit/b114daa2b410b07f3311feee2baece1f30ae2d05
[plans]: https://github.com/eidolon1222/competition-and-purpose/commit/9adb1c6e43fa6c2c3d364328650db7db69d8f9ab
[main-run]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48399036089
[number-run]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48397747608
[review-run]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48390012479
[rep-run]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48384259062
[old-validation]: https://github.com/eidolon1222/competition-and-purpose/blob/8e473fbde7f1bf278914b6ef570ae5e284908674/docs/validation.md#known-archived-cp020-iterator-defect
[rep-zip]: https://github.com/eidolon1222/competition-and-purpose/blob/485e2d033c06a5fe6d71cada4b5a7e4e4a3b2e44/studies/archives/competition-purpose-cp122-mixed-filing.zip

[published]: https://github.com/eidolon1222/competition-and-purpose/commit/1ce2890edf45948e3dbe45d94fa104c274b92864
[result-run]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48404083911

The full-source lane also runs the numbered core tests and its matched-verification CLI. This preserves the numbered-only CLI alongside the 13 commands from main. The [candidate validation](validation.md#joint-outcome-integration) gives actual local counts.
