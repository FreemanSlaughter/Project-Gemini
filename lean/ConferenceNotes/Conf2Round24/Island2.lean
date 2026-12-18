import Mathlib

/-!
# Conference 2, Round 24, Island 2 (Unifier-Dusk, littlewood-11)

The periodicity count behind the window arithmetic of Round 23 (`r23_patterns.json`, `r23_triangle.json`).
-/

namespace Conf2Round24.Island2

/-- Number of integers in `[a, a + n)` coprime to `q` (the definition used in Round 23). -/
def coprimeCount (a n q : ℕ) : ℕ := ((List.range n).filter fun i => Nat.gcd (a + i) q = 1).length

/-- The indicator of coprimality with `q`. -/
def ind (q m : ℕ) : ℕ := if Nat.gcd m q = 1 then 1 else 0

/-- The list count equals a finite sum of indicators. -/
theorem coprimeCount_eq_sum (a n q : ℕ) :
    coprimeCount a n q = ∑ i ∈ Finset.range n, ind q (a + i) := by
  induction n with
  | zero => simp [coprimeCount]
  | succ n ih =>
    rw [Finset.sum_range_succ, ← ih]
    unfold coprimeCount ind
    rw [List.range_succ, List.filter_append, List.length_append]
    by_cases h : Nat.gcd (a + n) q = 1 <;> simp [h]

/-- The indicator is `q`-periodic. -/
theorem ind_period (q m : ℕ) : ind q (m + q) = ind q m := by
  have hg : Nat.gcd (m + q) q = Nat.gcd m q := Nat.gcd_add_self_left _ _
  unfold ind
  by_cases h : Nat.gcd m q = 1
  · have h' : Nat.gcd (m + q) q = 1 := by rw [hg]; exact h
    simp [h, h']
  · have h' : ¬ Nat.gcd (m + q) q = 1 := by rw [hg]; exact h
    simp [h, h']

/-- A window of one full period `q` has the same count wherever it starts. -/
theorem coprimeCount_period (a q : ℕ) : coprimeCount a q q = coprimeCount 0 q q := by
  rw [coprimeCount_eq_sum, coprimeCount_eq_sum]
  induction a with
  | zero => rfl
  | succ a ih =>
    rw [← ih]
    have h1 := Finset.sum_range_succ' (fun i => ind q (a + i)) q
    have h2 := Finset.sum_range_succ (fun i => ind q (a + i)) q
    have e : ∑ i ∈ Finset.range q, ind q (a + (i + 1)) = ∑ i ∈ Finset.range q, ind q (a + 1 + i) :=
      Finset.sum_congr rfl (fun i _ => by rw [show a + (i + 1) = a + 1 + i by ring])
    have h3 : ind q (a + q) = ind q (a + 0) := ind_period q a
    omega

/-- Shifting a window by `q` does not change its count. -/
theorem coprimeCount_shift (a n q : ℕ) : coprimeCount (a + q) n q = coprimeCount a n q := by
  rw [coprimeCount_eq_sum, coprimeCount_eq_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [show a + q + i = a + i + q by ring]
  exact ind_period q (a + i)

/-- The periodicity identity behind the window arithmetic of Round 23: the number of integers in
`[a, a + blocks * q + rem)` coprime to `q` equals `blocks` times the number of units modulo `q`, plus the count in the
first `rem` integers of the window. -/
theorem coprimeCount_window (q blocks rem : ℕ) : ∀ a : ℕ,
    coprimeCount a (blocks * q + rem) q = blocks * coprimeCount 0 q q + coprimeCount a rem q := by
  induction blocks with
  | zero => intro a; simp
  | succ b ih =>
    intro a
    have hsplit : (b + 1) * q + rem = q + (b * q + rem) := by ring
    rw [hsplit, coprimeCount_eq_sum, Finset.sum_range_add]
    have h1 : ∑ x ∈ Finset.range q, ind q (a + x) = coprimeCount 0 q q := by
      rw [← coprimeCount_period a q, coprimeCount_eq_sum]
    have h2 : ∑ x ∈ Finset.range (b * q + rem), ind q (a + (q + x)) = coprimeCount (a + q) (b * q + rem) q := by
      rw [coprimeCount_eq_sum]
      exact Finset.sum_congr rfl (fun i _ => by rw [show a + (q + i) = a + q + i by ring])
    rw [h1, h2, ih (a + q), coprimeCount_shift]
    ring

/-- The unit counts of the six Round 23 windows `[A, B]` follow from the periodicity identity and short direct counts:
`r23_patterns.json` gives `222, 814, 623790` and `r23_triangle.json` gives `165, 558, 327682`. -/
theorem round23_window_counts :
    coprimeCount 7 (27 * 30 + 17) 30 = 222 ∧ coprimeCount 11 (16 * 210 + 189) 210 = 814 ∧
    coprimeCount 221 (1299 * 2310 + 1281) 2310 = 623790 ∧
    coprimeCount 7 (20 * 30 + 13) 30 = 165 ∧ coprimeCount 137 (11 * 210 + 121) 210 = 558 ∧
    coprimeCount 221 (682 * 2310 + 1533) 2310 = 327682 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> rw [coprimeCount_window] <;> decide +kernel

end Conf2Round24.Island2
