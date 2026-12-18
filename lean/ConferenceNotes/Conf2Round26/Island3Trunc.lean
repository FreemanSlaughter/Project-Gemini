import Mathlib

/-!
# Round 26 coffee break: complement pairing for every even `k` at once

If `gT s + gT (1 - s) = gP s` for all `s`, and the parts sum to one, then for even `k` twice the
`gT` alternating subset sum equals the `gP` alternating subset sum. No case split on `k`.
-/

namespace Conf2Round26Island3Trunc

open Finset

/-- Complement pairing: for even `k` and parts summing to one, `2 * (gT sum) = gP sum`. -/
theorem trunc_half {k : ℕ} (hk : Even k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1)
    (gT gP : ℝ → ℝ) (hpair : ∀ s, gT s + gT (1 - s) = gP s) :
    2 * ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (∑ i ∈ S, x i)
      = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gP (∑ i ∈ S, x i) := by
  have hcompl : ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (∑ i ∈ S, x i)
      = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (1 - ∑ i ∈ S, x i) := by
    refine (Fintype.sum_equiv (compl_involutive (α := Finset (Fin k))).toPerm _ _ ?_)
    intro S
    have h1 : ∑ i ∈ Sᶜ, x i = 1 - ∑ i ∈ S, x i := by
      have := Finset.sum_compl_add_sum S x
      linarith
    have h2 : (-1 : ℝ) ^ (Sᶜ).card = (-1 : ℝ) ^ S.card := by
      have hc : (Sᶜ).card + S.card = k := by
        have := Finset.card_compl_add_card S
        simpa using this
      have h3 : (-1 : ℝ) ^ (Sᶜ).card * (-1 : ℝ) ^ S.card = 1 := by
        rw [← pow_add, hc, hk.neg_one_pow]
      rcases neg_one_pow_eq_or ℝ S.card with h | h <;>
        rcases neg_one_pow_eq_or ℝ (Sᶜ).card with h' | h' <;>
        rw [h, h'] at h3 ⊢ <;> first | done | (exfalso; norm_num at h3)
    simp only [Function.Involutive.coe_toPerm, h1, h2, sub_sub_cancel]
  calc 2 * ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (∑ i ∈ S, x i)
      = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (∑ i ∈ S, x i)
        + ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (1 - ∑ i ∈ S, x i) := by
        rw [← hcompl]; ring
    _ = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gP (∑ i ∈ S, x i) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun S _ => ?_
        rw [← hpair]; ring

end Conf2Round26Island3Trunc
