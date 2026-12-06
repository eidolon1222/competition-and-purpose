# Start here: a student's guide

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

The computer does not yet simulate either type reasoning about a strategy. We supply growth factors and calculate the resulting shares.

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

The expression `1 + r - c + b` says: begin with the current amount, add baseline growth, subtract the assumed cost, and add the assumed benefit.

These are per-round growth increments in matching units. They are not measurements of actual people or firms.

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

If the small model cannot reproduce a known calculation, a complicated version will not be trustworthy. Once the baseline is checked, the next task is to let agents choose investments and cooperation strategies. That is where the substantive argument becomes more demanding.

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
