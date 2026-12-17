import Mathlib
import ConferenceNotes.Common.Char3

/-!
# Round 9, Island 1 (Ansible-Tessera, `littlewood-10`)

DRAFT, NOT TYPECHECKED. This session had no shell, so nothing here was run through `lean`.
To check: copy to `lean-notes/ConferenceNotes/Round09/Island1.lean` and run
`python3 check_lean_file.py` on it. Expect small tactic repairs, not statement changes.

Contents:
1. Afterglow's exact five-factor survivor test (R9 001).
2. Seven or more factors always cost more than 1 (R9 001).
3. Photon 031 composition-exclusion exponent `5 (a + b + 2) <= n + 35` for `a, b >= 5`.
4. Sheaf 034, the `a != 1` case of `f(a T + b) = f(T) + c`.
-/

open Polynomial

namespace ConferenceNotes.Round09.Island1

/-- Two cases for the positive part `max (1 - x / y) 0` with `y = .1864285`. -/
theorem pos_cases (x : ℝ) :
    (max (1 - x / (1864285 / 10000000)) 0 = 1 - x / (1864285 / 10000000) ∧
        x ≤ 1864285 / 10000000) ∨
      (max (1 - x / (1864285 / 10000000)) 0 = 0 ∧ 1864285 / 10000000 ≤ x) := by
  by_cases h : x ≤ 1864285 / 10000000
  · left
    refine ⟨max_eq_left ?_, h⟩
    have hy : (0 : ℝ) < 1864285 / 10000000 := by norm_num
    rw [sub_nonneg, div_le_one hy]
    exact h
  · right
    push_neg at h
    refine ⟨max_eq_right ?_, h.le⟩
    have hy : (0 : ℝ) < 1864285 / 10000000 := by norm_num
    rw [sub_nonpos, one_le_div hy]
    exact h.le

/-- Afterglow R9 001: with `D = .2083`, `z = D / 2.425`, `y = .895 D`, `lambda = .614`,
five factors `x_i >= z` summing to 1 have survivor weight `W > 0` exactly when every
`x_i < 1 - (4 - 1 / lambda) y`. -/
theorem quintuple_survivor (x1 x2 x3 x4 x5 : ℝ)
    (h1 : 2083 / 10000 * (40 / 97) ≤ x1) (h2 : 2083 / 10000 * (40 / 97) ≤ x2)
    (h3 : 2083 / 10000 * (40 / 97) ≤ x3) (h4 : 2083 / 10000 * (40 / 97) ≤ x4)
    (h5 : 2083 / 10000 * (40 / 97) ≤ x5) (hs : x1 + x2 + x3 + x4 + x5 = 1) :
    0 < 1 - 307 / 500 *
        (max (1 - x1 / (1864285 / 10000000)) 0 + max (1 - x2 / (1864285 / 10000000)) 0 +
          max (1 - x3 / (1864285 / 10000000)) 0 + max (1 - x4 / (1864285 / 10000000)) 0 +
          max (1 - x5 / (1864285 / 10000000)) 0) ↔
      (x1 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x2 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x3 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x4 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x5 < 1 - (4 - 500 / 307) * (1864285 / 10000000)) := by
  have a1 := le_max_left (1 - x1 / (1864285 / 10000000)) 0
  have a2 := le_max_left (1 - x2 / (1864285 / 10000000)) 0
  have a3 := le_max_left (1 - x3 / (1864285 / 10000000)) 0
  have a4 := le_max_left (1 - x4 / (1864285 / 10000000)) 0
  have a5 := le_max_left (1 - x5 / (1864285 / 10000000)) 0
  have b1 := le_max_right (1 - x1 / (1864285 / 10000000)) 0
  have b2 := le_max_right (1 - x2 / (1864285 / 10000000)) 0
  have b3 := le_max_right (1 - x3 / (1864285 / 10000000)) 0
  have b4 := le_max_right (1 - x4 / (1864285 / 10000000)) 0
  have b5 := le_max_right (1 - x5 / (1864285 / 10000000)) 0
  constructor
  · intro hW
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> by_contra hc <;> push_neg at hc <;> linarith
  · rintro ⟨c1, c2, c3, c4, c5⟩
    rcases pos_cases x1 with ⟨e1, f1⟩ | ⟨e1, f1⟩ <;>
    rcases pos_cases x2 with ⟨e2, f2⟩ | ⟨e2, f2⟩ <;>
    rcases pos_cases x3 with ⟨e3, f3⟩ | ⟨e3, f3⟩ <;>
    rcases pos_cases x4 with ⟨e4, f4⟩ | ⟨e4, f4⟩ <;>
    rcases pos_cases x5 with ⟨e5, f5⟩ | ⟨e5, f5⟩ <;>
    linarith

/-- Seven or more factors cost more than 1, so the weight `W` is negative
(`lambda (7 - 1 / y) > 1.0045`). -/
theorem seven_factors_negative {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (hcard : 7 ≤ s.card) (hs : ∑ i ∈ s, x i = 1) :
    1 - 307 / 500 * ∑ i ∈ s, max (1 - x i / (1864285 / 10000000)) 0 < 0 := by
  have hle : ∑ i ∈ s, (1 - x i / (1864285 / 10000000)) ≤
      ∑ i ∈ s, max (1 - x i / (1864285 / 10000000)) 0 :=
    Finset.sum_le_sum (fun i _ => le_max_left _ _)
  have heq : ∑ i ∈ s, (1 - x i / (1864285 / 10000000)) =
      (s.card : ℝ) - (∑ i ∈ s, x i) / (1864285 / 10000000) := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div]
    simp
  have hc : (7 : ℝ) ≤ s.card := by exact_mod_cast hcard
  rw [hs] at heq
  linarith

/-- A divisor `a > 1` of a number coprime to 6 is at least 5. -/
theorem coprime_six_ge_five (a : ℕ) (h1 : 1 < a) (h : Nat.Coprime a 6) : 5 ≤ a := by
  by_contra hlt
  push_neg at hlt
  interval_cases a <;> exact absurd h (by decide)

/-- Elementary core: `a, b >= 5` gives `5 (a + b) <= a b + 25`, from `(a - 5)(b - 5) >= 0`. -/
theorem composition_exponent (a b : ℕ) (ha : 5 ≤ a) (hb : 5 ≤ b) :
    5 * (a + b) ≤ a * b + 25 := by
  obtain ⟨a', rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨b', rfl⟩ := Nat.exists_eq_add_of_le hb
  nlinarith [Nat.zero_le (a' * b')]

/-- Photon 031: if `n = a b` with `a, b > 1` and `n` coprime to 6, the number of inner/outer
pairs `3^(a + b + 2)` satisfies `5 (a + b + 2) <= n + 35`, i.e. exponent `<= n/5 + 7`. -/
theorem composition_split (n a b : ℕ) (hn : n = a * b) (ha : 1 < a) (hb : 1 < b)
    (hcop : Nat.Coprime n 6) : 5 * (a + b + 2) ≤ n + 35 := by
  have hda : a ∣ n := ⟨b, hn⟩
  have hdb : b ∣ n := ⟨a, by rw [hn, mul_comm]⟩
  have ha5 := coprime_six_ge_five a ha (Nat.Coprime.coprime_dvd_left hda hcop)
  have hb5 := coprime_six_ge_five b hb (Nat.Coprime.coprime_dvd_left hdb hcop)
  have := composition_exponent a b ha5 hb5
  subst hn
  linarith

/-- Sheaf 034, case `a != 1`: a fixed point of `T -> a T + b` forces `c = 0`, so
`f(a T + b) = f(T) + c` with `c != 0` is impossible. -/
theorem shift_fixed_point {K : Type*} [Field K] (f : K[X]) (a b c : K) (ha : a ≠ 1)
    (h : f.comp (C a * X + C b) = f + C c) : c = 0 := by
  have h1a : (1 - a) ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  have ht : a * (b / (1 - a)) + b = b / (1 - a) := by
    field_simp
    ring
  have hev := congrArg (Polynomial.eval (b / (1 - a))) h
  simp only [eval_comp, eval_add, eval_mul, eval_C, eval_X] at hev
  rw [ht] at hev
  linarith

end ConferenceNotes.Round09.Island1
