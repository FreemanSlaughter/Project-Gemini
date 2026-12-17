open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Each Bill 1 branch is at most `C - 2e` (70ths): `u <= q` and `z, j >= 0`. -/
theorem b1Br_le_C {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he : 0 ≤ e)
    (heA : e ≤ A) : b1Br A q f e ≤ cLoc A f - 140 * e := by
  have hp := p_le_q hA hq hf he heA
  have hz := z_nonneg A q e
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  unfold b1Br
  have hmod : (q + e - pLoc A q f e) % 2 ≤ 1 := by omega
  split_ifs <;> omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- `A in {2, 3}`: the sum of the Bill 1 branches is at most `-35 A`, for every `q >= 1`, `f >= 0`,
every partition. Single-vertex facts by `omega` through `zFun`, `pLoc`, `cLoc`, then the partition
cases. -/
theorem local_014_br1_A23 {A q f e1 e2 e3 e4 : ℤ} (hA2 : 2 ≤ A) (hA3 : A ≤ 3) (hq : 1 ≤ q)
    (hf : 0 ≤ f)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A) :
    b1Br A q f e1 + b1Br A q f e2 + b1Br A q f e3 + b1Br A q f e4 ≤ -35 * A := by
  have hcle : ∀ e : ℤ, 0 ≤ e → e ≤ A → b1Br A q f e ≤ cLoc A f - 140 * e :=
    fun e he heA => b1Br_le_C (by omega) hq hf he heA
  by_cases hbig : (A = 2 ∧ 2 ≤ f) ∨ (A = 3 ∧ 1 ≤ f)
  · have hc : 4 * cLoc A f ≤ 105 * A := by
      unfold cLoc
      split_ifs <;> omega
    have c1 := hcle e1 h1 (by omega)
    have c2 := hcle e2 h2 (by omega)
    have c3 := hcle e3 h3 (by omega)
    have c4 := hcle e4 h4 (by omega)
    omega
  · have e4eq : e4 = A - e1 - e2 - e3 := by omega
    subst e4eq
    have hA : A = 2 ∨ A = 3 := by omega
    rcases hA with rfl | rfl
    · have hf1 : f = 0 ∨ f = 1 := by omega
      have hc70 : cLoc 2 f ≤ 70 := by
        unfold cLoc
        split_ifs <;> omega
      have v0 : b1Br 2 q f 0 ≤ cLoc 2 f := by
        have := hcle 0 (by omega) (by omega)
        omega
      have v1 : b1Br 2 q f 1 ≤ cLoc 2 f - 175 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v2 : b1Br 2 q f 2 ≤ cLoc 2 f - 420 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have b1 : e1 ≤ 2 := by omega
      have b2 : e2 ≤ 2 := by omega
      have b3 : e3 ≤ 2 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> omega
    · have hf0 : f = 0 := by omega
      subst hf0
      have v0 : b1Br 3 q 0 0 ≤ 105 := by
        have := hcle 0 (by omega) (by omega)
        simp only [cLoc] at this
        omega
      have v1 : b1Br 3 q 0 1 ≤ -105 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v2 : b1Br 3 q 0 2 ≤ -210 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v3 : b1Br 3 q 0 3 ≤ -455 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have b1 : e1 ≤ 3 := by omega
      have b2 : e2 ≤ 3 := by omega
      have b3 : e3 ≤ 3 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> omega

end ConferenceNotes.Round13.Island2
