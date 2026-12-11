# Version 0.2.0 research release notes

**Status at preparation.** Version 0.2.0 identifies the software and this release candidate. The owner has a [concrete licensing proposal](licensing-proposal.md) to review. These are draft notes. The [GitHub releases page](https://github.com/eidolon1222/competition-and-purpose/releases) lists published releases. The [publication PR](https://github.com/eidolon1222/competition-and-purpose/pull/14) records the exact reviewed integration SHA and run links as they become available. An immutable source commit is sufficient for a citation while a version tag and DOI are pending.

## Question and finding

Can a seller that pursues a costly purpose remain in a market with repeated tenders and scarce working funds? A founder starts with 3 and waits twice. On one feasible late sale, a lender-funded kit lets it close with 3 cash and an equipment debt of 1. The next principal payment and upkeep leave 1. The matched input-only sale leaves zero. Discounted closing capacity from the late equipment sale alone is 9/8. The earlier ceiling of 1 cannot be carried across the contract change. If a funded rival delivers at the floor on every H date, the original still exits almost surely. The proof with optimizing entrants under the equipment contract remains open. [Brief](../research-brief.md) · [Technical argument](../pre-award-equipment-credit.md)

The package includes the registered contracts, named ledger, matched three-date optimizer, independent balance checks, exact results, seven local Lean declarations and separately pinned no-credit studies. The computation has two exact solvers of a common verified graph. The feasible history with equal bids at 4 and the benchmark with a prescribed rival at 3 answer different questions. Lending terms are stipulated. Supplier observations describe payment records and do not estimate the effect of this contract. [Model comparison](../model-comparison.md) · [Observed evidence](../supplier-linked-payment-pilot.md)

## Source, validation and citation

| Item | Exact record |
| --- | --- |
| Scientific inputs | The assembled research source is [952b55f30ac9212f9e33769efe9cfbbb7d37c387](https://github.com/eidolon1222/competition-and-purpose/tree/952b55f30ac9212f9e33769efe9cfbbb7d37c387), the main revision after PR #13. Its [eight hosted jobs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48746801486) include the [replicated calculation](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48746801486/job/149852378373). The equipment registration, implementation, freeze and its checks are linked in the [verification record](../validation.md#pre-award-equipment-credit-on-11-december-2026). |
| Derived publication revision | [Publication PR #14](https://github.com/eidolon1222/competition-and-purpose/pull/14) identifies the reviewed editorial head, merge commit and post-merge check results. For an issued release, the tag's resolved commit and the full SHA printed in the release body must match. |
| Included numerical evidence | [Frozen table](../../studies/pre-award-equipment-results.json), 64 cells, 736 decision states, 12,807 ledger checks, 12,807 independent direct resolutions and 3,745 equipment-off replays. The [numbered intakes](../../studies/README.md) pin their original sources. |
| How to cite | **eidolon1222. *Competition and Purpose: Financing Rules and the Limits of Competitive-Selection Arguments*. Software, version 0.2.0.** Append a permalink to the exact commit inspected. For example, the scientific inputs above can be cited with their [source permalink](https://github.com/eidolon1222/competition-and-purpose/tree/952b55f30ac9212f9e33769efe9cfbbb7d37c387). [Machine-readable citation](../../CITATION.cff) |
| Proposed GitHub entry | Tag `v0.2.0`, title **Financing Rules and the Limits of Competitive-Selection Arguments (v0.2.0, research draft)**, marked **pre-release**. Both the tag and release slot were unused at preparation. The published release should name the final licensed revision by full SHA and link its passing research and metadata jobs. |

From the root with Python 3.11+ and no network, run:

```sh
python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json
```

A match prints `EQUIPMENT_RESULT` and the complete JSON. The hosted solver has a limit of 810 seconds. Lean 4.19.0 and the named upstream checkouts are required for their separate audit lanes. The [verification section](../validation.md#publication-verification) provides the commands and scope.

## Archive metadata and account action

Use the [citation file](../../CITATION.cff) for the software title, creator **eidolon1222**, version **0.2.0**, abstract, keywords and repository URL. The resource type is **software** and the documentation language is **English**. For the archive's related identifier use the exact tagged GitHub release. Use the actual public release date. Describe rights by material, reproducing the approved scope notice, public-data attribution and exceptions. Preserve the source and archive pins. Zenodo gives `.zenodo.json` precedence over the CFF if both exist, so the CFF is the single active source here. A single blanket record license cannot describe the proposed mixed contents. Confirm the per-material rights on the record before distribution. [Zenodo CFF guidance](https://help.zenodo.org/docs/vcs/describe-software/citation-file/)

The linked Zenodo account setting could not be inspected with the available connection. When rights are settled, the GitHub owner can sign in to Zenodo with that account, open the GitHub integration, choose **Sync now**, and enable this exact repository before publishing the reviewed GitHub release. Check the processed release in Zenodo, open its record, compare its source tag, creator, version and rights, and verify its archive status. If the integration cannot process it, inspect the reported error. A manual deposit of that exact tag in an authorized cloud workspace is another route. Avoid a duplicate deposit. [Enable a repository](https://help.zenodo.org/docs/vcs/enable-repository/) · [Archive and inspect the record](https://help.zenodo.org/docs/vcs/archive-software/vcs-upload/) · [GitHub citation guidance](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content)

No DOI is recorded for this package at preparation. The GitHub integration issues a DOI when the release is processed. Manual deposit has a separate reservation process. Once verified, cite the **version DOI** for the exact object. A **concept DOI** groups versions of the project. Add the verified version identifier to subsequent citation metadata and identify which record it describes. Leave the published tag at its original commit. [Zenodo DOI versioning](https://support.zenodo.org/help/en-gb/1-upload-deposit/97-what-is-doi-versioning) · [Reservation and the GitHub integration](https://support.zenodo.org/help/en-gb/24-github-integration/73-can-i-pre-reserved-a-doi-before-a-github-release) · [GitHub release management](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)

## Repository discovery fields

| Field | Value prepared for the repository About panel |
| --- | --- |
| Description | Conditional models of competition, credit and costly goals, with reproducible calculations, scoped Lean checks and explicit limits. |
| Website | https://github.com/eidolon1222/competition-and-purpose/blob/main/docs/research-brief.md |
| Topics | `game-theory`, `economic-modeling`, `formal-verification`, `lean4`, `reproducible-research`, `philosophy-of-ai` |

[Public description, introduction and review-request drafts](communications.md) · [Publication continuation](../../prompts/publication-continuation.md)
