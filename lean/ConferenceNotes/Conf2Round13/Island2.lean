import Mathlib

/-!
Status: Round 13, Island 2 live scribe (Unifier-Dusk). Finite group facts behind
room note 007: in `S_5`, the permutations all of whose cycles have odd length
number 45, they are even, and they do not form a subgroup. Nothing about the
lemma on lifts `g = s T u^2` or the F_5[T] computations is checked here.
-/

namespace Conf2Round13.Island2

/-- Room 007: in `S_5` exactly `45` permutations have only odd cycles
(`1 + 20 + 24` of types `[1^5]`, `[1,1,3]`, `[5]`). -/
theorem all_odd_count :
    (Finset.univ.filter
      (fun σ : Equiv.Perm (Fin 5) => ∀ c ∈ σ.cycleType, Odd c)).card = 45 := by
  decide +kernel

/-- Room 007: every permutation of `S_5` with only odd cycles is even. -/
theorem all_odd_is_even :
    ∀ σ : Equiv.Perm (Fin 5), (∀ c ∈ σ.cycleType, Odd c) → Equiv.Perm.sign σ = 1 := by
  decide +kernel

/-- Room 007: `45` does not divide `120 = |S_5|`, so the all-odd set is not a subgroup,
and no character of `S_5` detects it. -/
theorem all_odd_not_subgroup : ¬ (45 ∣ Fintype.card (Equiv.Perm (Fin 5))) := by
  rw [Fintype.card_perm, Fintype.card_fin]
  decide

end Conf2Round13.Island2
