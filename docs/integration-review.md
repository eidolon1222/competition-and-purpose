# Integration review of documentation and objective identification

## Revisions and decisions on 9 December 2026

The target for all three pull requests is [main at b83447b][main]. GitHub records the earlier base 0878e1b on PR 1. Comparing that source with current main shows three source-only commits and one main-only commit. PR 2 descends directly through the complete PR 1 head. This review uses the exact heads below.

| Pull request and source | Distinct work | Overlap and conflicts | Tests and formal evidence | Recommended action |
| --- | --- | --- | --- | --- |
| [1][pr1] · [research/objective-identification, 892e917][s1] · recorded base [0878e1b][old] | CP-ID01 inverts public observations under known payoffs. The protocol correction restricts continuations to pure deterministic policies. The counterexample shows why mixing can change the identification claim. | The original change covers 30 paths. All 17 identification-specific blobs match PR 2, including both corrections, implementation, oracle, figure, checked examples and Lean module. GitHub reports a conflict against main. | 112 Python tests and 74 audited declarations in its historical source configuration. [Push][c1] and [pull request][t1]. | Preserve the original branch and open PR as the record of CP-ID01. Its entire identification result is carried once in the successor. |
| [2][pr2] · [research/robust-objective-identification, 945c075][s2] · base [b83447b][main] | CP-ID02 jointly bounds a stable unknown cost and an add-on value. Its oracle checks 2,532 cases. In all 633 zero-width cases it recovers CP-ID01. Ten new local Lean declarations cover selected algebraic implications. | Five commits beyond the PR 1 head. Its 52 changed paths against main overlap the documentation in five places. The successor takes its 47 other blobs verbatim and reconciles the shared prose. | 143 tests, 13 CLI checks and 90 audited declarations in the combined package, including earlier results. [Push][c2] and [pull request][t2]. | Review the combined successor. Keep the original PR open for its review history. |
| [3][pr3] · [docs/consolidate-research-2026-12-08, 9694d32][s3] · base [b83447b][main] | Sixteen Markdown paths across the full PR. Eleven pages changed in the final correction. The CP084 synthesis retains its cutoff and citations. A dated addendum covers CP122 and the separate finite and empirical results. | README and the prompt index merge automatically. The conflicts in the validation record, examples index and formal index were reconciled in the successor, preserving both sets of results. | Source checks covered relative links, pinned paths, anchors, tables and math delimiters. Python and Lean passed on the [corrected push][c3] and [pull request][t3]. | Merge the exact documentation head first with a merge commit, subject to owner approval. |

## Prepared successor

The successor starts at the corrected documentation head. It applies the CP-ID02 content once without taking the protected PR 1 or PR 2 branch as a Git parent. GitHub can therefore preserve their separate review histories. The formal index has one row per module, and the package's single reported total is 90 declarations across 13 modules. Historical suite counts refer to their respective snapshots.

The only implementation adjustment beyond the PR 2 files makes the existing commitment CSV writer emit LF explicitly. Without this adjustment Windows adds one byte per row and exceeds the existing 90,000-byte artifact test. The Linux output and model calculations are the same. The successor includes the reconciled indexes and this review. The [validation record](validation.md) describes the two identification oracles and theorem boundaries.

If approved, merge PR 3 first, verify the new main, then recheck and merge the exact successor into main. Verify the resulting main and its Python and Lean jobs. The numbered and finite/empirical research branches have a separate publication history.

[main]: https://github.com/eidolon1222/competition-and-purpose/commit/b83447ba007d94e6e3aaf129c17ebe61d222c54b
[old]: https://github.com/eidolon1222/competition-and-purpose/commit/0878e1b033857b5954b8f9b79e78c1e3b5ec3d1a
[s1]: https://github.com/eidolon1222/competition-and-purpose/commit/892e917e54d5466247a321c2eb995392969bebd9
[s2]: https://github.com/eidolon1222/competition-and-purpose/commit/945c075b2615de33dd3f38788cf18d1b81554dd9
[s3]: https://github.com/eidolon1222/competition-and-purpose/commit/9694d324c3935749947bd08ced0a56963125cc2b
[pr1]: https://github.com/eidolon1222/competition-and-purpose/pull/1
[pr2]: https://github.com/eidolon1222/competition-and-purpose/pull/2
[pr3]: https://github.com/eidolon1222/competition-and-purpose/pull/3
[c1]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/47651637288
[t1]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/47651646334
[c2]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/47662254575
[t2]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/47662335279
[c3]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48390852204
[t3]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48390862505
