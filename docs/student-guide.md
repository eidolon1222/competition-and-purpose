# Start here: a student's guide

If a vendor earns the same average cash as its rival, can it still fall behind every time it delivers the extra service it cares about? Yes. It can make the money back on the orders where it delivers only the base service. The [two-row worked example](current-results.md#one-seller-one-policy-two-credit-states) follows the money and shows why a one-order average tells us little about staying in business. This guide introduces the original models. [Research synthesis](research-synthesis.md) · [Project status](project-status.md)

A second question follows the same seller for as long as it stays open. Suppose it has 3 in the till and owes 1 on each of four dates. Two newcomers each complete one of three funded orders. Even if the seller gets the remaining premium order and nets 2 from production, it ends with at most 3 + 2 − 4 = 1. The proof explains why strategic newcomers have a chance of forcing this outcome repeatedly. It also applies to a seller that never buys the extra service. [Worked market example](current-results.md#continuing-competition-through-cp140) · [Full proof](continuing-market-receipt-bound.md)

## What are we trying to find out?

Imagine two organizations with the same initial resources. Both can invest in becoming more capable.

One places capability growth first. The other also spends resources on a different purpose. Perhaps that purpose is human welfare, preserving a community, or producing something its members value.

Will the first organization necessarily take over? Or can the second keep acting on its purpose while remaining viable?

That is our working question. We will make its assumptions visible, use small models to understand the mechanisms, and only then consider more complicated simulations and evidence.

The project's historical starting point is documented in the [research protocol](research-protocol.md). You do not need to agree with Land, or disagree with him, before investigating the question.

## The most useful distinction

“This system gets better at thinking” and “this system ultimately cares only about getting better at thinking” are different claims.

For example, someone might study mathematics because they love mathematics. Someone else might study the same mathematics because it helps them design bridges. The observable action can be the same even though the purposes differ.

But there is a harder question: does the bridge designer eventually get to build bridges, or must every available resource keep going into further study to remain competitive?

Our project asks when a purpose makes a lasting difference to behavior. It also asks whether agents making those choices can survive competition.

## What the first experiment actually does

The first experiment is deliberately simple. It tracks the relative shares of two types, L and G.

- **L** is the comparison type associated with capability growth.
- **G** is the comparison type associated with another goal.

In this baseline we supply the growth factors and calculate the resulting shares. Later vendor games model strategic choices explicitly.

Suppose L has 50 units and G has 50 units. If L's growth factor is 1.10 and G's is 1.05, then after one round:

| Type | Before | Growth factor | After |
|---|---:|---:|---:|
| L | 50 | 1.10 | 55 |
| G | 50 | 1.05 | 52.5 |

Both have grown. L now has about 51.16% of the total, while G has about 48.84%.

**L's increased share does not mean G became poorer in absolute terms.** Relative advantage and absolute growth must be reported separately.

In a model with a fixed total population, shares may instead represent how a fixed population is allocated between types. These are different interpretations of the same share calculation. Choose one interpretation before drawing a real-world conclusion.

## How to read the letters

| Symbol | Meaning | Example in the first case |
|---|---|---:|
| p | Current share of type L | 1/2 |
| w_L | Growth factor of L | 11/10 = 1.10 |
| w_G | Growth factor of G | 21/20 = 1.05 |
| r | Common baseline growth increment | 1/10 = 0.10 |
| c | Assumed recurrent cost of G's additional purpose | 1/20 = 0.05 |
| b | Assumed compensating benefit for G | 0 |

If all three rates use the same starting resource stock $R$, the next stock is

$$
R_{\mathrm{next}}=R(1+r-c+b).
$$

The 1 carries forward the starting stock. The expression in parentheses is a dimensionless multiplier. For $R=50$ resource units and a growth factor of $1.05$, the new stock is $50 \times 1.05 = 52.5$ resource units. The increment is $2.5$ units. These rates are assumptions of the baseline.

## Run the examples

Use Python 3.11 or later. Open a terminal in the project folder and run:

```bash
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
```

This runs all three named cases. The program writes results to the output directory so the numerical values can be inspected as well as plotted.

To compare a range of costs and benefits:

```bash
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
```

To inspect the small repeated-game example at discount factor one half:

```bash
python -m competition_purpose game --discount 1/2
```

See the [main README](../README.md) for the complete current setup and output instructions. For an installed environment, `python3` may be the name of the Python command.

## What the three cases mean

All three comparisons assume positive constant growth factors and both types present initially ($0<p_0<1$). Without entry an initial share of zero or one stays at that boundary.

### 1. Reinvestment advantage

G pays an additional cost without a compensating benefit. L gains relative share.

This helps check a mechanism that could support a restricted competitive-selection argument. It does not show that every real additional purpose has such a cost.

### 2. Neutral comparison

The assumed benefit exactly offsets the assumed cost. Both types have the same growth factor, so their relative shares remain unchanged.

This shows that selection need not distinguish two types when their growth factors are equal. It does not show that the equality survives a change in assumptions.

### 3. Compensating-benefit advantage

G receives an assumed benefit larger than its additional cost, and gains relative share.

This identifies what would need explaining in a more realistic model: where could that benefit come from, and could L obtain it too?

**The first version supplies the benefit as an input. It has not demonstrated the existence of a special cooperation or welfare advantage.**

## Four different kinds of evidence

| Evidence | What it tells you | What it does not establish by itself |
|---|---|---|
| **A mathematical proof** | A conclusion follows from explicit assumptions. | That the assumptions describe actual societies. |
| **A Lean proof checked by the compiler** | The formal statement follows under the proof system's rules and assumptions. | That the formal statement perfectly captures the philosophical argument. |
| **A simulation** | A specified program produces certain outcomes in certain runs. | That all possible runs behave similarly, or that the real world follows the program. |
| **An empirical observation** | Something was measured outside the model. | That the proposed cause is the only explanation. |

A test passing is useful evidence that a program meets the tested conditions. It is not a new empirical observation about society.

## Why use a tiny model first?

A large simulation can contain many assumptions that are difficult to notice. A small model lets us ask which assumption caused the result.

If the small model cannot reproduce a known calculation, a complicated version will not be trustworthy. The investment extension now chooses research actions exactly. Cooperation between optimizing agents remains a later stage.

## What “exact” means here

It means we evaluate the arithmetic without rounding approximations
(except when the model explicitly requires rounding a budget share up),
and the solver finds the best feasible allocation in its stated finite
search space. It does **not** mean our assumptions are exactly how
competition works in the world. “We checked every allowed choice in
this small model” is the right level of confidence.

For example, suppose you have four units saved and earn one more after
maintenance. “Spend 25% of what you can use” asks for two units today,
because a quarter of five rounds up. “Spend 25% of what you just earned”
asks for one. Neither instruction is wrong. They describe different
commitments and can lead to different conclusions about the cost of
having a goal. Run the same case for eight rounds in the
[worked comparison](updates/003-proportional-purpose.md).

## How to investigate a result

For each interesting output, write five short sentences:

1. **Question:** What did I ask the model?
2. **Assumptions:** What did I put in?
3. **Observation:** What happened?
4. **Explanation:** Which mechanism seems responsible?
5. **Limit:** What has this not established?

Example:

> I asked what happens when G pays a recurrent cost without compensation. I assumed constant positive growth factors of 1.10 for L and 1.05 for G. L's relative share increased. The explanation is the persistent difference in growth factors. This does not establish that pursuing human welfare necessarily creates that difference.

That is already a useful research note because it separates an outcome from an interpretation.

## Productive questions for the next stage

- What happens if additional research eventually gives smaller returns?
- Can a goal generate a useful commitment, and can the competing type make the same commitment?
- Does a seemingly successful strategy survive when a better competitor enters?
- What changes if agents can copy discoveries?
- Can an institution pay the cost of enforcing its own rules?
- Does the goal remain visible in actual decisions, or only in an objective label?

The [glossary](glossary.md) explains technical terms. The [roadmap](roadmap.md) identifies the next concrete tasks and what would count as completing them.

## The new experiment: calculate the actual tradeoff

The initial model gives the types their growth rates. The investment model instead asks the computer to find the best sequence of research choices under a resource budget.

There are three separate quantities:

| Quantity | What it means in this model |
| --- | --- |
| Resources | Units available to store or spend. |
| Capability | An abstract research level that affects income and a stipulated threshold-task score. |
| Goal spending | Units actually spent on the additional purpose each round. |

Capability is not inferred from wealth. Neither the abstract research level nor its toy task score is a measured human or AI intelligence score.

Suppose we require one unit of goal spending **every round**. The computer finds the greatest final resource stock compatible with that requirement and a common capability target. It also solves the same problem with no required goal spending.

The difference is the **opportunity cost**: what the purpose costs in the best achievable resource outcome. The comparison uses the best finite plan, so a badly chosen reference strategy cannot manufacture the result.

Run:

~~~bash
python -m competition_purpose invest --config configs/investment_frontier.json --output results/investment
~~~

### A worked example you can explain

Start a round with 4 stored units. Earn 2, pay 1 for maintenance, and suppose storage can hold only 4. In this example capability is already at its allowed ceiling.

Without goal spending, 5 units remain: keep 4 and discard 1.

With goal spending of 1, exactly 4 remain: keep 4 and discard nothing.

Both paths reach the same next resource and capability state. The goal spending is real, but its opportunity cost is zero **under that fixed storage limit**. It uses something the model would otherwise force the planner to lose.

Now remove the storage limit. The zero-goal path can keep 5, while the goal-spending path keeps 4. The one-unit difference becomes a genuine opportunity cost.

That motivated the [shared storage-upgrade study](updates/002-removable-storage.md). Giving both planners the option broke some but not all favorable ties, showing which outcomes depended on the storage limit.

### What the eight-round results say

These rows require one unit of spending each round and preserve the same terminal capability as their resource reference.

| Environment | Reference resources | Resources with the goal | Opportunity cost |
| --- | ---: | ---: | ---: |
| Productive research, unlimited storage | 54 | 46 | 8 |
| Fixed capability and storage ceilings | 4 | 4 | 0 |
| Same capability ceiling, unlimited storage | 12 | 4 | 8 |
| Storage opens after the third round | 9 | 4 | 5 |
| No operating surplus | 4 | Infeasible | Undefined |

“Infeasible” is not the same as finishing with zero. It means no available plan can meet the requirement for the full horizon.

The model also checks whether a plan retains resources only by giving up capability. For example, spending 3 per round in the productive-research world can remain feasible for eight rounds, but ends at capability 2; it cannot match the reference capability 8.

### What a Pareto frontier means here

A resource/capability endpoint is on the frontier when no feasible endpoint offers at least as much of both quantities and strictly more of one. Some plans retain more cash; others finish with more capability. Reporting both prevents us from choosing whichever definition of success makes an argument look strongest.

Each exported frontier endpoint has a **witness**: the actual sequence of research decisions and the spending/accounting rows that reach it. You can inspect how a result happened.

### What you can honestly say about this addition

> We replaced assumed growth costs with an exact finite investment problem. Recurring purpose spending has a positive resource cost with unlimited storage, but it can use otherwise discarded surplus under fixed bottlenecks. We have not shown that those bottlenecks are permanent or that the resulting plans survive competition.

The [detailed update](updates/001-investment-frontier.md) separates proof, computation, and limitations. The [research agenda](research-agenda.md) explains what would make the project more substantial, and the [prompt index](../prompts/README.md) separates historical continuations from the recommended design task.
