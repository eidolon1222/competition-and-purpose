# CP115: the same award pays the same after disclosure

**Exact finite computation of held paths, not a filing equilibrium.**
When entry, award ticket, and realized credit availability are held
fixed, announcing credit before filing rather than after award does
not change eligible work, cash flows, or the lender's priority. The
two arms do give applicants different information before they pay to
enter. The ledger does not tell us who uses that information to file.

## What was replayed

[CP114](delivery-finance-disclosure-protocol.md) specifies two already
completed pilot add-ons, two equal opening cash and filing budgets,
one type-blind renewal award, and one lender that can pay only an
approved delivery shortfall from its own balance. We leave intact
the prior design, including the no-credit arm, independent priority
ticket, separate application wallet, same invoice face, voluntary
post-award work, and no refund to a losing filer or reaward after
decline. Late contenders learn only the prior before entry; the
winner learns actual eligibility before buying inputs.

There are 1,152 held contexts before work choice and at most 3,456
work requests. The compact audit keeps all 2,880 actual records:
288 no-award, 864 valid declines, 288 unfunded-work rejections,
and 1,440 paid deliveries. A rejected add-on attempt is not a
feasible work plan. The exact tape weights for priors 0, 1/2 and 1
remain separate; zero-weight tape labels keep their explicit rows
but supply no decision weight. Neither prior nor purpose weight
duplicates a physical record.

The 960 early/late record pairs match, as do the credit-off controls
and the 480 early self-funded comparisons. All 1,440 role/ticket
mirrors retain both sides. Every one of the 864 both-filer records
also preserves a losing application cost, even when work is rejected
or declined. Draws occur on 144 held paths. These counts describe
the enumerated record table, not participation frequencies.

## Two held outcomes

A starts with 2 for work and 3 reserved for filing; B starts the
same and abstains. A pays 9/4 to file and gets the sole award. At fee
1/2, a 1-unit advance funds the otherwise unaffordable 3-unit
add-on. Of the buyer's face 4, the lender receives 3/2 and A
receives 5/2. With the filing reserve left over, A ends with 13/4
in total cash versus B's 5. The same paid renewal happens in both
disclosure arms for this award; funding delivery did not restore
cash parity on this held path.

Hold the filing and award but remove available finance. The same
add-on request is rejected: the buyer gets its face back, A receives
no payment, and A's 9/4 filing cost is not refunded. A's remaining
application budget cannot fund work. The base-work alternative
is still feasible at the same award but does not deliver the
renewal add-on. Separately, with both filing and B's ticket, A
pays to lose; with only A filing on the same ticket, A wins.
This is a fixed-pool comparison, not a selected displacement effect.

## Evidence boundary

An independent posting implementation reproduces all 43,200 packed
bytes and checks the matched and mirrored paths and hand witnesses.
Eight Lean declarations check local identities: held award invariance,
entrant-only winners, no-credit, recipient conservation, filing
separation and exact cash examples. They prove neither the Python
implementation nor who files. [The Colombian credit study](https://www.nber.org/system/files/working_papers/w30634/w30634.pdf#page=8)
motivates the timing distinction, but it studied repayment deferral;
no level of uptake, actual lender payment, welfare, survival, or
verdict on Land follows from this ledger.

Replay `python studies/verify.py python` and
`python studies/verify.py lean` with the pinned compiler. See the
[executable archive](../studies/archives/competition-purpose-cp115-disclosure-ledger.zip)
and [next strategy prompt](../prompts/115-next-research-step.md).
