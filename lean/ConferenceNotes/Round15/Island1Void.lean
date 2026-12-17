import Mathlib
import ConferenceNotes.Round13.Island2

/-!
# Round 15, Island 1, Tessera-Kernel: Void r15-02, the claim `sum b_i <= -max(C_P, 0)`

Status: live draft. Units are 70ths, as in `Round13/Island2.lean`. `b1BrZ` is Void's
`b_i = C_P - 2 e_i - 3 z'_i - q + u'_i - j'_i / 2`. Checks the local claim only, not the
exponent arithmetic of the `2249/5247` candidate.
-/

namespace ConferenceNotes.Round15.Island1Void

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2
  ConferenceNotes.Round12.Island2 ConferenceNotes.Round13.Island2

/-- At `A = 1` an empty vertex scores at most `1` (that is `70`). -/
theorem b1Br_A1_empty {q : ℤ} (hq : 1 ≤ q) : b1Br 1 q 0 0 ≤ 70 := by
  have hz0 : zFun 1 q 0 = 0 := by unfold zFun; split_ifs <;> omega
  have hp0 : pLoc 1 q 0 0 = q := by unfold pLoc; rw [hz0]; omega
  unfold b1Br
  simp only [hz0, hp0]
  have e0 : (q + 0 - q) % 2 = 0 := by omega
  rw [e0, max_eq_left (by omega : (0 : ℤ) ≤ q)]
  unfold cLoc
  have hqp : 0 < q := by omega
  simp only [hqp, ite_true]
  omega

/-- At `A = 1` the loaded vertex scores at most `-9/2` (that is `-315`), and `-9/2 - 1/2` for
`q > 1`. This is Void's `-9/2 - 1_{q>1}/2`. -/
theorem b1Br_A1_loaded {q : ℤ} (hq : 1 ≤ q) :
    b1Br 1 q 0 1 ≤ -315 ∧ (1 < q → b1Br 1 q 0 1 ≤ -350) := by
  have hz1 : zFun 1 q 1 = 1 := by unfold zFun; split_ifs <;> omega
  have hp1 : pLoc 1 q 0 1 = q - 1 := by unfold pLoc; rw [hz1]; omega
  unfold b1Br
  rw [hz1, hp1]
  unfold cLoc
  constructor
  · split_ifs <;> omega
  · intro h1
    split_ifs <;> omega

/-- At `A = 1` the sum is at most `-3/2` (that is `-105`), which is `-max(C_P, 0)` with
`C_P = 3/2`. The Round 13 theorem `local_014_br1_A1` gave only `-1/2`. -/
theorem b1Br_A1_sum {q : ℤ} (hq : 1 ≤ q) :
    b1Br 1 q 0 1 + b1Br 1 q 0 0 + b1Br 1 q 0 0 + b1Br 1 q 0 0 ≤ -105 := by
  have a := (b1Br_A1_loaded hq).1
  have b := b1Br_A1_empty hq
  omega

/-- Void's claim, with extra `y`-valuations: for every partition and `dz_i >= 0`,
`sum b1BrZ <= -max(cLoc, 0)`, that is `-max(C_P, 0)` in 70ths. -/
theorem void_sum_le_negCP {A q f e1 e2 e3 e4 d1 d2 d3 d4 : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q)
    (hf : 0 ≤ f) (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A)
    (hd1 : 0 ≤ d1) (hd2 : 0 ≤ d2) (hd3 : 0 ≤ d3) (hd4 : 0 ≤ d4) :
    b1BrZ A q f e1 (zFun A q e1 + d1) + b1BrZ A q f e2 (zFun A q e2 + d2) +
      b1BrZ A q f e3 (zFun A q e3 + d3) + b1BrZ A q f e4 (zFun A q e4 + d4) ≤
      -(max (cLoc A f) 0) := by
  by_cases hA2 : 2 ≤ A
  · have k := local_014_br1_extra_y hA hq hf hf1 h1 h2 h3 h4 hs hd1 hd2 hd3 hd4
    have hc : max (cLoc A f) 0 ≤ 35 * A := by
      unfold cLoc
      split_ifs <;> omega
    omega
  · have hA1 : A = 1 := by omega
    have hf0 := hf1 hA1
    subst hA1
    subst hf0
    have key : ∀ (e d : ℤ), 0 ≤ d → b1BrZ 1 q 0 e (zFun 1 q e + d) ≤ b1Br 1 q 0 e := by
      intro e d hd
      have := b1BrZ_mono (A := 1) (q := q) (f := 0) (e := e) (z := zFun 1 q e) hd
      rw [b1BrZ_eq] at this
      exact this
    have hcase : ∀ e : ℤ, 0 ≤ e → e ≤ 1 →
        (e = 0 ∧ b1Br 1 q 0 e ≤ 70) ∨ (e = 1 ∧ b1Br 1 q 0 e ≤ -315) := by
      intro e he0 he1
      rcases (by omega : e = 0 ∨ e = 1) with rfl | rfl
      · exact Or.inl ⟨rfl, b1Br_A1_empty hq⟩
      · exact Or.inr ⟨rfl, (b1Br_A1_loaded hq).1⟩
    have k1 := key e1 d1 hd1
    have k2 := key e2 d2 hd2
    have k3 := key e3 d3 hd3
    have k4 := key e4 d4 hd4
    have hc : cLoc 1 0 = 105 := by unfold cLoc; norm_num
    rw [hc]
    rcases hcase e1 h1 (by omega) with ⟨_, c1⟩ | ⟨_, c1⟩ <;>
    rcases hcase e2 h2 (by omega) with ⟨_, c2⟩ | ⟨_, c2⟩ <;>
    rcases hcase e3 h3 (by omega) with ⟨_, c3⟩ | ⟨_, c3⟩ <;>
    rcases hcase e4 h4 (by omega) with ⟨_, c4⟩ | ⟨_, c4⟩ <;>
    omega

/-- Red witness: at `A = 1` the Round 13 bound `-35` is strictly weaker than the sharp `-105`,
so `-A/2` alone does not give `-max(C_P, 0) = -3/2` there. -/
theorem void_A1_needs_sharp : ¬ ((-35 : ℤ) ≤ -105) := by
  norm_num

end ConferenceNotes.Round15.Island1Void
