# CP105 independent prospective review

**Scope:** reviewed the clock and arithmetic against CP100/104; no new
production outcomes, software model, proofs, loan offers, or empirical
results. This note distinguishes a feasible transaction in the design
from a market forecast.

* **Cash two, k0, prefer add-on, face four.** Under an authorized second
  order, cap zero pays cost two for base and ends at four. Cap one pays
  cost three after borrowing one; the vendor receives three at
  clearance and ends at three. The original buyer pays four in both,
  its service net moving from −1 to +1. The first face-five order
  uses the same guard: on that path it moves from terminal cash five
  to four. Under rising at k0 the second order is withheld; B holds its
  two with no draw. The first recipient remains a separate decision.
* **Cash zero, k1, prefer add-on.** Bridge cap one still cannot fund
  base-plus-add-on cost two but can fund base alone for one. On the
  A29/B29 rising, clean A-ticket path the two roles draw separately and
  finish at four/three. The original buyer's incremental net by slot
  for the two newly completed orders is −2/−1. No paid renewal add-on
  is created. Cost, lender advance and repayment are not the same
  type of event.
* **Held rival and stock accounting.** A26/B0 at accurate low cash on
  a clean tape changes from (5,4) to (4,4) because A spends another
  unit, not because B loses one. Clean A-ticket B25 ends at four in
  fixed/falling, two in rising/disabled, and requires no advance.
  This single path cannot certify any expected best reply. In any valid
  drawn trace a single original buyer debit splits into gross face
  minus principal to the vendor and principal to the lender; each
  lender ends with its opening one. Held-out invalid settlement is a
  rejection, never extra income or permission to drop a bad tape.
* **Geometry.** Four rules and two caps over 224 distinct fixture keys
  yield 1,792 projections, 896 paired contrasts and 112 unfinanced
  pair/rule weighted checks. There are 112 mirror pairs when counting
  each reversed key once. A later exact game is a separate gate:
  20,736 keys, up to 165,888 projections and 80 strategy rows.
* **Required clarifications applied.** The original buyer score never
  takes the advance or first-order execution as input. A rejected
  bundle cannot create a lender event; affordability of permitted
  base fallback is separate. A positive draw is repaid at the named
  same-invoice clearance, not from already owned vendor cash. The
  insufficient-face example is a synthetic negative kernel guard,
  not a valid new price cell.

**Strongest limitation:** reserving a fee-free unit for each vendor and
assuming collection from a named future receivable may solve financing
frictions by assumption. Any later result must keep vendor liquidity,
buyer spending and buyer net, and lender commitment separate; the
protocol neither identifies market terms nor says credit is available
or profitable.
