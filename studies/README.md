# Research studies

## Integrated research

| Read or reproduce | What the integrated tree contains |
| --- | --- |
| [Equipment credit and the matched control](../docs/research-brief.md#reproduce-the-result) | Self-contained Python optimizer, independent balance checks, worked histories, frozen 64-cell result and local Lean arithmetic. [Technical report](../docs/pre-award-equipment-credit.md) |
| [CP181–183, the two responding early sellers](../docs/current-results.md#does-the-third-seller-ever-wait) | [Exact source lock](numbered-joint-early-lock.json), [replay](verify_joint_early.py), and [proof and computation scope](../docs/validation.md#curated-intake-of-cp181183). |
| [CP180, the earlier purpose offer](../docs/current-results.md#would-f2-promise-the-extra-before-the-award) | [Source lock](numbered-choice-lock.json), [independent reply check](verify_early_choice.py) and [commands](../docs/validation.md#independent-review-of-cp180). [Original archive](https://github.com/eidolon1222/competition-and-purpose/blob/4e3459b0d2e890e3416fc121bbf4556171623550/studies/archives/competition-purpose-cp180-preaward-paid-extra.zip) |
| [CP162–179, responses and exit fees](../docs/current-results.md#who-stays-for-the-next-order) | [Source lock](numbered-exit-lock.json), [native replay](verify_numbered_exit.py) and [commands](../docs/validation.md#no-credit-intake-through-cp179). The underlying [150 archives](https://github.com/eidolon1222/competition-and-purpose/blob/7b143b4bb3e93804f3d8cdbdb389ef1aced7a0cf/studies/archives.json) stay at the pinned source. |
| [CP158–161, H3 bid and paid-extra choices](../docs/h3-strategy-intake.md) | Intake report, [exact source lock](numbered-h3-lock.json) and a native replay against the pinned source. |
| [CP154–157, waiting and the named earlier receipt](../docs/waiting-receipt-intake.md) | Intake report, [source lock](numbered-waiting-lock.json) and native replay. |
| [CP145–153, no-credit bidder responses](../docs/no-credit-response-intake.md) | Intake, [source lock](numbered-no-credit-lock.json) and replay of CP142–144 prerequisites and CP145–153. |
| [Earlier financing and continuing-market results](../docs/current-results.md#continuing-competition-through-cp140) | The no-credit and input-credit exit arguments, CP140 cash review and original archive sources. [Payment observations](../docs/supplier-linked-payment-pilot.md) form a separate empirical study. |

The numbered intakes keep source hashes and verifier instructions here. Their original reports and ZIPs remain available at the commits recorded in each lock. The [comparison table](../docs/model-comparison.md) gives the objective, horizon, opponents and evidence for each family.

## After the cutoff

Dot retains the numbered branch. The [active handoff](../prompts/README.md) points to work after CP183. The [release record](../docs/publication/release.md) fixes the earlier v0.2.0 source.

## Historical archive snapshots

The [local registry](archives.json) has 15 original packages through CP140. The [independent cash review](verify_owner_cash_review.py) and [physical receipt checker](check_continuing_receipts.py) verify different claims. The earlier joint-outcome checks are in the [integration review](../docs/joint-outcome-integration.md). The [core examples](../examples/README.md) and both identification studies are on main. The following links preserve the CP084 cutoff.

- [Pinned numbered-study index](https://github.com/eidolon1222/competition-and-purpose/blob/7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726/studies/README.md):
  browse the study notes and exact archive links as of the consolidation cutoff.
- [Pinned archive registry](https://github.com/eidolon1222/competition-and-purpose/blob/7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726/studies/archives.json):
  authoritative study range, archive filenames, sizes, SHA-256 pins and Lean audit details.
- [Archive verification instructions and code](https://github.com/eidolon1222/competition-and-purpose/blob/7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726/studies/verify.py):
  run the catalog checks from that snapshot. For a single study, follow the
  reproduction commands inside its archive. Certificate checking and rerunning
  the original optimizer are distinct checks.
- [Identification sources](../docs/project-status.md#project-status-and-source-snapshots):
  separate exact revisions and review status.

The [complete numbered registry at CP124](https://github.com/eidolon1222/competition-and-purpose/blob/1ce2890edf45948e3dbe45d94fa104c274b92864/studies/archives.json)
contains all 101 historical archives. The five selected at that cutoff retain their original bytes. The [CP140 source](https://github.com/eidolon1222/competition-and-purpose/blob/7fee5f7ed7478ad6576b1c4858199620c009bdc2/studies/archives.json) retains those 101 historical entries and adds ten. See the [verification record](../docs/validation.md).
