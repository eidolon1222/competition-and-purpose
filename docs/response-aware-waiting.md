# CP169: Waiting before demand when the final seller can respond

**Question.** Does an already-paid seller still wait before knowing whether the final order is funded if the fresh rival can change its own bid or retire? CP168 solved the final date; CP169 solves the preceding two-seller wait/retire decision without changing earlier bids or who was paid.

**Exact finite result.** Endogenous response does not reproduce either held-price law in general. It reproduces the held-4 *purpose* cutoff on three histories, lowers the wait threshold relative to held quote 3 on those histories, and creates continuation-dependent *material* waiting in two cases. In three settings every law still makes seller f2 retire. These are statements about the specified finite pure strategies, not empirical or philosophical conclusions.

## What changes and what stays fixed

The [prospective registration](../configs/response-aware-waiting.json) pins both earlier H3 histories (BB base or BA paid extra, quote 3, f2 actually paid), charges 0/1, focal weights (0,0)/(0,3), and payout weight 4/5. Only f1 and f2 move at L, both before learning final funding. At H5 all active players observe the funding arm; fresh f5 arrives with three units and no kit as before. Dry f5 waits, there is no order, and all focal no-offer options remain. In funded H5, f5 either holds its kit/base quote at 3 or 4, or uses every compatible three-player pure response. Task technology, posted prices, cash constraints, seller capacity, tie awards, and full refunds are unchanged.

For each of the four L action profiles and each complete contingent H5 choice, a focal seller gets L capacity and weighted actual L payout plus \(3/4\) times the expected H5 score. H5 scores use capacity, own paid extra, and weighted actual owner payout. If \(d,w\) are the exact conditional H5 scores, the discounted term is \(3[d+p(w-d)]/4\). A unilateral comparison uses one common complete continuation assignment, including what happens after an off-path L deviation. Identical ordered focal score lines can be grouped for counting, but the corresponding three-seat actions reference every named dry and funded ticket in the pinned CP168 bank. Those tickets keep cash, payout, capacity, extra, refund and actual receipt separate. Selecting among equally valid continuations is not assumed.

| Fixed H3 history and charge | Focal objective | Held quote 3 | Held quote 4 | Responding fresh seller |
| --- | --- | --- | --- | --- |
| BB, 0 | Material | Retire | Retire | Retire |
| BB, 0 | Purpose | 16/33 | 8/39 | 8/39 |
| BB, 1 | Material | Retire | 2/3 | Retire or cutoff 2/3, by complete continuation |
| BB, 1 | Purpose | 4/21 | 4/51 | 4/51 |
| BA, 0 | Material | Retire | 2/3 | Retire or cutoff 2/3, by complete continuation |
| BA, 0 | Purpose | 4/21 | 4/51 | 4/51 |
| BA, 1 | Material | Retire | Retire | Retire |
| BA, 1 | Purpose | Retire | Retire | Retire |

Here a numerical cutoff means f2 retires below it and waits above it, with a weak tie at equality. Where there is more than one complete continuation, the action can depend on f1's L move. Zero-valued f1 ties do not imply solvency. Probability \(p\) ranges over \(0<p<1\); endpoints and any empirical distribution are unclaimed.

## Worked case and controls

For BA, charge 0, material objective, suppose f1 retires at L. If f2 retires immediately it receives three, scoring \(12/5\). If it waits, it gets one unit of L capacity; in a dry H5 it retires after paying the charge, scoring \(8/5\). Two funded pure continuations are possible. If f2 retires and fresh f5 serves, the funded f2 score remains \(8/5\) and waiting trails by \(1/5\) regardless of (p). If f5 retires and f2 serves, funded f2 capacity is 2 and its wait-minus-retire margin is \(-1/5+3p/10\). At \(p=3/4\) that is \(+1/40\), versus \(-1/5\) in the other continuation. The two fixed bids separately give those opposite rankings. At \(p=2/3\) the positive-slope branch is an exact tie. Checking both f1 actions yields four masks at \(p=3/4\), not one: in the order (wait/wait, wait/retire, retire/wait, retire/retire), they are 5, 6, 9 and 10 (bit 0 first). Each has 1,024 labeled complete assignments, not a 25% chance.

Equal scores do not mean equal paid behavior. In the funded BA charge-zero material case after (retire, wait), f2's kit/quote-3 base and extra deliveries are both pure if f5 retires. Both give f2 capacity 2 and f5 an actual owner payout 2. They give f2 different closing cash (3 vs 2) and paid extra (0 vs 1). The payee remains f2. Other pure continuations there instead pay f5. For BA charge 1, by contrast, extra is unaffordable after the charge. The best pictured wait-minus-retire margin is \(-1+9p/10<0\), so f2 retires under both objectives and all three laws in the modeled domain.

## Validation and limits

Native replay checks all 32 CP168 terminal cells, 2,370 joint H5 profiles and 3,066 named tickets, not only finalists. It verifies all 16 fixed-price CP166 cases, including 124 dated child-pair projections. The eight scenarios produce 24 law cases with 9,243 labeled assignments: 68 held-3, 167 held-4 and 9,008 responding, reducing to 30 affine selector groups. There are 111 per-law tests and 45 common scenario/probability points, retaining all off-path directional roots. No pure H5 arm or L response is missing in this domain. No new native ledger booking is required. The independent direct wallet reconstructs the terminal bank and enumerates L assignments without the native grouping algorithm. Eight small Lean 4.19.0 declarations check local margin arithmetic, affordability and an integer sign bound; they do not prove the market solver or its strategic modeling assumptions.

**Strongest objection.** Paying out cash counts toward score; still holding it at H5 does not, beyond the capability it buys. Forced final entry, stipulated probabilities and pure continuations also limit interpretation. These results identify a mechanism worth testing, not market prevalence, causal evidence, sustainability, earlier H3 behavior, or a verdict on Land. [Full verification commands and scope](validation.md#cp169-responding-final-rival-before-funding) · [Registered next question](../prompts/169-next-research-step.md).
