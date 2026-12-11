# Proposed publication licenses

**Owner decision pending.** This document presents four proposed files for review. A grant would take effect when the owner approves this scope and the files below are installed at their indicated paths. The current repository readme records the initial draft's license status.

The proposed split lets a developer reuse the original programs, proofs and tests under MIT while a teacher or author can adapt the original explanatory text and figures under CC BY 4.0. Both allow commercial reuse. The software notice travels with substantial copies. Reusers of the writing and figures must credit the creator, identify changes and link to the license. A recipient can continue using an authorized copy under its terms. The owner retains copyright in material they own. [MIT terms](https://opensource.org/license/mit) · [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)

## Material examined

| Material | Rights boundary |
| --- | --- |
| Root, package and formal system | The [README](../../README.md), [package metadata](../../pyproject.toml) and citation file identify the project account. At the inspected base there is no root license or package license field. Python declares no runtime dependencies. The [Lean manifest](../../formal/lake-manifest.json) lists no external Lake packages. Python, Lean, setuptools and GitHub Actions retain their own terms. |
| Public records | The DSIT transcription and original Q2 CSV are credited to the UK government in the [payment analysis](../payment-timing-evidence.md). The [supplier pilot](../supplier-linked-payment-pilot.md) identifies Colombian procurement records, a financial coverage check, and UK and Brazilian sources. A report's description of an official record and the underlying record have different provenance. |
| Historical evidence | The [archive manifest](../../studies/archives.json) lists byte-preserved study packages. Additional pinned source trees, locks and replay outputs document provenance. Keep embedded notices, citations, identifying keys and hashes intact. Reusing an archive member requires checking its origin separately. |
| Text, images and data | The [source guide](../sources.md) identifies Land's essay and its reprint. Attributed quotations, third-party illustrations and source documents retain their own rights. Original explanatory figures, such as project-drawn diagrams, fall within the proposed prose grant. Machine-readable datasets, including synthetic result tables and frozen records, are outside this proposal. Nothing here restricts facts or uses otherwise permitted by law. |

## Proposed `LICENSE`

```text
Competition and Purpose — scope of publication licenses

For material whose rights are held by eidolon1222:
* Original Python and Lean source, including proof scripts and tests, is
  licensed under the MIT License in LICENSES/MIT.txt.
* Original research prose and original explanatory figures are licensed
  under Creative Commons Attribution 4.0 International as identified in
  LICENSES/CC-BY-4.0.txt.

The grants cover only the owner's original contributions in those
categories. Datasets, machine-generated result files, historical study
archives and pinned external sources are outside these grants. Material
credited to other people or publishers retains its existing terms.
Consult THIRD_PARTY_NOTICES.md and any more specific file-level notice.
```

## Proposed `LICENSES/MIT.txt`

```text
MIT License

Copyright (c) 2026 eidolon1222

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Proposed `LICENSES/CC-BY-4.0.txt`

```text
Creative Commons Attribution 4.0 International (CC BY 4.0)

Original research prose and original explanatory figures within the scope
of the root LICENSE are licensed by eidolon1222 under CC BY 4.0.
The governing terms are at https://creativecommons.org/licenses/by/4.0/legalcode.en
License link: https://creativecommons.org/licenses/by/4.0/
Attribution: eidolon1222, Competition and Purpose, with the source
revision or release link from https://github.com/eidolon1222/competition-and-purpose
Retain applicable notices, link to the license and identify changes.
```

## Proposed `THIRD_PARTY_NOTICES.md`

```markdown
# Data, quotations and external material

- The UK DSIT figures in studies/payment-timing.csv and the original
  studies/dsit-jul-sep-2024.csv contain public sector information
  licensed under the Open Government Licence v3.0, © Crown copyright.
  Preserve the source rows and the attribution in docs/payment-timing-evidence.md.
  https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- studies/supplier_linkage/observed.json is a frozen projection of external
  records. See docs/supplier-linked-payment-pilot.md for Colombia Compra
  Eficiente/SECOP II, Supersociedades and the separate UK and Brazilian
  evidence. Consult the originating publisher's terms for each reuse.
- Quotations, linked papers, reproduced source material and images credited
  to others retain their original rights. See docs/sources.md and bibliography/.
- Keep historical archives and pinned snapshots with their original notices,
  provenance and hashes. The root grants exclude their contents and datasets,
  including machine-readable result files and transcriptions.
- External toolchains and actions retain their upstream licenses.
```
