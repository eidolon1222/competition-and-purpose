# Version 0.2.0 research release notes

**Licensing approved on 11 December 2026.** Version 0.2.0 identifies the software. The [owner's decision](licensing-proposal.md) applies MIT to owner-controlled original Python and Lean and CC BY 4.0 to original research prose and explanatory figures. The [scope notice](../../LICENSE) and [third-party notices](../../THIRD_PARTY_NOTICES.md) identify exclusions and existing rights. The [release candidate record](https://github.com/eidolon1222/competition-and-purpose/pull/15#issuecomment-7631313109) gives the integration status, exact checked source and release text. GitHub published [the v0.2.0 prerelease](https://github.com/eidolon1222/competition-and-purpose/releases/tag/v0.2.0) on 11 December 2026.

**GitHub publication is complete.** External DOI archiving is optional and outside the current work plan.

## Question and finding

Can a seller that pursues a costly purpose remain in a market with repeated tenders and scarce working funds? A founder starts with 3 and waits twice. On one feasible late sale, a lender-funded kit lets it close with 3 cash and an equipment debt of 1. The next principal payment and upkeep leave 1. The matched input-only sale leaves zero. Discounted closing capacity from the late equipment sale alone is 9/8. The earlier ceiling of 1 cannot be carried across the contract change. If a funded rival delivers at the floor on every H date, the original still exits almost surely. The proof with optimizing entrants under the equipment contract remains open. [Brief](../research-brief.md) · [Technical argument](../pre-award-equipment-credit.md)

The package includes the registered contracts, named ledger, matched three-date optimizer, independent balance checks, exact results, seven local Lean declarations and separately pinned no-credit studies. The computation has two exact solvers of a common verified graph. The feasible history with equal bids at 4 and the benchmark with a prescribed rival at 3 answer different questions. Lending terms are stipulated. Supplier observations describe payment records and do not estimate the effect of this contract. [Model comparison](../model-comparison.md) · [Observed evidence](../supplier-linked-payment-pilot.md)

## Source, validation and citation

| Item | Exact record |
| --- | --- |
| Scientific inputs | The assembled research source is [952b55f30ac9212f9e33769efe9cfbbb7d37c387](https://github.com/eidolon1222/competition-and-purpose/tree/952b55f30ac9212f9e33769efe9cfbbb7d37c387), the main revision after PR #13. Its [eight hosted jobs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48746801486) include the [replicated calculation](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48746801486/job/149852378373). The equipment registration, implementation, freeze and its checks are linked in the [verification record](../validation.md#pre-award-equipment-credit-on-11-december-2026). |
| Editorial and licensing revisions | [ab1d17f904584c9648ea12b4f44088ed8cfc04bd](https://github.com/eidolon1222/competition-and-purpose/tree/ab1d17f904584c9648ea12b4f44088ed8cfc04bd) is the PR #14 editorial integration. Its [research](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48836679698) and [metadata](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48836679856) checks passed. The [four approved files](https://github.com/eidolon1222/competition-and-purpose/commit/2e53853f7d952c75e938befcf45d3539be371937) are part of the licensed candidate. [PR #15's release record](https://github.com/eidolon1222/competition-and-purpose/pull/15#issuecomment-7631313109) identifies the reviewed merge and its checks. |
| Included numerical evidence | [Frozen table](../../studies/pre-award-equipment-results.json), 64 cells, 736 decision states, 12,807 ledger checks, 12,807 independent direct resolutions and 3,745 equipment-off replays. The [numbered intakes](../../studies/README.md) pin their original sources. |
| How to cite | **eidolon1222. *Competition and Purpose: Financing Rules and the Limits of Competitive-Selection Arguments*. Software, version 0.2.0, 11 December 2026.** [GitHub prerelease](https://github.com/eidolon1222/competition-and-purpose/releases/tag/v0.2.0) · [Machine-readable citation](../../CITATION.cff) |
| Published GitHub prerelease | **Financing Rules and the Limits of Competitive-Selection Arguments (v0.2.0, research draft)**. GitHub published [`v0.2.0`](https://github.com/eidolon1222/competition-and-purpose/releases/tag/v0.2.0) at 20:57 UTC on 11 December 2026. The tag resolves to [`1523625ce9c85c31e0735babafa1e8ebd6fb4bf0`](https://github.com/eidolon1222/competition-and-purpose/commit/1523625ce9c85c31e0735babafa1e8ebd6fb4bf0). |

From the root with Python 3.11+ and no network, run:

```sh
python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json
```

A match prints `EQUIPMENT_RESULT` and the complete JSON. The hosted solver has a limit of 810 seconds. Lean 4.19.0 and the named upstream checkouts are required for their separate audit lanes. The [verification section](../validation.md#publication-verification) provides the commands and scope.

## Rights and attribution

The [machine-readable citation](../../CITATION.cff) links to the [approved scope notice](https://github.com/eidolon1222/competition-and-purpose/blob/2e53853f7d952c75e938befcf45d3539be371937/LICENSE). The [third-party notices](../../THIRD_PARTY_NOTICES.md) give the applicable sources and attributions.

> MIT covers owner-controlled original Python and Lean code, including proofs and tests. CC BY 4.0 covers owner-controlled original research prose and explanatory figures. Datasets, machine-generated results, historical study archives, pinned external sources, quotations and third-party material are outside these grants. The UK DSIT records carry the Open Government Licence v3.0 attribution. Preserve the applicable source notices.

The [original Zenodo deposit guidance](https://github.com/eidolon1222/competition-and-purpose/blob/1523625ce9c85c31e0735babafa1e8ebd6fb4bf0/docs/publication/release.md#archive-metadata-and-account-action) is preserved as an optional reference.

## Repository discovery fields

| Field | Value verified in the repository About panel |
| --- | --- |
| Description | Conditional models of competition, credit and costly goals, with reproducible calculations, scoped Lean checks and explicit limits. |
| Website | https://github.com/eidolon1222/competition-and-purpose/blob/main/docs/research-brief.md |
| Topics | `game-theory`, `economic-modeling`, `formal-verification`, `lean4`, `reproducible-research`, `philosophy-of-ai` |

[Public description, introduction and review-request drafts](communications.md) · [Publication continuation](../../prompts/publication-continuation.md)
