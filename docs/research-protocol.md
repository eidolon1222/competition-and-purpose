# Research protocol

## The question

**Under what conditions can agents keep pursuing consequential goals other than their own capability growth while remaining competitively viable?**

This project studies a specific argument associated with Nick Land. It begins with transparent mathematical models and develops toward a game in which agents choose their own investment and cooperation strategies. Its objective is to identify conditions that support the argument, conditions that defeat a specified version of it, and the limits of both findings.

This is an initial research protocol, dated **6 December 2026**. It is not a claim that the project has disproved Land, established a new scientific discovery, or completed an empirical study. The baseline cases are deliberately constructed examples. Subsequent changes to hypotheses or experiments should be recorded in version control before reporting new results.

**Extension 001:** [the investment protocol](investment-model.md) now implements a finite allocation subproblem with exact research choices and recurring goal expenditure. It leaves the claim ledger intact. Strategic interaction, selection among optimizing agents, and endogenous goal modification remain later tasks; [the update](updates/001-investment-frontier.md) records the current result and its limits.

## 1. Textual starting point

In *Against Orthogonality* (25 October 2013), Land writes:

> Any intelligence using itself to improve itself will out-compete one that directs itself towards any other goals whatsoever.

The passage is reproduced on printed page 55 of *A Nick Land Reader*. See [source S1](sources.md#s1-land-against-orthogonality-2013).

The quotation leaves several research decisions unresolved: the meaning of intelligence, the meaning of competitive success, the admissible environments, and the time horizon. Our definitions below are explicit reconstructions. They should never be presented as equations or definitions supplied by Land himself.

## 2. Claim ledger

The identifiers keep conclusions traceable. Every substantial result should identify the claim it addresses.

| ID | Statement | Kind of claim | What could establish or challenge it? |
|---|---|---|---|
| **L1** | Land makes the quoted comparative claim. | Textual attribution. | Inspection of the cited primary text; distinguish the essay from comments or later interpretation. |
| **R1** | Sustained competition displaces agents whose additional commitments impose a persistent, uncompensated growth disadvantage. | Our working reconstruction. | A theorem under stated assumptions; evidence is separately required to establish their real-world applicability. |
| **B1** | In the constant-fitness, two-type baseline, the type with the larger positive growth factor gains relative share. | Elementary model result. | Algebra, exact calculations, tests, and an appropriately scoped formal proof. |
| **B2** | If two motivational types induce identical behavior and the environment responds only to that behavior, selection need not distinguish them. | Conditional conceptual/model result. | An explicit construction with equal fitness; this does not show that both goals remain behaviorally consequential. |
| **H1** | Pursuing a consequential alternative goal imposes an unavoidable net competitive cost within a specified class of environments. | Substantive research hypothesis. | Solve both types' available strategies; test the sign and persistence of their resulting competitive difference. |
| **H2** | Some environments permit recurrent costly pursuit of a distinct goal without displacement by an optimally responding capability-growth competitor. | Substantive research hypothesis. | A robust parameter region with meaningful goal expression and a specified invasion or best-response test. |
| **H3** | Institutions supporting H2 remain viable when enforcement, exit, entry, and institutional competition are included. | Later institutional hypothesis. | An explicit institutional game; a permanent external regulator cannot establish this result. |

**B1 is not evidence that H1 holds in nature.** A growth advantage entered as an input will predict a growth advantage as an output. The useful purpose of the baseline is to check the machinery, expose the assumptions, and prepare a more demanding comparison.

## 3. Definitions to fix before extending the model

### Intelligence and capability

Use a specified measure of cognitive performance, such as success across a fixed task distribution at a controlled computational budget. Report research efficiency separately from total resources. An agent should not be called more intelligent simply because it has more wealth or wins a contest.

The initial selection model does not yet implement cognitive tasks or a research production function. Its growth factors are inputs. It therefore isolates selection arithmetic without testing the causal link from intelligence to competitive success.

### Ultimate purpose and instrumental action

A **terminal goal** is an outcome valued for its own sake. An **instrumental goal** is pursued because it helps achieve another outcome. Agents with different terminal goals may use the same strategy for a long time. Bostrom's discussion distinguishes possible combinations of intelligence and final goals from convergent instrumental behavior; see [S2](sources.md#s2-bostrom-the-superintelligent-will-2012).

Do not infer a terminal goal merely from a behavior that many possible goals could motivate.

### Three kinds of goal persistence

1. **Preference persistence:** the original objective remains represented in the agent.
2. **Behavioral persistence:** the objective changes decisions, including consequential tradeoffs.
3. **Competitive persistence:** agents making those decisions remain viable under the defined selection mechanism.

The demanding version of H2 requires both behavioral and competitive persistence. An objective that is retained but postponed forever is not enough.

### Competitive success

Specify the outcome rather than combining several outcomes under the word “wins.” Candidates include resource share, survival, entry resistance, production, or the capacity to achieve a chosen goal. They can disagree.

The baseline uses **relative population or resource weight**. It does not interpret losing relative share as immediate extinction, decreasing absolute resources, or loss of cognitive competence.

### Time and scope

Separate finite-horizon results from limiting results. A 100-round run is not an observation of infinite time. Likewise, a counterexample to a universal statement does not estimate how often the counterexample occurs in relevant environments.

## 4. Baseline model and experiments

There are two types, L and G. L represents the capability-growth comparison type. G represents an agent type with an additional goal. Both labels are abstractions: the baseline does not simulate their reasoning or optimize their decisions.

Let p be L's current share, with 0 <= p <= 1. Let w_L and w_G be positive, constant growth factors. Selection updates the share according to:

```text
p_next = p * w_L / (p * w_L + (1 - p) * w_G)
```

For interpretation, write:

```text
w_L = 1 + r
w_G = 1 + r - c + b
```

Here r is a baseline net growth increment per round, c is an assumed recurrent competitive cost of the additional goal, and b is an assumed compensating net benefit. These quantities have matching units. Every run must keep both growth factors positive.

**The benefit b is exogenous in this version.** It is not generated by trust, reputation, cooperation, or an institution. Those mechanisms are possibilities for a later model, not findings of the current one. Likewise, the goal expenditure represented by c is assumed rather than chosen by an implemented agent.

### Three comparison cases

All three supplied cases start with p = 1/2, run for 100 rounds, and use r = 1/10 and c = 1/20.

| Config ID | b | w_L | w_G | Question isolated |
|---|---:|---:|---:|---|
| `reinvestment_advantage` | 0 | 11/10 | 21/20 | What happens when the added goal has an uncompensated recurrent cost? |
| `neutral_comparison` | 1/20 | 11/10 | 11/10 | Does equal growth preserve relative shares? |
| `compensating_benefit_advantage` | 1/10 | 11/10 | 23/20 | What happens when the assumed compensating benefit exceeds the cost? |

The third case is an illustration of a conditional reversal. **It does not establish that a real alternative goal produces the assumed benefit.** The neutral case is not evidence of a stable equilibrium under perturbation, mutation, or entry.

The parameter sweep maps outcomes across specified costs and benefits. Its entries are deterministic model evaluations, not independent samples of societies. Statistical significance should not be calculated from the size of that grid.

For mathematical derivations and the exact boundary of the formal work, see [mathematical results](mathematical-results.md) and [the formal project](../formal/README.md).

## 5. Strongest objections to our own approach

### “The other purpose never affects behavior”

A distinct objective can remain in code while never being acted upon. Future experiments must measure recurrent goal expression and the opportunity cost of those actions. Labels alone cannot establish meaningful motivational diversity.

### “The capability optimizer was made incompetent”

An optimizer of long-term capability can maintain infrastructure, conserve resources, cooperate, make commitments, and manage risk. It must have access to those actions. The alternative-goal agent must also be allowed to invest in research. Comparing a flexible agent with a rigid caricature is not a fair test.

### “You gave your preferred type an arbitrary benefit”

Correct for the initial baseline: b is an assumption. A later model must derive any differential benefit from an interaction and then allow the competing type to copy or respond to the strategy. If both types can obtain the same benefit, it cannot be counted as an unexplained advantage of one type.

### “The regulator exists outside the competition”

A rule enforced by an immortal, cost-free external authority cannot demonstrate H3. A later institution must pay its costs, attract participants, cope with violations, and remain viable when exit is possible. Conversely, an imaginable evasion route does not establish that evasion is feasible or profitable.

### “The result was selected after seeing the plots”

Keep the complete configuration grid, report failed runs, and distinguish exploratory work from any later confirmatory experiment. Record alterations to the hypotheses and outcome definitions. The present baseline is a constructed demonstration, not a preregistered empirical result.

## 6. Next model: chosen investment and cooperation

The next substantive milestone should replace assigned fitness with a dynamic game.

Each agent would have:

- A resource stock and maintenance requirement.
- A capability state and a research technology with adjustable returns.
- A terminal objective and an explicitly specified horizon or discount factor.
- Choices over production, research, goal expenditure, and cooperative commitments.
- The same information and feasible action set as its competitors.

The environment would specify how actions affect capability, resources, partners, and survival. First solve small instances exactly or by exhaustive policy enumeration. Learning agents can be introduced later, with matched training opportunities and a documented gap between learned performance and the best known policy.

Two distinct extensions must remain separate:

1. **Selection among fixed goal types:** which types become prevalent?
2. **Goal modification within agents:** when and why does an agent change its objective?

Hard-coding immutable goals cannot test the second. Allowing arbitrary cost-free goal changes would also be a strong assumption requiring justification.

### Candidate independent variables

| Variable | Reason to vary it |
|---|---|
| Returns to research | Tests whether persistent compounding or diminishing returns drive the outcome. |
| Resource bottlenecks | Separates useful intelligence from immediately usable production capacity. |
| Goal expenditure | Separates recurrent sacrifices from one-time costs and merely nominal goals. |
| Knowledge spillovers | Tests whether innovators can retain the advantage they create. |
| Partner choice and observability | Determines whether commitments can create differential opportunities. |
| Horizon and discounting | Tests dependence on the value assigned to distant outcomes. |
| Entry and mutation | Tests whether a population resists invasion rather than merely surviving an isolated run. |
| Enforcement costs and exit | Tests whether cooperation can sustain its own institutional conditions. |

### Required outcomes

Report capability, resource share, absolute resources, survival, goal-related expenditure, and goal achievement separately. For any proposed cooperative equilibrium, specify deviations and the response available to an invader. For stochastic extensions, report independent runs and uncertainty, rather than treating time steps within one run as independent observations.

## 7. What would count as progress?

**Support for a restricted mechanism:** a proof that a specified recurrent cost leads to loss of relative share under explicit positive-return and no-compensation assumptions.

**A robust challenge to a specified universal interpretation:** an admissible environment in which consequential alternative goals persist against the competitor's best response. The relevance of the chosen environment remains a separate question.

**A meaningful boundary result:** conditions dividing displacement, neutral coexistence, and stable alternative-goal pursuit, with a transparent account of which assumptions change the result.

**Empirical progress:** observations or experiments that estimate the mechanisms responsible for those conditions. A company or society's survival alone does not reveal its terminal objective or isolate the effect of its commitments.

**What would not count:** a plot generated by assumed payoffs, a test suite passing, or a formally checked implication being described as a proof about all real economies or all of Land's philosophy.

## 8. Reporting rule

Every reported result must state:

1. The claim ID addressed.
2. The model and assumptions used.
3. Whether the evidence is a hand proof, a machine-checked proof, a numerical result, or an empirical observation.
4. The code/configuration version and reproduction command where applicable.
5. The strongest remaining alternative explanation or limitation.

Do not combine these evidence categories into a single “proved” label. The [roadmap](roadmap.md) provides completion criteria for the next stages.
