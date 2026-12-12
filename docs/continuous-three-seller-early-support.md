# CP185: all three early choices across the full fee and funding range

**Result (exact computation in the registered model).** Across the closed
square of dry exit fee and later funding probability, both outer sellers
strictly prefer bidding to active waiting. The middle seller strictly
prefers base under the material objective and paid extra under the purpose
objective. These rankings hold against either action by each opponent and
for every compatible complete pure continuation, at both intermediate
charges and both objective settings. This closes [CP184](three-seller-early-choice.md)'s
gap between three probes. It differs from [CP183](continuous-joint-early-support.md),
which covered the whole square while fixing the first seller's bid.

No technology, buyer rule, services, early quote, financed input, cost,
menu, or information changed. The middle seller still has two same-price
bids and is always an eligible bidder. The first and third can buy the
kit and bid or stay active without either. Eight profiles give 16 actual
public offer/payee histories, with each named order weighted by the
reciprocal of the available bidder count (three, two, or one). Players
choose before knowing the payee or later funding draw. All intermediate
and terminal counterfactual branches remain, even at zero probability.
The same complete continuation specifies each unilateral alternative.

## Why the first seller's margin is constant

The exact registered L responses show a simple mechanism. When the first
seller wins its H3 bid, it gains two H3 capacity points and retires at L.
At intermediate charge $c$, it withdraws $2-c$ cash; the payout score is
$4/5$ times the cash, discounted by $3/4$. Its total score on that named
ticket is $16/5$ at charge 0 and $13/5$ at charge 1. Its score when it
bids and loses is zero. If it waits instead, it retains one cash after
H3 service and gets $3/5$ by retiring at L under charge 0. Under charge 1
the remaining cash is used by L service and its score is zero. At
zero-score histories, some different L labels tie. These statements are
about supported paths in this model; cash by itself is not the objective.

With the third seller bidding, the first seller's winning probability is
one third. Its charge-0 bid score is therefore $16/15$, compared with
$3/5$ if it waits: the gain is $7/15$. With the third seller waiting,
its probability rises to one half and the gain becomes $1$. The table
gives the exact gain for either middle-seller offer, across the entire
fee and funding square:

| Other early choice | First seller: bid minus active wait, charge 0 | Charge 1 |
| --- | ---: | ---: |
| Third seller bids | 7/15 | 13/15 |
| Third seller waits | 1 | 13/10 |

The third seller's smallest bid gain is $17/15$. The middle seller's
smallest favorable gain is $7/40$ for base under the material objective
and $331/640$ for extra under the purpose objective. An early ranking can
be strict without selecting a unique later plan. At fee 1, funding
probability 8/9, charge 1, and the material objective, 16 coefficient-distinct
complete joins give identical point scores and the same early actions. For the middle seller
when both outer sellers bid, the candidate base advantage $9p/40$ would
tie at $p=0$ if extrapolated there, but that continuation isn't supported
there: the actual advantage is $1/5$. At the genuine switch point
$p=8/9$, the two supported formulas agree at $1/5$.

## Exact coverage and limits

- **Reused settlement evidence.** The immutable CP183 and CP184 banks
  cover all 16 H3 histories and 256 intermediate charge/action prefixes;
  the new H3-wait physical ledgers had already matched all 73,512
  named funded tickets. This study made no new native settlement calls.
  It derives the dry retirement score from nonnegative integer cash
  after service, pins all dry/funded labels, checks all newly derived
  dry maxima at the CP184 anchors, and retains exact fee boundaries
  0, 11/16, 13/16, and 1. It does not merge unequal funded coefficients
  just because they coincide at $p=0$.
- **Arrangement.** At each fixed dry band or exact fee face, a deviation
  margin is $(A+Bx)(1-p)+Cp$. First enumerate the signs of every one-bit
  L inequality for each complete terminal-plan group. A funding root
  can appear, disappear, or swap order only at a recorded endpoint,
  a vanishing dry term or slope, or a root crossing. Coincident-root
  cross-products are affine in $x$. Census all compatible H3 plans
  over disjoint named histories before computing their twelve paired
  deviations. The three triangle vertices for $u=(1-p)x$ certify the
  sign for 323 distinct band-specific early functions outright; six
  functions touching the structural bound were checked in the exact
  controlled partition rather than extrapolated. The final 230 exact
  sign cells/representatives cover both objectives and charges in
  28 base strata, 112 distinct band-specific intermediate signatures
  and 2,422 compatible coefficient joins. No early ties, reversals or
  gaps occurred. Choice counts are not probabilities.
- **Independent geometry.** Reconstruct the ledger-derived coefficients
  separately. In $(u,p)$, intersect rational polygons of relevant L
  responses of each same-plan H3 deviation. Off-path histories can
  be extended because in all 504 band-specific local terminal-vector
  assignments weak pure L support exists at every legal point. Handle
  collapsed $p=1$ edges and excluded dry faces explicitly. Check both
  extrema on all twelve edges in every band, and cross-check 672 actual
  attaining witnesses by reconstructing their exact native L inequalities
  and named payee scores. The methods recovered all 12 CP184 finite rows
  and all 250 held CP183 controls (2,500 local histories), not just
  the favored labels.
- **Reproduction and proof boundary.** The [archive](../studies/archives/competition-purpose-cp185-continuous-three-seller-early-support.zip)
  has exact traces, proofs, the independent replay and original source
  pins. The canonical combined replay uses 603,245 counted operations
  (356,401 native, 203,356 independent geometry, and 43,488 witness and
  cross-check operations), below the two-million cap. Nine Python checks
  and eight Lean 4.19.0 declarations verify selected branch, budget and
  arithmetic identities. Lean does not prove that the simulator or polygon
  solver implements the game, nor that the model describes real firms.

**Strongest remaining objection:** the middle seller still has to make
one of two offers. It cannot reserve its cash and pursue later work
instead. Test that outside option before treating this as a model of
voluntary participation by every objective type. This is a fixed-price,
no-credit, finite, pure-strategy result, not evidence about field motives,
actual markets, mixed equilibria, or long-run survival.

[Next experiment: let the middle seller stay active without bidding](../prompts/185-next-research-step.md).
