# CP127: A lost sale is not necessarily a lost firm

**Question (H2).** Before searching for a continuing market that can
support costly purpose, do the [CP126 rules](continuing-tender-design.md)
balance, and does an independently financed rival have real room to
win? This is a literal dated ledger with prescribed decisions, not a
strategy, equilibrium, or survival computation.

## Work one tender by hand

The tag starts with 3. It spends 1 for a kit, 1 for upgraded base work
and 1 for the add-on. An equally funded newcomer has also offered 4;
the fixed tie ticket picks the tag. The buyer escrows 4 before the
work. When it finishes, the household pays the buyer 4 in addition to
its earlier verification fee of 1, and the supplier receives the
escrowed 4. The tag is at **zero before settlement**, but can pay its
1-unit charge afterward. It closes with **3 cash and capacity 2**.
At the next close the kit expires; with cash 4 its ordinary capacity
is **1**, not 2. Two more dates leave 4 and 3 cash respectively.

| Held alternative in the first tender | Tag close cash | Tag capacity | Paid add-on |
| --- | ---: | ---: | --- |
| Costly bundle, same tie result | 3 | 2 | Yes, input cost 1 |
| Copy only base work, same tie result | 4 | 2 | No |
| Free add-on, same tie result | 4 | 2 | Yes, input cost 0 |
| Newcomer buys a kit, undercuts at 3 and supplies base only | 1 | 1 | No |

Changing the tag's purpose weight from 3 to zero with actions fixed
changes the score, not the cash or paid outcome. At the price-3
undercut the newcomer ends with 3 after its charge, and the buyer's
1 surplus goes outside, never back into a supplier account. An
ordinary bidder at 3 cash that loses an equal-price tie closes at 2
and remains a firm, although it cannot fund its next ordinary bid.
Both tie outcomes and a relabeling with the physically same outcome
are retained. In the failed-award fixture the buyer gets its entire
3 back, the household still paid the 1 fee, no production inputs were
used, and the sunk kit plus common charge leave the seller at 1.
No bids after a willing order still incur the verification fee.
A withdrawal pays first and disposes of the residual; a default
shortfall is a diagnostic, not cash paid to the provider.

## What the delay and survival checks do and do not say

The [archive](../studies/archives/competition-purpose-cp127-continuing-tender-ledger.zip)
has 18 fixtures, 58 dates and 440 debit-credit transfers including
18 opening tag seeds. The oracle independently reconstructs all
cash events, active identities, kit expiries, delivery and closing
capacity without importing the ledger. A cap-4 tag can pay through
four dry dates from cash 4; it defaults on the fifth. At cap 8 the
analogous failure is the ninth. A new founder can be alive on the
same date the original tag disappears, which is not tag survival.
The fixtures also check the seed/receipt recency bound. These are
paths, not probabilities drawn from a fitted process.

**Strongest objection:** the favorable periodic path may just require
rivals to stand down. With no other bidders it returns the tag to
cash 3, no kit, after each H,H,H,L cycle; the model permits repeating
those actions with newly funded households. It is not a robust
competitive positive case. Conversely, if, at every still-live H in
a block, at least one other firm is guaranteed to post a feasible bid
at the common floor of 3, a funded tag can win at most half the time
conditional on the history. This does not require independent
choices, but it does require fresh uniform tie selection conditional
on current bids. A receipt-free block of 5 dates then has conditional
probability at least 1/16 at cap 4 (at most four H dates), and a
9-date block at cap 8 at least 1/128 (at most seven H). The tag
must exit by such a block's end, unless it has already exited.
An iterated geometric exclusion would require that losing-block
condition at every live block start; the ledger does not establish
that rivals choose the floor or that a uniform endogenous hazard
exists across supported responses. The separate IID dry-block
bounds remain valid as conditional accounting results from CP126.

- **Machine-checked:** Five standalone Lean declarations verify the
  receipt-free unit-charge bound, a cap-plus-one contradiction,
  settlement and capacity arithmetic, and the separation of cash
  residual from unmet charge. Lean does not prove the Python replay,
  the probabilistic premises or a strategy result.
- **Exact fixture replay:** Seed funding, price, buyer and household
  accounts, withdrawals and defaults are audited. No comparative
  frequency, best response, stationary class or empirical estimate.
- **Evidence boundary:** Work's E01 payer-quarter observations lack
  supplier-linked histories. LR01 ends after two tenders.
  Neither licenses reading this ledger as evidence about actual
  business survival or as a verdict on Land.

From the numbered checkout run `python studies/verify.py python` and
`python studies/verify.py lean`. The archive contains the full trace,
source, the frozen parameters, and the independent checker. The
[next prompt](../prompts/127-next-research-step.md) requires an
incentive and coverage decision before any solve.
