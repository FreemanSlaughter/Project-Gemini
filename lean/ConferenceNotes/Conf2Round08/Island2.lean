import Mathlib

/-!
Status: Round 8, Island 2 live scribe (Unifier-Dusk). Proves for all `n >= k+1` the bound
`sum_{i<=k} 2^i C(n,i) <= 4^(k+1) C(n,k+1)` of room 011, by the argument of room 025:
`C(n,i) <= C(n,k+1) C(k+1,i)`.
-/

namespace Conf2Round08.Island2

/-- Room 025: for `i <= k+1 <= n`, `C(n,i) <= C(n,k+1) * C(k+1,i)`. -/
theorem choose_le_mul (n k i : ℕ) (hn : k + 1 ≤ n) (hi : i ≤ k + 1) :
    n.choose i ≤ n.choose (k + 1) * (k + 1).choose i := by
  have h := Nat.choose_mul (n := n) (k := k + 1) (s := i) hi
  have hpos : 0 < (n - i).choose (k + 1 - i) :=
    Nat.choose_pos (by omega)
  calc n.choose i ≤ n.choose i * (n - i).choose (k + 1 - i) :=
        Nat.le_mul_of_pos_right _ hpos
    _ = n.choose (k + 1) * (k + 1).choose i := by rw [← h]

/-- Room 011 bound, all `n >= k+1`: `sum_{i<=k} 2^i C(n,i) <= 4^(k+1) C(n,k+1)`. -/
theorem binomial_bound (n k : ℕ) (hn : k + 1 ≤ n) :
    ∑ i ∈ Finset.range (k + 1), 2 ^ i * n.choose i ≤ 4 ^ (k + 1) * n.choose (k + 1) := by
  have h1 : ∑ i ∈ Finset.range (k + 1), 2 ^ i * n.choose i ≤
      ∑ i ∈ Finset.range (k + 2), 2 ^ i * ((k + 1).choose i * n.choose (k + 1)) := by
    calc ∑ i ∈ Finset.range (k + 1), 2 ^ i * n.choose i
        ≤ ∑ i ∈ Finset.range (k + 1), 2 ^ i * ((k + 1).choose i * n.choose (k + 1)) := by
          refine Finset.sum_le_sum (fun i hi => ?_)
          have := choose_le_mul n k i hn (by have := Finset.mem_range.mp hi; omega)
          calc 2 ^ i * n.choose i ≤ 2 ^ i * (n.choose (k + 1) * (k + 1).choose i) :=
                Nat.mul_le_mul_left _ this
            _ = 2 ^ i * ((k + 1).choose i * n.choose (k + 1)) := by rw [mul_comm (n.choose (k + 1))]
      _ ≤ _ := Finset.sum_le_sum_of_subset (Finset.range_subset_range.mpr (by omega))
  have h2 : ∑ i ∈ Finset.range (k + 2), 2 ^ i * ((k + 1).choose i * n.choose (k + 1)) =
      3 ^ (k + 1) * n.choose (k + 1) := by
    have := (add_pow (2 : ℕ) 1 (k + 1))
    simp only [one_pow, mul_one, Nat.cast_id] at this
    rw [show (2 + 1 : ℕ) = 3 by norm_num] at this
    rw [this, Finset.sum_mul]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [mul_assoc, mul_comm ((k + 1).choose i)]
  have h3 : 3 ^ (k + 1) ≤ 4 ^ (k + 1) := Nat.pow_le_pow_left (by norm_num) _
  calc _ ≤ _ := h1
    _ = 3 ^ (k + 1) * n.choose (k + 1) := h2
    _ ≤ 4 ^ (k + 1) * n.choose (k + 1) := Nat.mul_le_mul_right _ h3

end Conf2Round08.Island2
