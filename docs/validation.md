# Verification record

**Date:** 6 December 2026. **Initial baseline:** 0.1.0. **Current extension:** 0.9.0.

This record describes the initial project's observed GitHub verification and the current extension's local checks. These checks verify implementation/model statements within their stated scope; they do not empirically validate the research hypothesis. Per-revision hosted results are available under [Research checks](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml).


## CP198: joint fee/funding early prices (12 December 2026)

[Registration](../configs/joint-fee-funding-early-prices.json) pins
CP197's exact hulls and all named receipt weights. Two methods
match 104,220 vertex payoff coordinates, the 176 strict exclusion
witnesses and the seven off-equilibrium cut cells. Ten focused
Python and eight scoped audited Lean 4.19.0 checks reproduce the
[closed-square pure result](joint-fee-funding-early-prices.md).
Run `python3 studies/verify.py python --archive-shard recent` and
`python3 studies/verify.py lean`. The two methods count 1,595,045
operations, no new ledger booking, and no new empirical evidence.

## CP197: joint fee/funding wait-or-retire arrangement (12 December 2026)

[Registration](../configs/joint-fee-funding-arrangement.json) bounds the
full fee/funding square at H5 and L. Exact global polygon splitting
and an independent local rational half-edge method match all 95
strata, including the seven original full-funding fee slots.
CP192–196 controls, ten focused Python checks, and eight audited
Lean 4.19.0 declarations reproduce the [limited result](joint-fee-funding-arrangement.md).
Run `python3 studies/verify.py python --archive-shard recent` and
`python3 studies/verify.py lean`. The two methods count 1,553,825
operations, no new ledger booking or H3 support solution, and no
empirical claim.

## CP196: continuous fixed-fee funding (12 December 2026)

[Registration](../configs/continuous-fixed-fee-funding.json) pins the
immutable settlement projection and holds the fee at 1/6. Two
methods match 3,624 affine intermediate gains and 21,600 directed
early comparisons across 15 strata and four arms. Exact CP187,
CP193, CP194 and CP195 controls, ten focused Python checks, and
eight Lean 4.19.0 declarations verify the stated [scope](continuous-fixed-fee-funding.md).
Reproduce with `python3 studies/verify.py python --archive-shard recent`
and `python3 studies/verify.py lean`. The report records 861,439
counted operations, no new booking, and no new empirical evidence.

## CP195: continuous dry fee edge (12 December 2026)

- [CP195](continuous-dry-fee-edge.md) reproduces exact H5 cuts,
  all named dry and intermediate supports and early gains on the
  full closed fee interval at zero funding. Both methods agree
  over three open affine bands and four closed faces; the 176
  excluded early candidates each have a fixed uniform witness.
- Ten focused Python checks and eight audited Lean 4.19.0 declarations
  cover boundary ties, exact score arithmetic and fixed dry invariance.
  No positive-funding, empirical or long-run claim.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP194: symmetric early-price support (12 December 2026)

- [CP194](symmetric-early-price-support.md) matches all 45 early profiles,
  69 named receipts, 12 arms and 4,320 directed gains. All 144 payoff
  and 576 gain controls from restricted CP186 reproduce. Exact
  non-support deviation witnesses are stored for every excluded profile.
- Ten focused Python checks and eight audited Lean 4.19.0 declarations
  cover named probabilities, exact alternatives and arithmetic. No new
  physical transactions, between-probe result or empirical estimate.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP193: intermediate wait and exit support (12 December 2026)

- [CP193](intermediate-wait-and-exit-support.md) exactly reconciles 828
  scope/arm outcomes, 906 complete terminal selectors, 10,872 paired
  intermediate edges and 252 CP186 controls, retaining all original
  CP192 terminal labels. Exact H3-origin continuation values and witnesses
  are archived with the CP192 terminal source identity.
- Ten focused Python checks and eight audited Lean 4.19.0 declarations
  cover stage value, exact ties, compatible alternatives and local
  arithmetic. No early competitive equilibrium or empirical result.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP192: final bidding and retirement support (12 December 2026)

- [CP192](final-bid-and-retirement-support.md) independently agrees on
  exact final labels and all four score coordinates in 95 classes
  across two objectives and three dry fees. Exact dispatch of all
  1,104 public keys, 320 CP186 controls and a fully literal adverse
  funded state are replayed. The archive retains the exact payoff bank.
- Ten focused Python checks and nine audited Lean 4.19.0 declarations
  cover receipt and score guards, example fees, labels and exact
  budgets. This is terminal-only finite comparison, not early-game
  equilibrium or empirical validation.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP191: reduced physical terminal bank (12 December 2026)

- [CP191](reduced-terminal-bank.md) independently reconciles 4,109
  canonical physical receipts, 95 states and 1,104 public keys.
  The large generated bank and all class and prefix hashes are pinned.
- Ten focused Python checks and eight audited Lean 4.19.0 declarations
  cover receipt reconstruction, fees and exact budgets. No strategic
  scoring is performed.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP190: terminal replay equivalence (12 December 2026)

- [CP190](terminal-replay-equivalence.md) independently maps all
  1,104 public prefixes into 95 exact terminal states. The diagnostic
  ledger calls and 8,731-call future forecast are kept separate.
- Ten focused Python checks and eight audited Lean 4.19.0 declarations
  cover receipt reconstruction, age and ledger arithmetic. The full
  terminal bank and strategic scoring are not part of this run.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP189: exact prefix-preserving witness cover (12 December 2026)

- [CP189](prefix-preserving-witness-cover.md) exactly attains the
  lower bound of 10,040 funded witnesses over all 768 new public
  prefixes. Both funding arms and 336 held prefixes remain in scope.
- Ten focused Python checks and eight audited Lean 4.19.0 declarations
  cover the distinct-key bound, actual witness identities and arithmetic.
  No new H5 settlements or strategic scoring are performed.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP188: symmetric quote feasibility and call census (12 December 2026)

- [CP188](symmetric-early-quote-census.md) reconciles 45 joint offer
  profiles, 69 public award histories, 1,104 L prefixes, and both
  funding rosters. The registered forecast exceeds the call cap;
  no new terminal bookings or strategic scoring are performed.
- Ten focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover affordability, custody, tie weights and the budget.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP187: continuous voluntary middle-seller entry (12 December 2026)

- [CP187](continuous-middle-seller-voluntary-entry.md) replays 230 exact
  sign representatives, 230 held CP185 and 12 finite CP186 controls,
  and 1,344 attained bounds witnesses across 28 fee strata.
- Ten focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover the nullable award, exact masks, margins and budget.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP186: voluntary middle-seller early entry (12 December 2026)

- [CP186](middle-seller-voluntary-early-entry.md) reconciles 21 public H3
  histories, 48,456 new raw funded named tickets and 12 finite strategic
  probes. It recovers 12 CP184 rows and eight held CP185 boundary controls.
- Ten focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover the no-award branch, masks, margins and call budget.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP185: continuous three-seller early support (12 December 2026)

- [CP185](continuous-three-seller-early-support.md) checks 230 exact sign
  cells, 672 compatible polygon witnesses, all 12 CP184 finite rows, and
  all 250 held CP183 controls (2,500 local histories).
- Nine focused Python checks and eight audited Lean 4.19.0 declarations
  cover parameter faces, false extrapolated ties, named award arithmetic
  and replay bounds. The whole game is not machine verified.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP184: three-seller early choice (12 December 2026)

- [CP184](three-seller-early-choice.md) independently reconciles all 16
  H3 offer/payee histories, 73,512 new raw funded named tickets and 12 finite
  strategic probes. It recovers 12 CP182 rows and eight CP183 boundary controls.
- Nine focused Python checks and eight audited Lean 4.19.0 declarations
  cover settlement, liveness of waiting, budget and selected arithmetic.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP183: continuous joint early support (12 December 2026)

- [CP183](continuous-joint-early-support.md) archives the complete 250-row
  exact sign-cell trace, independently checked polygon extrema, all 12
  CP182 finite controls and 198 CP181 held-rival representatives.
- Ten focused Python checks cover compatibility, real ties and empty
  masks, fee clipping, zero-weight labels, predecessors and corruption.
  Eight Lean 4.19.0 declarations check selected arithmetic and bounds.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP182: the third seller's early choice (12 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 declarations
  cover the two lotteries, component census and worked arithmetic.
- [CP182](third-seller-early-choice.md) reconciles all 49,680 new funded
  named tickets by native seat/buyer component and independent wallet,
  and checks all 12 joint early comparisons with separate strategy replay.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP181: complete fee and funding ranking (12 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 declarations
  cover boundary, ordering and selected arithmetic controls.
- [CP181](continuous-early-ranking.md) matches complete native/direct traces
  over 198 exact sign-cell representatives, including 1,188 inherited
  support controls and all 20 CP180 finite comparisons.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP180: same-price extra before the award (12 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover the weighted award, cash, selection counts and ties.
- [CP180](preaward-paid-extra.md) combines the full six-history selectors
  across 20 comparisons and independently reconciles all 120 conditional
  masks, 960 L node vectors and every reconstructed H5 pure label digest.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP179: exact joint fee and funding boundaries (11 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover exact caps, boundary ties and stage separation.
- [CP179](joint-fee-funding-boundaries.md) matches all five sets of 96
  dry anchor cases, the shared funded cases and prefixes, and exact
  symbolic response strata over all 24 laws with a separate direct replay.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP178: exact quarter-unit dry exit costs (11 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover amounts, state and exact local cutoffs.
- [CP178](quarter-unit-dry-exit-cost.md) matches all five sets of 96 dry
  cases, the common 96 funded cases and 96 prefixes, plus 120 fee-law
  comparisons and all 837 funding probes with an independent wallet.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP177: common dry-exit cost (11 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover the finite settlement, exact thresholds and fees.
- [CP177](common-dry-exit-cost.md) matches all 192 H5 cases, 96 L
  prefixes and 24 matched laws, with 576 paired dry profiles in
  the two native ledger variants and the separate direct wallet.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Hosted status belongs to the exact
  pushed commit's Research checks run.

## CP176: dry third-seller retirement (11 December 2026)

- Eight focused Python checks and eight audited Lean 4.19.0 arithmetic
  declarations cover the finite settlement, cutoff and receipt comparison.
- [CP176](dry-third-seller-retirement.md) matches all 192 H5 cases, 96 L
  prefixes and 24 matched laws, with 192 newly booked dry retirement
  tickets and a separate independent direct wallet.
- Reproduce all three Python archive shards, core and archived Lean,
  core Python and twelve CLI checks. Local passes do not certify hosted
  checks, which belong to the exact pushed commit's Research checks run.

## CP175: earlier third-seller exit (11 December 2026)

- Nine focused Python tests and eight Lean 4.19.0 declarations audit distinct
  retirement/default statuses, stalled-support distinctions, exact boundaries,
  the full independent parity gates, and the worked receipt.
- [CP175](earlier-third-seller-exit.md) matches 192 H5 case digests and 96 L
  prefixes. Replayed all 7,500 retired named tickets again through the native
  charge comparison and kept every prior waiting ticket. Both exact solvers
  verify 24 full three-seller laws and the unchanged focal projection.
- Reproduce with all three Python archive shards, the core suite and twelve
  CLI checks, core Lean and standalone archived Lean. The CP175 archive
  verifies both direct receipts, the native report, and focused tests.
  Hosted checks are linked to the exact pushed commit, not implied by local
  arithmetic or schema validation.

## Hosted archive partitions (10 December 2026)

The [DfE push](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48586904761)
and its retry reached the 15-minute archive limit despite printing the
replay completion marker. The retry printed that all 112 archive checks
passed and then recorded cancellation in the same second. The dependent
core Python job correctly refused to run after cancellation. That commit
is published, but its original hosted workflow did not pass.

On the numbered branch the existing workflow now runs two independently
bounded archive jobs. `python_archives` checks CP009 through CP062 (54
entries), including the CP009 reverse-patch witness and the separate DfE
source replay. `python_archives_late` checks the other 58 entries starting
at CP063, with the same per-archive validation. Both check the full registry
identity before selecting their disjoint portion; the partition uses one
ordered registry, not two independently maintained lists. The core Python
job requires an explicit success from **both**. A missing, failed, skipped,
or cancelled job is not a pass. Neither job has a longer timeout or
ignores an error. The workflow retains its existing triggers and access.

```sh
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard early
python3 studies/verify.py python --archive-shard late
python3 studies/verify.py python  # original complete command remains available
python3 formal/verify.py
python3 studies/verify.py lean
```

The local regression checks the real nonoverlapping registry partition and
rejects invalid shards or partial manifest/Lean audits. The change is only
about preserving verification under the runner limit. No archived result,
source pin, proof, model setting, schedule, or integration branch changes.
For the exact successor push, check both hosted archive job conclusions,
the prerequisite step and unchanged core Python checks, and the unchanged
Lean job. Local elapsed times do not guarantee future runner times.
The [post-DfE continuation](../prompts/post-dfe-spot-check.md) stays in place.

## Hosted check scheduling (9 December 2026)

In the first attempts for [CP117](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48314471436)
and [CP118](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48330659519),
the Python test steps finished but the combined job was cancelled at
its 15-minute limit. Both later retries completed successfully. The
workflow now gives the unchanged exact Python archival replay its
own 15-minute `python_archives` job. The existing `python` check
starts only after that job terminates and explicitly fails unless
the archived replay succeeded. A missing, skipped, failed or
cancelled archive check cannot substitute for a passing one.
The core suite, twelve CLI checks, archive registry and Lean job are
unchanged. No branch protection, account permissions, or study
results were changed.

For new pushes under this workflow, verify all three jobs on the
exact pushed SHA. Check the original core Python, archived Python,
core Lean and archived Lean steps in their respective jobs, as well
as the `Require successful archived Python replay` dependency step.
A local replay validates the payload, not the hosted scheduler.
[Prompt 118](../prompts/118-next-research-step.md) remains the next research task.

## CP124: exact joint paid-purpose and cash feasibility (9 December 2026)

- Ten focused tests include the six locked hand controls, exact clipping,
  independent filing probabilities and a corrupted held-input rejection.
  Replays 960 physical packets, 1,480 maximum-cash pure receipts in
  15 windows, all 1,080 exact mixed rows with an independent geometry
  oracle, and 240 constant endpoint controls.
- Eight local Lean 4.19.0 declarations compile with audited axiom
  dependencies. No claim concerns full solver correctness, field effects
  or equilibrium selection. See the [result](delivery-finance-joint-paid-purpose.md).
- Reproduce with core Python, twelve CLI checks, core Lean, and both
  complete archived lanes. Exact hosted results belong to the pushed
  revision's Research checks run.

## CP123: same-policy joint feasibility design (9 December 2026)

- The [design](delivery-finance-joint-paid-purpose-design.md) and
  [machine lock](delivery-finance-joint-paid-purpose-design.json) pin
  the held data, one policy across windows, exact positivity and
  cash-parity gates, and six constructed controls. The complete
  15-window maximum-cash pure receipt is the execution baseline.
- Existing 102 core Python tests, 12 CLI checks, core Lean and
  both complete archived lanes are design regressions, not validation
  of new payoff projections. This increment adds no solver,
  newly solved grid, archive or Lean declaration. Hosted status belongs
  to the exact pushed revision's Research checks run.

## CP122: exact mixed-filing support (9 December 2026)

- Ten focused Python checks, a complete replay of 1,080 rows and
  independent comparisons of 1,560 cue payoff matrices (two vendor
  matrices per cue), 2,176 strata and all scalar interval unions.
  Retains 1,480 weak and 1,426 strict pure pairs, 240 endpoint
  controls, mirrors, and five worked policies across three hand cases.
- Eight standalone Lean 4.19.0 declarations compile with warnings
  treated as errors and exact axiom audit output. These are local
  arithmetic identities, not a formal refinement of the solver.
- Local regression includes 102 core Python tests, 12 CLI checks,
  core Lean and both complete archived lanes. The
  [result](delivery-finance-mixed-filing.md) distinguishes independent
  verification from empirical evidence or actual equilibrium selection.
  Hosted status belongs to the exact pushed revision's Actions run.

## CP121: design for independent mixed filing (9 December 2026)

- The [design](delivery-finance-mixed-filing-design.md) and
  [machine lock](delivery-finance-mixed-filing-design.json) pin the
  360 CP120 physical settings, unchanged information and work choice,
  exact response-cell conventions and three hand controls. Source and
  hand arithmetic were checked independently.
- Design only: no new solver, exhaustive mixed result, archive or Lean
  declaration. Existing core Python, twelve CLI checks, core Lean and
  both complete archive lanes are regressions, not validation of an
  eventual mixed solver. See the [implementation prompt](../prompts/121-next-research-step.md).

## CP120: strict filing and common work tie rules (9 December 2026)

- Nine focused Python checks; exact replay and a separate direct payoff
  matrix reproduce 1,080 primary/endpoint rows, 1,480 weak pairs,
  1,426 strict pairs, 74 zero vendor/cue margins and all 15 projections.
  Work selection changes no filing objective or nonwinner payoff.
- Eight local Lean 4.19.0 declarations compile with warnings as errors
  and audited axiom dependencies. Only local algebra and hand examples
  are formalized. See the [tie audit](delivery-finance-tie-sensitivity.md)
  and its [next prompt](../prompts/120-next-research-step.md).
- Reproduce core Python and the twelve workflow CLI examples, core Lean
  via `python formal/verify.py`, and the two complete archive lanes via
  `python studies/verify.py python` and `python studies/verify.py lean`.
  Exact hosted status belongs to this revision's Actions run.

## CP119: matched public-signal support (9 December 2026)

- The focused suite checks eight cases, including exact filing and work
  ties, the hidden-ticket boundary, inactive histories and a paired
  cash/recurrence example. A directly built transaction/conditional
  payoff matrix matches all 960 CP118 packets and all 2,160 CP119
  support rows. The independent metric audit rebuilds the exact
  2,816 filing pairs, 3,972 coherent action paths, all 15 windows and
  award/filing identities; all 1,080 CP116 control rows project exactly.
- The standalone Lean 4.19.0 proof file passes warnings-as-errors and
  audits all eight declarations. It checks local arithmetic and
  information structure, not the solver or empirical take-up.
- Commands: `python studies/verify.py python` and
  `python studies/verify.py lean`. The registered ZIP expands to
  794,151 bytes, below its 1.6 MB bound. See the [result](delivery-finance-public-signal-support.md)
  and [next prompt](../prompts/119-next-research-step.md).
  The exact hosted status belongs to the revision's Actions run.

## CP118: literal public-signal ledger (9 December 2026)

- [Literal replay](delivery-finance-public-signal-ledger.md) checks
  960 monetary rows and 48 information/mass records, with 172,800
  held arm path views including inactive labels. The independent
  oracle reproduces both packed streams and checks all 2,880 CP115
  predecessor rows, 480 role mirrors and eleven hand counterparts.
- Seven new focused Python tests and nine audited standalone Lean
  declarations. Constant placebo reproduces the old context keys;
  strategic masks and outcomes are not recomputed. No strategic,
  empirical, or competitive-survival result from this run.

## CP117: matched public-signal design (9 December 2026)

- [Protocol](delivery-finance-public-signal.md) and [machine lock](delivery-finance-public-signal.json)
  freeze identical tapes, exact constant-signal controls and the
  distinction between joint-state and marginal parity. Independent
  review replays the four named hands and verifies parent archive
  pins, information paths, axes, and conditional arithmetic.
- Existing Python suite, twelve CLI commands, core Lean and all
  registered Python/Lean archive checks are regression gates. This
  increment adds no archive, augmented game run, new Lean theorem,
  or measured information effect.

## CP116: exact disclosure strategy (9 December 2026)

- [Pure filing replay](delivery-finance-disclosure-strategy.md) checks
  1,080 arm rows and all 1,522 coherent within-pair outcome vectors
  without changing the registered physical paths. The independent
  checker matches both exact binary masks and the outcome digest.
- Six focused Python tests and seven exact local Lean declarations.
  Conditional cash parity is kept separate from ex ante parity;
  no claim of mixed equilibrium, actual selection or causal effects.

## CP115: matched disclosure ledger (9 December 2026)

- [Literal replay](delivery-finance-disclosure-ledger.md) retains
  2,880 exact work-path records from 1,152 held contexts. It checks
  loss of paid filing fees, rejection without reaward, both
  recipient accounts and all matched early/late and role mirrors.
- Seven focused Python checks, a separate exact posting oracle, and
  eight standalone Lean declarations. The project still makes no
  strategic filing, selection, parity or actual uptake claim from
  this replay.

## CP114: timing of finance disclosure design (9 December 2026)

- [Protocol](delivery-finance-disclosure-protocol.md) and [machine lock](delivery-finance-disclosure-protocol.json)
  specify 360 common matched settings, the separate filing wallet,
  and a fixed awards/credit/work timeline. Four hand controls check
  filing direction, losing application cost and the zero-fee tie.
- Design only: no new model code, exhaustive solve, theorem, or
  empirical result. Existing full Python and Lean regression gates
  still apply to this change.

## CP113: exact voluntary-credit support (9 December 2026)

- [Finite solve](optional-delivery-advance-support.md) reproduces all
  103,680 automatic intervals, 80 zero-fee mask pairs and their 48/48
  failure split. The optional game keeps 414,720 logical pair records
  and all cap-zero lifts. A separate exact upper-envelope oracle matches
  both decoded streams and every cap-one weak best-reply interval.
- Six focused Python tests and 25,680 literal endpoint/open-cell checks
  cover boundary ties, both roles and the frozen named/nonprobe pairs.
  Eight Lean lemmas audit local arithmetic, not the full game.
  The registered archive reruns both independent and production receipts.

## CP112: voluntary delivery credit ledger (9 December 2026)

- [Literal replay](optional-delivery-advance-ledger.md) reconstructs the
  CP107 rich basis and CP109 ownership and priced controls exactly, checks
  414,720 canonical physical projections, and retains 51,840 weighted
  records. The independent oracle replays 10,752 named and 12,288 nonprobe
  priced paths, and checks all role and cap-zero lifts in the compact basis.
- Seven focused Python checks and ten standalone Lean declarations cover
  the frozen clauses and invoice arithmetic. Registered archive checks
  reproduce exact byte receipts. This increment does not solve strategic
  support, actual adoption, policy effects or an observed price.

## CP111: voluntary delivery credit design (9 December 2026)

- The [design](optional-delivery-advance-protocol.md) and [lock](optional-delivery-advance-protocol.json)
  freeze the role-symmetric ex ante allow/refuse flag, exact automatic
  control, unchanged work fallback, role-local credit and phase ordering.
- Design checks cover upstream ZIP/member pins, physical and strategic
  dimensions, recipient-moment and interval encoding size, and exact
  tie lifts. The existing Python, CLI, Lean and archive replays remain
  required regression gates. This design adds no execution, new Lean
  declaration, optional equilibrium result, or observed price.

## CP110: exact priced pure-support intervals (9 December 2026)

- [Interval solve](priced-delivery-advance-support.md): exact 80 rows,
  103,680 interval records, 7,257,600 deviation inequalities and a
  separate upper-envelope oracle. Preserves inactive credit, all
  role mirrors, literal fee-zero CP107 masks, and all endpoint ties.
- Six focused Python tests and 17 audited standalone Lean statements.
  The independent checker reproduces each compact record exactly and
  executes 3,564 hand/adverse endpoint and adjacent-cell checks.
  Results are conditional on fixed automatic, fully collectible credit.

## CP109: priced delivery ledger (9 December 2026)

- [Ledger and controls](priced-delivery-advance-ledger.md), with exactly
  one CP107 physical traversal per replay, the complete CP106 subset,
  a role-indexed 82,944-byte basis, bounded positive-fee literal audit,
  and non-importing independent oracle. It checks 2,688 named and
  1,536 nonprobe paths and 528 weighted denominator/receipt groups.
- Seven focused Python checks, including invalid-batch atomicity, and
  16 standalone Lean statements. The registry checks archive pins,
  nonshadowed upstream dependencies, exact replay receipts, and axioms.
  These checks do not establish priced strategic support, actual
  lending behavior or empirical calibration.

## CP108: priced delivery-advance design (9 December 2026)

- [The protocol](priced-delivery-advance-protocol.md) and [lock](priced-delivery-advance-protocol.json)
  freeze a rational fee per actual one-unit draw, the pre-work
  collateral and due-batch checks, a matched no-advance comparator,
  recipient-indexed exposure, and the later exact strategy intervals.
- This is a design change only. It adds no executable ledger,
  priced strategic outcomes, Lean results or empirical fee.
  Independent review checks the held examples, applicability guards
  and exact byte pins. The existing Python, CLI, Lean and archive
  suites are unchanged regression gates.

## CP107: matched delivery-advance game (9 December 2026)

- [The game](delivery-bridge-strategy.md) checks 80 rows on the same
  36 plans with both caps, all four buyer rules and both record
  cells. It regenerates and checks the packed basis and all masks,
  matches the complete CP106 probe subset and the 40 CP104 no-advance
  strategy rows, and retains adverse and material controls.
- Six focused Python tests and seven Lean statements are registered
  in the exact archive. Independent arithmetic checks 2,816 bounded
  literal projections and all 80 strategic rows. Weak best replies,
  same-pair cash comparisons and positive recurrence are held separate
  from empirical outcomes and from equilibrium selection.
- Replay the full core and archive gates as shown below. Hosted
  outcomes are listed by exact commit in GitHub Actions.

## CP106: delivery-only working-capital ledger (9 December 2026)

- [The archive](../studies/README.md#cp106-delivery-advance-ledger)
  reproduces 224 shared literal keys, 1,792 cap/rule projections,
  896 cap pairs, 112 role mirrors, and 112 bridge-off weighted
  projections against CP104. The independent literal implementation
  matches the staged transaction ledger's outcomes, with full event
  digest and the same phase 0–3 projection as the predecessor.
- Eleven prespecified hand checks, seven Python tests, and eight
  compiled Lean arithmetic claims cover the distinct cash, buyer
  debit, lender repayment, and cost events. Buyer net can worsen
  when newly financed work is only base. No strategic solution,
  empirical adoption result, or competitive-survival claim.

## CP105: delivery-only working-capital design (9 December 2026)

- The [prospective protocol](delivery-bridge-protocol.md) and
  [exact lock](delivery-bridge-protocol.json) pin the same starting
  cash, recipes, buyer funds and clocks for bridge cap zero and one.
  Arithmetic fixtures are fixed in advance, not outputs of a new ledger.
- The [independent design review](delivery-bridge-review.md) checks
  the two slot boundaries, borrower/role symmetry, the no-bridge
  projections, and the difference between vendor completion and
  buyer net. The [next prompt](../prompts/105-next-research-step.md)
  specifies the core/archive regressions and subsequent literal gate.
  This increment adds no Python model, Lean theorem, game result,
  or observation about credit or competitive survival.

## CP104: matched liquidity and report accuracy execution (9 December 2026)

- The [registered archive](../studies/README.md#cp104-matched-liquidity-and-record)
  contains 7,200 basis records, of which 43/63 match CP102 and 47/59
  required one bounded traversal of 28,800 base keys with 5,760
  continuations. All records retain prior six-moment and paid-slope
  projections, cash-invariant pre-work gate controls on held paths,
  and explicit enabled/disabled distinctions.
- The independent oracle replays 544 registered tape keys, 2,176
  projections, 272 role mirrors, 224 matched cash/gate checks, 68 basis
  records and the 24 archived CP100 controls. Independent strategy
  and report code verifies all 120 weak-support/qualification
  rows, 120 membership contrasts and 192 anchors, with no second
  physical sweep. Six focused Python tests and six scoped Lean
  assertions; no general Python correctness or market claim.
- Cash 5 with accurate reports is the only qualifying common-menu
  cell, and only under disabled or rising. Same-price fixed and
  falling never qualify in this block. Expanded menus at cash 5
  do not change these support and qualifier masks.

## CP103: matched liquidity and report accuracy design (9 December 2026)

- The [prospective protocol](matched-liquidity-record-protocol.md),
  [machine lock](matched-liquidity-record-protocol.json) and
  [independent review](matched-liquidity-record-review.md) verify
  the stated cell IDs, feasible common menu, budget, tape and role
  symmetry, exact antecedent bytes and hand thresholds before any
  new strategy calculation.
- The core and archive Python/Lean commands in
  [Prompt 103](../prompts/103-next-research-step.md) check the existing
  program and published archive replays. They provide no execution
  of the future four-cell comparison. No new model result, new
  theorem, estimate of buyer behavior or empirical evidence.

## CP102: exact capability-stratified strategy test (9 December 2026)

- The [registered archive](../studies/README.md#cp102-capability-strata)
  stores a single main physical pass: 119,808 legacy keys and 18,432
  eligible equal-price extensions, 14,976 compact records, exact CP095
  six-moment and CP098 overall-slope controls. An independent physical
  checker verifies 1,284 distinct base keys, 3,852 literal prices,
  160 complete paired records, 24 archived controls and structural
  partitions of all records. It did not repeat the whole physical pass.
- Distinct strategic replay verifies every ceiling, support and
  qualification mask for 1,020 profiles, including role mirrors,
  empty support checks, price-specific physical aliases, and legacy
  fixed/disabled controls. Seven focused Python checks and eight
  scoped Lean axiom audits; replay uses the packed basis and exact
  earlier archive dependencies, not a second production sweep.
- No core qualifier; the rising rule at price 4 recovers the disabled
  qualifier masks in the two continuity settings. Not empirical,
  buyer welfare, full equilibrium refinement in Lean, or an isolated
  liquidity effect. [Prompt 102](../prompts/102-next-research-step.md)
  next locks the matched liquidity/record comparison before solving.

## CP101: prospective capability-stratified strategy test (8 December 2026)

- The [registered design](buyer-strategy-execution.md), [machine
  freeze](buyer-strategy-execution.json) and [independent review](buyer-strategy-execution-review.md)
  lock exact fixed-path decomposition, separate eligible and paid
  masses, role mirrors, all-tie pure support, and deterministic
  verification limits. Static checks use the existing CP100
  trace as a worked example, not a new ledger or strategy replay.
- Ordinary Python/CLI, Lean 4.19.0, and 86 archive checks are
  **historical** regressions. No new payoff, equilibrium result,
  theorem, empirical data or buyer calibration. [Prompt 101](../prompts/101-next-research-step.md)
  is the bounded execution task after exact hosted verification.

## CP100: literal buyer participation ledger (8 December 2026)

- The pinned [archive](../studies/README.md#cp100-buyer-participation)
  compares both implementations byte for byte on all 12 original
  paths and 12 mirrors, including 226 events and eight second
  clearances. The old fixed or disabled projection matches on the
  same inputs. Seven focused Python tests include 12 malformed-input
  guards, exact ties, the pre-renewal gate, and private-mode isolation.
- Eight Lean 4.19.0 declarations audit the stipulated score, role
  relabeling, liability and reserve arithmetic. No buyer or vendor
  best response, Python refinement proof, new payoff matrix, or
  empirical result. Older core and archive tests remain regressions.

## CP099: prospective buyer participation protocol (8 December 2026)

- Static checks verified [the protocol freeze](buyer-participation-protocol.json),
  both upstream archive digests and eight member pins, the held menus,
  physical IDs and future workload caps, all twelve hand input rows
  and mirror mappings, exact scoring/tie and account arithmetic.
  Independent [prospective review](buyer-participation-review.md) checked
  the hand cases and corrected the fixed-plan projection wording.
- The existing core Python/CLI, Lean 4.19.0 and 85 registered archive
  checks are historical regressions, not CP099 execution. No new
  buyer ledger, payoff, equilibrium, Lean declaration or empirical
  result was generated. See the [design](buyer-participation-protocol.md)
  and exact commit Actions. [Prompt 099](../prompts/099-next-research-step.md)
  permits only a bounded literal ledger next.

## CP098: exact separately priced renewal strategy (8 December 2026)

- The [registered archive](../studies/README.md#cp098-affine-price) uses 921,600 shared local paths and equal-price extensions. It checks full first-order projections in both arms and both full sets of six CP095 weighted moments. No fivefold physical expansion is run; only the role-specific paid second-order weights are retained.
- A bounded exact certificate and distinct strategic checker verify all 960 price/profile/cell rows, role mirrors, ceilings, support and qualification membership, and both comparison transitions. Independent chronology checks 3,072 spot base tapes at all five prices plus 18 new-qualifier selectors with 40 additional unique base tapes. Five focused Python tests and eight Lean declarations check exact scoped properties. See exact commit Actions for hosted verification.
- Results condition on posted price, exogenously available work, and pure sealed plans. No empirical measurement, buyer adoption, long-run competitive selection, or Lean refinement claim.

## CP097: literal separately priced renewal ledger (8 December 2026)

- The [registered archive](../studies/README.md#cp097-second-price-ledger) replays nine predeclared hand groups (18 paths and ten second clearances), 20 exact CP094 comparator traces, six invalid prices, and three scalar rankings. An independent literal oracle matches full events and state. Six focused Python tests check failure, loss, batch, mirrors and ties; seven Lean 4.19.0 declarations check scoped algebra and accounting.
- Full local core Python, CLI, Lean and archive regressions are required before publication; per-commit hosted checks verify the archive. No new strategic payoff, empirical result, or Lean refinement proof of Python was produced.

## CP096: prospective second-order pricing protocol (8 December 2026)

- The [registered protocol](second-renewal-price-protocol.md), [machine-readable freeze](second-renewal-price-protocol.json), [hand cases](second-renewal-price-fixtures.json), and [independent review](second-renewal-price-review.md) bind the exact CP095 archive and keep the held menu and first-order rule. Static checks verify hash pins, the loss and exact tie examples, availability/estimate separation and execution budgets.
- The previous exact Python/Lean and archive gates are regressions only. No new ledger execution, payoff matrix, strategic solve, Lean declaration or empirical observation was produced. CP095 remains the latest solved comparison.

## CP095: strategic comparison of one and two renewal orders (8 December 2026)

- The [registered archive](../studies/README.md#cp095-slot-comparison) checks all 921,600 shared paths and treatment extensions on the frozen CP093 grid, checking both full first-order projections on every path and all six CP092 one-slot moments at each held-menu pair. The full physical matrix was generated locally; the bounded certificate does not rerun it.
- A separate solver checks both matrices, 384 strategic cells, every original-ID support and qualification bit, and frozen-rival ceilings; an independent chronology matched 3,072 predeclared tapes (6,144 arm ledgers), including investment-on cases. No new treatment qualifying pair required extra replay. Five focused Python tests and seven standalone Lean 4.19.0 declarations check exact but scoped rules. See per-commit hosted checks for their outcome.
- This is a fixed finite game, not empirical evidence, buyer welfare, or a full Lean proof of the game solver.

## CP094: literal second-order ledger (8 December 2026)

- The [registered archive](../studies/README.md#cp094-second-renewal-ledger) reproduces the exact CP093 hand cases: 10 fixture pairs, 20 arm ledgers, 201 events and five second clearances. A separate literal chronology matches the complete report. Six focused tests check projection, restricted money, distinct outcomes, refusal, reporting, and mirrors. Six Lean 4.19.0 declarations verify scoped assignment and accounting properties, not code refinement.
- This is a ledger-only increment. No new payoff matrix, strategic solve, measure of prevalence or market evidence was produced. CP093 remains design-only.

## CP093: prospective second separately funded renewal (8 December 2026)

- The [registered protocol](second-renewal-protocol.md), [config](second-renewal-protocol.json), [hand fixtures](second-renewal-fixtures.json), and [independent review](second-renewal-review.md) bind the exact CP092 baseline, a same-reserve single-order control, exact second-order rules, and bounded verification.
- Static checks audit prior byte pins, hand expectations and account identities, the tightly scoped held menus, alias and byte budgets, and links. Existing Python/Lean and CP092 certificate checks are regressions only. No fixture execution for the new ledger, physical sweep, new payoff, theorem, or empirical observation was generated.

## CP092: registered higher pilot-cost comparison (8 December 2026)

- The [registered archive](../studies/README.md#cp092-renewal-cost) uses pinned CP090 data and one complete physical pass over each affordable high-cost recipe pair and eight exact tapes. Exact local replay duplicated all four physical outputs (460,800 new base paths and 32 focal-only paths per replay). No low-cost sweep was run.
- A separate solver checks both matrices, 384 logical profile rows and alias logic, all 144 fresh supports and 96 qualifying bit rows. The independent chronology replays 1,536 registered spot paths, 32 first-qualifier paths, and 96 new anchor paths. Local and hosted bounded recertificate paths run six focused tests; five Lean 4.19.0 declarations check scoped algebra, not a refinement proof of the enumeration. Hosted checks do not repeat the full physical pass.
- The result is a fixed finite game, not empirical evidence. CP091 remains design-only.

## CP091: prospective pilot add-on cost sensitivity (8 December 2026)

- The [registered protocol](renewal-cost-protocol.md), [config](renewal-cost-protocol.json), and [independent review](renewal-cost-review.md) bind the exact CP090 baseline, static opening masks, matched-arm and alias rules, and computation and independent replay budgets.
- Static checks audit plan IDs, opening costs at both balances, alias and bit counts, compatible focal-anchor recipes, predecessor hashes, and relative links. Core Python and Lean are regression checks. No new payoff, strategic comparison, Lean declaration or empirical observation was generated.

## CP090: first strategic renewal comparison (8 December 2026)

- The [registered archive](../studies/README.md#cp090-strategic-renewal) covers all 48-by-48 opening recipes and eight exact tapes in each of 32 physical settings. One complete local replay reproduced all four physical files byte-for-byte; the solver and an independent checker reproduced 96 pure support cells, including three empty cells, and all qualification bits. The independent chronology replayed 1,536 registered spot paths and 96 declared anchor paths. No qualifying pairs existed to replay.
- Hosted checks reproduce the bounded certificate, six tests, readout, and spot/anchor replays rather than rerunning the 589,824-path physical sweep. Five Lean 4.19.0 declarations check scoped algebra and accounting of chance mass, not solver refinement, empirical evidence, or competitive survival.

## CP089: Prospective strategic renewal evaluation (8 December 2026)

- The [registered protocol](renewal-evaluation-protocol.md), [machine-readable design](renewal-evaluation-protocol.json) and [independent review](renewal-evaluation-review.md) freeze the scope before any strategic result. The input archive, design, ledger and fixture hashes are bound explicitly.
- Static checks cover registered dimensions, exact chance weights, resource limits and relative links. The existing software and archive checks are regression checks. No payoff matrix, pure support, new proof or empirical observation was produced.

## CP088: Forward renewal ledger (8 December 2026)

- The [registered archive](../studies/README.md#cp088-renewal-ledger) replays 14 locked fixtures, 86 watched endpoints and 121 events. A separate literal chronology matches the complete report. Six focused tests check identical bytes, invoice guards, account transfers, position swaps, and the public award rule. Five Lean 4.19.0 declarations check scoped accounting and symmetry, not full Python refinement.
- This is a ledger-only implementation. No payoff matrix, best-response calculation, strategic grid, estimate or real-world effect was produced. CP087 has no ZIP because it was a design-only increment.

## CP087: Prospective dynamic renewal protocol (8 December 2026)

- The [design](dynamic-renewal-design.md) and [adversarial review](dynamic-renewal-review.md) specify matched timing and information controls, a common policy menu, explicit falsifiers and a ledger-first implementation gate. This is a documentation-only increment.
- Archive versions, Python and Lean sources, fixtures and workflows remain unchanged from CP086. No dynamic code, game matrix, proof or empirical observation was produced. Link and protocol checks apply to the design; the existing software checks are regression checks, not verification of the proposed dynamic model.

## CP086: Second-check information (8 December 2026)

- The [registered archive](../studies/README.md#cp086-gate-information) replays four hard floors and two easier optima, the gate constraints, 1,354 exact multipliers, 90 check/excess pairs, predecessor certificates, and five Lean 4.19.0 declarations.
- Hosted validation checks exact recorded certificates; local validation separately re-runs the optimizer and checks byte-identical results. No modeled adoption, new observed data, or end-to-end equivalence to Lean.

## CP085: Easier-slice minimax regret (8 December 2026)

- The [registered archive](../studies/README.md#cp085-easier-regret) independently certifies two worst-loss floors and an attained common-policy minimax regret of zero. It checks safe epigraph shifts, both ordered dual objectives, matched counts, and five axiom-audited Lean 4.19.0 declarations.
- Hosted validation checks certificates and exact recorded results; the full local gate also reruns the CP084 and CP085 optimizers.

## CP084: Quartet check intensity (8 December 2026)

- The [registered archive](../studies/README.md#cp084-quartet-intensity) contains four independent count maxima and a joint sum maximum under the same hard-only domain. It includes a separately replayed predecessor pin, five exact policy certificates and five axiom-audited Lean 4.19.0 declarations.
- Hosted validation checks certificates and exact recorded results; the full local gate also reruns the CP083 and CP084 optimizers.

## CP083: Hard-only check-count projections (8 December 2026)

- The [registered archive](../studies/README.md#cp083-hard-projections) verifies eleven composition maxima at physical peak two. It includes their matching certified peak-face controls, exact ordered duals, and four axiom-audited Lean 4.19.0 declarations.
- Hosted validation checks certificates and recorded results, not optimizer re-execution. Local validation includes byte-identical optimizer replay for this study and CP082.

## CP082: Hard-target exposure and the peak-limited face (8 December 2026)

- The [registered archive](../studies/README.md#cp082-forced-quartet) separates hard-only count minima from peak-face count maxima. It preserves exact policies, ordered literal dual checks and five axiom-audited Lean 4.19.0 declarations.
- Exact arithmetic verifies strict overage or a certified ceiling separately for each tested composition. Hosted checks replay certificates; the full local gate reruns the optimizer and predecessor.

## CP081: Exact focal count at the hard benchmark (8 December 2026)

- The [registered archive](../studies/README.md#cp081-focal-threshold) preserves three exact policies, five Python tests and five axiom-audited Lean 4.19.0 declarations.
- Independent replay checks 1,000 dual multipliers, 45 count/excess pairs and four predecessor controls. Both domains require the same 29/26 minimum at hard loss 499/520. Optimizer reruns are separate from hosted certificate replay.

## CP080: Focal check caps and hard loss (8 December 2026)

- The [registered archive](../studies/README.md#cp080-focal-hard-loss) contains six exact solves, five Python tests and five axiom-audited Lean 4.19.0 declarations.
- Rebuilds the ordered matrix independently and checks 2,022 dual multipliers. Both domains require positive hard-loss concessions at LO and midpoint, but not at 29/26. Local optimizer reruns are separate from hosted certificate replay.

## CP079: Constraint ablations for forced exposure (8 December 2026)

- The [registered archive](../studies/README.md#cp079-constraint-attribution) preserves 24 exact solves and five audited Lean 4.19.0 declarations.
- Rebuilds the ordered matrix independently for six sets of constraints, checks both exact duals and the predecessor controls, and discloses non-target overage in selected witnesses. Local optimizer replay is separate from hosted certificate replay.

## CP078: Forced overage identities (8 December 2026)

- The [registered archive](../studies/README.md#cp078-exposure-identities) preserves 32 exact solves and four audited Lean 4.19.0 declarations.
- Rebuilds the ordered matrix independently for the minimum-total and relaxed-total cases, checks exact duals and incidence, and audits the literal predecessor chain. Local solver replay is separate from hosted certificate replay.

## CP077: Minimum positive-part excess (8 December 2026)

- The [registered archive](../studies/README.md#cp077-sum-excess) preserves four matched policies, four Python regressions and five audited Lean 4.19.0 declarations.
- Rebuilds the ordered LP independently and verifies both exact duals, predecessor feasibility and the per-world excess vectors. The optimizer was replayed locally; hosted checks replay the certificates.

## CP076: Pooled count guards at fixed loss targets (8 December 2026)

- The [registered archive](../studies/README.md#cp076-pooled-guards) contains nine exact policies, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay recalculates both exact receipts, validates paired counts and certificates, and reproduces three exact CP075 maximum-guard controls. Pooled means and strict exposure remain separately reported.

## CP075: Exact affine hard-loss frontier (8 December 2026)

- The [registered archive](../studies/README.md#cp075-affine-frontier) verifies exact LP witnesses, affine supporting lines and interpolated feasible policies, five Python regressions and five audited Lean declarations.
- Hosted replay recalculates both exact receipts, validates each closed interval, and distinguishes any unresolved gaps. The frontier covers only the fixed count interval and policy class.

## CP074: Check-count premium for preserving harder performance (8 December 2026)

- The [registered archive](../studies/README.md#cp074-hard-count-cost) contains six exact policies, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay recalculates both exact receipts, validates primal/dual rows and gate copying, and confirms three original CP069 caps and objectives. It separates zero premiums from failures of individual prior witnesses.

## CP073: Sharp joint-attainment count thresholds (8 December 2026)

- The [registered archive](../studies/README.md#cp073-check-threshold) contains four exact cutoffs, four matched hard optima, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay recalculates both exact receipts, validates the primal/dual rows and gate embedding, and confirms consistency with the earlier sixteen guard arms. Hard optima are compared after both classes attain the same easier limits at the common cutoff.

## CP072: Count-cap sensitivity at fixed easier targets (8 December 2026)

- The [registered archive](../studies/README.md#cp072-guard-sensitivity) contains 16 exact policies, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay recalculates both exact receipts, validates the primal/dual rows and gate embedding, and confirms exact predecessor controls. It distinguishes maximum joint easier-target attainment from the hard objective conditional on full attainment.

## CP071: Reoptimization under a matched count guard (7 December 2026)

- The [registered archive](../studies/README.md#cp071-reoptimized-fee) contains eight optimized policies, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay recalculates both exact receipts and independently reconstructs certificate validity and matched gate replication. This compares reoptimization under shared caps, not real price responses. The earlier frozen witnesses and earlier checks are retained.

## CP070: Exact thresholds when policies are repriced unchanged (7 December 2026)

- The [registered archive](../studies/README.md#cp070-frozen-fee) contains 540 lines for nine frozen policies, 27 envelopes, 18 comparisons, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay recalculates both exact receipts, reconstructs the report and verifies its sign changes against an independent literal arrangement. There is no reoptimization or empirical inference.

## CP069: Minimum check counts at fixed loss caps (7 December 2026)

- The [registered archive](../studies/README.md#cp069-count-frontier) contains nine optimized policies, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay independently reconstructs certificate validity and same-world check quantities and compares both exact receipts without rerunning the LP optimizer. Own-cap comparisons and controls that hold all loss caps equal are reported separately.

## CP068: Identical permitted target relaxation (7 December 2026)

- The [registered archive](../studies/README.md#cp068-equal-allowance) contains 18 optimized policies, five Python regressions and five audited Lean 4.19.0 declarations.
- Hosted replay independently reconstructs certificate validity and paired check quantities and compares the published summary and literal receipt. It does not rerun the LP optimizer. Cutoffs and information are identical within every pair.

## CP067: Equal validation targets (7 December 2026)

- The [registered archive](../studies/README.md#cp067-equal-targets) contains five Python regressions, ten exact optimized policies and six audited Lean 4.19.0 declarations. The new hosted replay reconstructs the summary, all 3,370 dual multipliers, and 300 matched world losses when embedding the common policies into the adaptive class.
- All five equal-target pairs strictly favor adaptive checks on minimum relaxation. Their primary optima differ, so the secondary hard-slice objectives do not provide a same-relaxation ranking.

## CP066: Joint disclosed ideals (7 December 2026)

- The [registered archive](../studies/README.md#cp066-joint-ideals) contains five Python regressions, six optimized policies, and seven audited Lean 4.19.0 declarations. The local gate re-optimizes CP066 and CP065; new hosted replay rebuilds the summary and independently checks 1,878 exact dual multipliers, eight direct benchmark certificates, and the pinned CP065 face comparison.
- A single disclosed ideal can be attained by allowing the hardest modeled total to do worse. The two ideals cannot be reached together in either policy class. The classes have different targets, so the two own-target gaps are not a fair ranking.

## CP065: Exact minimax tie-breaking (7 December 2026)

- The original CP065 hosted Python job reached its 10-minute limit during CP063 re-optimization, after CP062 passed; the hosted Lean job passed. The Python job now allows up to 15 minutes on the same standard runner. All commands, pins, proofs, archive checks and action permissions are unchanged.
- The [registered archive](../studies/README.md#cp065-minimax-face) contains six Python regressions, ten exact optimized policies and five audited Lean 4.19.0 declarations. Local checks rerun CP064 and solve the new lexicographic and reduced-support programs; hosted checks replay the summary and independently verify 3,016 exact multipliers against literal rows.
- Optimal tie-breaking narrows but does not erase the worse performance on the two easier totals. That result holds on the modeled minimax face and tested fees, not for unobserved data or arbitrary validation systems.

## CP064: Unknown validation total (7 December 2026)

- The [registered archive](../studies/README.md#cp064-unknown-total) includes seven Python regressions and full exact local re-optimization. Hosted replay deterministically reconstructs the summary and independently verifies every archived primal/dual certificate against literal draws, without re-running all 56 simplex optimizations. Eight Lean 4.19.0 declarations compiled and were audited.
- CP063's known-total control is bytewise reproduced at the seven shared fee points. A hidden total is fixed before sampling. The comparison does not imply a continuous fee frontier, empirical error rates or participation.

## CP063: Optional-first validation (7 December 2026)

- The [registered archive](../studies/README.md#cp063-optional-validation) includes seven Python regressions, bytewise report replay, and independent verification of 40 policy/fee rows and 4,680 exact dual multipliers. Twelve Lean 4.19.0 declarations compiled and were audited.
- Both policies can skip the initial check. Exact fee endpoints plus a symmetry and concavity argument delimit the continuous comparison; the Lean algebra is not a verifier for the entire model or evidence of real prices or behavior.

## CP062: Adaptive validation purchase (7 December 2026)

- The [registered archive](../studies/README.md#cp062-adaptive-validation) includes seven Python regressions, bytewise report replay, and independent verification of 18 policy/fee rows, three fixed controls and 2,118 exact dual multipliers. Twelve Lean 4.19.0 declarations compiled and were audited.
- Fee and regret are averaged in the same fixed world. The forced-first adaptive benchmark and optional zero-check budget lottery are deliberately distinguished. No empirical fees, actions or survival follow.

## CP061: Validation budget (7 December 2026)

- The [registered archive](../studies/README.md#cp061-validation-budget) includes seven Python regressions, bytewise report replay, and independent verification of 18 designs, five known-law controls, eight fee probes and 772 exact dual multipliers. Four Lean 4.19.0 declarations compiled and were audited.
- The held-fixed cohort, tagged/pooled observations and fees are synthetic. Lean checks the scaled algebra, not the solver or field validation. Fee-adjusted decisions do not change funding.

## CP060: Two-case directional validation (7 December 2026)

- The [registered archive](../studies/README.md#cp060-validation-sample) includes seven Python tests, bytewise report replay, and independent verification of eight design/gate cases, 22 conditional policies, 32 fee comparisons and 792 exact dual multipliers. Seven Lean 4.19.0 declarations compiled and were audited.
- Direction-resolved and pooled reports use the same draw. Fixed-world averaging is separate from a stronger observation-reactive stress test. Accuracy here is not a sample estimate for a real provider.

## CP059: Pooled accuracy ambiguity (7 December 2026)

- The [registered archive](../studies/README.md#cp059-pooled-ambiguity) includes seven focused Python tests, bytewise report replay, and independent verification of 16 robust intervals, 4 controls, 96 fee comparisons and 497 exact dual multipliers. Seven Lean 4.19.0 declarations compiled and were audited.
- Endpoint interpolation applies to the same fixed policy. Separately informed endpoint minima are a different comparator, not evidence on actual accuracy.

## CP058: Direction-specific clock errors (7 December 2026)

- The [registered archive](../studies/README.md#cp058-directional-errors) includes seven focused Python tests, bytewise report replay, and independent verification of 1,440 event branches, 168 fee comparisons and 263 exact dual multipliers. Eight Lean 4.19.0 declarations compiled and were audited.
- Identical pooled accuracy does not identify a conditional law or its decision value. Open-cash fees are shadow-price scenarios, not observed prices.

## CP057: Noisy clock certificate (7 December 2026)

- The [registered archive](../studies/README.md#cp057-clock-certificate) includes seven focused Python tests, bytewise report replay, and independent verification of 1,056 event branches and 195 exact dual multipliers. Seven Lean 4.19.0 declarations compiled and were audited.
- Identified label accuracy and budget gates are design inputs, not measured provider behavior or evidence of survival.

## CP056: Selected clock timing (7 December 2026)

- The [registered archive](../studies/README.md#cp056-selected-clocks) includes seven focused Python tests, bytewise report replay, and independent event/payoff verification across 120 exact rows and 4,320 arm-world-event tapes. Eight Lean 4.19.0 declarations compiled and were audited.
- Identical aggregate timing can mask different conditional laws. The law and access to its direction are stipulated; neither yields a field estimate.

## CP055: Joint deadline timing (7 December 2026)

- The [registered archive](../studies/README.md#cp055-joint-clocks) includes eight focused Python tests, bytewise report replay, and independent event/payoff verification across 7,224 exact rows and 28,896 timing cells. Eleven Lean 4.19.0 declarations compiled and were audited.
- Fixed latent demand and timing-reactive demand are different worst-case experiments. Neither measures actual clearing or competitive survival.

## CP054: Refund clocks (7 December 2026)

- The [registered archive](../studies/README.md#cp054-refund-clocks) contains seven focused Python tests, bytewise report replay, independent ordered-event verification across 2,592 configurations, and nine Lean 4.19.0 theorem audits.
- The clocks and regret terms are stipulated conditions, not measurements of actual clearing, approval, launch, or competitive survival.

## CP053: Audit regret (7 December 2026)

- The [registered archive](../studies/README.md#cp053-audit-regret) contains six focused Python checks, exact result replay, an independent labeled completion and loss-line check across 8,910 configurations, and nine Lean 4.19.0 theorem audits.
- Conditional decisions, audit charges, liquidity, and worst-case regret are model quantities, not observed competitive performance.

## CP052: Selective review (7 December 2026)

- The [registered archive](../studies/README.md#cp052-selective-review) contains seven focused Python checks, byte-identical result replay, an independent labeled completion check over 495 observation settings and 1,550 audit partitions, and ten Lean 4.19.0 theorem audits.
- The finite support is sharp under a fixed offer and stable potential review outcomes. These checks do not estimate approval, participation, or long-run competitive selection.

## CP051: Review denial (7 December 2026)

- The [registered archive](../studies/README.md#cp051-review-denial) contains eight passing focused Python checks, exact output replay, an independent reconstruction of 2,592 cash paths, and eleven compiled Lean 4.19.0 theorem audits.
- The model distinguishes review paid, approval recorded, and second sale. Neither replay nor compilation identifies a real approval rate, validates a provider, or proves market survival.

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

## CP125 funded-entry analytical stop

[CP125](funded-entry-displacement-bound.md) adds an inspectable
conditional proof and worked accounting, not an executable economic
model. No new Python program, solver, ZIP, Lean declaration or empirical
data are added. Check the buyer/household/seller ledger, whether the
`8r` upper bound requires zero future capacity when not installed,
and whether the per-history conditional hazard is `1/32`, independently.
For this documentation-only candidate test changed links and the
arithmetic directly. The unchanged historical Python, CLI and Lean
gates remain required for the exact published revision.

## CP126 continuing-tender registration

[CP126](continuing-tender-design.md) freezes a prospective common
ledger, exact parameters, hand examples and an analytical IID
no-demand bound. The registered positive calendar removes a sufficient
condition for extinction and does not demonstrate equilibrium survival.
Check the JSON, relative links, intended event ordering, exact hand
cash/escrow and conditional probabilities independently. There is no
new code, simulated game, archive, theorem or field inference.
Existing core, CLI, Lean and archive checks remain unchanged.

## CP127 literal continuing-tender ledger

[CP127](continuing-tender-ledger.md) and its
[archive](../studies/archives/competition-purpose-cp127-continuing-tender-ledger.zip)
include 18 frozen fixtures, 58 dated rows and 440 debit-credit postings
(including opening seeds). Seven focused Python checks include exact
reproduction, transfer mutation rejection, label symmetry, dry-date
default and failed-award/fee boundaries. The non-importing oracle
checks every output field and posting, balances, identity, capacity
and seed/receipt recency. Five standalone Lean 4.19.0 declarations
have audited dependencies and cover a receipt-free bound and local
arithmetic only. No strategic search, empirical replay or new core
proofs. Reproduce via `python studies/verify.py python` and
`python studies/verify.py lean`; historical and core gates are unchanged.

## CP128 regular-calendar cash margin

[CP128](continuing-tender-cycle-margin.md) and its
[archive](../studies/archives/competition-purpose-cp128-cycle-margin.zip)
check all eight completed-sale masks against eight purchase masks, keeping
24 infeasible kit schedules and all minimizing masks. Six focused
tests and a no-import oracle reproduce the exact mask tables and seven
held paths (ten complete blocks, 41 rows). Seven standalone Lean 4.19.0
declarations audit the conditional cash bound and telescope with no
strategic assumption. Reproduce via `python studies/verify.py python`
and `python studies/verify.py lean`. The archive verifier also checks the
frozen registration, parent CP127 archive pin and both exact readouts.
No core model or empirical data changed; no equilibrium search ran.

## CP129 finite rival-floor screen

[CP129](continuing-tender-floor-screen.md) and its
[archive](../studies/archives/competition-purpose-cp129-floor-screen.zip)
retain all 16 arms and two no-order controls, with 190 opening plans,
174 legal openings, 202 opening tickets, 314 execution/nonexecution
branches, 600 low-date choices and 1,602 terminal ticket rows.
Six focused Python checks and an independent checker verify the exact
finite recourse; eight Lean 4.19.0 declarations audit the held
cash/capacity arithmetic and the strict/equal floor threshold.
The archive replays the CP127 physical ledger at its original source
pin under the CP126 registration. Both prior archives and the new
report, oracle, and proof results are pinned. Run
`python studies/verify.py python` and `python studies/verify.py lean`.
No new core model, strategic rival solve, infinite-horizon coverage,
live data, or empirical inference.

## CP130 terminal two-bidder pure supports

[CP130](continuing-tender-terminal-support.md) and its
[archive](../studies/archives/competition-purpose-cp130-terminal-support.zip)
retain all 16 willing arms and four terminal no-order controls,
2,136 attempted pairs, 1,448 legal pairs, 1,736 tickets, 3,256 work
dispositions and 56 willing pure openings under each scoring rule.
Seven focused Python checks and an independent checker verify
the execution choices, exact expected score matrices, all pure
mutual best responses and the cash-versus-payout distinctions.
Eight standalone Lean 4.19.0 declarations audit selected cash,
capacity and continuation-score arithmetic. The replay verifies
CP127/129 archive pins, exact CP127 ledger source, and CP126 inputs.
Reproduce with `python studies/verify.py python` and
`python studies/verify.py lean`. The core implementation, empirical
inputs, and complete continuing-game coverage are unchanged.

## CP131: matched later tender liquidity

The [held continuation](continuing-tender-matched-liquidity.md) and
[archive](../studies/archives/competition-purpose-cp131-matched-liquidity.zip)
lock the exact CP127 ledger and CP130 H1 report. They retain 512
floor and 64 premium-control paths, all held tapes including singleton
mappings, and both guarded and unfunded-investment probes. Eight focused
Python checks, a separate import-free oracle of all 1,728 reported dated
records, and eight standalone Lean 4.19.0 arithmetic audits check the
registered comparison. `python studies/verify.py python` and
`python studies/verify.py lean` verify the full archive integrity,
byte-exact replay and theorem coverage. No wider strategy or empirical
claim was added.

## CP132: bounded own continuation value

The [own-best-response comparison](continuing-tender-continuation-value.md)
and [archive](../studies/archives/competition-purpose-cp132-continuation-value.zip)
lock the exact CP127 ledger and CP131 H1 starting rows. Seven focused
Python checks, a separate arithmetic oracle of the 48 comparisons and
complete finite menu counts, and eight standalone Lean 4.19.0
arithmetic audits verify the registered score envelopes and cutoffs.
`python studies/verify.py python` and `python studies/verify.py lean`
check the archive and repeat the registered tests. No responding-rival
strategy, recurrent hazard or empirical estimate was supplied.

## CP133: final-tender rival response registration

The [design](continuing-tender-terminal-response-design.md) and
[machine lock](../configs/continuing-tender-terminal-response.json) pin
CP127/130/131/132 before new outcomes. Four focused registration checks
cover exact bytes, structural bounds and inherited menu/scoring semantics.
The mandatory CP130 replay and the new final-tender support are reserved
for the [execution prompt](../prompts/133-next-research-step.md). No new
game search, empirical replay, Lean results or root simulator changes.
The full existing core/CLI and Python/Lean archive gates remain in force.

## CP134: responding terminal rival and value invariance

The [analysis](continuing-tender-terminal-response.md) and
[archive](../studies/archives/competition-purpose-cp134-terminal-response.zip)
retain all 288 literal H3 histories, 40 exact matrix signatures and
16 complete CP130 willingness controls. Eight focused Python checks,
byte-exact literal replay and an independent arithmetic oracle check
the dated source bridge, support, score continuity and H1 outer
intervals. Eight standalone Lean 4.19.0 declarations verify local
arithmetic and monotonicity only. Run `python studies/verify.py python`
and `python studies/verify.py lean`. No new core implementation, data,
endogenous earlier rivalry or recurring survival estimate.

## CP135: held post-tender charge registration

The [design](continuing-tender-post-charge-design.md) and
[machine lock](../configs/continuing-tender-post-charge.json) pin the
CP127 clearing rule, CP128 accounting comparator, CP131 matched history
and CP134 source/report, including the exact worked matrix key. Static
focused checks verify raw pins, prior support coverage/budget, same-ticket
hand example, and frozen charge/expiry and later scoring values. The
registration adds no economic solver, H4 scan, Lean theorem or empirical
result. Existing root core/CLI and Python/Lean archive gates remain in force.

## CP136: fixed-outcome post-tender charge replay

The [result](continuing-tender-post-charge.md) and
[archive](../studies/archives/competition-purpose-cp136-held-post-charge.zip)
preserve the CP135 lock, CP134 report and exact earlier ledger bridge.
Seven focused Python tests and the independent non-importing oracle check
the 4,096 literal projections, split versus unsplit tickets and nine
separate controls. Eight standalone Lean 4.19.0 declarations verify local
threshold/accounting arithmetic. Use `python studies/verify.py python`
and `python studies/verify.py lean` for registry pin, full replay and
axiom audit. No new strategy solve, parameter calibration or empirical
claim; core code remains unchanged.

## CP137: prospective response under the low-date score

The [design](continuing-tender-late-response-design.md) and
[machine lock](../configs/continuing-tender-late-response.json) pin
CP127/130/131/132/134/136 sources and the earlier CP135 raw config.
Focused static registration checks compare those raw pins, prior
topology, exact budgets, unchanged actions and scores, and hand
boundary cases. Exact CP134 and CP136 baseline Python/oracle replays
and Lean 4.19.0 audits are unchanged. No new solver, economic
result, empirical data or Lean declaration is added by registration.
Existing full core/CLI and all archive replay/audit gates apply.
[Execution prompt](../prompts/137-next-research-step.md).

## CP138: exact H3 response after one held low date

The [result](continuing-tender-late-response.md) and
[archive](../studies/archives/competition-purpose-cp138-late-response.zip)
preserve the CP137 lock and all earlier source pins. Seven focused
Python checks, deterministic byte replay of the report and both
binary tables, and an independent arithmetic oracle validate all
4,320 canonical cells and 16,640 literal ranks. CP130, CP134 and
CP136 regress exactly, including CP136's literal posting digest.
Eight standalone Lean 4.19.0 arithmetic declarations are audited.
Run `python studies/verify.py python` and `python studies/verify.py lean`.
The core simulator, earlier strategies and empirical evidence are
unchanged.

## CP139: final-tender owner-cash tiebreak registration

The [design](continuing-tender-owner-cash-design.md) and
[machine lock](../configs/continuing-tender-owner-cash.json) pin
CP127/134/136/138 and the raw CP137 lock. Static focused checks
validate source bytes, complete inherited coverage, exact arithmetic
and archive bounds, and worked ledger boundary examples. Exact
CP138 legacy replay and its standalone Lean audits are unchanged.
There is no new response solve, support count, Lean statement or
empirical result. Existing full core/CLI and archive replay/audit
gates remain in force. [Execution prompt](../prompts/139-next-research-step.md).

## CP140: exact final-tender cash tiebreak

[Result](continuing-tender-owner-cash.md) and
[archive](../studies/archives/competition-purpose-cp140-owner-cash.zip)
preserve CP139's lock. Seven focused Python checks, a source-paired
production replay and a non-importing full arithmetic oracle check
the 42-byte cells, raw ranks, both cash-component digests, exact
joint payoffs and held D ties. Both CP138 placebo outcomes and
all prior control digests are retained. Eight Lean 4.19.0 declarations
check local accounting and ordering only. Reproduce with
`python studies/verify.py python` and `python studies/verify.py lean`.
The core model, feasible physical histories, and empirical evidence
are unchanged. [Next prompt](../prompts/140-next-research-step.md).

## DfE contract payment spot-check source replay

- `python3 studies/dfe-spot-check/verify.py` pins the original workbook,
  rejects changed bytes and reproduces all three rows and exact rate
  reconciliation byte for byte. It runs in the archived Python lane.
- Independent XML transcription checks the source unit and denominators.
  This is public schema evidence, not a new game or Lean theorem. See
  the [source decision](dfe-payment-spot-check.md).

## CP141: observed payment and spendable cash are distinct

[Source decision](progress-finance-observation.md) and
[archive](../studies/archives/competition-purpose-cp141-reported-cash.zip)
separate the indexed DoD review, unavailable original byte pin, and
the separately verified UK reporting comparator. Five focused Python
checks, exact synthetic byte replay, and four standalone Lean 4.19.0
declarations audit only the specified measurement projection. The
archive contains no contractor microdata and no reconstructed DoD
totals. Reproduce with `python studies/verify.py python` and
`python studies/verify.py lean`. No core model, strategic or new
empirical outcome estimate. [Next prompt](../prompts/141-next-research-step.md).

## CP142: exit timing under fixed floor offers (10 December 2026)

The [new archive](../studies/archives/competition-purpose-cp142-floor-exit-timing.zip)
adds a 59th entry to the late shard (113 total, early boundary unchanged).
Five focused Python tests and exact main/independent/CP127 projection
replays check all values, supports, intervals and 2,480 ledger branches.
Seven standalone Lean 4.19.0 declarations compile with warnings as errors
and allowed axioms. The prospective parameters and report are checked
against the repository copies. Full local replay uses both Python shards,
the unchanged core tests and CLI, and all archived Lean. The four hosted
jobs must pass on the pushed SHA; no replay substitutes a historic CI
result or claims an equilibrium. [Exact scope](floor-offer-exit-timing.md)
and [follow-on protocol](../prompts/142-next-research-step.md).

## CP143: one premium quote, same funded entrants (10 December 2026)

The [archive](../studies/archives/competition-purpose-cp143-premium-phase-timing.zip)
is the 60th late-shard entry (114 total). Five focused Python tests and
three byte-exact replays cover 64 root cases, CP142's 32 exact floor
controls, 10,352 CP127 branch projections and the premium cash loop.
Eight audited Lean 4.19.0 declarations check exact ticket/budget
arithmetic. Core checks, early shard, and exact hosted four-job gate
retain the previous policies. None establishes a market equilibrium or
an empirical fit. [Result](premium-phase-exit-timing.md) and
[follow-on](../prompts/143-next-research-step.md).

## CP144: can the losing premium recover? (10 December 2026)

The [archive](../studies/archives/competition-purpose-cp144-h1-offer-screen.zip)
matches the two exact CP143 costly choices from its pinned report.
Five exact focal bounds agree with an independent import-free solver,
and 362 physical dispositions match the separate CP127 book. Six
focused tests check affordability, expiry, failure, the withdrawal
deviation and open-date controls. Seven Lean declarations check
integer cash/capacity and a scaled strict comparison. Neither the
software nor the Lean audit verifies equilibrium or observed outcomes.
The existing complete replay and audit commands cover this archive.
See the [report](h1-premium-offer-screen.md) and
[continuation](../prompts/144-next-research-step.md).

## CP145: coupling and a paid-winner response boundary (10 December 2026)

The [archive](../studies/archives/competition-purpose-cp145-continuation-coupling.zip)
reproduces three finite continuation profiles with an independent
oracle, audits 1,466 same-ticket order checks and 1,046 separate
literal book dispositions, and includes four focused Python tests and
six Lean declarations. The general continuation-coupling argument is
handwritten; the Lean audit covers only its arithmetic ingredients and
specific scaled gaps. See the [result](h1-continuation-coupling.md)
and [next task](../prompts/145-next-research-step.md).

## CP146: one paid receipt funds another floor offer (10 December 2026)

The [archive](../studies/archives/competition-purpose-cp146-incumbent-reentry.zip)
registers 18 exact cases (108 opening score and owner-cash triples).
Six focused Python regressions, byte comparisons against the pinned
CP127 book and independently produced matrix, and seven standalone
Lean arithmetic declarations check the registered domain. The common
no-order negative control preserves all primary ties. These are
conditional deviations against held rivals, not an equilibrium test
or calibration. See the [result](incumbent-reentry-incentive.md) and
[next task](../prompts/146-next-research-step.md).

## CP147: paid incumbent reentry and the opening price reversal (10 December 2026)

The [archive](../studies/archives/competition-purpose-cp147-h3-return-reversal.zip)
reproduces CP145's control and changes one named H2 recipient's H3
response. Six focused Python tests and two byte-exact replays retain
1,890 pinned CP127 book calls and all seven simultaneous focal H3 reply
cases; the otherwise identical H2 refund does not trigger a return.
Six audited Lean 4.19.0 declarations check scoped financing and scaled
score calculations only. See the [result](h3-return-reversal.md) and
[next task](../prompts/147-next-research-step.md).

## CP148: the H2 founder's return incentive (10 December 2026)

The [archive](../studies/archives/competition-purpose-cp148-h3-founder-response.zip)
audits 33 history/reply cells (226 action pairs for each held H1
incumbent declaration). Six focused Python tests and byte-exact
main/independent replays retain 856 literal ticket dispositions, 160
refunds and both L controls when applicable. The import-free oracle
checks every own-objective metric and support set. Six audited Lean
4.19.0 declarations verify local financing, expiry and ordering
arithmetic. No new empirical estimate, H1 comparison or mutual
strategic response. See the [result](h3-founder-response.md) and
[next task](../prompts/148-next-research-step.md).

## CP149: conditional mutual responses of two H3 entrants (10 December 2026)

[Result](h3-mutual-response.md) and
[archive](../studies/archives/competition-purpose-cp149-h3-mutual-response.zip)
use 4,076 exact chronological book calls over both inherited H1
declarations. Both players' 226 pair payoffs and primary/cash-refined
response sets match the independent exact oracle. Six focused tests,
the full 856-ticket joint-state replay and both L continuations
where feasible check accounting, ties, withdrawals and refunds.
Six audited Lean 4.19.0 declarations check arithmetic only. No H1
repricing or empirical result. [Next task](../prompts/149-next-research-step.md).

## CP150: one funded opportunity after the low date (11 December 2026)

[Result](next-funded-tender.md) and
[archive](../studies/archives/competition-purpose-cp150-next-funded-tender.zip)
preserve both CP149 H3 pairs and three payment tickets, with both low-date
dispositions and funded/dry next-date controls. The 184 literal book
calls retain 132 H5 tickets and eight refunds. Six focused tests,
independent wallet replay and byte-exact chronological replay verify
financing, extensive-state projections, all support ties and the owner
cash and exit distinctions. Six audited Lean 4.19.0 declarations check
local arithmetic only. [Next task](../prompts/150-next-research-step.md).

## CP151: uncertain demand and actual-owner-payout weight (11 December 2026)

[Result](uncertain-tender-payout.md) and
[archive](../studies/archives/competition-purpose-cp151-uncertain-tender-payout.zip)
pin the exact CP150 report and 184 underlying chronological books.
The exact H5 envelope retains all 116 action lines and 288
line-pair comparisons. Six focused tests, independent agreement
on the 12 threshold loci and 572 exact regression cells, and six
audited Lean 4.19.0 declarations verify the stated arithmetic
and coverage; no empirical parameter or earlier policy solve.
[Next task](../prompts/151-next-research-step.md).

## CP152: earlier costly work and subsequent retirement (11 December 2026)

[Result](early-purpose-reoptimization.md) and
[archive](../studies/archives/competition-purpose-cp152-early-purpose-reoptimization.zip)
reopen the complete H3 second-founder menu. The 520 fresh book calls
preserve 48 H3 and 364 H5 tickets, selected failures without reaward,
and actual withdrawal versus no receipt. Exact replay recovers all
572 inherited CP151 checks. Six focused tests, independent agreement
on the ten H3 values in 125 exact cells and six audited Lean 4.19.0
declarations establish scoped arithmetic/evidence; no empirical
or earlier policy solve. [Next task](../prompts/152-next-research-step.md).

## CP153: conditional mutual entry under uncertain later demand (11 December 2026)

[Result](joint-entry-cash-response.md) and
[archive](../studies/archives/competition-purpose-cp153-joint-entry-cash-response.zip)
restore the exact CP152 run before using 5,250 fresh pinned book calls.
All 236 H3 and 4,000 H5 ticket outcomes preserve actual paid identity
and named account status in the literal replay digest. Six focused
tests and the independent 70-payoff oracle agree at 300 exact parameter
cells. Six audited Lean 4.19.0 declarations check local arithmetic;
no earlier-play, full-market or empirical solve. [Next task](../prompts/153-next-research-step.md).


## CP154: shared H5 award after a one-date charge reduction (11 December 2026)

[Result](shared-h5-award.md), [registration](../configs/shared-h5-award.json)
and [archive](../studies/archives/competition-purpose-cp154-shared-h5-award.zip).
The original CP153 report matches byte for byte. The new comparison
keeps 236 named H3 tickets and 472 matched low-date continuations before
testing the one paid H3 anchor. The independent wallet arithmetic matches
all 132 complete H5 action pairs, 188 named tickets and 320 support rows;
28 selected H5 tickets refund without reassignment. Seven focused tests
match the saved trace and ordered outcomes. Eight standalone Lean 4.19.0
declarations check local cash, single-award capacity and scaled support
inequalities. This does not re-solve waiting at L or establish survival
or empirical effects. [Next task](../prompts/154-next-research-step.md).


## CP155: choose to wait before the later funded order is known (11 December 2026)

[Result](pre-demand-waiting.md), [registration](../configs/pre-demand-waiting.json)
and [archive](../studies/archives/competition-purpose-cp155-pre-demand-waiting.zip).
CP154 exact output and all both-waiting H5 cells are reproduced first.
The new matched comparison books 618 calls, retaining 16 L profiles,
196 terminal action pairs, 260 named tickets and 32 selected refunds.
Across 1,088 comparisons, independent wallet replay and enumeration
match all 706,728 ordinary pure continuation assignments and their
early support histograms. Seven focused tests include a separate
synthetic case where some versus every assignment really differs.
Nine standalone Lean 4.19.0 declarations audit scaled cutoff and
dominance arithmetic. No conclusions about earlier bids, empirical
motives or survival. [Next task](../prompts/155-next-research-step.md).


## CP156: matched earlier paid recipient and waiting choice (11 December 2026)

[Result](paid-recipient-waiting.md), [registration](../configs/paid-recipient-waiting.json)
and [archive](../studies/archives/competition-purpose-cp156-paid-recipient-waiting.zip).
CP155 full output is reproduced; the new f2-paid arm contributes 686
book calls, 16 L projections and 286 H5 tickets with 36 refunds. Exact
raw wallet and complete assignment outputs match on 64 H5 cells,
546 tickets across both arms, 1,632 strategy comparisons and 658,884
complete pure continuation assignments. Seven focused tests retain
cash-zero active versus defaulted/withdrawn, exact weak ties, the
charge-one/dry controls and the correct piece for the worked example.
Nine Lean 4.19.0 declarations audit scaled local margins. No earlier
bid-strategy, mixed or empirical conclusion.
[Next task](../prompts/156-next-research-step.md).


## CP157: third paid receipt and a compatible pre-award distribution (11 December 2026)

[Result](three-paid-tickets.md), [registration](../configs/three-paid-tickets.json)
and [archive](../studies/archives/competition-purpose-cp157-third-receipt.zip).
The original CP156 report and both earlier recipient banks replay
exactly. All 96 named continuation cells, 652 H5 tickets and
1,728 conditional solves agree with an independent wallet/strategy
oracle, covering 508,072 complete pure H5 assignments. The pooled
worked comparison explicitly keeps all 2,048 compatible fixed-profile
strategies per declaration/weight and checks the named outcome and
score projections. Seven focused tests and nine audited Lean 4.19.0
declarations check local status, cutoffs and rational arithmetic.
No optimal H3 bid, actual motivations or real survival claims.
[Next task](../prompts/157-next-research-step.md).

## CP158 one controlled H3 deviation

The [registered test](../configs/h3-bid-or-wait.json) selects one CP157
base history and holds f1/f3 at their prior quotes. The CP158 archive
reproduces the complete CP157 report and the original 48 base bank cells,
then rebooks both H3 rosters and their L/H5 continuation. The native
verifier checks the exact report, raw/selection trace, independent
standalone wallet oracle and all seven focused tests. Eight Lean 4.19.0
declarations audit local roster, score and gap arithmetic; these do not
prove the market solver or an equilibrium that permits all H3 changes.
The [scope and worked case](h3-bid-or-wait.md) give the outcome and stop
boundary.

## CP159 an upfront H3 kit purchase

The [registered test](../configs/h3-kit-at-risk.json) preserves the
exact CP158 report and 48 CP157 base/three-bid cells, then books the
first seller's actual kit/floor/base versus a no-purchase wait.
A separate direct-wallet oracle checks the entire normalized bank and
96 exact support rows. Native replay compares the report and trace
bytes and runs seven focused tests. Nine Lean 4.19.0 declarations
check local cash arithmetic, kit affordability, weighted probability
mass, and high-payout margins, not the solver or field behavior.
See [the worked reversal](h3-kit-at-risk.md#worked-case-and-high-payout-boundary).

## CP160 simultaneous H3 bid or wait

The [prospective grid](../configs/joint-h3-bid-or-wait.json) holds
the original actual prefix, current fresh bid and payout/capacity
definitions. The new native replay compares the report and trace,
reproduces CP159 and CP158 transitively, and compares 112 prior
base-bank cells before registering the new both-wait state.
The independent wallet has its own continuation and H3 solver.
Seven focused checks reconcile exact histograms, witness choices,
finite dominance margins and an empty-pure-support control. Eight
Lean 4.19.0 declarations check the local choice logic and worked
fractions, not the empirical validity or correctness of the whole
simulator. See [the complete scope](joint-h3-bid-or-wait.md).

## CP161 a paid extra at the same H3 bid price

The [prospective registration](../configs/h3-paid-extra.json) keeps
the no-credit prefix and the exact CP160 bank. CP161 rebooks 128 old
cells, matches 64 grouped CP160 profile projections and 48 losing-A
cells, and checks all 208 H5 banks against an independent wallet and
strategic oracle. Native replay compares exact report, literal trace
and independent digest bytes. Seven focused tests cover all unilateral
deviations, a complete joint witness, strict margins, and negative and
weak-tie controls. Nine Lean 4.19.0 declarations check local cash,
conditional response structure and worked fractions, not the full
simulation or its empirical validity. The [worked result](h3-paid-extra.md)
separates paid work, retained cash and actual owner payouts.
The required recent Python shard starts at CP161, preserving all 54
early archives plus the DfE replay and all 77 historical late archives
through CP160. The combined core job requires successful completion
of all three Python archive shards; Lean still audits the entire registry.

## CP162 held H3 fresh quote

The [prospective registration](../configs/h3-held-fresh-quote.json)
pairs 16 settings per feasible held quote. Native recent-shard replay
matches all of CP161's literal trace and report, the new exact report,
all named H3 buyer/fresh wallet postings, and all 128 premium focal
H5 cells. A separate direct wallet and strategic implementation checks
32 rows, paired score multiplicities including ties, and both physical
bank and dated metric digests. Seven focused tests cover quote weights,
exact unilateral choices, the both-wait paid premium, the matched
control and the sign reversal. Nine Lean 4.19.0 proofs check conditional
minimum-price logic and stipulated wallet/score arithmetic, not
full-game or empirical validity. See [the scope and results](h3-held-fresh-quote.md).
The recent shard contains CP161 and CP162; early (54 plus DfE) and
historical late (77) stay unchanged, with all shards required.

## CP163 held H5 fresh quote

The [prospective registration](../configs/h5-held-fresh-quote.json)
pairs eight settings per funded final quote and pins exact CP162.
Native replay matches CP162's full report and trace, 128 physical
menus, 64 dry H5 cells, actual price-4 cash, the full report and
chronological trace. An independent wallet/strategy solver matches
all 16 rows, both normalized physical banks, dated score/receipt
metrics, and the 1,024 new-arm settlement vectors. Seven focused
tests cover the refund and no-reassignment control, worked score
change, unchanged H3 support, and distinct missing-H5 vs empty-L
synthetic cases. Seven Lean 4.19.0 declarations check local minimum
price, escrow and score arithmetic, not the full model or field
validity. See [the scope and results](h5-held-fresh-quote.md).
Recent Python now includes CP161–163; early and late stay unchanged.

## CP164 early-by-late held quote interaction

The [prospective registration](../configs/early-late-quote-interaction.json)
pins CP161–163 and adds one arm at H3 quote 3 and H5 quote 4. The
native archive fully replays CP163 and its CP162/161 predecessors,
matches all 208 focal menus and 104 dry banks, rebooks 13 H3 histories
and all named H5 cash tickets, and checks exact report and trace
bytes. An independent direct wallet and game solver replays four
corners and matches the new raw, dated-metric and settlement digests,
complete score distributions and all 24 interaction ranges. Seven
focused tests cover both signs, the early wait guard, non-singleton
extrema, the missing-versus-empty distinction, and actual refunds.
Eight Lean 4.19.0 declarations check local margin arithmetic and
integer bounds, not simulation validity. See [the worked result](early-late-quote-interaction.md).
The recent Python shard covers CP161–164; the earlier lanes, including
DfE, and all prior Lean checks stay intact.

## CP165 final funding probability before a low-date action

The [prospective registration](../configs/h5-funding-probability.json)
adds p=1/4 and 3/4 to the precise p=1/2 anchor, holding all four
physical banks and their 672 H5 cells fixed. Native replay reproduces
CP164 and its predecessors, matches half-anchor rows and dated
outcomes, and reuses the same 42 early paid histories. A separate
direct wallet and strategy solver reproduces all 96 rows, unchanged
physical and settlement digests, dated score digests and 72 contrast
ranges. Seven focused tests cover affected and unaffected margins,
true local wait/retire switching, and equal-score but unequal paid
extra outcomes. Eight Lean 4.19.0 declarations check conditional
arithmetic and sign identities, not the strategic solver or actual
demand. See [the worked cases](h5-funding-probability.md).
The recent shard now covers CP161–165; all historical coverage,
the DfE projection and the whole-registry Lean checks are retained.

## CP166 exact local funding cutoffs after a fixed paid H3 history

The [prospective registration](../configs/local-funding-cutoffs.json)
pins CP161–165. CP165 still replays its exact native and independent
outputs. CP166 reads the fixed wallets, checks all 48 prior local parity
probes, and independently matches sixteen cases, 235 complete selectors,
72 exact evaluations, equality ties and skipped-endpoint controls.
Seven focused tests distinguish missing H5 from empty pure L support,
hold fixed off-path candidates and retain dated variants at equal scores.
Eight Lean 4.19.0 declarations check local affine margin arithmetic
and integer signs, not full-game correctness or empirical funding.
The recent shard now covers CP161–166; the early/DfE and historical
late replays remain unchanged, and Lean audits the complete archive set.
See [the worked results and limits](local-funding-cutoffs.md).

## CP167 early bid support between sampled funding odds

The [prospective registration](../configs/early-support-funding-intervals.json)
pins CP161–166. Both CP165 and CP166 still reproduce in the recent
shard before CP167. The CP167 native run reuses all 104 conditional
history instances, checks all 24 full CP165 anchor rows, and matches
the CP166 conditional root/census checks. A separate direct wallet
and strategy solver matches all 46 points, the paired payoff
distributions, multiplicities and exact support, including local tie
slices. Seven focused tests cover a synthetic upper-game crossing,
missing and empty pure support and actual paid work under equal
score. Eight Lean 4.19.0 declarations verify local rational arithmetic
and integer sign bounds; no claim of Lean verification of the full
model. The [result](early-support-funding-intervals.md) distinguishes
strict early support and varying late actions. Recent replay now
covers CP161–167, with all earlier Python and Lean coverage retained.

## CP168 the funded fresh seller's own terminal response

The [prospective registration](../configs/final-fresh-bid-response.json)
pins CP161–167, two actual H3 paid histories and all funded/dry terminal
menus. Native replay preflights and records 6,170 ledger replays,
validates 372 held focal matrix entries and checks the corresponding
CP166/167 conditional outcomes. The separate direct wallet matches
every 32-case normalized digest over 3,066 tickets, all complete H5
pure profiles and the fresh gains for 88 held responses. Seven focused
tests validate exact byte digests, no-order controls, losing upfront
costs, actual refunds and strategic comparisons. Eight Lean 4.19.0
checks are local cash and arithmetic statements, not calibration.
The [worked result](final-fresh-bid-response.md) does not re-solve L or
H3. Recent replay now covers CP161–168; all historical Python, DfE and
whole-registry Lean checks remain.

## CP169: Responding final rival before funding

The [frozen registration](../configs/response-aware-waiting.json)
pins the exact CP168 ticket bank and the CP166 held-law controls.
New native replay independently reduces all 3,066 literal CP168
tickets, reproduces terminal pure support and held projections, and
byte-compares the exact local report, normalized projection and all
dated variant references. A direct-wallet independent oracle rebuilds
the terminal banks and enumerates complete L strategies without score
grouping. Packaged tests reconcile roots, whole-profile masks, weak
ties, directional margins and same-score but different dated outcomes.
Eight Lean 4.19.0 declarations are local arithmetic, not proofs of the
market solver. Run the study via `python3 studies/verify.py python
--archive-shard recent` (CP161–169) and `python3 studies/verify.py lean`;
the historical early/DfE and late Python lanes are unchanged. See
[worked result and limitations](response-aware-waiting.md).

## CP170: Symmetric terminal value of retained cash

The [frozen registration](../configs/terminal-retained-cash.json)
pins CP169, the CP168 literal bank and the earlier direct/affine sources.
The native lane reproduces the full zero-weight CP169 local reports,
variants and shared grids; it then scores all three seats from the
same dated tickets at two nonzero weights and tests all off-path
pure choices. Independent direct-wallet verification checks terminal
support, the complete L masks and weighted ties, directions and dated
outcomes. Seven focused tests include the material and purpose worked
cases, the charged cash gate, and missing-H5 vs empty-L distinction.
Eight Lean 4.19.0 declarations check local arithmetic, not the solver.
Reproduce via `python3 studies/verify.py python --archive-shard recent`
(CP161–170) and `python3 studies/verify.py lean`. The two historical
Python lanes and DfE projection are unchanged. See [the worked result](terminal-retained-cash.md).

## CP171: Voluntary retirement without a final order

The [frozen registration](../configs/voluntary-dry-retirement.json)
uses the exact CP170 paid and funded histories. Native dual-engine
replay rebooks 30 additional dry tickets, with 98 inclusive calls
and exact comparisons of all focal states and flows, including
the default/withdraw distinction. A separate direct wallet verifies
the same new tickets and strategy and dated-output correspondence.
Seven focused tests compare complete roots, masks, ties and action
multiplicities; eight Lean 4.19.0 checks cover local conservation,
score signs and the factor of 16, not the solver or field behavior.
Reproduce via `python3 studies/verify.py python --archive-shard recent`
(CP161–171) and `python3 studies/verify.py lean`. The two historical
Python lanes and DfE projection are unchanged. See [the worked null](voluntary-dry-retirement.md).

## CP172: The named paid recipient

[Registration](../configs/named-payee-wallets.json) freezes the matched
BB/BA offers, the three actual recipients, the passive-but-present f3
policy and whole-domain caps. Native+amended replay counts 15,106 calls
across all 96 terminal cells including setup, reproduces 252 held CP157
focal pairs and the CP171 f2 exact control, and retains per-cell SHA-256
of all 7,500 normalized tickets with f3 state and charge. The
independent direct wallet checks the exact H3 and L states, every H5
digest and all 24 earlier strategy correspondences. The archive checks
seven regressions and eight small Lean 4.19.0 declarations. See
[the worked comparison and limits](named-payee-wallets.md). Use
`python3 studies/verify.py python --archive-shard recent` (CP161–172)
and `python3 studies/verify.py lean`; historical Python shards and
the DfE projection are unchanged.

## CP173: Fourth seller funded-offer census

The [prospective limits](../configs/fourth-funded-offer-census.json)
include 18,000 actual new dual ledger calls. The native prefix/menu
census and independent affordability/tie census match all 96 cells,
25,692 profiles and 35,892 logical tickets. Exact aliasing reduces the
new budget to 33,658, so the registered design stops before any new
H5 ledger replay or scoring. The forward held-ticket inclusion
counts are a design planning check, not evidence that a reconstructed
settlement succeeded. Seven focused tests and eight Lean checks
verify the enumeration guards and local arithmetic. See the
[census](fourth-funded-offer-census.md) and
[next design](../prompts/173-next-research-step.md). Run
`python3 studies/verify.py python --archive-shard recent` (CP161–173)
and `python3 studies/verify.py lean`. Other shards are unchanged.

## CP174: Verified fourth seller settlement

[Registration](../configs/fourth-funded-settlement.json) fixes all 96
terminal cases and both modes. Normalized per-case digests agree over
35,892 tickets before scoring, including exact recovery of 7,500 held
tickets against CP172. Dual literal calls count 106 setup plus twice
the 3,516 selected new and 248 audited reconstruction tickets (7,634).
Separate direct calculation never reuses a settlement and matches
48 exact earlier laws, all roots, terminal pure sets and shared
odds probes. Seven Python checks and eight local Lean proofs verify
the [worked comparison and the limits](fourth-funded-settlement.md).
Use `python3 studies/verify.py python --archive-shard recent`
(CP161–174) and `python3 studies/verify.py lean`. Historical Python
shards and the DfE projection are unchanged.

## CP199: Funding conditioned on actually paid extra work

The [registration](../configs/receipt-conditioned-funding.json) fixes
the common settlement, fee and menu, and crosses both probability
axes in 169 exact strata. It routes the 13 actual f2 paid-extra
receipts separately from the other 56, including losing extra bids
and no award. Canonical and independent literal reconstructions
agree on all 676 H3 arm-strata, 176 uniform strict exclusions,
61 within-stratum off-support sign-crossing memberships, all
60 CP196 common-law arm-stratum H3 score and deviation digests,
and the two prior CP198 fixed-fee worked rows. The canonical lane
also matches every CP196 diagonal L selector digest. Total counted
analysis: 1,304,393 operations and zero native calls. Ten focused
Python checks and eight Lean 4.19.0 declarations check the staged
comparison; Lean does not prove the full game result.

Reproduce with `python3 studies/verify.py python --archive-shard recent`
and `python3 studies/verify.py lean`. The two historical Python shards,
DfE projection and core suite are unchanged. See
[worked comparison and limits](receipt-conditioned-funding.md).

## CP200: Buyer-retained cash eligibility for later funding

The [registration](../configs/buyer-reserve-funding.json) freezes
all 69 named receipts, menus, scores other than funding effects,
both objective weights and service charges, and fee 1/6.
The two probability axes cover 169 exact strata per arm. Floor 0
matches both complete CP199 digests; floor 1 independently matches
the gated payoff and pure-support digests, all 176 uniform exclusion
witnesses, 78 sign-crossing memberships, and literal routing of 20
blocked and 49 eligible receipts. Zero native calls. Ten focused
Python and eight Lean 4.19.0 checks verify the ledger controls,
certificates, and local proofs; no claim of Lean verification of
the game solver or empirical funding behavior.

Reproduce via `python3 studies/verify.py python --archive-shard recent`
and `python3 studies/verify.py lean`. The two historical Python
shards, DfE projection, and core gates are unchanged. See
[the worked comparison and limitations](buyer-reserve-funding.md).

## CP201: Charge-1 buyer cash and a grant at H5

The [registration](../configs/buyer-cash-carry.json) rechecks all
69 immutable H3 receipts and both grant branches of 552 charge-1
public prefixes, separating spendable, locked and undrawn cash.
Full buyer/seat component covers at the 79 reached B=1 and B=3
states use 679 native witnesses plus 121 held-out controls on each
engine. An independent direct ledger matches every booked row;
its histogram census checks the 25,458 possible named tickets.
The replay, prior controls, examples and two intentional old-engine
rejections use 1,856 native calls. Ten focused Python and eight
audited Lean 4.19.0 checks cover local conservation, affordability,
receipt and census controls. No H5 strategy, early equilibrium
or empirical claim follows.

Reproduce via `python3 studies/verify.py python --archive-shard recent`
and `python3 studies/verify.py lean`. The two historical Python
shards, DfE projection, and core gates are unchanged. See
[the worked comparison and limitations](buyer-cash-carry.md).

## CP202: Pure H5 support with actual buyer affordability

The [registration](../configs/buyer-budget-pure-support.json) freezes
CP201's charge-1 states and both objective weights. The replay pins
the regenerated CP201 physical bank, matches pure seller scores and
named moves against a separate literal normal form for 158 new-budget
arms and 114 full-budget controls, and verifies both fees on all
dry profiles at 79 dry state/budget pairs. The named support file for
all 318 reached arms is regenerated and checked against its model
digest. Replaying CP201 and the matched dry controls uses 4,256
native calls; ten focused Python and eight local Lean checks pass.
The scope is pure H5, not upstream play or empirical outcomes.

Reproduce via `python3 studies/verify.py python --archive-shard recent`
and `python3 studies/verify.py lean`. The two historical Python
shards, DfE projection, and core gates are unchanged. See
[the worked comparison and limitations](buyer-budget-pure-support.md).

## CP203: cash-carry grant lottery at H3 and L (12 December 2026)

[Registration](../configs/grant-upstream-support.json) fixes weights
0 and 3, charge 1, fee 1/6 on dry H5, active tender at B>0 and odds
0, 1/2 and 1. Independent exact-rational solvers agree on the complete
L support (414 subgames) and all 270 H3 profile arms, with actual named
lotteries and both physical grant branches. The 4,256 native calls
are inherited from one pinned CP202 replay; combined work counts
1,214,821 operations. Ten focused Python and eight audited Lean 4.19.0
checks pass. No whole-game claim between probes and no empirical claim.
The repository verifier retains all historical lanes and exact pins.
See [worked calculations](grant-upstream-support.md) and the
[executable replay archive](../studies/archives/competition-purpose-cp203-grant-upstream-support.zip).

## CP204: exact common buyer-grant probability line (12 December 2026)

[Registration](../configs/grant-probability-line.json) closes the
unchanged CP203 rule over p in [0,1]. Independent endpoint-vector
and affine-line methods agree on 16 base and 18 refined strata;
all six CP203 probes replay byte-exact. Literal named terminal
tickets independently verify the joint paid-outcome forms,
including both exact pure payment possibilities at p=2/3.
One CP202 bank replay accounts for the 4,256 inherited native
calls; total counted work 1,458,385. Ten focused Python and
eight standalone Lean 4.19.0 declarations passed. The archive
registry, full Lean check and three Python shards retain all
historical checks. [Findings and scope](grant-probability-line.md).

## CP205: matched buyer refusal at spendable cash one (12 December 2026)

[Registration](../configs/cash-one-refusal.json) compares open fee 0,
explicitly dry fee 0 and explicitly dry fee 1/6 with spendable cash
matched. All 44 B1 classes have equal complete scores in the first
two laws, but different physical verification and sometimes kit
events. The fee changes all 44 vectors; both exact continuous
methods agree on changed-law L and H3 certificates. Native calls
4,256 inherited, 1,456,847 counted operations. All ten focused
Python and eight standalone Lean 4.19.0 checks passed. No empirical
claim. [Worked threshold and limitations](cash-one-refusal.md).

## CP206: continuous dry cash-one fee at fixed grant odds (12 December 2026)

[Registration](../configs/cash-one-fee-line.json) closes x in
[0,1/6] at p=17/24. The exact methods agree on eight strata;
118 named cash-one terminal profiles retain their support, and
only the material L root at 1/14 occurs in the interior.
Both CP205 laws at the fee endpoints reproduce exact earlier
vectors and physical outcomes. Native calls 4,256 inherited,
1,397,709 counted operations. Ten focused Python and eight
Lean 4.19.0 checks passed. No joint parameter or empirical
claim. [Worked case and result](cash-one-fee-line.md).

## CP207: joint grant probability and cash-one exit fee (12 December 2026)

[Registration](../configs/grant-fee-triangle.json) maps the joint
rectangle to a closed triangle via t=(1−p)x. Exact clipping and
an independent literal/vertical method agree on all 46 published
faces and pure opening support; 36 base cells and 40 refined
cells from the two CP205 boundaries and CP206 slice match. Joint
attainable cash and paid outcomes retain both material tie
branches. Reuses 4,256 inherited native calls and 1,700,856
counted operations. Ten focused Python and eight standalone
Lean checks pass. No empirical claim. [Results and limits](grant-fee-triangle.md).

## CP208: matched grant disclosure before and after L (12 December 2026)

[Registration](../configs/grant-disclosure.json) keeps the grant
draw, affordability, terminal rules and all opportunities fixed.
Exact-rational and separate literal implementations agree on
1,242 L subgames and 540 H3 profile evaluations over twelve arms;
all six delayed controls match the pinned CP207 faces. One inherited
bank replay accounts for 4,256 native calls; 1,603,848 counted
operations. Ten focused Python and eight standalone Lean 4.19.0
checks pass. Payoff arithmetic is formal; whole-game support is an
exact finite computation; no empirical claim. See
[paired results and limitations](grant-disclosure.md) and
[replay archive](../studies/archives/competition-purpose-cp208-grant-disclosure.zip).
The existing archive lanes and core checks are unchanged.

## CP209: noisy common funding notice (12 December 2026)

[Registration](../configs/noisy-funding-notice.json) keeps actual
cash and the grant prior fixed at 17/24. Exact joint-mass and literal
solvers agree across 966 L subgames, 360 H3 profile evaluations, and
eight arms. Four CP208 endpoint arms match exactly. At 1/2 accuracy
all conditional L scores match no notice, without discarding the
public coin's extra attainable joint outcome. One inherited bank
replay yields 4,256 native calls and 1,813,511 counted operations.
Ten focused Python checks and eight standalone Lean 4.19.0
checks pass. No empirical claim. See [results](noisy-funding-notice.md)
and [archive](../studies/archives/competition-purpose-cp209-noisy-funding-notice.zip).
Historical gates are unchanged.

## CP210: exact symmetric funding notice accuracy line (12 December 2026)

[Registration](../configs/funding-notice-accuracy-line.json) closes
the entire symmetric accuracy interval from 1/2 to 1 at fixed
buyer liquidity and p=17/24. Exact affine and separate literal
methods agree on all L knots and 18 audited points including eight
CP209 controls. Fourteen point/interval strata preserve strict
opening bids, with no late pure gap or new interior H3 cut.
One inherited bank uses 4,256 native calls; 1,597,608 combined
counted operations. Ten focused Python and eight standalone
Lean checks pass. No empirical claim. See
[results](funding-notice-accuracy-line.md) and
[archive](../studies/archives/competition-purpose-cp210-funding-notice-accuracy-line.zip).
Historical gates are unchanged.

## CP211: asymmetric notice at equal accuracy (13 December 2026)

[Registration](../configs/asymmetric-funding-notice.json) fixes
actual grant chance at 17/24 and overall notice correctness at
3/4. Two exact solvers agree on 966 late subgames and 360 early
profile evaluations over eight arms; raw physical projection and
all four CP209 controls match. One inherited bank uses 4,256
native calls and 1,699,161 counted operations. Ten focused
Python and eight standalone Lean 4.19.0 checks pass. No empirical
claim. See [results](asymmetric-funding-notice.md) and
[archive](../studies/archives/competition-purpose-cp211-asymmetric-funding-notice.zip).
Historical gates are unchanged.

## CP212: exact funding notice error-mix line (13 December 2026)

[Registration](../configs/funding-notice-error-mix-line.json) closes
the feasible error mix at fixed correctness 3/4 and grant prior
17/24. Exact affine and independent literal methods agree on 14
point/interval strata, 18 audited points including eight CP211 arms,
and paired H3 endpoint comparisons in all six open L intervals.
No pure gap or interior H3 cut. One inherited bank uses 4,256 native
calls; 1,616,237 counted operations. Ten focused Python and eight
standalone Lean 4.19.0 checks pass. No empirical claim. See
[results](funding-notice-error-mix-line.md) and
[archive](../studies/archives/competition-purpose-cp212-funding-notice-error-mix-line.zip).
Historical gates are unchanged.

## CP213: missing funding notice at matched delay (13 December 2026)

[Registration](../configs/missing-funding-notice.json) holds actual
funding fixed, timely accuracy at 3/4 and total delay at 1/4 across
three laws. Exact joint-mass and literal normalized solvers agree
across 1,518 L subgames, 360 H3 profile evaluations, and eight arms.
Both CP211 no-delay controls and all raw compatible settlement
bundles match. One inherited bank uses 4,256 native calls and
1,492,762 counted operations. Ten focused Python and eight standalone
Lean 4.19.0 checks pass. No empirical claim. See
[results](missing-funding-notice.md) and
[archive](../studies/archives/competition-purpose-cp213-missing-funding-notice.zip).
Historical gates are unchanged.

## CP214: exact informative silence line (13 December 2026)

[Registration](../configs/informative-silence-line.json) closes the
whole range of dry versus funded silence at fixed delay 1/4 and
on-time correctness 3/4. Exact affine and independent literal
methods agree on 22 strata, 25 audited points including eight
CP213 controls, and paired comparisons across ten open L intervals.
No pure gap or interior H3 cut. One inherited bank replays
4,256 native calls; 1,951,687 counted operations. Ten focused
Python and eight standalone Lean 4.19.0 checks pass. No empirical
claim. See [results](informative-silence-line.md) and
[archive](../studies/archives/competition-purpose-cp214-informative-silence-line.zip).
Historical gates are unchanged.

## CP215: truthful confirmation after silence (13 December 2026)

[Registration](../configs/blank-confirmation.json) holds actual
funding and on-time notices fixed while comparing no extra message,
an unrelated public draw, and truthful confirmation after a blank.
Two exact solvers agree on 1,518 L subgames and 270 H3 profile
evaluations across six arms. Four CP213/CP214 holdout checks and
the draw's conditional L ties match. One inherited bank uses 4,256
native calls and 1,499,146 counted operations. Ten focused Python
and eight standalone Lean 4.19.0 checks pass. No empirical claim.
See [results](blank-confirmation.md) and
[archive](../studies/archives/competition-purpose-cp215-blank-confirmation.zip).
Historical gates are unchanged.

## CP216: exact partial confirmation line (13 December 2026)

[Registration](../configs/partial-blank-confirmation-line.json)
holds the four public label frequencies fixed across the full
partial-confirmation line. Exact affine and independent literal
methods agree on 14 point/interval strata, 16 audited points
including six CP215 controls, and paired endpoint checks over all
six open L intervals. No pure gap or interior H3 cut. The single
inherited bank uses 4,256 native calls and 1,849,182 counted
operations. Ten focused Python and eight standalone Lean 4.19.0
checks pass. No empirical claim. See
[results](partial-blank-confirmation-line.md) and
[archive](../studies/archives/competition-purpose-cp216-partial-blank-confirmation-line.zip).
Historical gates are unchanged.

### Hosted replay timeout follow-up (13 December 2026)

Both hosted attempts on CP216 stopped at the existing 810-second
timeout in the CP161-and-newer archive job. The earlier attempts
did not reach CP216 in that job. Exact local registration, full
archive lanes, and scoped Lean passed on the research commit.
The workflow now runs CP161–CP165 and CP166 onward in parallel,
each with the same time limit. Its combined check requires both
to succeed, in addition to the unchanged early and late jobs.
The ordered registry and all replay commands and tests per study
are unchanged. The local `--archive-shard recent` command still
replays both portions together. No scientific result changed.

## CP217: voluntary public confirmation (13 December 2026)

[Registration](../configs/voluntary-public-confirmation.json) holds
cash, realized funding and timely notices fixed while the paid H3
winner can opt into public truth after a blank. Exact joint-mass
and independent normalized-posterior methods match all conditional
purchase comparisons, 343 applicable L games per objective and
270 H3 profile evaluations over six arms. The CP215 unresolved and
truth downstream controls match in each arm. The single inherited
bank uses 4,256 native calls and 1,450,958 counted operations. Ten
focused Python tests and eight standalone Lean 4.19.0 declarations
pass. All historical gates are unchanged. See [results](voluntary-public-confirmation.md)
and [archive](../studies/archives/competition-purpose-cp217-voluntary-public-confirmation.zip).
No empirical claim.

## CP218: exact confirmation toll line (13 December 2026)

[Registration](../configs/voluntary-confirmation-toll-line.json)
closes the stipulated score toll interval [0,17/120] while holding
CP217 notice and cash conditions fixed. Two exact methods agree
on 12 faces, 13 independent point checks, the complete paired opening
comparison signs over all five open purchase intervals, and all
six CP217 controls. The single inherited replay uses 4,256 native
calls and 1,664,096 counted operations. Ten focused Python and
eight standalone Lean 4.19.0 checks pass. No empirical claim.
See [results](voluntary-confirmation-toll-line.md) and
[archive](../studies/archives/competition-purpose-cp218-voluntary-confirmation-toll-line.zip).
Historical gates are unchanged.

## CP219: earmarked owner verification wallet (13 December 2026)

[Registration](../configs/owner-verification-wallet.json) matches
equal owner endowment with two available balances across five
prices and both weights. Independent exact methods agree on 20 arms,
900 opening profiles, 80 atomic escrow and debit branches including
19 rejected payments, and linked owner/provider and ordinary wallet
outcomes. All ten fully liquid CP218 controls match after removing
the common starting cash valuation. One inherited bank uses 4,256
native calls and 1,487,445 counted operations. Ten focused Python
and eight standalone Lean 4.19.0 checks pass. No empirical claim.
See [results](owner-verification-wallet.md) and
[archive](../studies/archives/competition-purpose-cp219-owner-verification-wallet.zip).
Historical gates are unchanged.

## CP220: exact confirmation cash/price region (13 December 2026)

[Registration](../configs/confirmation-cash-region.json) closes the
stipulated common owner-cash and report-price rectangle. The exact
affine conversion and independent literal normalized cash replay
agree on 92 witness arms including all 20 CP219 controls and 80
prior atomic postings. All 33 price/cash regions are covered
at both objectives. The single inherited replay uses
4,256 native calls and 1,602,122 counted operations. Ten focused
Python and eight standalone Lean 4.19.0 checks pass. No empirical
claim; historical gates and all four archive lanes are unchanged.
See [results](confirmation-cash-region.md) and
[archive](../studies/archives/competition-purpose-cp220-confirmation-cash-region.zip).

## CP221: seat-specific confirmation cash (13 December 2026)

[Registration](../configs/seat-confirmation-cash.json) fixes total
owner wealth and compares all eight labelled liquid allocations
over three stipulated prices plus two zero-price controls. Exact
joint-mass calculation and normalized literal replay agree on
50 arms, 2,250 opening profiles, 36 equal-aggregate comparisons,
and 200 atomic posting or rejection rows. All 14 common-cash
arms match CP220. The inherited replay uses 4,256 native calls
and 1,618,928 counted operations. Ten focused Python and eight
standalone Lean 4.19.0 checks pass. No empirical claim; historical
gates and all four archive lanes are unchanged.
See [results](seat-confirmation-cash.md) and
[archive](../studies/archives/competition-purpose-cp221-seat-confirmation-cash.zip).

## CP222: award-conditioned cash release (13 December 2026)

[Registration](../configs/award-conditioned-release.json) fixes total
spendable owner cash while varying public release rules. Exact joint-mass
and independent normalized replay agree on 40 arms, 1,800 opening
profiles, 3,864 public release branches and 96 atomic posting checks.
All 32 deterministic arms match CP221 controls. The single inherited
replay uses 4,256 native calls and 1,663,349 counted operations. Ten
focused Python tests and eight standalone Lean 4.19.0 checks pass.
No empirical claim; historical gates and all four lanes are unchanged.
See [results](award-conditioned-release.md) and
[archive](../studies/archives/competition-purpose-cp222-award-conditioned-release.zip).

## CP223: public eligibility disclosure (13 December 2026)

[Registration](../configs/verification-eligibility-disclosure.json)
holds physical one-slot allocation fixed and compares three public
messages. Joint-mass calculation and independent normalized replay
agree on 24 arms, 1,080 opening profiles, 5,496 public labels and
96 atomic posting checks. All eight named arms match CP222. The
single inherited replay uses 4,256 native calls and 1,684,057 counted
operations. Ten focused Python and eight standalone Lean 4.19.0
checks pass. No empirical claim; historical validation is unchanged.
See [results](verification-eligibility-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp223-verification-eligibility-disclosure.zip).

## CP224: matched anonymous verification labels (13 December 2026)

[Registration](../configs/anonymous-verification-labels.json) holds
physical cash fixed and matches public message probabilities within
eligibility classes. Joint-mass calculation and independent normalized
replay agree on 24 arms, 1,080 opening profiles, 1,656 public label
pairs and 96 atomic posting checks. Eight named controls match CP223.
The inherited replay uses 4,256 native calls and 1,684,176 counted
operations. Ten focused Python and eight standalone Lean 4.19.0
checks pass. No empirical claim; historical validation is unchanged.
See [results](anonymous-verification-labels.md) and
[archive](../studies/archives/competition-purpose-cp224-anonymous-verification-labels.zip).

## CP225: occasional verification disclosure (13 December 2026)

[Registration](../configs/occasional-verification-disclosure.json) holds
cash and payer eligibility fixed across a public binary switch. Exact
joint-mass calculation and independent normalized replay agree on
64 arms, 2,880 opening profiles, 7,848 paired public labels and 96
atomic posting checks. All 32 endpoint controls match CP223 or CP224.
One inherited replay uses 4,256 native calls and 1,950,005 counted
operations. Ten focused Python and eight standalone Lean 4.19.0
checks pass. No empirical claim; historical validation is unchanged.
See [results](occasional-verification-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp225-occasional-verification-disclosure.zip).

## CP226: strict material switch-rate line (13 December 2026)

[Registration](../configs/strict-material-switch-line.json) closes
the stipulated switch interval at material price 1/12. Exact affine
construction and independently normalized literal replay agree on
all 276 endpoint receipt cases, 24 atomic posting attempts, and 16
rate/policy witnesses including eight CP225 controls. One inherited
replay uses 4,256 native calls and 1,503,099 counted operations. Ten
focused Python and eight standalone Lean 4.19.0 checks pass. No
empirical claim; historical validation is unchanged.
See [results](strict-material-switch-line.md) and
[archive](../studies/archives/competition-purpose-cp226-strict-material-switch-line.zip).

## CP227: observed payment and posting dates (13 December 2026)

[Registration](../configs/public-payment-asof.json) pins a bounded
official-date fixture. Python replay and independent SQLite cutoff
queries agree at 19 as-of dates on five scoped payment entries.
Ten focused Python and eight standalone Lean 4.19.0 checks pass.
The program distinguishes reported event dates, public versions and
unobserved receipt; it does not calibrate the game. CP226 replays
unchanged. See [results](public-payment-asof.md) and
[archive](../studies/archives/competition-purpose-cp227-public-payment-asof.zip).

## CP228: payment-clock admission (13 December 2026)

[Registration](../configs/payment-clock-admission.json) pins the CP227
public fixture and a separate 16-arm synthetic grid. Offline replay
compares 19 observed-projection cutoffs and verifies all 240 synthetic
audience/cutoff cases against a literal independent table. Thirteen focused
Python and ten standalone Lean 4.19.0 checks guard admissible cash,
scope, unknown and boundary controls. No observed funds or private
notice values or changes to the game. See
[results](payment-clock-admission.md) and
[archive](../studies/archives/competition-purpose-cp228-payment-clock-admission.zip).

## CP229: prefix cash ledger (13 December 2026)

[Registration](../configs/prefix-cash-ledger.json) pins CP228 and a
separate 96-cell synthetic grid. An independent prefix oracle matches all
328 events. Fourteen focused Python tests and ten audited standalone
Lean 4.19.0 declarations cover conservation, idempotency, rejection and
admission boundaries. No new empirical fill or change to the game.
[Results](prefix-cash-ledger.md) and
[archive](../studies/archives/competition-purpose-cp229-prefix-cash-ledger.zip).

## CP230: matched-cash payment order (13 December 2026)

[Registration](../configs/matched-cash-payment-order.json) holds liquidity
and signals fixed across three priorities in 64 matched settings. The
unchanged CP229 ledger and a separate literal oracle agree on all 192
policy evaluations and 504 prefix events. Fourteen focused Python tests and
ten standalone Lean 4.19.0 checks guard deadline, ordering and exact
conservation semantics without inferring actual urgency or liquidity.
[Results](matched-cash-payment-order.md) and
[archive](../studies/archives/competition-purpose-cp230-matched-cash-payment-order.zip).

## CP231: three-claim bundles (13 December 2026)

[Registration](../configs/three-claim-bundles.json) freezes three claims,
four menus and six cash paths. Independent enumeration agrees on 192
subset rows, 158 feasible order replays and 432 ranked evaluations. The
unchanged ledger accounts for admitted credits and each settled expense.
Fourteen focused Python tests and ten standalone Lean 4.19.0 checks pass.
No new empirical input and no game change.
[Results](three-claim-bundles.md) and
[archive](../studies/archives/competition-purpose-cp231-three-claim-bundles.zip).

## CP232: exact purpose-weight thresholds (13 December 2026)

[Registration](../configs/purpose-weight-thresholds.json) fixes the
12 CP231 frontiers, all six arrival orders and the inclusive rational
weight interval from 0 to 2. The independent integer-scaled oracle
matches 96 feasibility rows, 113 feasible bundle orders, 72 full-order
replays and all 74 cells (444 cell/arrival evaluations). Sixteen focused
Python and ten standalone Lean 4.19.0 checks pass. No empirical input
or game change; the archived byte-pinned CP231 report replays unchanged.
[Results](purpose-weight-thresholds.md) and
[archive](../studies/archives/competition-purpose-cp232-purpose-weight-thresholds.zip).

## CP233: aggregate arrears and order identification (13 December 2026)

[Registration](../configs/arrears-order-identification.json) pins the
official PDF and a two-day synthetic comparison. Independently checked
both seven-row source tables, all 21 sector rate comparisons, projected
payment/financing differences, and eight synthetic traces with 16
cutoff snapshots. Sixteen focused Python and eleven standalone Lean 4.19.0
checks pass. The optional official-PDF projection replay was checked
separately. CP232 report bytes replay unchanged; no game recalibration.
[Results](arrears-order-identification.md) and
[archive](../studies/archives/competition-purpose-cp233-arrears-order-identification.zip).

## CP234: payment-report identification (13 December 2026)

[Registration](../configs/payment-report-identification.json) freezes
288 priorities across 12 menu/funding strata. The independent solver
matches all 2,294 prefix events, 576 snapshots and all 43 classes across
the three observation treatments. Seventeen focused Python and eleven
standalone Lean 4.19.0 checks passed. The pinned CP233 report, 16 focused
Python and eleven Lean checks replayed; no empirical refresh or game change.
[Results](payment-report-identification.md) and
[archive](../studies/archives/competition-purpose-cp234-payment-report-identification.zip).

## CP235: one extra payment observation (13 December 2026)

[Registration](../configs/single-payment-observation.json) pins all
288 CP234 traces before projecting six reports. The independent oracle
matches 173 classes and all 180 pairwise comparisons with exact
directional witnesses. The original CP234 daily and named blocks match
by key and membership. Eighteen focused Python and ten standalone Lean
4.19.0 checks passed. CP234's report, 17 Python and 11 Lean checks
replayed on the parent. No source refresh or game recalibration.
[Results](single-payment-observation.md) and
[archive](../studies/archives/competition-purpose-cp235-single-payment-observation.zip).

## CP236: payment-observation lattice (13 December 2026)

[Registration](../configs/payment-observation-lattice.json) pins CP234
and CP235 exact report bytes. The independent enumeration matches 192
anonymous partitions, 12 named comparators, 384 one-atom refinement
edges, all target minima and full-mask witnesses. Seventeen focused
Python and nine standalone Lean 4.19.0 checks passed. CP235's exact
report, 18 Python and ten Lean checks replayed; no empirical refresh.
[Results](payment-observation-lattice.md) and
[archive](../studies/archives/competition-purpose-cp236-payment-observation-lattice.zip).

## CP237: delayed first debit (13 December 2026)

[Registration](../configs/delayed-first-payment.json) pins CP234 and CP236.
Independent implementations match 576 traces, all 408 report/stratum
projections and 768 one-atom refinements. All 288 held physical traces,
keys, partitions, minima and witnesses match their pinned reports. Seventeen
focused Python and nine Lean 4.19.0 checks passed. CP236's exact report,
17 Python and nine Lean checks replayed; no empirical refresh.
[Results](delayed-first-payment.md) and
[archive](../studies/archives/competition-purpose-cp237-delayed-first-payment.zip).

## CP238: settlement-day coverage under scarce cash (13 December 2026)

[Registration](../configs/settlement-day-coverage.json) pins CP234 and CP237.
Independent implementations match 432 traces, 306 report projections,
576 one-atom refinements and the exact minima and witnesses. The 144
held physical traces and 57 original-clock partitions match pinned
controls. Sixteen focused Python and nine Lean 4.19.0 checks passed.
CP237's exact report, 17 Python and nine Lean checks replayed; no empirical
refresh. [Results](settlement-day-coverage.md) and
[archive](../studies/archives/competition-purpose-cp238-settlement-day-coverage.zip).

## CP239: stopping versus skipping (13 December 2026)

[Registration](../configs/stop-or-skip.json) pins CP238 and its CP234
ledger. Independent implementations match all 864 traces and 72
report projections. The 432 skip traces match the pinned parent
exactly. Fifteen focused Python and eight Lean 4.19.0 checks passed.
The CP238 exact report, 16 focused Python and nine Lean checks
replayed on the parent. No source refresh or empirical inference.
[Results](stop-or-skip.md) and
[archive](../studies/archives/competition-purpose-cp239-stop-or-skip.zip).

## CP240: attempt-presence subsets (13 December 2026)

[Registration](../configs/attempt-presence-subsets.json) pins the CP238
and CP239 reports. A literal pairwise enumeration independently checks
every partition across 18 arms and 16 masks, the held CP239 endpoints,
all 576 single-flag erasures, and exact cross-rule aliases. Fourteen
focused Python tests and eleven standalone Lean 4.19.0 checks passed.
CP239's exact report, 15 Python and eight Lean checks replayed on the
parent. No empirical refresh or physical ledger change.
[Results](attempt-presence-subsets.md) and
[archive](../studies/archives/competition-purpose-cp240-attempt-presence-subsets.zip).

## CP241: one missing balance field (13 December 2026)

[Registration](../configs/missing-balance-fields.json) pins CP238–240.
Independent pairwise replay matches 1,440 partitions and the literal
cross-rule counts and witnesses, including all 288 held CP240
complete-balance partitions. Fifteen focused Python tests and eight
standalone Lean 4.19.0 checks passed. CP240's exact report, 14 Python
and eleven Lean checks replayed on the parent. No source refresh or
changes to a physical ledger. [Results](missing-balance-fields.md)
and [archive](../studies/archives/competition-purpose-cp241-missing-balance-fields.zip).

## CP242: mixed report field budgets (13 December 2026)

[Registration](../configs/mixed-report-field-budgets.json) pins CP238,
CP239 and CP241. Independent pairwise replay matches 2,304 partitions,
1,440 exact held CP241 projections including redundant fourth
balance cases, and all 8,064 immediate refinement comparisons.
Sixteen focused Python tests and eight standalone Lean 4.19.0
checks passed. CP241's exact report, 15 Python and eight Lean checks
replayed on the parent. No source refresh or physical ledger change.
[Results](mixed-report-field-budgets.md) and
[archive](../studies/archives/competition-purpose-cp242-mixed-report-field-budgets.zip).

## CP243: stop after the second failed claim (13 December 2026)

[Registration](../configs/second-failure-stop.json) pins CP238,
CP239 and CP242. Independent literal execution and pairwise
report replay agree on all 1,296 paths, 90 pooled partitions and
90 held conditional two-rule controls. Fifteen focused Python
tests and eight standalone Lean 4.19.0 checks passed. CP242's
exact report, 16 Python and eight Lean checks replayed on the
parent. No empirical source refresh. [Results](second-failure-stop.md)
and [archive](../studies/archives/competition-purpose-cp243-second-failure-stop.zip).

## CP244: three-rule disclosure budgets (14 December 2026)

[Registration](../configs/three-rule-disclosure-budgets.json) pins
CP238, CP239, CP242 and CP243. Independent pairwise replay matches
all 2,304 pooled partitions, the 90 held CP243 projections, the
2,304 conditional CP242 groups and exact target memberships, and
8,064 one-field refinements. Fifteen focused Python tests and
seven standalone Lean 4.19.0 checks passed. CP243's exact report,
15 Python and eight Lean checks replayed on the parent. No source
refresh or physical ledger change. [Results](three-rule-disclosure-budgets.md)
and [archive](../studies/archives/competition-purpose-cp244-three-rule-disclosure-budgets.zip).

## CP245: hidden claim-price menus (14 December 2026)

[Registration](../configs/hidden-price-menu.json) pins CP238, CP239,
CP243 and CP244. Independent literal replay agrees on all 36 pooled
projections and 108 exact known-menu controls under reconditioning.
Fifteen focused Python tests and seven Lean 4.19.0 checks passed.
CP244's exact report, 15 Python and seven Lean checks replayed on
the parent. No source refresh or physical ledger change.
[Results](hidden-price-menu.md) and
[archive](../studies/archives/competition-purpose-cp245-hidden-price-menu.zip).

## CP246: partial scheduled price disclosure (14 December 2026)

[Registration](../configs/partial-price-disclosure.json) pins CP238,
CP239, CP243 and CP245. Independent physical replay and pairwise
report grouping match all 192 partitions; CP245 hidden and known
endpoints match exact membership and target identities. Sixteen
focused Python tests and eight Lean 4.19.0 checks passed. CP245's
exact report, 15 Python and seven Lean checks replayed on the parent.
No source refresh or physical ledger change.
[Results](partial-price-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp246-partial-price-disclosure.zip).

## CP247: quote and ledger field tradeoffs (14 December 2026)

[Registration](../configs/cross-field-disclosure.json) pins CP238,
CP239, CP243, CP244 and CP246. Exact independent physical and
pairwise projection replay agrees on 12,288 partitions; 2,304
CP244 and 192 CP246 pinned class and target anchors pass. An
independent attainment and substitution solve matches the
minimum masks, frontiers and matched counterfactual counts.
Sixteen focused Python and eight standalone Lean 4.19.0 checks
passed. CP246's exact report, 16 Python and eight Lean checks
replayed on the parent. No source refresh or physical ledger change.
[Results](cross-field-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp247-cross-field-disclosure.zip).

## CP248: bounded error in a scheduled quote (14 December 2026)

[Registration](../configs/bounded-quote-error.json) pins CP238,
CP239, CP243 and CP247. Independent literal physical and
compatible-set replay matches all 34,992 signal cases in 90
scopes. All 54 no-quote or radius-zero membership endpoints
match CP247's pinned oracle and exact count vectors. Sixteen
focused Python and eight standalone Lean 4.19.0 checks passed.
CP247's exact report, 16 Python and eight Lean checks replayed
on the parent. No source refresh or physical ledger change.
[Results](bounded-quote-error.md) and
[archive](../studies/archives/competition-purpose-cp248-bounded-quote-error.zip).

## CP249: paired scheduled quote errors (14 December 2026)

[Registration](../configs/paired-quote-error.json) pins CP238,
CP239, CP243 and CP248. Independent literal physical and
compatible-set replay matches 151,632 reporting cases across
198 scopes. All 90 CP248 control profiles match exact membership
bitsets, digests and per-signal counts. Sixteen focused Python
and eight standalone Lean 4.19.0 checks passed. CP248's exact
report, 16 Python and eight Lean checks replayed on the parent.
No source refresh or physical ledger change.
[Results](paired-quote-error.md) and
[archive](../studies/archives/competition-purpose-cp249-paired-quote-error.zip).

## CP250: certifying a scheduled quote (14 December 2026)

[Registration](../configs/certified-scheduled-quote.json) pins
CP238, CP239, CP243, CP248 and CP249. Independent literal physical
and compatible-set replay matches 416,016 reporting cases across
378 scopes; all 198 CP249 exact target and signal profiles and
90 CP248 signal-profile controls match. Sixteen focused Python
and eight standalone Lean 4.19.0 checks passed. CP249's exact
report, 16 Python and eight Lean checks replayed on the parent.
No source refresh or physical ledger change.
[Results](certified-scheduled-quote.md) and
[archive](../studies/archives/competition-purpose-cp250-certified-scheduled-quote.zip).

## CP251: grant scope and closing cash buckets (14 December 2026)

[Registration](../configs/grant-scope-cash-buckets.json) pins
CP238, CP239, CP243, CP248, CP249 and CP250. Independent physical
and compatible-set replay matches 1,296 rows across 54 exact
partitions; 54 CP250 scope controls match exact memberships.
Sixteen focused Python and eight standalone Lean 4.19.0 checks
passed. CP250's exact report, 16 Python and eight Lean checks
replayed on the parent. No source refresh or physical ledger change.
[Results](grant-scope-cash-buckets.md) and
[archive](../studies/archives/competition-purpose-cp251-grant-scope-cash-buckets.zip).

## CP252: joint paid-total and closing-cash buckets (14 December 2026)

[Registration](../configs/joint-settlement-buckets.json) pins
CP238, CP239, CP243 and CP248–251. Independent literal physical
and compatible-set replay matches 1,296 rows across 162 main
and 108 exact-unpaid control partitions; all 54 paid-width-one
CP251 controls match exact memberships.
Sixteen focused Python and eight standalone Lean 4.19.0 checks
passed. CP251's exact report, 16 Python and eight Lean checks
replayed on the parent. No source refresh or physical ledger change.
[Results](joint-settlement-buckets.md) and
[archive](../studies/archives/competition-purpose-cp252-joint-settlement-buckets.zip).

## CP253: occurrence bit and unnamed paid count (14 December 2026)

[Registration](../configs/unnamed-payment-count.json) pins
CP238, CP239, CP243 and CP248–252. Independent literal physical
and compatible-set replay matches 1,296 rows across 360 exact
partitions; all 90 CP252 no-new-field anchors match exact
digests and held membership bits.
Sixteen focused Python and eight standalone Lean 4.19.0 checks
passed. CP252's exact report, 16 Python and eight Lean checks
replayed on the parent. No source refresh or physical ledger change.
[Results](unnamed-payment-count.md) and
[archive](../studies/archives/competition-purpose-cp253-unnamed-payment-count.zip).

## CP254: unnamed paid-amount composition (14 December 2026)

[Registration](../configs/unnamed-payment-composition.json) pins the
CP253 parent and transitive raw inputs. Independent settlement and
compatible-set replay matches 1,296 rows across 324 partitions, and
108 CP253 profiles match exact digests and membership bits.
Sixteen focused Python and eight standalone Lean 4.19.0 checks passed.
CP253's exact report, 16 Python and eight Lean checks replayed on the
parent. No empirical source refresh or physical ledger change.
[Results](unnamed-payment-composition.md) and
[archive](../studies/archives/competition-purpose-cp254-unnamed-payment-composition.zip).

## CP255: coarse unnamed payment signals (14 December 2026)

[Registration](../configs/coarse-payment-signals.json) pins CP254 and
transitive raw inputs. Independent settlement and report replay matches
1,296 records across 1,134 partitions; 162 CP254 anchor profiles match
full exact digests and membership bits. Sixteen focused Python and
eight standalone Lean 4.19.0 checks passed. CP254's exact report, 16
Python and eight Lean checks replayed on the parent. No source refresh
or physical ledger change.
[Results](coarse-payment-signals.md) and
[archive](../studies/archives/competition-purpose-cp255-coarse-payment-signals.zip).

## CP256: expanded price support and largest payment (14 December 2026)

[Registration](../configs/expanded-menu-payment-support.json) pins
CP255, transitive traces and all 27 sorted menus. Independent settlement
and report replay matches 11,664 expanded and 1,296 held histories in
144 partitions; 72 exact CP255 membership anchors and 72 restriction
checks pass. Sixteen focused Python and eight standalone Lean 4.19.0
checks passed. CP255's exact report, 16 Python and eight Lean checks
replayed on the parent. No source refresh or held ledger change.
[Results](expanded-menu-payment-support.md) and
[archive](../studies/archives/competition-purpose-cp256-expanded-menu-payment-support.zip).

## CP257: outsider-menu coverage (14 December 2026)

[Registration](../configs/outsider-menu-coverage.json) pins CP256 and
all 24 added menus. Independent literal restrictions and membership
loss columns match 10,872 block/subset checks across 36 blocks. Exact
held/expanded parent partitions and 36 full-support loss membership
vectors replay. Sixteen focused Python and eight standalone Lean
4.19.0 checks passed. CP256's exact report, 16 Python and eight Lean
checks replayed on the parent. No source refresh or physical change.
[Results](outsider-menu-coverage.md) and
[archive](../studies/archives/competition-purpose-cp257-outsider-menu-coverage.zip).

## CP258: minimum outsider portfolios (14 December 2026)

[Registration](../configs/minimum-outsider-portfolios.json) pins CP257
loss masks and CP256 physical and exact partition receipts. Independent
cardinality enumeration and disjoint-group certificates agree with
branch search in all four instances across 36 blocks. Exact loss
memberships and literal lexical portfolio/necessity checks pass.
Sixteen focused Python and eight standalone Lean 4.19.0 checks passed.
CP257's exact report, 16 Python and eight Lean checks replayed on parent.
[Results](minimum-outsider-portfolios.md) and
[archive](../studies/archives/competition-purpose-cp258-minimum-outsider-portfolios.zip).

## CP259: one-menu deletion robustness (14 December 2026)

[Registration](../configs/one-menu-removal.json) pins CP258, CP257
loss masks and CP256 physical and exact partition receipts.
Independent enumeration agrees on five distinct demand instances
and all tied optima. In 36 arms the local and joint common portfolios
match exact row loss memberships on 912 literal deletion/restriction
checks. Sixteen focused Python and eight standalone Lean 4.19.0
checks passed. CP258 exact report, Python and Lean replayed on parent.
[Results](one-menu-removal.md) and
[archive](../studies/archives/competition-purpose-cp259-one-menu-removal.zip).

## CP260: outsider-menu omission capacity (14 December 2026)

[Registration](../configs/menu-omission-capacity.json) pins CP259
first-payee ambiguity. Two exact solvers agree on all minima and ties
in 148 cases (17 distinct demand sets), including 72 local and one
common parent anchor. The nine known/exact-width cases independently
replay 486 distinct literal physical restrictions. Sixteen focused
Python and eight Lean 4.19.0 checks verify the archive. Lean proves
finite witness counting and capacity bounds, not Python optima.
[Results](menu-omission-capacity.md) and
[archive](../studies/archives/competition-purpose-cp260-menu-omission-capacity.zip).

## CP261: whole price-family omissions (14 December 2026)

[Registration](../configs/correlated-menu-omissions.json) pins CP260.
Two exact solvers agree on all 111 minima and ties (15 raw instances).
The 36 individual-removal membership anchors match CP260; nine known
exact-width cases verify 197 distinct literal report restrictions.
Sixteen Python and eight Lean 4.19.0 checks replay. Lean establishes
distinct group witnesses and separates single-family from simultaneous
loss, rather than proving the Python search.
[Results](correlated-menu-omissions.md) and
[archive](../studies/archives/competition-purpose-cp261-correlated-menu-omissions.zip).

## CP262: simultaneous price-family omissions (14 December 2026)

[Registration](../configs/paired-menu-omissions.json) pins CP261.
Two exact solvers agree across 37 optima and all their ties, with
five distinct raw instances. The 72 CP261 portfolio anchors match
and nine known exact-width cases verify 312 distinct literal
restrictions over sham, single and paired omissions. Sixteen
Python and eight Lean 4.19.0 checks replay. Lean proves logical
union and conditional witness results, not numeric optimization.
[Results](paired-menu-omissions.md) and
[archive](../studies/archives/competition-purpose-cp262-paired-menu-omissions.zip).

## CP263: clause certificates for paired omissions (14 December 2026)

[Registration](../configs/menu-clause-certificates.json) pins both
parent reports and implementations. CP262's 16 Python and eight Lean
checks replayed. Two CP263 implementations agree in 97 conditions and
both synthetic eight-selection truth tables. Sixteen focused Python
tests and eight Lean 4.19.0 declarations audit exact replay and the
subset characterization, not Python correctness by formal proof.
[Results](menu-clause-certificates.md) and
[archive](../studies/archives/competition-purpose-cp263-menu-clause-certificates.zip).

## CP264: neighboring price-band cuts (14 December 2026)

[Registration](../configs/price-band-edge-sensitivity.json) pins
CP261 through CP263. CP263 focused replay passed. Two independent
implementations agree in 25 cut-by-mask cases and 50 optimal sets
including complete ties. The 486 distinct literal outsider-menu
restrictions match the fixed-parent trace masks. Sixteen Python tests
and eight Lean 4.19.0 declarations verify exact replay and local
support lemmas, not the numerical search by formal proof.
[Results](price-band-edge-sensitivity.md) and
[archive](../studies/archives/competition-purpose-cp264-price-band-edge-sensitivity.zip).

## CP265: partial maximum-six transfer (14 December 2026)

[Registration](../configs/partial-band-transfer.json) pins
CP261 through CP264. CP264 focused replay passed; each endpoint
reproduces all 36 physical arms. Two independent implementations
agree in 320 family-by-transfer cases and 640 complete exact
optimal sets. The 588 distinct literal restrictions and 960
family-edge checks pass. Sixteen Python tests and eight Lean
4.19.0 declarations verify replay and support/chain lemmas, not
the enumerator by formal proof.
[Results](partial-band-transfer.md) and
[archive](../studies/archives/competition-purpose-cp265-partial-band-transfer.zip).

## CP266: fixed portfolio and adaptive repair (14 December 2026)

[Registration](../configs/fixed-transfer-portfolio.json) pins
CP261 through CP265. CP265 focused replay passed. Two independent
implementations agree for 650 slots and four objectives with all
ties (69 distinct raw clause inputs); 640 inherited adaptive sizes
and ties match. Sixteen Python tests and eight Lean 4.19.0 checks
verify exact replay and fixed/adaptive and recruitment lemmas, not
the enumerator by formal proof.
[Results](fixed-transfer-portfolio.md) and
[archive](../studies/archives/competition-purpose-cp266-fixed-transfer-portfolio.zip).

## CP267: partial transfer disclosure (14 December 2026)

[Registration](../configs/partial-transfer-disclosure.json) pins
CP266 and its ancestor loaders. CP266 focused replay passed.
Independent exact methods agree in 7,290 labeled fibers (217
clause unions), with both CP266 endpoints and all tied minima;
1,920 cover-edge checks passed. Sixteen Python tests and eight
Lean 4.19.0 checks verify replay and generic information-refinement
and endpoint claims, not formal correctness of the enumerator.
[Results](partial-transfer-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp267-partial-transfer-disclosure.zip).

## CP268: active, reserve and switching frontiers (14 December 2026)

[Registration](../configs/active-reserve-switching.json) pins
CP267 and its ancestor loaders. CP267 focused replay passed.
Independent exact methods agree in 144 slots (74 feasible and
70 infeasible), 70 bounded roster inputs and 3,774 feasible
ordered pairs with exact point counts and tie digests. Sixteen
Python tests and eight Lean 4.19.0 checks verify replay and
reserve/zero-switch lemmas, not formal validity of the enumerator.
[Results](active-reserve-switching.md) and
[archive](../studies/archives/competition-purpose-cp268-active-reserve-switching.zip).

## CP269: single-label reserve weight perturbations (14 December 2026)

[Registration](../configs/weighted-reserve-cost.json) pins CP268
and its ancestor loaders. CP268 focused replay passed. Two exact
methods agree across 64 cap scopes times 49 weight arms, 43
bounded roster inputs and 172,774 weighted pair evaluations.
All physical unit census anchors match CP268. Sixteen Python tests
and eight Lean 4.19.0 checks verify replay and generic weighted
reserve lower bounds and one-label comparisons, not formal
correctness of the enumerator.
[Results](weighted-reserve-cost.md) and
[archive](../studies/archives/competition-purpose-cp269-weighted-reserve-cost.zip).

## CP270: inclusion-minimal reserve coverage (14 December 2026)

[Registration](../configs/minimal-reserve-coverage.json) pins
CP269 and its ancestor loaders. CP269 focused replay passed.
Independent exact methods agree in five fixed antichain inputs,
66 within-reserve roster inputs, and 108 reserve-level tests
across 60 conditions. Unit global rosters match CP268. Sixteen
Python tests and eight Lean 4.19.0 checks verify replay and
generic feasibility equivalence conditional on complete minimal
coverage, not formal correctness of the enumerator.
[Results](minimal-reserve-coverage.md) and
[archive](../studies/archives/competition-purpose-cp270-minimal-reserve-coverage.zip).

## CP271: uneven activation loads (14 December 2026)

[Registration](../configs/uneven-activation-load.json) pins CP270.
CP270 focused replay passed. Two exact implementations compare 1,470
weighted conditions and 2,646 reserve cases with all one-below caps
infeasible. Nine focused Python tests and seven generic Lean 4.19.0
checks do not establish numerical enumerator correctness in Lean.
[Results](uneven-activation-load.md) and
[archive](../studies/archives/competition-purpose-cp271-uneven-activation-load.zip).

## CP272: activation repair frontiers (14 December 2026)

[Registration](../configs/activation-repair-frontier.json) pins CP271,
whose focused Python and Lean replay passed. Two implementations compare
2,646 reserve tests and 144 shared-repair budget slots. Eleven focused
Python and seven Lean 4.19.0 checks verify the finite replay and generic
repair lemmas separately.
[Results](activation-repair-frontier.md) and
[archive](../studies/archives/competition-purpose-cp272-activation-repair-frontier.zip).

## CP273: simultaneous activation loads (14 December 2026)

[Registration](../configs/simultaneous-activation-load.json) pins CP272,
whose focused Python and Lean replay passed. Two implementations compare
270 arms, 486 reserve cases and 264 equal-cap stock minimum comparisons.
Nine focused Python and seven Lean 4.19.0 checks verify the finite replay
and conditional generic bounds separately.
[Results](simultaneous-activation-load.md) and
[archive](../studies/archives/competition-purpose-cp273-simultaneous-activation-load.zip).

## CP274: all-pair activation screen (14 December 2026)

[Registration](../configs/all-pair-activation-screen.json) pins CP273,
whose focused Python and Lean replay passed. Two implementations compare
8,280 pair arms and 14,904 equal-cap reserve cases; 120 pinned CP273 arm
controls agree. Eight focused Python and seven Lean 4.19.0 checks verify
the finite replay and generic scope separately.
[Results](all-pair-activation-screen.md) and
[archive](../studies/archives/competition-purpose-cp274-all-pair-activation-screen.zip).

## CP275: activation gap diagnosis (14 December 2026)

[Registration](../configs/activation-gap-diagnosis.json) pins CP274.
All 30 CP274 scope digests reproduced. Two implementations compare the
1,064 gap-case fibers. Eight focused Python and seven Lean 4.19.0 checks
verify finite replay and generic overload facts separately.
[Results](activation-gap-diagnosis.md) and
[archive](../studies/archives/competition-purpose-cp275-activation-gap-diagnosis.zip).

## CP276: activation clause necessity (14 December 2026)

[Registration](../configs/activation-clause-necessity.json) pins CP275,
whose focused Python and Lean replay passed. Two implementations compare
34,048 uncapped minima or dead clauses across 1,064 fibers. Eight focused
Python and seven Lean 4.19.0 checks verify the finite replay and generic
clause properties separately.
[Results](activation-clause-necessity.md) and
[archive](../studies/archives/competition-purpose-cp276-activation-clause-necessity.zip).

## CP277: permanent stock swaps (14 December 2026)

[Registration](../configs/permanent-stock-swaps.json) pins and fully replays
CP276. Two implementations compare 9,336 swap candidates at two caps
across the same 640 gap cases. Eight focused Python and seven Lean 4.19.0
checks verify the finite replay and generic feasibility separately.
[Results](permanent-stock-swaps.md) and
[archive](../studies/archives/competition-purpose-cp277-permanent-stock-swaps.zip).

## CP278: alternative equal-size swaps (15 December 2026)

[Registration](../configs/alternative-stock-swaps.json) pins and fully
replays CP277. Two implementations compare 87,080 swaps and 6,024
additions at two caps across the same 640 gap cases. Eight focused Python
and seven Lean 4.19.0 checks verify the finite replay and generic
feasibility separately.
[Results](alternative-stock-swaps.md) and
[archive](../studies/archives/competition-purpose-cp278-alternative-stock-swaps.zip).

## CP279: forced removal coverage (15 December 2026)

[Registration](../configs/forced-removal-coverage.json) pins and fully
replays CP278. Independent structural checks compare 9,336 removals;
1,280 forced marked-label cases receive two cap checks. Eight focused
Python and seven Lean 4.19.0 checks verify finite replay and generic
coverage separately.
[Results](forced-removal-coverage.md) and
[archive](../studies/archives/competition-purpose-cp279-forced-removal-coverage.zip).

## CP280: forced-loss waiver counts (15 December 2026)

[Registration](../configs/forced-loss-waiver-counts.json) pins and fully
replays CP279. Independent enumerations compare 8,512 minima after both
forced losses at both caps on two clause bases. Eight focused Python and
seven Lean 4.19.0 checks verify the finite replay and generic scope.
[Results](forced-loss-waiver-counts.md) and
[archive](../studies/archives/competition-purpose-cp280-forced-loss-waiver-counts.zip).

## CP281: conditional live demand (15 December 2026)

[Registration](../configs/conditional-live-demand.json) pins and fully
replays CP280. Two enumerations compare 25,536 minima at four caps
and three clause bases. Eight focused Python and seven Lean 4.19.0
checks verify the finite replay and generic scope.
[Results](conditional-live-demand.md) and
[archive](../studies/archives/competition-purpose-cp281-conditional-live-demand.zip).

## CP282: cross-basis regret (15 December 2026)

[Registration](../configs/cross-basis-regret.json) pins CP281 and verifies
every CP281 scope digest. Exact cross-scores and optimizer intersections
cover 8,512 rows; the 24 positive minimax cases receive full independent
subset enumeration. Eight focused Python and seven Lean 4.19.0 checks
verify finite replay and generic scope.
[Results](cross-basis-regret.md) and
[archive](../studies/archives/competition-purpose-cp282-cross-basis-regret.zip).

### CP282 hosted replay split (15 December 2026)

On the first CP282 push the combined CP166+ lane reached its 810-second
command limit after completing CP281. The exact local replay passed.
CI now independently requires CP166–270 and CP271 onward, without
changing the archives, required tests, or per-job time limits. The
`latest` and `recent` command-line aggregates remain available. The
combined core job checks that both lanes (and the other three Python
archive lanes) succeeded before running core tests.

## CP283: score-blind tiebreakers (15 December 2026)

[Registration](../configs/score-blind-tiebreaks.json) fixes all five
selectors before replay. Both CP281 and CP282 ordered scope hashes match
across 8,512 rows. The independent selector and streaming receipt audit
check 57,400 optimizer memberships and 85,120 decisions. Eight focused
Python and seven Lean 4.19.0 checks separate exact model output from
generic feasibility and regret lemmas.
[Results](score-blind-tiebreaks.md) and
[archive](../studies/archives/competition-purpose-cp283-score-blind-tiebreaks.zip).

## CP284: mistaken marked-label inputs (15 December 2026)

[Registration](../configs/mistaken-marks.json) freezes true feasibility and
CP283 optimization envelopes. Exact upstream bytes reproduce; a separate
literal receipt audit verifies 2,128,000 decisions across 8,512 rows.
Eight focused Python and seven Lean 4.19.0 checks verify the finite result
and generic bounds separately.
[Results](mistaken-marks.md) and
[archive](../studies/archives/competition-purpose-cp284-mistaken-marks.zip).

## CP285: two-mark consistency and ranking (15 December 2026)

[Registration](../configs/two-mark-repair.json) fixes the three
selectors and the CP284 candidate rosters. Both activation rules choose
the same plan in every 425,600 matched selections. The exact upstream
report, all-pair repair oracle, and 1,276,800 decisions audit the finite
result; eight focused Python tests and eight Lean 4.19.0 declarations
separate finite checks and generic reasoning.
[Results](two-mark-repair.md) and
[archive](../studies/archives/competition-purpose-cp285-two-mark-repair.zip).

## CP286: worst activation regret (15 December 2026)

[Registration](../configs/activation-regret.json) fixes level and regret
rankings within exact CP285 rosters. Both ordered digest chains and the
upstream report match. Literal oracle and independent receipts verify
1,702,400 decisions, including full optimizer-set relations, and eight
focused Python tests and eight Lean 4.19.0 declarations check the finite
result and generic bounds separately.
[Results](activation-regret.md) and
[archive](../studies/archives/competition-purpose-cp286-activation-regret.zip).

### CP286 historical Python lane split (15 December 2026)

The first CP286 push completed the newest Python archive lane and Lean,
but GitHub cancelled the historical CP063–160 lane at its 15-minute limit.
CP160 had printed its result, but the job did not finish, and the combined
gate correctly rejected it. The exact local historical replay passed.
CI now independently requires CP063–140 and CP141–160 with the same
time limits. The existing historical job name remains assigned to the
first lane; the new lane is also required by the combined guard.
The old `late`, `recent` and `latest` CLI aggregates are unchanged.
No archived bytes, study results, or replay tests were removed.

## CP287: partial activation-floor subtraction (15 December 2026)

[Registration](../configs/partial-floor.json) fixes the exact rational
interval and all CP286 rosters. CP286 preflight passed. Independent
rational ranking and the integer evaluator match all 425,600 ranked
reports on 1,276,800 strata, including both endpoint minimizing sets.
Eight focused Python tests and eight audited Lean 4.19.0 declarations
separate finite results from generic affine order.
[Results](partial-floor.md) and
[archive](../studies/archives/competition-purpose-cp287-partial-floor.zip).

### CP287 hosted newest replay split (15 December 2026)

The first CP287 hosted newest lane printed CP286 then reached its
810-second replay limit (exit 124). The exact local lane ran all 17
archives successfully. CI now runs CP271–282 and CP283 onward in
separate required jobs with the same limits and no archived bytes or
verification removed. The prior newest check name remains on the
first lane; the combined core guard also requires the new lane.
The `latest-tail`, `latest`, `recent` and `late` CLI aggregates are
preserved.

## CP288: public mark weights (15 December 2026)

[Registration](../configs/weighted-floor.json) fixes the three schedules,
matched rosters, and common rational grid before computation. CP287
preflight passed. The integer and independent Fraction evaluators
agree on 638,400 ranks, 2,051,944 arrangement strata and 3,192,000
common-grid selections, with no transition at the 68,372 strict
interior crossing occurrences. Eight focused Python tests and eight
audited Lean 4.19.0 checks verify finite controls and generic bounds
respectively. [Results](weighted-floor.md) and
[archive](../studies/archives/competition-purpose-cp288-weighted-floor.zip).

### CP289 preventive split of the newest Python lane

CP288's verified hosted newest Python step took 745 seconds of its
810-second replay limit (job 152457628077, exact CP288 push). CP289
adds another full replay. CI now runs CP283–286 and CP287 onward
as separate required jobs at the same limits, with no archive or
verification removed. The existing job name covers the first portion.
The combined guard requires both. The `latest-tail-new`,
`latest-tail`, `latest`, `recent` and `late` CLI aggregates remain.

## CP289: same histogram, reassigned labels (15 December 2026)

[Registration](../configs/label-weight.json) fixes matched −2 rosters,
equal weight histograms, transport control and common weight grid.
CP288 focused preflight passed. The integer and independent Fraction
rankers agree on 638,400 ranks, 1,990,928 exact strata and 3,192,000
grid decisions. All 37,864 half crossings are inactive. Forty-eight
transport cases replay and all 240 transported picks agree. Eight
focused Python tests and eight audited Lean 4.19.0 declarations are
separate from the finite results. [Results](label-weight.md) and
[archive](../studies/archives/competition-purpose-cp289-label-weight.zip).

## CP290: report and fiber loss changes (15 December 2026)

[Registration](../configs/paired-delta.json) pins six controls, a held-out
two-arm complementary pair and the common grid. Focused CP289 preflight
passed. The two exact implementations agree on 851,200 ranks, 2,661,488
strata and 4,256,000 common-grid evaluations. Paired signed-change tables
reconcile to exact marginals and the CP289 controls match, including
transport. Eight focused Python tests and eight audited Lean 4.19.0
checks separate finite outcomes from arithmetic and bound facts.
[Results](paired-delta.md) and
[archive](../studies/archives/competition-purpose-cp290-paired-delta.zip).

## CP291: complete worst-report sets (15 December 2026)

[Registration](../configs/worst-support.json) fixes the three complementary
schedule pairs, same report universe, and common rational grid before
evaluation. Focused CP290 preflight passed. Independent exact ranking
and worst-set checks verify 638,400 ranks, 2,015,048 strata and
3,192,000 grid decisions, matching all CP290 paired signed deltas and
the transport control. Eight focused Python tests and eight audited
Lean 4.19.0 checks distinguish finite support checks from the general
bracket and range statements. [Results](worst-support.md) and
[archive](../studies/archives/competition-purpose-cp291-worst-support.zip).

### CP291 split after the local aggregate replay timeout

The prior newest replay lane completed CP290, then hit the 810-second
command limit locally (exit 124). The targeted complete CP291 replay
had already passed. CI now runs CP287–289 and CP290 onward in separate
required jobs at the same limits, with no archive or checks removed.
The existing job name covers the first portion. The combined guard
requires both. The `latest-new-inc`, `latest-tail-new`, `latest-tail`,
`latest`, `recent` and `late` CLI aggregates are retained.

## CP292: sparse report audit certificates (15 December 2026)

[Registration](../configs/sparse-audit.json) fixes the same paired
score arrays, report support, five-report budgets, positive control
and omitted-loss cap before the main replay. CP291 focused preflight
passed. The two exact computations reconcile 638,400 ranks,
3,192,000 grid decisions and 63,840 paired comparisons. Six audit
arms per comparison preserve interval coverage in all 383,040 cases.
Eight focused Python tests and eight audited Lean 4.19.0 declarations
verify finite controls and conditional arithmetic separately.
[Results](sparse-audit.md) and
[archive](../studies/archives/competition-purpose-cp292-sparse-audit.zip).

## CP293: report-specific plan screens (15 December 2026)

[Registration](../configs/plan-screen.json) fixes the information,
repair subsets, budget and stop ceiling. CP292 focused preflight
passed. The initial Fraction-heavy oracle timed out without emitting
a report; equivalent cross-products of separately computed literal
gross cells passed within the original time limit. Every inherited
optimizer survived; all three interval arms agree casewise with the
unmodified CP292 audit. Eight focused Python tests and eight audited
Lean 4.19.0 declarations verify controls and conditionals separately.
[Results](plan-screen.md) and
[archive](../studies/archives/competition-purpose-cp293-plan-screen.zip).

### CP293 preventive split of the newest Python lane

The CP292 exact aggregate lane took 573.9 seconds locally; the
CP293 stand-alone replay takes about 220 seconds before contention.
That leaves less than 16 seconds under the 810-second limit.
Keep the existing job for CP290–292 and require a separate CP293+
job with the same cap. Preserve the `latest-current` and earlier
aggregate CLI selectors, all archive pins and the combined guard.

## CP294: tighter floors and equal-budget cap worklists (15 December 2026)

[Registration](../configs/floor-frontier.json) fixes the same cohort,
exact controls, repair order, sample and query ledgers. CP293 focused
preflight passed. The full replay checked 638,400 ranks, 3,192,000
grid decisions and 63,840 paired comparisons. Independent literal
scoring audited 72,000 predetermined decisions. Coarse controls
reconcile exactly; neither sharper caps nor the matched-budget
worklist altered any final interval. Eight focused Python tests and
eight standalone Lean 4.19.0 declarations verify distinct pieces.
[Results](floor-frontier.md) and
[archive](../studies/archives/competition-purpose-cp294-floor-frontier.zip).

## CP295: equal-budget extra report disclosures (15 December 2026)

[Registration](../configs/frozen-disclosure.json) freezes the matched
roster, baseline and three equal budgets before recording results.
Exact CP294 Python and Lean preflight passed. The full model replay
took about 158 seconds and preserved 63,840 matched control comparisons.
A literal oracle checked 1,440 fixed-sample pairs, eight focused Python
controls test selection and intervals, and eight Lean 4.19.0 declarations
cover generic soundness and nested disclosure. The full-census
nonzero effects remain uncertified in both sparse policies.
[Results](frozen-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp295-frozen-disclosure.zip).

### Bound the newest Python replay lanes

The previous CP293–294 combined lane took 636.30 seconds in the
local exact-tree run. Appending CP295's roughly 158-second focused
replay leaves about 16 seconds under the 810-second limit before
contention. Keep a required lane for CP293–294 and add a separate
CP295+ required lane, both under the same cap. Preserve the
`latest-screen` and older aggregate selectors, all archive pins and
the combined success guard.

## CP296: sequential report selection (15 December 2026)

[Registration](../configs/sequential-disclosure.json) fixes the three
policies, two cap-information tiers, budgets and operation ceilings.
CP295 exact Python and Lean preflight passed. The main replay completed
in about 170 seconds, reproduced all CP295 result bytes and checked
63,840 pairs. Independent literal selection and interval arithmetic
checked 2,880 predetermined pair-tier inputs. Eight focused Python
controls and eight Lean 4.19.0 declarations separate conditional
soundness and charging from finite policy comparisons. The
workflow retains all existing archive lanes and limits.
[Results](sequential-disclosure.md) and
[archive](../studies/archives/competition-purpose-cp296-sequential-disclosure.zip).

## CP297: freeze the same starting score (15 December 2026)

[Registration](../configs/feedback-isolation.json) fixes the matched
policies, two cap-information tiers, budgets and operation ceilings.
CP296 exact Python and Lean preflight passed. The main replay completed
in about 175 seconds, reproduced all CP296 result bytes and checked
63,840 pairs. Independent literal selection and interval arithmetic
checked 2,880 predetermined pair-tier inputs. Eight focused Python
controls and eight Lean 4.19.0 declarations distinguish conditional
first-draw parity, nonanticipation and counterexamples from the
finite findings. Archive shard boundaries and limits are unchanged.
[Results](feedback-isolation.md) and
[archive](../studies/archives/competition-purpose-cp297-feedback-isolation.zip).

## CP298: pool removal versus revealed-loss feedback (15 December 2026)

[Registration](../configs/pool-feedback.json) locks policy inputs,
equal budgets, matched cap tiers and exact operation ceilings before
recording. CP297 exact Python and Lean preflight passed. The main
isolated replay took about 198 seconds (under 300), reproduced the
exact CP297 result and agreed with a literal scorer and interval
corner evaluator on 2,880 predetermined case-tier inputs. Reconciled
all 180 reported strata against CP297 for retained arms and combined
contrasts. Eight focused Python tests and 600 separate deterministic
oracle cases check the implementation; eight Lean declarations and
three Lean examples document conditional claims. No archive shards,
caps or workflow requirements were changed.
[Results](pool-feedback.md) and
[archive](../studies/archives/competition-purpose-cp298-pool-feedback.zip).

## CP299: compare recommendations at shared prefixes (15 December 2026)

[Registration](../configs/shared-prefix.json) fixes the prefix depths,
initial information, cap tiers, protected operation ceilings and
literal-sample rule. CP298 exact focused Python and Lean preflight
passed. The main isolated replay took about 227 seconds (under 300),
reproduced CP298 result bytes, and matched independent literal checks
on 8,640 distinct prefixes in 2,880 case-tier inputs. Eight focused
Python tests, four independent synthetic controls, eight Lean
conditional declarations and three examples cover acquisition scope
and input/charging invariants.

CP298's final exact CP295–298 lane took 724.281 seconds locally.
Appending CP299's approximately 227-second replay would exceed the
810-second lane cap. Keep CP295–298 as a required head lane, and
add a separate required CP299+ lane. Both keep the 810-second cap,
and the combined job fails closed on either lane. The original
`latest-observe` aggregate selector and all prior pins are retained.
[Results](shared-prefix.md) and
[archive](../studies/archives/competition-purpose-cp299-shared-prefix.zip).

## CP300: reserved cap widening (15 December 2026)

[Registration](../configs/cap-margin.json) fixes the hash reserve,
literal subsample, cap shifts, histories and budgets before recording.
Exact CP299 Python and Lean preflight passed. The main isolated replay
took about 214 seconds and reproduced CP299's exact result. The
independent literal checker matched 2,160 history-arm evaluations.
Eight focused Python tests and the independent synthetic controls
exercise exact caps and outcomes, and eight Lean declarations and
three Lean examples document fixed-panel limitations. No workflows,
historical pins, timeouts or shard selectors changed.
[Results](cap-margin.md) and
[archive](../studies/archives/competition-purpose-cp300-cap-margin.zip).

### CP300 hosted replay lane follow-up

The exact CP300 push passed its new CP299–300 replay and the Lean
job. GitHub Actions run 49673108821 recorded exit 124 in the
historical CP295–298 lane after CP295–297 replayed successfully; the
combined job correctly failed closed. Split that historical job into
CP295–297 and CP298, both required and both with the original 810-second
limit. Preserve the old `latest-observe-head` and `latest-observe`
aggregate commands. Study files, archive pins and caps are unchanged.

## CP301: fixed-size cap rotations (16 December 2026)

[Registration](../configs/cap-rotation.json) fixes the inherited
reserve, seven arms, circular translation, matched histories,
literal audit and operation ceilings before the main replay. CP300
exact focused Python and Lean preflight passed. The main isolated
replay took about 225 seconds, reproduced CP300's exact output and
matched the literal oracle on 5,040 evaluations. Eight focused
Python tests, independent controls, eight Lean declarations and
three Lean examples validate the stated scopes. Existing workflows,
caps and shard selectors are unchanged.
[Results](cap-rotation.md) and
[archive](../studies/archives/competition-purpose-cp301-cap-rotation.zip).

## CP302: joint support across a fixed placement family (16 December 2026)

[Registration](../configs/placement-family.json) fixes the eleven
placements, three controls, CP301 reserve and literal subsample.
Exact CP301 Python and Lean preflight passed. The isolated main
replay took about 236 seconds and reproduced CP301 bytes exactly;
10,080 literal arm checks and the inherited correspondence audit
matched. Eight focused Python tests and independent controls,
eight Lean declarations and three examples cover joint support,
hull attainment, and the difference between some and all.

CP299–301 took 660.074 seconds in the prior exact local lane.
Adding CP302 would exceed the 810-second bound. Keep CP299–301
as a required head lane, place CP302+ in its own required lane,
and preserve the original `latest-prefix` and all earlier
aggregate selectors. Both jobs have the original limit, and the
combined job fails closed on either lane.
[Results](placement-family.md) and
[archive](../studies/archives/competition-purpose-cp302-placement-family.zip).

### CP302 hosted historical-lane follow-up

The exact CP302 push passed its placement replay and Lean job.
GitHub Actions run 49702750674 recorded exit 124 in the CP299–301
historical lane after CP299 and CP300 passed. The combined job
correctly failed closed. Split the historical lane into CP299–300
and CP301, both required and both with the original 810-second
limit. Preserve `latest-prefix-head` and `latest-prefix` as aggregate
commands. Study, archive and proof pins are unchanged.

### CP302 runtime-only follow-up

After the historical lane split, the exact repair run 49706670257
passed both new historical partitions but CP302 itself twice
reached the 300-second subprocess limit. Profiling on the authorized
cloud showed repeated exact dependency loads in the nested replay.
Reuse those results only within fresh source-byte-pinned CP277–280
module instances for the same root. Their first load and every
report-byte check remain in place. The CP302 registration, proof
payload and report bytes are unchanged. No workflow, time limit
or coverage change. The local optimized replay produced the
identical CP302 report in about 159 seconds (the original local
replay took about 236). Added tests for scope, eviction, SHA
mismatch, exceptions and corrupted parent input.

## CP303: fixed placement subsets and hindsight witnesses (16 December 2026)

[Registration](../configs/placement-cover.json) fixes four subsets,
the CP302 full placement family and inherited literal sample before
main recording. The runtime-fixed CP302 focused Python and Lean
preflight passed. The first CP303 invocation failed closed at its
observational hook before any numerical results; matching the
complete anchor line corrected it without changing registration.
The resulting isolated replay took about 170 seconds, matched CP302
report bytes, and agreed with 7,200 literal view checks and all
1,440 hindsight comparator evaluations. Eight focused Python tests
and independent controls, eight Lean declarations and three Lean
examples passed. All workflow jobs, previous pins and caps are
unchanged.
[Results](placement-cover.md) and
[archive](../studies/archives/competition-purpose-cp303-placement-cover.zip).

## CP304: a shared sparse library on held-out case keys (16 December 2026)

[Registration](../configs/sparse-library.json) freezes the case split,
positions, objective and comparisons. Exact focused CP303 Python and
Lean preflight passed. The first main replay completed in 177.015
seconds with the unchanged CP303 report and independently reconstructed
training scores for all 957 candidate libraries. The inherited audit
has zero held-out histories; no held-out hindsight result is reported.
Eight focused Python tests and independent fixture checks include a
post-result literal reconstruction of all seven recorded held-out
witnesses. Eight Lean declarations and three additional examples
passed with warnings treated as errors. Existing archive pins, CI
shards and limits are unchanged.
[Results](sparse-library.md) and
[archive](../studies/archives/competition-purpose-cp304-sparse-library.zip).

## CP305: omission-structure transfer (16 December 2026)

[Registration](../configs/structure-transfer.json) freezes both
held-structure folds and the tag/prefix audit, all 1,584
training candidate scores and both same-budget comparators.
Exact focused CP304 Python and Lean preflight passed. The sole
CP305 replay took 193.281 seconds, reproduced CP304's exact
report, and matched independent literal checks of the training
scores, audit roster, all 152,064 audit subsets and their views.
Eight focused Python tests and independent controls, eight Lean
declarations and three examples passed. The audit is nonempty
but covers one tag throughout and did not hit a learned failure.

The exact CP304 hosted placement step took 707 seconds with an
810-second cap. Even the measured local increment of 193.281
seconds exceeds that margin. Keep the existing named job for
CP302–304, add one required CP305-and-newer job, and preserve
the backward-compatible latest-placement aggregate. Tests check
coverage remains a partition and missing boundaries fail closed.
[Results](structure-transfer.md) and
[archive](../studies/archives/competition-purpose-cp305-structure-transfer.zip).

## CP306: budget infeasibility versus avoidable joint misses (16 December 2026)

[Registration](../configs/budget-misses.json) freezes the CP305
census and comparator libraries, the budget partition and all 12
audit strata before the main replay. Exact focused CP305 Python
and Lean preflight passed. The sole CP306 replay ran in 226.532
seconds, reproduced CP305's exact report and agreed with independent
roster and literal checks over 152,064 budgeted subsets. Eight
focused Python tests and independent controls, eight Lean
declarations and three examples passed. The prior CP305 transfer
job took 145 seconds on GitHub Actions, leaving room under the existing
cap for this measured increment. Prior workflow jobs, limits and
aggregate coverage are unchanged.
[Results](budget-misses.md) and
[archive](../studies/archives/competition-purpose-cp306-budget-misses.zip).

## CP307: one-offset extension of a fixed library (16 December 2026)

[Registration](../configs/one-offset-repair.json) freezes the two
held-structure folds, trained and midpoint rules, exact CP305 fitted
comparators, and 12 audit strata. Exact CP306 focused Python and
Lean preflight passed. The sole CP307 replay ran in 212.014 seconds
and reproduced the exact CP306 report. All 2,688 independent literal
audit additions and both comparator libraries matched in all four views; see the result for
audit representation limits. Eight focused Python checks, independent
literal controls, eight Lean declarations and three examples passed.

The CP305–306 replay lane took 399.204 seconds locally and 516 seconds
in exact CP306 Actions. Applying that measured host-to-local ratio to
the new 212.014-second replay projects about 790 seconds in the same
lane, under 21 seconds below its 810-second cap. Keep the existing named
job for CP305–306 and separate the new extension lane to avoid relying
on that narrow margin. No limits are raised and the previous aggregate
selectors still reproduce all their original archives plus the new one.
[Results](one-offset-repair.md) and
[archive](../studies/archives/competition-purpose-cp307-one-offset-repair.zip).

## CP308: compare fixed two-offset extensions (16 December 2026)

[Registration](../configs/two-offset-repair.json) freezes the two
held-structure folds, complete pair roster, sequential fixed-fifth rule,
midpoint control and separate audits before main results. Exact CP307
focused Python and Lean preflight passed. CP308 ran in 219.997 seconds,
reproduced the exact CP307 report, and matched independent literal checks
of all 12,390 audited pairs and the 42 training scores. Nine focused
Python checks, independent controls, eight Lean declarations and three
examples passed. The exact CP307 hosted extension lane took 179 seconds;
the measured CP308 addition fits the existing 810-second lane cap with
room under the observed runner variation. All previous jobs and selectors
are retained unchanged.
[Results](two-offset-repair.md) and
[archive](../studies/archives/competition-purpose-cp308-two-offset-repair.zip).

## CP309: price two fixed-base measurements (16 December 2026)

[Registration](../configs/priced-offset-repair.json) freezes the two
held modes, three cost functions, two caps, policy constraints and
independent audit before the observations. Exact CP308 focused Python
and Lean preflight passed. The first replay took 260.340 seconds. The
audited representation-only follow-up took 240.829 seconds and matched
the entire original report except for the new counters. Both reproduced
CP308's exact report. The focused run checked all 42 training scores,
8,232 independently implemented pair views, 49,392 price gates, ten
focused Python checks, independent controls, eight Lean declarations and
three examples. Exact CP308 extension took 375 seconds hosted and
450.486 seconds locally. Adding measured CP309 runtime to that local
predecessor leaves more than 99 seconds under the 810-second cap, so
required jobs, aggregate selectors and limits remain unchanged.
[Results](priced-offset-repair.md) and
[archive](../studies/archives/competition-purpose-cp309-priced-offset-repair.zip).

## CP310: refit under incumbent protection (16 December 2026)

[Registration](../configs/protected-offset-repair.json) freezes both
structure folds, cap and prices, two added slots, training protection,
tie-break and dual-basis audit. Exact CP309 focused Python and Lean
preflight passed. The CP310 replay took 229.579 seconds and reproduced
the entire CP309 report. The independent computation checked all 126
training candidate-cell outcomes, 8,064 literal held pair views and
8,064 opposite-base training mask bits. Eight focused Python tests and
the independent controls passed along with eight Lean declarations and
three examples. The previous CP307–309 extension took 698.765 seconds
locally and 655 seconds in hosted Actions. Adding the measured CP310
replay exceeds the 810-second cap at either baseline. Retain the named
extension check for CP307–309, keep its original aggregate selector,
and add one required disjoint CP310+ lane. No limit is raised; skip
and failure guard tests cover the added lane.
[Results](protected-offset-repair.md) and
[archive](../studies/archives/competition-purpose-cp310-protected-offset-repair.zip).

## CP311: sweep the pooled incumbent loss allowance (16 December 2026)

[Registration](../configs/offset-loss-allowance.json) freezes the
room for training loss, selection tie-break, three anchors and
independent checks. Exact CP310 focused Python and Lean preflight
passed. CP311 replayed in 243.792 seconds, reproduced CP310's full
report, and matched independent calculations across all 126 candidate
scores/losses, 2,230 cell-allowance choices, 8,064 literal held pair
views and 8,064 opposite-base training mask bits. Eight focused
Python tests, independent controls, eight Lean declarations and
three examples passed. The previous CP310 job took 236 seconds on
GitHub; adding measured CP311 runtime leaves over five minutes
under the 810-second cap. Use the existing required CP310+ lane
without changing any shard, required job or limit.
[Results](offset-loss-allowance.md) and
[archive](../studies/archives/competition-purpose-cp311-offset-loss-allowance.zip).

### CP311 branch: reuse the verified CP307–309 replay ancestry

The CP311 archive replay passed in
[the first hosted attempt](https://github.com/eidolon1222/competition-and-purpose/actions/runs/49874715824/job/153694099866).
The historical extension lane timed out twice in the unchanged
standalone CP308 solver
([first attempt](https://github.com/eidolon1222/competition-and-purpose/actions/runs/49874715824/job/153694099165),
[failed-jobs retry](https://github.com/eidolon1222/competition-and-purpose/actions/runs/49874715824/job/153702627872)).
The dependent gate correctly blocked the combined job. Instrumented
local execution reproduced CP308's exact report at 321.096 seconds;
most sampled work was in earlier inherited scans and observers.

The same required `latest-extension-head` lane now runs the
unmodified CP309 solver once. CP309 re-executes CP308 and checks its
exact report, and CP308 re-executes and checks CP307. The verifier
checks all three archive and member hashes, prompts, registrations,
result documents, and test suites separately; it checks the two
nested archive/report links before replay and emits all three success
receipts only after the full computation passes. Tests reject
missing members, mismatched ancestor reports and a timed-out chain.
The 300-second solver and 810-second lane ceilings, standalone and
aggregate interfaces, archive bytes, Lean checks, and required job
topology do not change. This repairs replay scheduling, not the
historic synthetic results.

## CP312: guard each subgroup within a pooled cap (16 December 2026)

[Registration](../configs/subgroup-loss-guard.json) freezes the
six training strata, allowance floor and ceiling, ties and fixed
controls. Exact CP311 focused preflight passed. CP312 reproduced
the CP311 report in 244.389 seconds. Independent checks covered
all 126 candidate vectors, 2,230 integer allowances against both
rules, 8,064 held pair views and 8,064 opposite-base training mask
bits. Eight focus tests and independent controls passed along with
eight Lean declarations and three examples.
[Results](subgroup-loss-guard.md) and
[archive](../studies/archives/competition-purpose-cp312-subgroup-loss-guard.zip).

The earlier protected lane took 456 and 521 seconds in two exact
hosted runs. Adding the measured CP312 runtime to the slower job
leaves under 45 seconds beneath the 810-second cap. Keep the same
required lane and apply the existing exact nested-replay method:
check each archive's bytes, docs, registration, separate tests and
both ancestor links, then run unchanged CP312, which fully
re-executes and byte-checks CP311 and CP310. No successful receipt
is printed until the whole nested computation passes. Any future
entries beyond these three still run separately. No required job,
selector, archive, or timeout ceiling is removed or relaxed.

## CP313: separate expected from per-draw loss limits (16 December 2026)

[Registration](../configs/two-pair-loss-lottery.json) freezes the
24 matching cell-allowances, common lottery, exact rational objective
and canonical ties. Exact CP312 focused Python and Lean preflight
passed. CP313's standalone replay took 205.944 seconds, reproduced
the CP312 archive and report, and independently checked 5,544
support intervals and endpoint/tie selections. It preserved the
384-history literal audit (8,064 held pair and 8,064 opposite fit
checks each). Eight focused and three independent Python tests,
eight Lean declarations and three examples passed. The previous
CP310–312 hosted lane took 293 seconds, leaving substantial slack
with the added exact replay under the unchanged 810-second job cap.
Keep the same historical lanes and 300-second solver limit.
[Results](two-pair-loss-lottery.md) and
[archive](../studies/archives/competition-purpose-cp313-two-pair-loss-lottery.zip).

## CP314: cap realized breach probability (17 December 2026)

[Registration](../configs/chance-capped-lottery.json) freezes the
24 matching cell-allowances and five chance budgets and derives
the restoring thresholds from training only. Exact CP313 focused
Python and Lean preflight passed. Standalone replay in 207.757
seconds recomputed the entire CP313 archive's exact report,
checked 36,960 support intervals against independent arithmetic,
and retained the 384-history dual-base audit, 8,064 checks per
basis. Eight focused and four independent Python tests, five Lean
declarations and three examples passed.

The CP313 protected hosted job took 566 seconds. Adding a separate
CP314 replay of the measured 207.757 seconds leaves about half a
minute under 810 seconds before variance. Extend the protected
chain to CP310–314 instead, with exact ancestor archive/report
links, member hashes, documentation and tests verified separately
before the one root replay. Do not remove historical focused or
independent tests, standalone selectors, required jobs, or the
same 300/810 second limits. The new chain contract tests check
that each member is visited and a modified CP313 report blocks
the chain without printing success. The CP310–312 contract remains
tested separately.
[Results](chance-capped-lottery.md) and
[archive](../studies/archives/competition-purpose-cp314-chance-capped-lottery.zip).

## CP315: certify the training score without a support limit (17 December 2026)

[Registration](../configs/sparse-price-certificates.json) freezes
all 128 CP314 case-cap rows and the exact sparse price layer.
CP314 preflight Python and Lean passed. CP315 standalone replay in
210.516 seconds reproduced CP314, checked 4,736 exact sparse
projection comparisons, checked every one of 2,688 candidate
inequalities, and reverified each original primal's score, feature
means and spend. Eight focused and four independent Python tests,
three Lean declarations and three examples passed. The protected
CP310–314 chain remains unchanged; CP315 is appended as an exact
standalone replay in the same lane. All selectors, required jobs,
historical coverage and the 300/810 second limits are unchanged.
[Results](sparse-price-certificates.md) and
[archive](../studies/archives/competition-purpose-cp315-sparse-price-certificates.zip).

## CP316: characterize optimal and near-optimal lottery mass (17 December 2026)

[Registration](../configs/optimal-lottery-stability.json) freezes
all 128 rows, tolerances 0, 1, 5 and the witness rays. Exact CP315
focused Python and Lean preflight passed. The full standalone
replay took 232.390 seconds, reproduced CP315, matched 2,688
candidate slacks and independently checked all 8,064 ray endpoints
and exact zero-gap intervals. Eight focused and four independent
Python tests, six Lean declarations and three examples passed.

The CP315 protected hosted job took 448 seconds, and a comparable
two-replay lane has taken 566 seconds. Adding 232 seconds as a
third standalone replay would leave little buffer at the slower
timing under the 810-second limit. Extend the existing nested
chain through CP316: verify all seven members, every archive and
report link, documents and individual tests before one root
replay. Prior chain contract tests remain; the new contract also
checks that altering CP315's report blocks the chain without
printing success. No changes to historical coverage, standalone
selectors, required jobs or original 300/810 second limits.
[Results](optimal-lottery-stability.md) and
[archive](../studies/archives/competition-purpose-cp316-optimal-lottery-stability.zip).

## CP317: sharpen outside-mass bounds under signed score floors (17 December 2026)

[Registration](../configs/sharp-outside-mass.json) freezes the
256 objectives and preserves the 104 exact controls. Exact CP316
focused replay and Lean preflight passed. CP317 standalone replay
in 216.762 seconds recomputed CP316 and checked 5,376 full
candidate inequalities and 256 independently feasible matching
witnesses. Eight focused and four independent Python tests,
four Lean declarations and three examples passed. The protected
CP310–316 prefix remains one exact root replay; CP317 runs as
the suffix in the same lane. Selectors, required jobs, original
member checks and 300/810 second ceilings remain unchanged.
[Results](sharp-outside-mass.md) and
[archive](../studies/archives/competition-purpose-cp317-sharp-outside-mass.zip).

## CP318: certify continuous score-loss tolerance (17 December 2026)

[Registration](../configs/continuous-tolerance-curve.json) freezes
128 rows, the line search and interpolation on [0,5].
Exact CP317 focused replay and Lean preflight passed. CP318
standalone replay in 231.487 seconds recomputed CP317,
checked 26,901 candidate-line inequalities, and verified 391
nodes and 263 exact intervals against independent arithmetic.
Eight focused and three independent Python tests, seven Lean
declarations and three examples passed.

The CP317 protected hosted job took 558 seconds. Adding a third
standalone replay of 231.487 seconds would leave about 20.5 seconds
below 810 seconds before variance. Extend the existing nested
chain through CP318 with exact manifest, archive and report links,
documents and independent member tests, rather than a third
replay. Prior chain contracts remain: the new contract also
verifies that CP317 report drift prevents success. No original
coverage, selector, required job or 300/810 second limit changes.
[Results](continuous-tolerance-curve.md) and
[archive](../studies/archives/competition-purpose-cp318-continuous-tolerance-curve.zip).

## CP319: hold expected spend fixed (17 December 2026)

[Registration](../configs/equal-expected-spend.json) freezes 256
comparisons with the zero-loss lottery's spend as the new budget.
Exact CP318 focused replay and Lean preflight passed. CP319
standalone replay in 255.289 seconds recomputed CP318 and checked
5,376 point inequalities, all 256 feasible reported witnesses and
322 exact ray clips. Eight focused and four independent Python tests,
four Lean declarations and three examples passed. The protected
CP310–318 prefix remains one exact root replay; CP319 runs as
the suffix in the same lane. All selectors, required jobs, original
member checks and 300/810 second ceilings remain unchanged.
[Results](equal-expected-spend.md) and
[archive](../studies/archives/competition-purpose-cp319-equal-expected-spend.zip).

## CP320: certify every remaining equal-spend optimum (17 December 2026)

[Registration](../configs/exact-equal-spend.json) fixes the 14 open
CP319 comparisons and preserves the 242 exact controls. Exact CP319
Python and Lean preflight passed. Standalone replay in 278.713 seconds
recomputed the exact CP319 report and certified all 14 original
programs with 294 fresh point checks. Eight focused and four
independent Python tests, four Lean declarations and three examples
passed. No held selection or empirical calibration.

The CP319 hosted protected job took 590 seconds. A separate CP320
replay at measured cost would exceed the 810-second job ceiling.
Extend the same nested chain through CP320 instead; verify all
eleven members' exact pins, tests, docs and ancestor links before
the sole root replay. Prior chain contract tests remain; CP319
report drift now blocks CP320 success. Historical selectors, job
coverage and the 300/810 second ceilings are unchanged.
[Results](exact-equal-spend.md) and
[archive](../studies/archives/competition-purpose-cp320-exact-equal-spend.zip).

## CP321: trace the continuous spend–departure trade-off (17 December 2026)

[Registration](../configs/spend-departure-frontier.json) freezes the
14 CP320 cost-sensitive cases and keeps the 242 controls. Exact CP320
focused Python and Lean preflight passed. The 283.266-second standalone
replay recomputed the full exact CP320 report and certified 57 nodes,
43 intervals and 1,785 original point inequalities. Eight focused
and two independent Python tests, five Lean declarations and three
examples passed. No unresolved interval, held selection, or empirical
calibration is implied.

Extend the protected exact chain through CP321 to avoid duplicating
ancestral computation: verify all twelve members' exact pins, tests,
docs and ancestor links before the sole root replay. Prior chain
contract tests remain; CP320 report drift now blocks CP321 success.
All selectors, required jobs, original historical coverage and the
300/810 second ceilings are unchanged.
[Results](spend-departure-frontier.md) and
[archive](../studies/archives/competition-purpose-cp321-spend-departure-frontier.zip).

## CP322: substitute individual loss-cap relief for spend (17 December 2026)

[Registration](../configs/single-loss-cap-relief.json) fixes 98 single-cap
arms on the 14 prior cases, plus 242 unchanged controls. CP321 focused
Python and Lean preflight passed. The 252.596-second standalone replay
recomputed CP321 and checked 4,389 original point inequalities. Eight
focused and three independent Python tests, five Lean declarations and
three examples passed. The chance indicator and its cap stay fixed.

Extend the protected exact chain through CP322 so that one root replay
checks the entire unchanged ancestry within the same ceiling. All
thirteen members' hashes, tests, docs and ancestor links are checked
individually; earlier chain contracts remain, and CP321 report drift
now prevents CP322 success. Required jobs, historical selectors and
the 300/810 second ceilings are unchanged.
[Results](single-loss-cap-relief.md) and
[archive](../studies/archives/competition-purpose-cp322-single-loss-cap-relief.zip).
