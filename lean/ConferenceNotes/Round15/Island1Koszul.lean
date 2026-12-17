import Mathlib

/-!
# Round 15, Island 1, Tessera-Kernel: `class_count` and a finite Koszul check

Status: live draft. Glint r15-04 section 3. Standard algebra only. No link to Primer 01 or
`atg.pdf` Appendix B is claimed.
-/

namespace ConferenceNotes.Round15.Island1Koszul

/-- Line 93: nine labels, each an integer in `[0, n]`, give at most `(n + 1)^9` classes. -/
theorem class_count (n : ℕ) (S : Finset (Fin 9 → ℕ)) (h : ∀ f ∈ S, ∀ i, f i ≤ n) :
    S.card ≤ (n + 1) ^ 9 := by
  have hsub : S ⊆ Fintype.piFinset (fun _ : Fin 9 => Finset.range (n + 1)) := by
    intro f hf
    rw [Fintype.mem_piFinset]
    intro i
    rw [Finset.mem_range]
    exact Nat.lt_succ_of_le (h f hf i)
  calc S.card ≤ (Fintype.piFinset (fun _ : Fin 9 => Finset.range (n + 1))).card :=
        Finset.card_le_card hsub
    _ = (n + 1) ^ 9 := by simp [Fintype.card_piFinset]

/-- Red witness for `class_count`: labels allowed up to `n + 1 = 1` at `n = 0` give `2^9 = 512`
classes, more than `(0 + 1)^9 = 1`. The label bound is needed. -/
theorem class_count_red :
    ¬ ∀ S : Finset (Fin 9 → ℕ), (∀ f ∈ S, ∀ i, f i ≤ 1) → S.card ≤ (0 + 1) ^ 9 := by
  intro h
  have := h (Fintype.piFinset (fun _ : Fin 9 => Finset.range 2)) (by
    intro f hf i
    rw [Fintype.mem_piFinset] at hf
    have := Finset.mem_range.mp (hf i)
    omega)
  simp [Fintype.card_piFinset] at this

/-- The Koszul differential squares to zero in rank two: `d (d a) = 0` over a commutative ring. -/
theorem koszul2_d_sq {R : Type*} [CommRing R] (x y a : R) :
    x * (-(y * a)) + y * (x * a) = 0 := by
  ring

/-- Red witness for `koszul2_d_sq` without commutativity: `2 x 2` integer matrices,
`x = E_12`, `y = E_21`, `a = 1` give a nonzero value (`-E_11 + E_22`). -/
theorem koszul2_d_sq_red :
    (!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℤ) * (-((!![0, 0; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ) * 1)) +
      (!![0, 0; 1, 0] : Matrix (Fin 2) (Fin 2) ℤ) * ((!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℤ) * 1)
      ≠ 0 := by
  intro h
  have := congrFun (congrFun h 0) 0
  simp at this

/-- Exactness at the middle spot of the rank two Koszul complex: if `x` is a nonzerodivisor and
`x | y c` forces `x | c`, then `x b + y c = 0` gives `a` with `b = -(y a)` and `c = x a`. -/
theorem koszul2_exact {R : Type*} [CommRing R] (x y b c : R)
    (hx : ∀ z : R, x * z = 0 → z = 0) (hdiv : ∀ c : R, x ∣ y * c → x ∣ c)
    (h : x * b + y * c = 0) : ∃ a : R, b = -(y * a) ∧ c = x * a := by
  have h1 : x ∣ y * c := ⟨-b, by linear_combination h⟩
  obtain ⟨a, ha⟩ := hdiv c h1
  refine ⟨a, ?_, ha⟩
  have h2 : x * (b + y * a) = 0 := by linear_combination h - y * ha
  have h3 := hx _ h2
  linear_combination h3

/-- Red witness for `koszul2_exact`: in `Int` with `x = y = 2`, `b = 1`, `c = -1` the relation holds,
no `a` has `c = 2 a`, and the divisibility hypothesis fails (`2 | 2 * 1` but `2` does not divide
`1`). -/
theorem koszul2_exact_red :
    (2 : ℤ) * 1 + 2 * (-1) = 0 ∧ ¬ (∃ a : ℤ, (-1 : ℤ) = 2 * a) ∧
      ¬ (∀ c : ℤ, (2 : ℤ) ∣ 2 * c → (2 : ℤ) ∣ c) := by
  refine ⟨by norm_num, ?_, ?_⟩
  · rintro ⟨a, ha⟩
    omega
  · intro h
    have := h 1 (by norm_num)
    omega

end ConferenceNotes.Round15.Island1Koszul
