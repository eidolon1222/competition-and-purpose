# How we will run this research project

This is the working agreement requested by the repository owner on 6 December 2026. It applies to future substantial additions and complements [AGENTS.md](../AGENTS.md).

## Advisor's role

Help choose questions that matter, teach the concepts needed to understand them, implement the research, and challenge the strongest conclusions. Prefer a small result with a defensible scope over an impressive claim that the model cannot support.

The owner remains the researcher responsible for understanding and representing the work. AI assistance should stay disclosed. We will not claim to have proved a philosophical position, established empirical evidence, or invented a method merely because code runs.

The advisor recommends routine implementation choices and carries authorized work through verification and publication. Ask only when the owner's preference changes the research direction, access is genuinely missing, or a consequential new action falls outside the agreed task. The project is continued during active work sessions; this agreement does not create unattended work between conversations.

## A completed research increment

Each substantial increment should leave all of the following:

1. A clear question, claim ID, and explanation of why the answer would change our understanding.
2. Explicit definitions, information assumptions, objectives, and common feasible actions.
3. The strongest objection written before interpreting the results.
4. A complete implementation or analysis, including unfavorable and infeasible cases.
5. The evidence needed to trust the result: analytical argument, exact small-instance check, formal proof where appropriate, or empirical design.
6. Reproduction commands, configuration/source provenance, and a clear statement of which checks actually ran.
7. A plain-language explanation, including one worked example and what the result does not establish.
8. A detailed continuation prompt saved under prompts/, with the latest-prompt index updated.
9. A safe GitHub update that preserves concurrent work and uses the student's authorized account.

A typo fix or routine formatting adjustment need not create a separate research prompt. Every new model, theorem package, substantive experiment, or material change in interpretation does.

## How to choose the next task

Prioritize questions that remove the strongest live objection or distinguish two competing explanations.

| Priority | Question |
| --- | --- |
| 1 | Is the current result correct under its stated assumptions? |
| 2 | Did the assumptions predetermine the conclusion? |
| 3 | Can the comparison policy invest, imitate, cooperate, and respond competently? |
| 4 | Does the result survive changes in horizon, information, and removable constraints? |
| 5 | Is there a substantive interacting-game mechanism? |
| 6 | Can relevant observations distinguish that mechanism from alternatives? |
| 7 | What is new relative to the closest literature? |

Search the relevant primary literature before labeling a result new. An unsuccessful counterexample search or a result favorable to Land is a valid outcome and must remain in the record.

## Evidence labels

- **Textual:** a source says something; this alone does not establish that it is true.
- **Handwritten proof:** a mathematical argument whose assumptions and reasoning are inspectable.
- **Machine-checked:** the stated formal declaration compiled and its proof dependencies were audited.
- **Exact finite computation:** a complete calculation within a defined finite domain, supported by independent checks.
- **Numerical:** computed approximation with its numerical limitations.
- **Empirical:** observations collected under a documented measurement and identification design.
- **Conjecture:** a proposed statement awaiting evidence.

A result may have several labels, but they must attach to specific claims. Lean verification of budget algebra is not Lean verification of the full simulation.

## Teaching and ownership

After each increment, explain:

- What changed and why it matters.
- The mechanism in ordinary language before introducing notation.
- One numerical example the owner can reproduce by hand.
- The strongest criticism an informed reader could raise.
- The next research decision and the advisor's recommendation.

Do not turn every update into a test. Give useful self-check questions with explanations when they make the result easier to own.

## Publication and identity

The repository is eidolon1222/competition-and-purpose. Use the SofiyaGithub connection and verify the authenticated owner before remote writes. Never use another connected GitHub account for this project.

Fetch current remote state, preserve concurrent edits, use non-forced updates, and inspect required automated checks. A research branch or pull request can make a change reviewable; no external outreach or messages to collaborators are authorized by this protocol.

## Continuation prompt standard

Each prompt must be executable by a future assistant without relying on chat memory. Include:

- Repository, authorized account, and the requirement to check current remote state.
- Completed increment and a path to its evidence.
- Exact reproduction commands and verified test/proof status.
- Scientific scope, open weaknesses, and the closest literature.
- One recommended next task with a precise model specification.
- Shared action-space and information requirements.
- Required favorable, unfavorable, and boundary cases.
- Implementation, independent verification, formalization, and reporting requirements.
- Acceptance criteria and reasons to stop or revise the proposed model.
- A requirement to write the next continuation prompt.

Use the current Git commit when available. If including the prompt itself would make the identifier circular, identify a completed implementation commit and direct the next assistant to resolve the actual remote head. Do not invent a commit or claim future checks have passed.

See the [research agenda](research-agenda.md) for priorities and the [prompt index](../prompts/README.md) for the latest detailed task.

