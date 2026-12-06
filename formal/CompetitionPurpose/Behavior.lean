import Std

/-!
# What identical behavior can establish

The results below are about a deterministic, fully specified environment.
They show that identical state-dependent policies produce identical states
and fitness scores. An arbitrary goal label cannot be identified from those
outcomes alone. We do not assert that a goal label has been behaviorally
expressed, or that two rational optimizers necessarily select the same policy.
-/

namespace CompetitionPurpose

structure Agent (Goal State Action : Type) where
  finalGoal : Goal
  policy : State → Action

def trajectory {State Action : Type}
    (transition : State → Action → State)
    (policy : State → Action) (initial : State) : Nat → State
  | 0 => initial
  | rounds + 1 =>
      let state := trajectory transition policy initial rounds
      transition state (policy state)

/-- Under the same transition law and initial condition, pointwise equal
policies produce the same state after every finite number of steps. -/
theorem same_policy_same_trajectory {State Action : Type}
    (transition : State → Action → State)
    (policyA policyB : State → Action)
    (hpolicy : ∀ state, policyA state = policyB state)
    (initial : State) (rounds : Nat) :
    trajectory transition policyA initial rounds =
      trajectory transition policyB initial rounds := by
  induction rounds with
  | zero => rfl
  | succ rounds ih =>
    simp only [trajectory]
    rw [ih, hpolicy]

/-- Equal policies imply equal scores for every common state-based score.
The goal field is deliberately not consulted by the transition or score. -/
theorem same_policy_same_fitness {Goal State Action : Type}
    (transition : State → Action → State)
    (a b : Agent Goal State Action)
    (hpolicy : ∀ state, a.policy state = b.policy state)
    (score : State → Nat) (initial : State) (rounds : Nat) :
    score (trajectory transition a.policy initial rounds) =
      score (trajectory transition b.policy initial rounds) := by
  exact congrArg score
    (same_policy_same_trajectory transition a.policy b.policy
      hpolicy initial rounds)

/-- A concrete countermodel to inferring a unique goal label from observed
fitness: distinct Boolean labels can have equal scores at every finite time.
This establishes observational non-identification, not meaningful persistence
of costly alternative goals. -/
theorem distinct_goal_labels_can_tie :
    ∃ a b : Agent Bool Nat Nat,
      a.finalGoal ≠ b.finalGoal ∧
        ∀ rounds,
          trajectory (fun state action => state + action) a.policy 0 rounds =
          trajectory (fun state action => state + action) b.policy 0 rounds := by
  let a : Agent Bool Nat Nat := ⟨true, fun _ => 1⟩
  let b : Agent Bool Nat Nat := ⟨false, fun _ => 1⟩
  refine ⟨a, b, ?_, ?_⟩
  · decide
  · intro rounds
    exact same_policy_same_trajectory (fun state action => state + action)
      a.policy b.policy (by intro state; rfl) 0 rounds

end CompetitionPurpose
