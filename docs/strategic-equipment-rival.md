# Do optimizing rivals still interrupt the original seller under pre-award equipment credit?

**Yes across the two-date loan-maturity window—provided subsequent willing dates retain floor competition—with a uniform conditional non-payment bound of `1/2` on every willing date (`H1`, `H2`, `H3`).** If instead the horizon is truncated before the equipment loan matures (`horizon = 1`), or if future entry ceases so a borrower anticipates an uncontested monopoly sale at `4` on date 2, zero-interruption optimal entrant policies (`min_interruption = 0`) appear.

[Prospective registration](strategic-equipment-rival-registration.md) · [Frozen exact results](../studies/strategic-equipment-rival-results.json) · [Earlier equipment study](pre-award-equipment-credit.md) · [Detailed next prompt](../prompts/post-strategic-equipment-rival.md)

## Why one-date truncation and uncontested date-2 monopoly fail

In the [pre-award equipment contract](pre-award-equipment-credit-registration.md), a fresh founder `R` enters on an `H` date with `3` cash and may apply for the `1`-unit interest-free pre-award kit loan. Suppose `R` wins the grant while the tagged incumbent `T` offers base work at the floor price `3`.

- **Myopic one-date horizon (`horizon = 1`, `cap = 4`).** If `R` abstains from bidding, it pays `1` upkeep and closes date 1 with `2` cash and `1` remaining kit date: financed capacity `min(2, 2) = 2` and owner sweep `max(0, 2 - 4) = 0`. If `R` instead bids `3` and wins the fair tie (`1/2` probability), it spends `1` on equipped base inputs, collects `3`, and pays `1` upkeep, closing with `4` cash and `1` kit date: financed capacity `min(4, 2) = 2` and owner sweep `max(0, 4 - 4) = 0`. On date 1 alone both scores equal `(2, 0)`, so abstaining (`interruption = 0`) ties bidding `3` (`interruption = 1/2`).
- **Two-date horizon without next-date entry (`r2_present = False`).** Suppose `T` exits at date-1 close (for example `Seller(cash=1, kit=0, used=True)` reserving the input line to bid `3`, leaving `0` before upkeep even on a win) and no fresh founder `R2` enters on `H2`. From `cash = 2`, `R` wins an uncontested premium order at `4` on `H2`: after `1` equipped input, `1` maturing equipment principal, and `1` upkeep, `R` closes `H2` with `2 - 1 + 4 - 1 - 1 = 3` cash and an expired kit (`kit = 0`), attaining unequipped capacity `1` (`total primary = 2 + (3/4)(1) = 11/4`). At `cap = 8` (or when `owner = 0` ties at `cap = 4`), abstaining on `H1` or `H2` again ties bidding (`min_interruption = 0`), whereas `H3 -> L` already breaks the tie (`min_interruption = 1/2`) because `L` offers no order.

## How loan maturity and floor competition restore the `1/2` bound

Follow the same two closing states of `R` (`cash = 2` after abstaining or losing versus `cash = 4` after winning at `3`, both holding `kit = 1` and owing `1` equipment principal) into date-2 maturity:

| Maturity setting at date 2 | From date-1 abstain/loss (`cash = 2, kit = 1, debt = 1`) | From date-1 floor win (`cash = 4, kit = 1, debt = 1`) | Tie broken by |
| --- | --- | --- | --- |
| **Dry date (`H3 -> L`)** | Repays `1` principal and `1` upkeep; closes with `0` cash (`capacity = 0`, withdrawal `owner = 0`). | Repays `1` principal and `1` upkeep; closes with `2` cash (`capacity = 0`), or withdraws to pay owner **`2`**. | Secondary owner payout (`+3/2` discounted owner cash) |
| **Compulsory date-2 withdrawal (`H1 -> H2` or `H2 -> H3`)** | Withdraws after `1` principal and `1` upkeep: **`0`** to owner. | Withdraws after `1` principal and `1` upkeep: **`2`** to owner. | Secondary owner payout (`+3/2` discounted owner cash) |
| **Open date-2 re-bidding with active floor rival `R2`** | Kit cannot be repurchased while `kit = 1`, so closing `kit = 0`. Any bid `4` loses to `R2`'s `3`; even winning at `3` leaves `2 - 1 + 3 - 1 - 1 = 2 < 3` cash (**`capacity = 0`**, `owner = 0`). | Winning the date-2 floor tie at `3` leaves `4 - 1 + 3 - 1 - 1 = 4 >= 3` cash (**`capacity = 1`** after kit expiry!). | **Primary capacity** (`>= +1/4` discounted capacity) |

When `R` does **not** receive an equipment grant (`grant != "R"`), self-funding a kit and winning at `3` raises immediate date-1 closing cash from `1` (`capacity = 1`) to `3` (`capacity = 2`), strictly increasing date-1 primary score before date 2 is even reached. Declining admission yields `(0, 3)`, which is strictly dominated because primary score takes lexicographic priority over retained seed cash.

Across all **10 registered two-date strategic arms within the 500,000 transition ceiling** (`cap = 4` across `(extra_cost, weight_r) in {(1, 0), (1, 3), (0, 3)}` and `cap = 8` across `{(1, 0), (1, 3)}`, each under `compulsory_withdraw in {True, False}` with date-2 floor entrant `R2`), every public `H` opening (`H1`, `H2`, `H3`), every conserved bank state (`cash = 1`, `debtor = "T"`, `debtor = "P"`, `loss_to = "old"`), and every contingent application/bid/delivery strategy of `T`, **minimum optimal entrant interruption is `1/2` with zero exceptions**. Notably, this includes the **free-add-on purpose entrant (`extra_cost = 0, weight_r = 3`)**, which had been inconclusive under PR 8's pathwise upper-bound envelope because an immediate paid free add-on adds `+3` primary score at age 1.

## Conditional block-exit implication and remaining open limit

Let an admissible infinite-horizon continuation satisfy the uniform conditional bound `Pr(sold_t != "T" | H_t, T alive) >= delta = 1/2` along every reached receipt-free path of `T`. By `settle` and `StrategicEquipmentRival.receipt_free_drain_induction`, every live date without an own completed sale reduces `T`'s closing cash by at least `1` (equipment grants pay the kit vendor directly and cannot pay upkeep).

- At **`cap = 4`**, any `5` consecutive calendar dates contain at most `4` willing `H` dates, so `5` receipt-free dates occur with conditional probability at least `(1/2)^4 = 1/16` and exhaust opening cash `<= 4`.
- At **`cap = 8`**, any `9` consecutive calendar dates contain at most `7` willing `H` dates, so `9` receipt-free dates occur with conditional probability at least `(1/2)^7 = 1/128` and exhaust opening cash `<= 8`.

**What this does and does not prove.** Unlike PR 10 (which stipulated floor bidding by the arrival entrant), the `1/2` arrival-date interruption bound is now derived from exact two-date optimization by the arrival entrant across both material and purpose objectives. However, as the uncontested date-2 control demonstrates, the open re-bidding arm (`compulsory_withdraw = False`) relies on date-2 floor pressure from `R2`. Closing the full infinite-horizon strategic loop without prescribing `R2` requires verifying a stationary or Markov-perfect profile in which *every* cohort's entrant simultaneously chooses floor-competitive entry anticipating the same continuation by later cohorts.

## Verification and reproduction

Run from a clean checkout with Python 3.11+ and Lean 4.19.0:

```bash
python -m studies.verify_strategic_equipment_rival --check studies/strategic-equipment-rival-results.json
python -m unittest discover -s tests -p "test_*equipment*.py" -v
(cd formal && lake env lean continuing_review/StrategicEquipmentRival.lean)
```

Every evaluated one-date settlement is checked against both `settle` and `direct`, and every two-date rational optimum and `[min, max]` interruption interval is checked against an independent `576`-scaled integer bottom-up calculation. Seven Lean 4 declarations in `formal/continuing_review/StrategicEquipmentRival.lean` verify the one-date tie, uncontested monopoly tie, contested floor maturity break, dry-date maturity break, self-funded floor gain, and `M + 1` receipt-free cash-drain exhaustion.
