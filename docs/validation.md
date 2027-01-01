# Verification record

This record distinguishes checks performed for the consolidation from
earlier model verification. [Project status](project-status.md) fixes the
source revisions. It is not a claim that the assembled models are
empirically valid.

## Two-date strategic entrant interruption under pre-award equipment credit

The [prospective registration](strategic-equipment-rival-registration.md) precedes the solver implementation, [frozen output](../studies/strategic-equipment-rival-results.json), and [readable report](strategic-equipment-rival.md).

| Check | Command or source | Verified scope |
| --- | --- | --- |
| Exact two-date entrant subgames and controls | `python -m studies.verify_strategic_equipment_rival --check studies/strategic-equipment-rival-results.json` | Evaluates 10 registered strategic arms across caps 4 and 8, material and purpose objectives (including free add-ons at cap 4), and compulsory vs. open date-2 rival exit, plus myopic 1-date and uncontested date-2 controls, within the 500,000 transition limit. Compares every distinct one-date settlement against both `settle` and `direct`, and compares every two-date rational optimum and `[min, max]` interruption interval against an independent 576-scaled integer bottom-up calculation. |
| Focused regressions | `python -m unittest discover -s tests -p test_strategic_equipment_rival.py -v` | Checks the date-1 grant-recipient tie `(2, 0)`, dry-date and contested-floor maturity breaks, uncontested date-2 monopoly tie, named-debtor `2` vs `3` tag cash sensitivity, and frozen output agreement. |
| Local Lean 4.19.0 lemmas | `(cd formal && lake env lean continuing_review/StrategicEquipmentRival.lean)` | Seven standalone integer declarations (`one_date_grant_cap_tie`, `uncontested_monopoly_tie`, `maturity_floor_breaks_tie`, `dry_date_maturity_break`, `self_funded_floor_gain`, `receipt_free_drain_induction`, `cap_window_exhaustion`) audited against standard foundations. Multi-stage lottery expectations and overlapping-cohort equilibrium remain outside the compiled Lean scope. |

## Curated intake of CP181–183

This intake preserves and replays the original numbered sources. It does not merge the numbered branch or alter the v0.2.0 release. Each source was already published and independently checked before this intake. The narrower proof, exact-computation and no-empirical-evidence distinctions remain.

| Study | Exact numbered source | Hosted source evidence |
| --- | --- | --- |
| CP181 | [`36751d0`](https://github.com/eidolon1222/competition-and-purpose/commit/36751d057f687d8d320f86ecaf2bcbd716f52a52) | [Exact source workflow](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48913289987) |
| CP182 | [`f0e3cf8`](https://github.com/eidolon1222/competition-and-purpose/commit/f0e3cf82f81a14770f2e1756751989a0964b9a9d) | [Exact source workflow](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48916508197) |
| CP183 | [`124057b`](https://github.com/eidolon1222/competition-and-purpose/commit/124057be24ce2e254766fffb9054597ace2fbc59) | [Exact source workflow](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48921021196) |

From this main worktree, pass a clean checkout of the exact source at full lineage depth (four commits suffice):

```sh
git clone https://github.com/eidolon1222/competition-and-purpose.git /tmp/cp183-source
git -C /tmp/cp183-source checkout --detach 124057be24ce2e254766fffb9054597ace2fbc59
timeout 810s python -B -m studies.verify_joint_early /tmp/cp183-source
```

The verifier enforces the exact revision and tree, the CP180 registry prefix, all archive pins and the three original ZIP blobs. It reruns CP181's 198 sign strata, CP182's 12 simultaneous cases, and CP183's 250 sign strata and independent polygon bounds. It audits 24 original standalone Lean declarations. The Lean scope is local arithmetic; the full finite game is not machine verified. The integrated hosted run is attached to the exact intake PR and merge revisions.

## Publication verification

On 12 December 2026 the [public v0.2.0 prerelease](https://github.com/eidolon1222/competition-and-purpose/releases/tag/v0.2.0) and [CITATION.cff](../CITATION.cff) were checked against the tag. The version, publication date (11 December 2026) and [source revision](https://github.com/eidolon1222/competition-and-purpose/commit/1523625ce9c85c31e0735babafa1e8ebd6fb4bf0) matched. The About description and all six topics matched the [release notes](publication/release.md#repository-discovery-fields), and the homepage opened the [research brief](research-brief.md). The [citation and package check](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48876466987) passed on the commit that recorded the release.

The assembled research base [952b55f](https://github.com/eidolon1222/competition-and-purpose/commit/952b55f30ac9212f9e33769efe9cfbbb7d37c387) passed [all eight research jobs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48746801486). Its [equipment job](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48746801486/job/149852378373) ran seven focused tests and the complete reproduction command. The [publication PR](https://github.com/eidolon1222/competition-and-purpose/pull/14) records the exact publication head, the integration checks and the merged main checks. The publication workflow validates the citation against the official [CFF 1.2.0 schema](https://github.com/citation-file-format/citation-file-format/blob/396f738fb025b1d8acdb02a56ffc923f95dc8999/schema.json) and compares the citation, Python package, runtime and Lean package versions. Its dependencies are confined to editorial validation. The [licensing integration](https://github.com/eidolon1222/competition-and-purpose/pull/15) also builds the Python source distribution and wheel and checks that each carries the four original rights files, with their full relative paths and matching bytes. Its [candidate record](https://github.com/eidolon1222/competition-and-purpose/pull/15#issuecomment-7631313109) gives the exact merged source and check results.

| Task | Command or evidence | What it checks |
| --- | --- | --- |
| Recompute the headline | From the root with Python 3.11+: `python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json` | Offline calculation using the standard library. Rebuilds the registered graph, checks legal bids against independent inequalities and resolves balances by two implementations. The rational and integer solvers compare both score coordinates and tied outcome bounds, then the command checks every result against the frozen JSON. |
| Read the outcome | `EQUIPMENT_RESULT` followed by JSON | 64 cells across 32 physical settings, 736 economic decision states, 12,807 ledger resolutions, 12,807 independent direct resolutions and 3,745 equipment-off replays, totaling 29,359 calls. The hosted runner sets a limit of 810 seconds and the registration caps calls at 500,000. |
| Test exceptional settlements | From the root: `python -m unittest discover -s tests -p test_pre_award_equipment.py -v` | Seven focused tests on the integrated research base cover named debt, default, rationing, independent arithmetic and worked histories. [Test file](../tests/test_pre_award_equipment.py) |
| Compile the equipment arithmetic | From `formal/` with Lean 4.19.0 installed: `lake env lean continuing_review/PreAwardEquipment.lean` | Seven local declarations including rationing, cash while principal is due, write-off, maturity and dry-date drain. The strategic and infinite-horizon arguments are handwritten. [Declarations](../formal/continuing_review/PreAwardEquipment.lean) |
| Rebuild the wider evidence | [Research workflow](../.github/workflows/research-checks.yml) and [intake locks](../studies/README.md) | Full checks include both historical archive shards, core Python, Lean and three pinned no-credit intake jobs. Pinned upstream checkouts and toolchain access are needed for these broader replays. A certificate or manifest match alone checks neither optimizer completeness nor incentives in another market. |

[Worked equipment report](pre-award-equipment-credit.md) · [Citation and release record](publication/release.md)

## Pre-award equipment credit on 11 December 2026

The [prospective contract](https://github.com/eidolon1222/competition-and-purpose/commit/ac835a9db979c6f9b2ef28a43f79b5cf24bfbcb1) precedes the [implementation](https://github.com/eidolon1222/competition-and-purpose/commit/5492eec48990e7ee40d72e0656cbeeb898cd991e) and [frozen arithmetic](https://github.com/eidolon1222/competition-and-purpose/commit/8701e1bfcd77d6c2dd7f66cc2557e6cc59daadbc). At the freeze, [all five GitHub-hosted jobs passed](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48675107407), including the early and late Python archive partitions, core Python, Lean and the equipment calculation. The archive partitioning is exhaustive and both partitions must pass. PR 9’s older single archive run stopped at the 15-minute deadline and its dependent Python job recorded a cancelled prerequisite. [Original attempts](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48618593371)

| Check at the frozen revision | Result |
| --- | --- |
| `python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json` | Matched every value and tie endpoint in 64 cells. The 736 decision states generated 12,807 ledger resolutions and 12,807 independent equation checks including worked witnesses. Another 3,745 replays checked the equipment-off control against PR 8. Total 29,359 under 500,000 and the 810-second limit. [Study job](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48675107407/job/149610962407) |
| `python -m unittest discover -s tests -p test_pre_award_equipment.py -v` | Six focused tests passed at the freeze. They include rationing, repayment after a failed award, default, reachable named debts, feasibility and the independent integer solution. The report revision also exercises the free-add-on late-sale witness. [Tests](../tests/test_pre_award_equipment.py) |
| `cd formal && lake env lean continuing_review/PreAwardEquipment.lean` | Seven declarations for single-unit funding, write-off, capacity inequalities, maturity and cash drain compiled. Dependencies reported across the set were propext, Classical.choice and Quot.sound. The exit proof under a prescribed floor bidder is handwritten. [Lean output](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48675107407/job/149610961777) |

The [integration table](project-status.md#integration-on-11-december-2026) gives the reviewed source, merged revision and two hosted runs for each predecessor. The PR-event suites ran 166, 169, 175 and 177 core tests respectively for PRs 6–9. The equipment report at [4233d6a](https://github.com/eidolon1222/competition-and-purpose/commit/4233d6ad593d8fd9d962b6ab5bab4f8d3ba53a18) passed seven focused equipment tests, the frozen 64-cell replay and the inherited jobs on its original review base. [Report-head run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48677279797) · [Stacked PR run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48677372804). The integration revision also proves that the two grant tickets give exactly 1 or 2 first-close cash in the receipt-free example. [Final equipment integration](https://github.com/eidolon1222/competition-and-purpose/pull/10)

## Working-credit experiment on 10 December 2026

The [prospective contract](https://github.com/eidolon1222/competition-and-purpose/blob/1ce31328f2048a172473d918e2d22106cdb5fa2a/docs/funded-input-credit-registration.md) pins the budget and strategy class. The [implementation](https://github.com/eidolon1222/competition-and-purpose/commit/9dd868a179297fa71f709f304da30d511741f54b) was executed by GitHub-hosted [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48589017278). The [frozen output](../studies/funded-input-credit-results.json) preserves the actual results, including the free-purpose arm with an inconclusive early-receipt bound.

| Verified object | Command or receipt | Result |
| --- | --- | --- |
| New main after PR 5 | [Exact main push](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48583873907) on [93586b6](https://github.com/eidolon1222/competition-and-purpose/commit/93586b6e5474801bfb7ae10b06cf9af0b3d10244) | 145 integrated core tests, 13 CLI checks, 90 core Lean declarations, and the complete 101-archive Python and Lean replay passed. |
| Funded contract and timing | `python -m studies.verify_funded_input_credit` at [study 9dd868a](https://github.com/eidolon1222/competition-and-purpose/commit/9dd868a179297fa71f709f304da30d511741f54b) | The independent recurrence and the posted ledger agreed across 224 one-date state/control combinations and 2,784 actual market resolutions. Across 64 founder cases the program counted 17,286 transitions including the posted cases, under the 500,000 budget. Three nominal lines totalled 9 while the maximum actual draw was 3. [hosted results](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48589017278/job/149303407553) |
| Additional arithmetic | `cd formal && lake env lean continuing_review/FundedInputCredit.lean` at [study 9dd868a](https://github.com/eidolon1222/competition-and-purpose/commit/9dd868a179297fa71f709f304da30d511741f54b) | All five local integer lemmas compiled. The reported dependencies were `propext` and `Quot.sound`. The probabilistic conditioning and strategic argument are in the [research note](funded-input-credit.md). |
| Publication regressions | `python -m unittest discover -s tests -p test_funded_input_credit.py -v` and `python -m unittest discover -s tests -v` | Tests cover cash-funded fees, directed draws, repayment order, failed work, the outside option, the free-purpose case and exact agreement with the complete frozen result. The full workflow also preserves both identification suites, 13 CLI checks, the 90-declaration core Lean audit and the pinned CP140 111-archive replay. |

## Continuing-market review on 10 December 2026

| Scope | Command and evidence |
| --- | --- |
| Source and original controls | At [CP140](https://github.com/eidolon1222/competition-and-purpose/tree/7fee5f7ed7478ad6576b1c4858199620c009bdc2), run `python -m unittest discover -s tests -p test_owner_cash_registration.py -v`, `python studies/verify.py python` and `python studies/verify.py lean`. The [source CI](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48562949827) passed the full 111-entry archive registry, including CP140's seven tests and eight standalone Lean declarations. |
| Source preservation | On [implementation 33bacc7](https://github.com/eidolon1222/competition-and-purpose/commit/33bacc7cdb26fc6514cc0cd7d2e50289439d4a5c), `python studies/verify_owner_cash_review.py --sources .study-source/numbered .study-source/at-cp124` compares the 101 predecessor entries with the full 111 and checks the curated 15 plus source reports, registrations and prompts. The exact upstream ZIP SHA-256 is `831a0c4ddf024a1433f74fb7b75eae33b4fb19c589a454b233f790d1966bba45`. [Hosted archive lane](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48567281327/job/149225412631) |
| Terminal arithmetic | `python studies/verify_owner_cash_review.py --native` reruns both original implementations and a third independent cash/paired-support reconstruction. The 4,320 canonical opening cells unfold to 34,176 literal attempted openings, 14,496 legal openings, 16,640 tickets (2,848 null) and 30,432 dispositions. The source recorded 80,832 paired ledger calls and 434,304 dated rows, within 95,040 calls and 505,632 rows. The CP138 placebo and independent pure and fixed-rival paired records are checked. [Source report](continuing-tender-owner-cash.md) · [Integrated workflow](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48567281327) |
| Continuing-market proof | `python studies/check_continuing_receipts.py` checked 9,949 finite transitions. Against CP127 it compared 18 native fixtures and 17 additional cases across 76 dates and 308 firm snapshots. It also checked no-receipt paths, attainable deviations and cycle budgets. `cd formal && lake env lean continuing_review/ReceiptBudget.lean` checks five integer statements. The probability and incentive steps are in the [handwritten proof](continuing-market-receipt-bound.md). [Lean job](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48567281327/job/149225410793) |
| Integrated regression | The existing integrated workflow passed both identification studies, all 164 integrated core tests, 13 CLI checks, the 90-declaration core Lean audit, the prior CP122/CP124 comparisons and the extended archive replay. See the [complete job and step results](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48567281327). The Python archive, Lean and main Python jobs took 644, 126 and 127 seconds respectively. The numbered checkout passed its separate six CP139 registration tests and 121 core tests. CLI commands and source checkout pins are fixed in the [workflow](../.github/workflows/research-checks.yml). |

The integrated candidate in [PR 6](https://github.com/eidolon1222/competition-and-purpose/pull/6) is based on the approved joint-outcome head. Counts of archived checks, core regression tests and formal lemmas measure different things. Source and integration CI are separate. The [public pilot](https://github.com/eidolon1222/competition-and-purpose/tree/research/supplier-linked-payment-pilot/studies/supplier_linkage) uses its own frozen inputs and identification criteria.

## Joint-outcome integration

The [CP123 registration](delivery-finance-joint-paid-purpose-design.md) preceded the [numbered CP124 result](delivery-finance-joint-paid-purpose.md). The [integration review](joint-outcome-integration.md) fixes the sources. The Markdown and artifact checks in this section concern this review. [PR 5](https://github.com/eidolon1222/competition-and-purpose/pull/5) records the exact reviewed head, its hosted jobs and the separate inspection of the rendered pages.

| Gate | Verified scope |
| --- | --- |
| Predecessors | Regenerated CP122 rows, scalar supports and summary byte-for-byte, all 960 CP118 packets, 1,480 pure CP120 receipts with 1,426 strict flags, all 15 windows and 21 projection fields. All 2,176 held cue strata satisfy the closure test. Of these, 32 have one free coordinate and zero have two. |
| Canonical CP124 | The original ZIP is 62,953 bytes, 1,076,128 uncompressed. SHA-256 is `6acc25c193c87558e7dcf432526e0b76aa50bf5fdd9488a880227484d38feaf1`. Its ten tests, solver with independent oracle, JSONL, report and worked-trace receipts replay. The JSONL SHA-256 is `3f993ae4d7f0afd91029cd9a6e24275de39c843e201904ff171419335184183d`. |
| Independent integration check | Reconstructed the ledger, complete filing correspondence and conditional products from pinned inputs. Separate exact feasibility code matched 1,080 rows, 16,200 window entries including 5,040 inactive slots, 8,640 physical ranges and 2,784 stored policy certificates and counterexamples. All six registered hand controls and six additional regression tests passed. The independent projection SHA-256 is `e9faf798a1b32f75fcd3d3b2003e4549508fd437434d1174fcf800d5f3c82913`. |
| Historical source | On the CP124 source, 102 core Python tests, 12 CLI checks and 75 core Lean declarations passed. The 101-entry registry passed its complete Python and Lean gates locally in 466.4 s and 146.9 s respectively. Windows used the published POSIX line endings and path spelling for historical receipts. The exact Linux [source CI](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48404083911) independently passed all three jobs. |
| Integrated behavior | The candidate starts with main's 143 tests and adds the LR01 and E01 regression tests for 145. It retains all 13 main CLI checks and 90 core Lean declarations. The CP122 source comparison and integrated solver, canonical CP124 and independent CP124 review are separate gates. The 90 core declarations and the eight standalone CP124 declarations refer to different modules. |
| Formal scope | Lean 4.19.0 audited all eight CP124 declarations. They cover the strict paid boundary, same-path event, constructed qualification counterexamples, positive credit partition and the rational bilinear counterexample. The frozen Python test reads the exact incompatible-slice probabilities from the lock. Lean illustrates that quantifier with a simpler losing-slice payment. Economic grid completeness, equilibrium correspondence and packet reconstruction were independently checked computationally. |

Use the [candidate reproduction commands](joint-outcome-integration.md#integrated-verification). To inspect an individual policy, extract the canonical ZIP, set `CP124_CHECKOUT` to the absolute repository path and run `python solve124.py "$CP124_CHECKOUT" --detail 0,2,1,1,0,6,2,0` from its extracted directory. The higher-fee adverse case has key `0,2,1,1,0,12,2,1`. Printed probabilities are exact rationals. A certificate with maximum paid probability zero records a boundary optimum and fails the strictly positive qualification test.

## Synthesis and formatting review

**8 December 2026; documentation only.** The source cutoff, branch
distinctions and authoritative records are in [project status](project-status.md).
The review did not rerun every research optimizer, alter an archive
or integrate the identification branches.

- Compared maintained Markdown sources, repaired broken math delimiters
  and a split formalization table, and checked internal link targets
  and headings. The dated audit copy is labeled and points to its
  original snapshot. Formula contents and historical validation entries
  are preserved; the new prose states the positive-factor and interior
  share assumptions for strict changes, and distinguishes a rate from
  a resource amount. The GitHub preview exposed one disallowed math macro;
  the population function now uses supported operator typography with
  the same arguments and equality.
- Checked source values from the core storage and renewal examples and
  the two identification notes, with exact arithmetic for the displayed
  derivations. Independently replayed the pinned CP027, CP049, CP054
  and CP084 archive certificates. CP010 and CP015 comparisons were
  checked against their original cases and the dated audit. No optimizer
  was rerun for the consolidation.
- Checked the recorded main formal count against
  [the actual report](../formal/verification/report.json) and verified the
  archived CP009–CP084 range, sizes and checksums from the pinned registry.
  This is provenance verification, not a fresh local build of main.
- Inspected hosted results from the exact published source heads:
  [main](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47680444765),
  [numbered CP084](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48034244783),
  [CP-ID01](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47651637288)
  and [CP-ID02](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47662254575).
  Those are historical source checks, not checks for the consolidation
  itself. See the consolidation pull request for its own check run and
  rendered-page verification.

### Known archived CP020 iterator defect

The [unchanged CP020 archive](https://github.com/eidolon1222/competition-and-purpose/blob/7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726/studies/archives/competition-purpose-cp020-attempt-lineage.zip)
has an interface edge case in `attempts.py`, `snapshot`: the day
validation consumes a one-pass iterable before the later sort. In the
unpacked archive, this reproducible comparison gives one attempt
for the list, but zero for the generator:

```python
from attempts import ev, snapshot
events = [ev("claim", "attempt", 0, "issue")]
print(snapshot("A", {"claim"}, events, 0)["attempts"])
print(snapshot("A", {"claim"}, (e for e in events), 0)["attempts"])
```

The published fixtures use re-iterable collections. The eight
archive tests and independent fixture replay still passed; the edge
case does not overturn those results. A separate versioned repair
should make list and generator inputs agree and preserve the original
archive provenance. This documentation change does not repair it.

## Historical records

The dated entries below preserve their original claims and scope.
**Original record date:** 6 December 2026. **Baseline:** 0.1.0.
**Extension at that recording:** 0.9.0. Per-revision results remain
available under [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml).

## Parallel CP-ID02: purpose and an unknown stable cost

- **Python (local):** the combined repository passes **143 tests** in **59.971 seconds**, including 24 new robust-identification tests (17 core and seven runner tests). The combined pre-extension baseline had 119 tests. The command was `python -m unittest discover -s tests -v`, using Python 3.12.16.
- **Independent calculation:** an oracle importing no production inversion, projection, interval, or witness routines checks all **2,532** declared records through literal utilities and independently derived boundary/cell/tail partitions. It checks 12,520 value probes, 7,842 cost probes, 18,414 threshold probes, 42,788 joint-membership probes, and 29,972 fixed-cost value-section probes, plus returned witnesses and endpoints. These counts describe different checks and are not an empirical sample size. The partition argument covers each configured instance's continuous parameter domains; it is not a formal proof of the Python implementation for arbitrary inputs.
- **Computed classifications:** shared-cost explanations are nonempty in **1,660** cells and context-specific explanations in **1,852**. The projections coincide in **2,340** cells. All **192** differences have an empty shared-cost set and nonempty varying-cost set; no two nonempty projections differ. There are 174 value singletons, 802 bounded nonsingletons, and 684 unbounded value sets. All 633 zero-width cost cases recover CP-ID01. Six of 12 bands admit an exact guaranteed separating return.
- **Runner checks:** every serialized record/support/window row and all named examples are checked independently. The tests verify source/configuration/artifact hashes, deterministic replay, strict artifact sizes below 90,000 bytes, explicit contradictions, open separator boundaries, nonempty-output preservation, altered valid configurations, invalid workloads before writes, and figure labels for empty and unbounded sets. The published counts are computed outcomes, not enforced targets.
- **Checked artifacts:** all **11 files** were generated twice from clean published source `79a9660068e734c3b9c4681b3b7087c29725f5d1`. Both runs recorded a clean worktree and matched byte for byte, including the summary and manifest. The exact files were copied to [the checked examples](../examples/robust-identification/). All source/configuration/artifact hashes were validated; root independently repeated the integrity and replay comparison. There are 2,532 record rows, 128 support rows, and 18 window rows. Every artifact is below 90,000 bytes; the largest is 89,999 bytes. The final SVG was rendered and visually inspected.
- **Lean 4.19.0 (local):** the actual compiler and axiom audit pass for **90 declarations**, including **10 new robust-identification declarations**. Root independently reran the read-only verifier after the recorded build. Statements cover integer common-cost inversion, finite-bound projections, shift equivalence, shared/varying comparisons, supplied-probe cutoffs, equivalent worlds, an endpoint singleton, and nonnegative-return support. The real/rational density argument, infinite/adaptive histories, arbitrary-record varying-cost projections, and Python refinement are outside the compiled scope. Only the documented standard axioms occur.
- **Review:** independent mathematical and skeptical reviews found no unresolved computational or mathematical blocker. Two wording corrections distinguish failed internal consistency checks from count targets, and explain that a measured varying-cost comparison assumes the narrowed band constrains every context. A reading of one context alone would not justify that transfer. The main measurement result assumes stable cost.
- **Design timing:** the initial protocol preceded the new production sweep. The later observation clarification, also before the first production sweep, explicitly excludes observed expenditure and net cash. Independent oracle enumeration had already begun at that clarification; no counts selected the grid or model. The [protocol](analysis/robust-objective-identification-protocol.md) preserves this timing.
- **Provenance:** [the CP-ID02 check record](analysis/robust-objective-identification-checks.json) identifies the checked sources, inputs, tests, and compiler evidence. Historical CP-ID01 and primary-track records retain their original scope. The primary latest continuation remains 008, and the [new parallel continuation](../prompts/parallel-affordability-identification-next.md) asks about affordability interventions.
- **Hosted checks:** source revision `79a9660068e734c3b9c4681b3b7087c29725f5d1` passed [Research checks run 47655654944](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47655654944). That result is attached to the clean artifact source. Inspect [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml) for the later artifact/documentation revision being used; a different commit needs its own hosted-status check.

Reproduce from the repository root, using an absent or empty output directory:

```bash
python -m competition_purpose.robust_identification_runner --config configs/robust_objective_identification.json --output results/robust-identification
python -m unittest discover -s tests -v
python formal/verify.py
```

See the [mathematical note and worked comparison](analysis/robust-objective-identification.md), [formal declaration scope](../formal/README.md), and [checked-artifact location](../examples/robust-identification/). These are conditional identification results, not empirical motivation or competitive-survival evidence.

## Integration baseline before CP-ID02

On 6 December 2026, the parallel CP-ID01 revision `892e917` was combined with the primary costly-verification revision `b83447b`, preserving both models and the primary continuation 008. The combined local baseline passes **119 Python tests** (53.894 seconds) and the actual Lean 4.19.0 build/audit passes **80 declarations**. These are integration checks before the robust-identification extension, not new CP-ID02 results. Historical increment records below retain their original scope and counts.

## Parallel CP-ID01: objective identification

- **Python (local):** the integrated suite passes **112 tests**, including **23 identification tests**. The pre-change baseline passed 89 tests. The final integrated run completed in 41.125 seconds.
- **Independent calculation:** a separate literal-utility oracle checks 900 typed games, 2,700 complete/action-only inverse queries, and 12,420 boundary/cell/tail membership comparisons. Returned endpoints must belong to independently derived boundaries. The 225 affordable pairs reproduce 159 equal, 56 overlapping but nonidentical, and 10 disjoint public supports; 225 unaffordable pairs have equal support.
- **Serialized evidence:** all 450 pair rows, 1,800 complete-observation query rows, and 1,100 observation-matching pure-policy rows are checked independently. The query statuses are 886 compatible, 450 infeasible actions, 450 incredible responses, and 14 with no compatible nonnegative value. These are exhaustive model queries, not observed frequencies.
- **Checked artifacts:** generated all six example files from clean published source `176ea708894560c790c8a8097c695b82c2a7ec7d`; all 28 declared analytical controls match. A fresh run reproduces every CSV and SVG byte-for-byte, with only the recorded Git dirty-state changing in the summary. Every manifest/source/configuration hash was checked, and the final SVG was rendered and visually inspected.
- **Controls:** exact ties, affordability, repetition, the incentive sequence `[7/10,4/5]`, unknown off-path responses, restricted persistent A/B hypotheses, all-four convention sensitivity, joint inconsistency, and cost misspecification are checked. Configuration errors and workload limits fail before output.
- **Lean 4.19.0 (local):** root reran the actual compiler and axiom audit successfully for **74 declarations**, including nine new identification results. The arithmetic domain is integer-scaled utilities; the real-valued bridge, Python refinement, and mixed-response identification are outside the verified claims. The generic persistence implication is logical and does not have that arithmetic restriction.
- **Review:** independent review identified a material scope omission. The report, code, configuration, and figure now explicitly restrict continuation enumeration to pure/deterministic policies. A mixed-policy counterexample and retrospective protocol clarification document why this matters.
- **Provenance:** the source, configuration, tests, and unchanged renewal benchmark are recorded in [the CP-ID01 check record](analysis/objective-identification-checks.json). The generated manifest records source/configuration and artifact hashes. Use its listed artifacts; generate altered configurations into a fresh output directory to avoid stale shards.
- **Hosted checks:** [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml) must be inspected for the exact published revision. A local pass alone is not a hosted-status claim.

Reproduce from the project root:

```bash
python -m unittest discover -s tests -v
python -m competition_purpose.identification_runner --config configs/objective_identification.json --output results/identification
python formal/verify.py
```

See the [mathematical note and worked examples](analysis/objective-identification.md), [design and amendment](analysis/objective-identification-protocol.md), [checked artifacts](../examples/identification/), and [parallel continuation prompt](../prompts/parallel-objective-identification-next.md). The primary track below is preserved.
## Costly verification (version 0.9)

- **Python (local):** 96 tests, seven new, and all 11 documented CLI
  checks pass. The new tests also derive exact payoffs from individual
  terminal events in the previous mixed-support receipts.
- **Exact arithmetic:** 720 choice cells, linked to 75 distinct physical
  continuations and 202 polygon-product blocks. Independent scalar active-face
  arithmetic rederives receiver cash from joint report masses, checks full
  profit-difference sets and signs, and does not mistake an envelope crossing
  zero for an attainable tie. The matched identical-tech placebo and complete
  report-label reversal are controls.
- **Lean 4.19.0 (local):** 71 declarations, six new, pass the build and
  compiled axiom audit. These show decision implications for supplied exact
  supports, not Python equilibrium completeness.
- **Reproduction:** `python -m competition_purpose verification --config configs/costly_verification.json --output results/verification`.
  [Snapshots](../examples/verification/) index the byte-hashed CSV and SVG
  artifacts. The JSON result is compared excluding environment-dependent
  provenance fields. See the [design](costly-verification-model.md) and
  [worked example](updates/008-costly-verification.md).
- **Hosted checks:** See [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml)
  for a job attached to the exact commit. Local results do not imply hosted
  status.

## Exact mixed reputation (version 0.8)

- **Python (local):** 89 tests, six new. The mixed solver checks all
  270 institution-specific settings and reproduces the pure Boolean
  points exactly. A separate scalar chamber construction checks
  closed ties, signal reversal and zero information, and projection
  without filling gaps across disconnected sets.
- **Independent comparison:** all 135 paired prevalence projections and
  partner cash extrema; valid vertex pairs in all 499 distinct
  polygon-product blocks, and complete coverage of independently
  constructed active-face regions. Blocks may overlap and are not
  selected outcomes or probability weights. The exact CLI artifacts
  are indexed, and the figure was rendered and inspected.
- **Lean 4.19.0 (local):** all 65 declarations compile and pass the
  axiom audit, including seven new local cutoffs, mixed-response
  arithmetic and witnesses. Python completeness here also relies on
  the mathematical region argument and independent checks, not a
  machine-checked solver refinement.
- **Hosted checks:** inspect [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml)
  for this exact revision; a local result does not imply hosted status.

Reproduce:
`python -m competition_purpose mixing --config configs/noisy_reputation.json --output results/mixing`.
See [design](mixed-reputation-model.md) and [results](updates/007-mixed-reputation.md).

## Noisy reputation fixture (version 0.7)

- **Python (local):** 83 tests, eight new. A literal payoff and
  signal-mass oracle independent of production code checks all 135
  matched primitives, 270 institution-specific support calculations,
  and their actor deviations and receiver choices.
- **Independent comparison:** 1,080 belief rows, 1,206 checked
  candidate-policy rows, 169 supported discretionary witnesses and 144
  binding witnesses. The tables retain unsupported maps and exact ties.
  Neither counting these rows nor taking their range assigns a
  likelihood to an equilibrium. The indexed artifacts replay under the
  same provenance.
- **Lean 4.19.0 (local):** 58 declarations compile and pass the axiom
  audit, including eight new conditional arithmetic and pure-pooling
  statements. No optimizer refinement, mixed-equilibrium completeness,
  empirical fit, or commitment adoption is proved.
- **Hosted checks:** inspect [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml)
  for this exact revision, rather than assuming hosted success.

Reproduce:
`python -m competition_purpose reputation --config configs/noisy_reputation.json --output results/reputation`.
See [design](noisy-reputation-model.md) and [results](updates/006-noisy-reputation.md).

## Voluntary renewal fixture (version 0.6)

- **Python (local):** 75 tests, eight new. A literal terminal-payoff
  oracle checks all 900 games, including partner indifference, actor
  ties, infeasible delivery, both financial controls and reverse renewal.
- **Independent comparison:** 450 objective pairs, 1,456 credible pure
  witnesses and 1,288 distinct typed public outcomes across the grid.
  Distinct public signatures are not all complete strategies, causal
  findings, or evidence that a specific objective generated a real
  receipt. Indexed artifact bytes replay under the same provenance.
- **Lean 4.19.0 (local):** 50 declarations compile and pass the axiom
  audit, including seven new local sign, budget and threshold
  statements. No Python refinement or actual motive inference is proved.
- **Hosted checks:** inspect [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml)
  for this exact revision. Local verification does not imply hosted status.

Reproduce with
`python -m competition_purpose renewal --config configs/voluntary_renewal.json --output results/renewal`.
See [design](voluntary-renewal-model.md) and [results](updates/005-voluntary-renewal.md).

## Shared commitment game (version 0.5)

- **Python (local):** 67 tests, eight new. A literal payoff and deviation
  oracle tests the full 776-cell grid without using the production
  transition or payoff helpers. Tests retain funded, unfunded, inactive,
  tied, off-path, and separate delivery cases.
- **Independent comparison:** matched 776 scenarios, 3,080 feasible
  public offer histories, 3,300 credible project continuations, 2,081
  selected offer-plus-continuation witnesses, and 2,150 unique on-path
  records. Reproduced all 194 paired M/M versus M/P project supports.
  Numbers count records across the design, not all complete delivery
  strategies, all mixed equilibria, or empirical event frequencies.
- **Lean 4.19.0 (local):** 43 declarations compiled and passed the axiom
  audit, including seven new local incentive and funding statements.
  The pure equilibrium enumeration was tested independently but is
  not verified by Lean, and no refinement proof is claimed.
- **Hosted checks:** inspect [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml)
  for the exact revision. Local gates do not establish hosted status.

Reproduce with
`python -m competition_purpose commitment --config configs/shared_commitment.json --output results/commitment`.
See [design](shared-commitment-model.md) and [results](updates/004-shared-commitment.md).
No empirical observations or evolutionary predictions follow.

## Proportional purpose extension (version 0.4)

- **Python (local):** 59 tests, including nine new purpose tests.
  Independent exhaustive enumeration covers 396 tiny combinations of
  world, horizon, upgrade and floor; it tries every feasible goal
  payment above the floor as well as the minimum. The new solver also
  reproduces all 132 older fixed-floor storage cases.
- **New grid (local):** 252 labeled cases, 114 zero-cost, 110 positive,
  21 financially infeasible and seven that miss reference capability.
  A separate enumeration checked all 252 cases, 342 endpoint bindings
  and 604 round records for 129 distinct retained witnesses. Repeated
  output was byte-checked under the same provenance; the SVG was
  rendered and reviewed.
- **Lean 4.19.0 (local):** all 36 declarations compiled and passed the
  axiom audit, including five new proofs for complementary rounding and
  exact-floor feasibility on a common schedule. The cross-rule
  cash-vs-flow ordering argument is handwritten; there is no formal
  refinement proof for Python or model of competitive survival.
- **Hosted checks:** inspect [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml)
  for this exact revision. Local evidence does not imply a hosted run.

To reproduce:
`python -m competition_purpose purpose --config configs/proportional_purpose.json --output results/purpose`.
See [protocol](proportional-purpose-model.md) and [results](updates/003-proportional-purpose.md).

## Shared storage extension (version 0.3)

- **Python (local):** 50 tests, including 11 new storage tests. The tiny
  oracle exhaustively enumerates goal spending at or above its floor,
  research and purchase actions in 216 cases. No-offer parity covers
  all 100 legacy allocation points; 4,000 fixed-income cases check the
  isolated scalar formula against independent stepping.
- **Grid (local):** 132 points, 110 goal-feasible and 22 infeasible.
  Of the 110 feasible points, 62 tie and 48 have positive resource
  cost. Independently enumerated purchase dates and checked the
  entire grid, all endpoint roles and all 846 witness ledger rows.
  Repeated CLI outputs are byte-reproducible under the same provenance.
- **Lean 4.19.0 (local):** all 31 theorem declarations compile and
  pass the compiled axiom audit, including eight new storage lemmas.
  The formal results relate to timing, affordability, accounting, and
  an isolated constant-surplus comparison, not the Python optimizer.
- **Hosted checks:** consult [GitHub Actions](https://github.com/eidolon1222/competition-and-purpose/actions)
  for the exact revision being used. A hosted run is not implied by
  these local results.

Reproduce the grid with
`python -m competition_purpose storage --config configs/removable_storage.json --output results/storage`.
See the [protocol](removable-storage-model.md) and [result](updates/002-removable-storage.md).
There is no empirical, equilibrium, or selection result in this extension.

## Investment extension: completed local checks

| Check | Observed result | Evidence or reproduction command |
| --- | --- | --- |
| Full Python suite | 39 tests passed: 22 existing and 17 investment tests. | `python -m unittest discover -s tests -v` |
| Independent exhaustive comparison | 72 tiny world/horizon/floor cases; oracle independently enumerates research and goal spending at or above the floor, then compares Pareto endpoints and tested capability-floor optima. | `tests/test_investment.py` |
| Complete configured grid | 100 points: 56 goal-feasible, 44 goal-infeasible, 53 feasible while matching reference capability; 1,565 transitions. | `python -m competition_purpose invest --config configs/investment_frontier.json --output results/investment` |
| Executable witnesses | 312 per-round accounting rows for the exported Pareto endpoints. | [Investment examples](../examples/investment/) |
| Formal extension | All 23 audited theorem declarations compiled: initial 16 plus 7 investment declarations. | `python formal/verify.py`; [current report](../formal/verification/report.json) |
| Axiom audit | Only the permitted standard axioms; no proof holes or project-specific axioms. | [Current audit](../formal/verification/axioms.txt) |
| Plot readability | Investment SVG rendered and visually inspected; infeasibility is shown separately from a zero cost. | [Investment figure](../examples/investment/frontier.svg) |
| Independent adversarial review | No solver/Lean correctness blocker found; clarified that the uncapped lower bound requires unbounded storage, not merely zero observed discard on the goal-spending path. | [Protocol amendment](investment-model.md#10-amendment-log) |

The current source/configuration hashes identify the checked implementation and inputs. Stored examples may record a dirty worktree because they were generated during the versioned addition; the source hash, rather than a bare preceding commit, identifies their model code. Re-running at a later Git revision can change provenance metadata while preserving model results.

The new Lean results prove accounting, one-step monotonicity, an uncapped finite-path comparison, and the surplus identity. They do not prove Python optimizer correctness, Pareto completeness, equilibrium, or survival. See the [formal boundary](../formal/README.md#investment-extension-exact-theorem-boundary).

## First GitHub Actions verification

[Research checks, run 1](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47628544789) completed successfully for [commit cefd24f](https://github.com/eidolon1222/competition-and-purpose/commit/cefd24f850e8a93a561e3693db9c5e7e3f5aa9df). Both jobs checked out that exact source revision.

| Job | Observed result | Evidence |
| --- | --- | --- |
| Python | All 22 tests passed; the three baselines, parameter sweep, and repeated-game calculation completed successfully. | [Python job and logs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47628544789/job/146015495809) |
| Lean | Lean 4.19.0 compiled all 16 audited theorem declarations; the compiled axiom audit passed. | [Lean job and logs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47628544789/job/146015495641) |

The committed files under `formal/verification/` preserve the original local build record. The hosted run's evidence is in the linked GitHub logs. This section records that specific run; see [Actions](https://github.com/eidolon1222/competition-and-purpose/actions) for later revisions.

## Initial baseline local checks (version 0.1)

| Check | Observed result | Evidence or reproduction command |
| --- | --- | --- |
| Python tests | All 22 tests passed. | `python -m unittest discover -s tests -v`; see [test sources](../tests/). |
| Baseline command | Completed all three configured 100-round cases. | `python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline` |
| Parameter sweep | Completed 49 cases: 21 L-favoring, 7 ties, 21 G-favoring. | `python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep` |
| Repeated-game calculation | Exact threshold 1/2; at 1/2 cooperation and one-shot deviation both have value 6. | `python -m competition_purpose game --discount 1/2` |
| Lean compilation | All 16 initial theorem declarations compiled with Lean 4.19.0. | The [first hosted Lean job](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47628544789/job/146015495641) preserves this initial result; the current local report includes the larger 23-theorem package. |
| Compiled axiom audit | No proof holes or dependencies outside the standard allowlist. | [Axiom output](../formal/verification/axioms.txt); `python formal/verify.py`. |
| Reproducible outputs | Automated tests reproduced artifact bytes under the same environment and inputs. | `tests/test_runner.py`; configuration and implementation hashes in the example summaries. |
| Plot readability | The selection SVG was rendered and visually inspected. | [Selection figure](../examples/baseline/selection.svg). |
| Documentation review | A separate review checked source-to-model qualifications and formalization scope. | [Protocol](research-protocol.md), [mathematical results](mathematical-results.md), and [formal README](../formal/README.md). |

The compiled theorem audit allows only `propext`, `Classical.choice`, and `Quot.sound` when required by Lean's standard foundations. Some theorems use none. There are no additional project-specific unproved axioms. This is different from claiming that every mathematical theorem is axiom-free.

## Observed baseline values

All cases begin with an L share of 0.5 and use a baseline growth increment of 0.1, a recurrent goal-cost parameter of 0.05, and 100 rounds.

| Case | Assumed benefit | L share after 100 rounds | G share after 100 rounds |
| --- | ---: | ---: | ---: |
| Reinvestment advantage | 0.00 | 0.9905477153472683 | 0.0094522846527317 |
| Equal net growth | 0.05 | 0.5 | 0.5 |
| Compensating benefit advantage | 0.10 | 0.0115989236614484 | 0.9884010763385516 |

The complete outputs and provenance are in [examples/baseline](../examples/baseline/) and [examples/sweep](../examples/sweep/). These numbers are consequences of stipulated growth factors. They are not measurements of actual AI systems or evidence that a real goal produces the assumed benefit.

## What is machine-checked

The Lean package checks finite-time statements about natural-number weights, integer-scaled growth comparisons, deterministic behavioral equivalence, a concrete payoff table, and the cleared-denominator discount boundary. Its evidence record includes the compiler version and hashes of the checked source files.

The natural-number representation bridge to rational normalized shares, real-valued asymptotic arguments, and the full infinitely repeated-game equilibrium explanation are handwritten mathematical arguments. See [mathematical results](mathematical-results.md) for the explicit distinction.

## What remains unverified or unimplemented

- No real-world dataset has been collected or analyzed.
- The selection baseline does not optimize agents. The investment extension exactly optimizes an abstract allocation model; its threshold-task score is not a cognitive benchmark.
- Compensating benefits are assigned, not derived from cooperation or institutions.
- There is no model of endogenous goal modification, entry, or institutional survival yet.
- The favorable investment bottleneck cannot yet be bought away or expanded, and there is no strategic opponent in that model.
- The project has not established a novel theorem or a verdict on Land's philosophy.

## Reproduce the formal audit

Install the official Lean toolchain manager, then run `python formal/verify.py` from the project root. If Lake is installed in a nonstandard location, supply `--lake /absolute/path/to/lake`. The initial version used the official Lean 4.19.0 Linux release, compiler commit `6caaee842e94`.

The verifier checks theorem audit coverage, builds the package, and examines compiled axiom dependencies. Add `--record` to refresh the evidence under `formal/verification/`; ordinary verification leaves the committed record unchanged. A successful run establishes the checked source revision's results under Lean's stated foundations. It does not establish that the chosen model faithfully represents a real competitive environment.


## December 9 synthesis and integration review

The [integration review](integration-review.md) records the source revisions, overlapping files, conflict resolutions, checks and proposed order for the three original pull requests.

The [dated claim map](current-results.md) draws on immutable source revisions. The independent CP122 payload and canonical numbered payload agree on 1,080 arm rows, every cue matrix, 14,040 cell classifications, all registered scalar sets and 1,480 pure policies. No counts are added across them. See the [reconciliation and hashes](https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/mixed-filing-replication.md). LR01 has 16 complete priority paths and 284 independently reconstructed decisions. E01 has four payer-quarters. Its supplier-level identification question remains open.

The historical documentation head is cdb880b1e2f4d18f061e9727c7d0dcd0578a3ac1. The source of PR 1 is an ancestor of PR 2; 17 identification-specific paths, including the corrected deterministic-policy protocol, note, checked artifacts, oracle and Lean module, are byte-identical between their heads. The new documentation cites the research branches without importing their ZIPs. Its original CP084 synthesis and pins are retained.

The 11 revised pages passed source checks for 126 relative link targets, 23 paths in reviewed pinned trees, 11 heading anchors, 22 continuous Markdown tables and 25 paired display-math blocks. Separately, a three-worker Windows replay checked all 100 immutable canonical archive pins and registered Python replays in 238.2 seconds with POSIX-compatible line endings and path spelling. The bounded research checkout passed 104 core tests, including its two new regressions. Hosted Linux workflows are the reference for their compiled formal statements.

## Independent credit-state review

The [state projection review](reviews/credit-state-projection.md) compares a fixed deviation at two reachable PR #8 histories and checks a separate named-debt maturity example. The exact [test revision](https://github.com/eidolon1222/competition-and-purpose/commit/a6dd6912cbc643984cf4f11390f142cb94725cd7) and its [GitHub Actions run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48617768879) identify the code used. The existing `python -m unittest discover -s tests -v` job discovers both new tests. The targeted reproduction command is `python -m unittest discover -s tests -p test_credit_state_projection.py -v`. The two financial examples have hand-worked accounts in the review. Their scope is exact finite ledger arithmetic; the existing exit argument is handwritten.

## No-credit response intake

The [scope, source pins and reproduction commands](no-credit-response-intake.md)
keep the CP140 and CP153 checkouts distinct. On the local integration
checkout, all seven new intake controls passed. They cover the intended
chronological slice, altered verifier or registry bytes, an altered
historical prefix, reordered or duplicate runs, different selected
archive records, a wrong or modified checkout, and explicit Lean version
selection outside the formal directory. Against the clean
CP153 source, the native manifest accepted 124 archives, followed by
12 successful CP142–153 Python replays and 77 strict standalone Lean
declaration audits (Python 3.12.16 and Lean 4.19.0, Linux). The source
and independent arithmetic outputs are reproduced using their original
checks, not a second experimental run counted as new evidence.

The extra workflow job uses Python 3.11 and the existing Lean toolchain.
Its local command is `python studies/verify_numbered_no_credit.py "$NUMBERED"`.
See the candidate and eventual main [GitHub Actions runs](https://github.com/eidolon1222/competition-and-purpose/actions)
for the separate hosted results. The legacy archive partitions, main core
and Lean suites, and equipment job are unchanged.

## Waiting-receipt intake

The CP154–157 lane starts from a separate clean checkout of
`c69b7995f5ce55e3ea540d17b5d8561dea905a57`, tree
`188558870fd334d25d971e48bb6cb619dd13a49c`. The original exact-source
[Actions run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48709550243)
passed both Python archive partitions, Lean and Python core. Main's
new [source lock](../studies/numbered-waiting-lock.json) verifies the
complete 128-entry manifest and an unchanged canonical 124-entry CP153
prefix. The original source itself checks all archive hashes and unpacked
members.

From main (Python 3.11+, with Lean 4.19.0 on PATH):

```sh
python -m unittest discover -s tests -p test_numbered_waiting_intake.py -v
timeout 810s python -B -m studies.verify_numbered_waiting "$NUMBERED"
```

The seven focused intake controls exercise the exact four records, the
predecessor boundary, registry/verifier tampering and pre-execution
checkout validation. The separate native lane compares selected traces,
exact reports, literal independent oracle stdout and focused archive
tests; audits CP154/155/156/157's 8/9/9/9 Lean declarations. It does not
replace the earlier six workflow jobs or alter the curated archive,
core proofs or working/equipment-credit checks. See
[the claim boundaries](waiting-receipt-intake.md#source-and-validation-boundaries).

## H3 strategy intake

The [CP158–161 lock](../studies/numbered-h3-lock.json) requires
a clean [CP161 checkout](https://github.com/eidolon1222/competition-and-purpose/tree/325198b817cfe7a2f37a91ef3925a89e806a98de)
and its exact tree, registry and verifier. It also re-encodes the
128 inherited archive rows in the original CP157 format and checks
the digest from the unchanged [waiting lock](../studies/numbered-waiting-lock.json).
Seven focused tests guard wrong revisions, rewritten history, extra or
reordered rows and archive metadata mismatch. The native source already
passed all five [numbered checks](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48737076583);
the new main-based job independently runs its 132-entry manifest, replays
the four added packages and audits 34 local Lean declarations in their
original checkout. Previous workflow jobs and locks remain intact. See
[what this test establishes](h3-strategy-intake.md#validation-boundary).

```sh
python -m unittest discover -s tests -p test_numbered_h3_intake.py -v
timeout 810s python -B -m studies.verify_numbered_h3 "$NUMBERED"
```

## No-credit intake through CP179

**12 December 2026, post-release.** The [intake implementation](https://github.com/eidolon1222/competition-and-purpose/commit/efbc9b5812809ba0bcbed8f3fc008c7e7f5f78a8) extends main at `8784af4cdfa2d2934f613070b2c97821b81d469a`. The [lock](../studies/numbered-exit-lock.json) checks CP179 commit `7b143b4bb3e93804f3d8cdbdb389ef1aced7a0cf`, tree `33cf483f72511e6a97a4312cdb55393aaf2112bb`, the native verifier, registry and 18 ordered records. The 132 inherited entries must reproduce the unchanged CP161 registry digest. Supply a separate clean checkout at that exact commit, including the predecessor ZIPs. For example, from a full clone with that commit available, use `git worktree add --detach ../numbered 7b143b4bb3e93804f3d8cdbdb389ef1aced7a0cf`.

**Executed in the cloud workspace** with Python 3.12.16 and Lean 4.19.0. The main-based tests and intake ran from the repository root.

```sh
python -m unittest discover -s tests -p test_numbered_exit_intake.py -v
python -m unittest discover -s tests -v
timeout 810s python -B -m studies.verify_numbered_exit ../numbered
```

All seven intake controls and all 212 tests passed. The intake matched all 150 manifest entries, replayed CP162–179 with 132 focused tests and audited 144 local declarations. It rechecked the source after execution. Separate source commands also passed from the CP179 checkout.

```sh
python -B studies/verify.py manifest
timeout 810s python3 -B studies/verify.py python --archive-shard recent
timeout 810s python3 -B studies/verify.py lean
```

The recent partition has 19 archives including CP161. The Lean run covers all 150 packages, including the 18 in this intake. Counts overlap. The native audit rejects proof holes, nonstandard axioms and mismatched declaration sets. It covers specified arithmetic and local rules. The Python replays compare receipts, oracle outputs, support and exact ties. CP173 is a census. CP174 independently compares all 35,892 named settlements. CP179 checks 24 laws, 328 fee samples and 2,031 funding classifications. [Interpretation and worked comparison](current-results.md#who-stays-for-the-next-order)

**Prior hosted evidence.** The [five source jobs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48902378802) passed on CP179 and the [eight starting-main jobs](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48906415597) passed on 8784af4. The integration adds a ninth job. Its PR and resulting main checks have separate run records. No release metadata is changed.

## Independent review of CP180

**12 December 2026.** [Dot’s source](https://github.com/eidolon1222/competition-and-purpose/commit/4e3459b0d2e890e3416fc121bbf4556171623550) is a direct child of CP179. [Work’s verifier](https://github.com/eidolon1222/competition-and-purpose/commit/dafa8341d8aa23f877434adff44e227a23077568) runs on the reviewed CP162–179 intake. The [new lock](../studies/numbered-choice-lock.json) checks the source commit, tree, registry and verifier, plus the 150-record prefix against the [CP179 lock](../studies/numbered-exit-lock.json). Use a separate, clean CP180 checkout with its full dependencies.

```sh
git worktree add --detach ../cp180 4e3459b0d2e890e3416fc121bbf4556171623550
python -m unittest discover -s tests -p test_early_choice_review.py -v
python -m unittest discover -s tests -v
timeout 810s python -B -m studies.verify_early_choice ../cp180
```

**Executed in the cloud workspace.** Python 3.12.16 and Lean 4.19.0. All eight review controls and the full 220-test suite passed. The review command checked all 151 manifest entries, the original CP180 reports, eight source tests and eight Lean declarations. Their axiom outputs contained only propext or no axioms. The statements cover specified weights, retained capacity, selected expected scores, selector counts and size identities. They do not prove the solver. These additional commands passed from the CP180 source.

```sh
python3 -B studies/verify.py manifest
timeout 810s python3 -B studies/verify.py python --archive-shard recent
timeout 810s python3 -B studies/verify.py lean
```

The recent partition covered CP161–180. The Lean run covered 151 archives. Counts overlap. The original source reports 5,972 native calls and 308,028 combined counted operations. The CP180 ZIP is 27,872 bytes, 149,915 unpacked. The [review](../studies/verify_early_choice.py) adds no native ledger calls. Its preflight bounds the source replay plus the review at 847,180 model operations using profile and reply counts. This is a work estimate in the stated counting convention, independent of the runtime cap.

**Independent challenge.** The source methods reuse earlier funded response records. Work instead checked the following from the pinned predecessors.

- Match CP161’s actual price-tie rosters and weights with all six CP172 wallets. Reconstruct L charges, default and distributions for the 96 physical prefixes. No award information enters the H3 decision.
- Check every feasible funded menu against CP176. A seller facing one indivisible order needs the lowest rival price and the number tied there to price its own move. A selected failure refunds the buyer without another award. Rebuild all pure replies over 31,200 funded profiles for each objective. Check dry optima separately after service and the capped fee. Recover the terminal label digests even off path.
- At fixed funding anchors use a CP179 fee midpoint only for support inside a certified open interval. Recompute amounts at the actual fee. Check all 960 L payoff vectors, 1,920 terminal subgames across probes, 120 held masks and complete label counts. The 3,408 supported six-history L combinations were counted before the review replay and then directly enumerated. Different public histories admit independent continuations. Within a history each one-bit deviation uses the selected reply at its destination. Equal terminal payoff vectors for the three L movers justify carrying label multiplicity as a product.
- Match every resulting margin, count and witness without grouping L choices by score. Independent adversarial review checked the source and integration, including fee placement, the worked ticket arithmetic and the distinction between equal scores and equal behavior. All 20 [reported margins](current-results.md#would-f2-promise-the-extra-before-the-award) match the review output. The two exact fee ties are later decisions. Neither creates an early tie here.

The [numbered source run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48909622466) and the main-side review job are separate hosted evidence. Consult the review PR for the tested head, merge and main run.
