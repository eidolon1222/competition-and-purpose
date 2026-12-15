# CP282: Most ranking disagreements can be resolved by a tiebreak
[Registration](../configs/cross-basis-regret.json) · [Replay archive](../studies/archives/competition-purpose-cp282-cross-basis-regret.zip)

**Finite model result.** At two units below the original capacity, the raw and conditioned live-clause counts shared an optimal plan in 2,104 of 2,128 demand cases. The other 24 had no shared optimum and an exact minimum worst regret of one. At the other three capacity levels, every case had a shared optimum.

**Why ties matter.** At cap minus two, choosing the lowest numeric mask among conditioned optima caused positive regret under the raw count in 1,432 cases. Cross-scoring the tied plans eliminated that regret in 1,408 of them. At cap minus one it eliminated all 128 such cases. Some conditioned ties at cap minus two scored as many as 17 additional raw misses. Optimizing over all feasible plans never improved the worst regret below the better of the two cross-aware single-objective tiebreaks.

**Worked example.** In the common paired condition at observation mask 2, after removing menu mask 2048 and setting cap 14, the best raw count is two live misses and the best conditioned count is one. Plan 5911135 attains the raw minimum and is one above the conditioned minimum; plan 5959775 does the reverse. The lowest-mask minimax plan, 4878943, is one above both minima. No plan is optimal under both, and that compromise does not lower worst regret below one.

**Verification.** Reconstructed all CP281 scope digests. Cross-scored 57,400 optimizer memberships in 8,512 fiber–cap rows, preserving complete tie envelopes and common sets. The 24 nonzero minimax cases were independently enumerated; all zero cases use the exact intersection certificate. Seven Lean lemmas prove generic regret identities and dominance, not the numerical results.

**Limitations.** The two count scales are treated equally by construction, not calibrated. These are stipulated clause losses, not observed prices, harm, or welfare. The cross-aware selector explicitly sees both representations.

[Next study: try tiebreakers without the second score](../prompts/282-next-research-step.md).
