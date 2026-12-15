# CP300: wider caps on the same purchase histories

CP299 found that updating the sampled maxima changed some scores but
no next choice. CP300 stress-tests this in a reserved synthetic subset
using the same history and two selectors. The case filter is the
first SHA-256 hex digit of the canonical inherited case identifier;
digit 0 reserves the case in both cap tiers. Within each case, tier
and depth (0, 2 or 4 additional reports observed), ordered histories
are deduplicated exactly as in CP299. The independent literal subset
requires a second digit of 0. Selection uses identifiers rather than
effect, score, or whether policies will disagree.

The baseline keeps the inherited caps. The indexed arm adds two to
A reports with indices 0 modulo 4 and B reports with indices 1
modulo 4. The uniform arm sets each schedule's caps to its largest
original cap plus two, for every report. Both selectors see the same
cap arm and the same already purchased reports. One ranks at the
original five-report maxima; the other ranks at the actual maxima of
the common history. Each buys one report pair. Their certificates
both use the actual observed losses, regardless of the ranking rule.
The fixed-panel audit separately holds the original purchase fixed
while widening caps.

## Exact finite results

The reserve contained 3,840 paired cases spanning 7,680 case-tier
inputs, with 23,042 distinct within-case histories across both tiers.
There were 69,126 history-arm evaluations and 2,160 literal
cross-checks. The full CP299 report reproduced byte-for-byte before
the CP300 report was accepted. The reserved census truth was 33
negative, 35 positive, and 3,772 zero; no arm newly certified a
strict sign.

| Case histories, not unique cases | Screen (11,522) | Support (11,520) |
|---|---:|---:|
| Indexed widening: both switched to the same new report | 4,650 | 4,690 |
| Uniform widening: both switched to the same new report | 52 | 0 |
| Indexed widening: exact zero became unknown | 7,506 | 7,470 |
| Uniform widening: exact zero became unknown | 7,506 | 7,470 |
| Any held-versus-updated recommendation or bound difference | 0 | 0 |

Indexed widening changed 9,340 recommendations for each selector,
always together. It erased 14,976 exact-zero certificates across
histories. Uniform widening erased the same number. In the indexed
screen tier, 9,210 intervals widened at fixed original purchase
and 9,208 widened after re-ranking. All reranked widened-arm intervals
either contained or equaled the corresponding baseline interval in
this reserve. There were no crossings or strict narrowings. This
numerical observation is separate from the fixed-panel Lean result.

For the raw-basis odd/even arm 1 at key
`[[0,"separate",0],1049088,1768031,16,512,0,-2]`, with starting
reports 0–4 and shared prefix [5, 6], both selectors switch from
report 7 to 8. The baseline [0, 0] becomes [−2, 2]. Holding report 7
fixed also gives [−2, 2] under widened caps. The exact zero in this
model has not changed; the information needed to certify it has.

## Proofs and limitations

Eight Lean 4.19 declarations prove conditional fixed-panel facts:
observed lower maxima stay fixed; admissible upper caps which only
increase may enlarge the two-schedule difference interval; a strict
sign certified by the wider interval is also certified by the
narrower one. Three Lean examples include loss of a sign
certification under enlargement. These proofs do not cover a change
of purchased report or establish that a held floor is generally
equivalent to an updated floor. The model's inherited observations,
cap construction, deterministic index pattern and hash reserve are
synthetic. No empirical error scale was estimated. This tests one
additional choice on a supplied history, not a repeated policy path.
