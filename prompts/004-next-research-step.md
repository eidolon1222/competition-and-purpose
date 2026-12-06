# Continuation 004: when does observable delivery get copied?

## Recover and verify

Continue eidolon1222/competition-and-purpose with only SofiyaGithub
authenticated as eidolon1222. Check remote head, existing research
branches and active checkpoint. Read AGENTS.md, the advisory protocol,
validation, docs/shared-commitment-model.md, and the increment 004 update.
Reproduce its grid and Lean audit before changing behavior. Do not
force-push, alter access, overwrite others' work or contact people.
Keep one scheduled workflow. Preserve an exact verified branch if
work cannot safely advance main.

## Question and strongest objection

The shared escrow game lets either type copy useful project cooperation;
its extra public-delivery control intentionally has no material benefit.
Now ask when an individual can copy the delivery itself because a partner
chooses to renew. Different motives can then produce the same receipts.
Do not start a population game. The strongest objection is that if the
partner prefers renewal only because we assign an arbitrary reputation
bonus, this repeats the initial exogenous-benefit model. Give the
partner explicit continuation payoffs, report both parties' material
returns and test cases where there is no reason to renew. This is a
synthetic mechanism test, not a calibration of those payoffs.

## Bounded sequential model

1. A focal actor chooses costly delivery D or no delivery N. Both
   objective types have the same menu, cash budget and information.
   Use cost k=1, material type delivery utility v=0, purpose type v=3/4.
   Delivery requires liquid budget at least k before any material
   renewal benefits. Model observation perfectly in this first run:
   the partner observes actual D/N, not the actor's internal objective.
2. The partner chooses Renew or Decline after either observation.
   Partner payoff from decline is 0; renewal yields material surplus
   s_D or s_N, written down before enumeration. If renewing, the focal
   actor receives explicit net renewal return r_D or r_N (report any
   cost used to obtain this separately when extending). The actor also
   incurs k if it delivers and adds v for its private objective only.
   Report utilities and material outcomes in separate fields.
3. Partner best response keeps both Renew and Decline when its surplus
   is exactly zero. Retain all pure contingent continuations after
   both D and N, then all best responses of the focal actor. Distinguish
   on-path outcomes, credible continuation witnesses and mixed choices.
   Keep the shared escrow grid unchanged. Any connection from this
   renewal fixture back to escrow requires a separate declared model.
4. Conditional renewal control: make s_D>0 and s_N<0, and let r_D=r.
   With r in {0,1/4,1/2,1,3/2}, the two delivery margins should be
   r−1 (material) and r−1/4 (purpose). Verify, do not assume, neither
   strict at 0, purpose tie at 1/4, purpose only at 1/2, material tie
   at 1, both strict at 3/2. If both deliver and renew, receipts do
   not identify the objective under this common feasible menu.
5. Include declining at both signals (s_D,s_N<0), unconditional renewal
   with equal focal returns (s_D,s_N>0, r_D=r_N), a partner tie after each
   signal, and reversal (s_D<0<s_N). The two unconditional controls
   cancel a material reward difference. Consider a separate labeled
   randomized renewal opportunity only if it is independent of
   delivery and does not add another useful mechanism. If adding noisy
   evidence later, do not treat a noisy report as known action or let
   a partner conditioned on that report inherit a type posterior for
   free. Derive conditional best responses under the actual game.

## Verification and publication

Before seeing the main outcomes, lock the finite exact grid and a
small dictionary of cash-feasible and infeasible boundary cases.
Build a separate literal best-response oracle and independently
enumerate contingent partner decisions and focal deviations.
Check the strong positive, negative, and indifferent regimes, hidden
objective labels, unequal renewal returns, and cash feasibility.
Use exact fractions in Python. If helpful, Lean can prove the action
margin and the strict/tie threshold algebra with cleared denominators;
do not claim a proof of Python, learning, market share, or evolutionary
stability. Preserve regression tests for the budget, storage and
commitment modules. Check exact GitHub Actions before release.

[Dekel, Ely and Yilankaya](https://academic.oup.com/restud/article-abstract/74/3/685/1563303)
distinguish preference observability from behavior in an evolutionary
setting. [Alger and Weibull](https://publications.ut-capitole.fr/id/eprint/15801/)
study private preferences under assortative matching. Our two-stage
fixture is not their evolutionary model and its chosen numbers are not
estimates. Check primary literature before novelty claims. Preserve the
strongest objection in the student explanation. Write a worked example,
an updated validation and roadmap, and a new detailed continuation
prompt with the index updated. Report which findings are exact model
outputs versus proofs or evidence. No empirical finding is expected.
