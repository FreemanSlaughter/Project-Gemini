import Mathlib
import ConferenceNotes.Conf2Round26.HalationTruncPair
import ConferenceNotes.Conf2Round26.Island3Trunc

/-!
# Round 27 (Halation): the truncated Beta(0,2) score, for every even and every odd `k`

* `trunc_even`: Ferrite's `trunc_half` instantiated with `HalationTruncPair.gT` and `gB2`:
  for even `k` and parts summing to one, the truncated alternating subset sum (no factor 1/2)
  equals `1/2` times the polynomial one. This covers `k = 6` (the case whose direct 64-term
  proof timed out in Round 26).
* `poly_odd_zero`: for odd `k`, any profile with `gP (1 - s) = gP s` has alternating subset
  sum zero over parts summing to one. Hence odd-`k` statements must use the truncated profile.
-/

namespace Conf2Round27HalationTruncInst

open Finset HalationTruncPair

theorem trunc_even {k : ℕ} (hk : Even k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gT (∑ i ∈ S, x i)
      = 1 / 2 * ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gB2 (∑ i ∈ S, x i) := by
  have h := Conf2Round26Island3Trunc.trunc_half hk x hs gT gB2
    (fun s => pair s (1 - s) (by ring))
  linarith

theorem poly_odd_zero {k : ℕ} (hk : Odd k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1)
    (gP : ℝ → ℝ) (hsym : ∀ s, gP (1 - s) = gP s) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gP (∑ i ∈ S, x i) = 0 := by
  have hcompl : ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gP (∑ i ∈ S, x i)
      = ∑ S : Finset (Fin k), -((-1 : ℝ) ^ S.card * gP (∑ i ∈ S, x i)) := by
    refine (Fintype.sum_equiv (compl_involutive (α := Finset (Fin k))).toPerm _ _ ?_)
    intro S
    have h1 : ∑ i ∈ Sᶜ, x i = 1 - ∑ i ∈ S, x i := by
      have := Finset.sum_compl_add_sum S x
      linarith
    have hc : (Sᶜ).card + S.card = k := by simp [Finset.card_compl_add_card S]
    have h3 : (-1 : ℝ) ^ (Sᶜ).card * (-1 : ℝ) ^ S.card = -1 := by
      rw [← pow_add, hc, hk.neg_one_pow]
    have h2 : (-1 : ℝ) ^ (Sᶜ).card = -(-1 : ℝ) ^ S.card := by
      rcases neg_one_pow_eq_or ℝ S.card with h | h <;>
        rcases neg_one_pow_eq_or ℝ (Sᶜ).card with h' | h' <;>
        rw [h, h'] at h3 ⊢ <;> first | (exfalso; norm_num at h3; done) | norm_num
    simp only [Function.Involutive.coe_toPerm, h1, h2, hsym]
    ring
  rw [Finset.sum_neg_distrib] at hcompl
  linarith

/-- The Beta(0,2) polynomial is symmetric, so its odd-`k` subset sums vanish. -/
theorem gB2_odd_zero {k : ℕ} (hk : Odd k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * gB2 (∑ i ∈ S, x i) = 0 :=
  poly_odd_zero hk x hs gB2 gB2_symm

/-- The `k = 6` instance, the case left open in Round 26. -/
theorem trunc_k6 (x : Fin 6 → ℝ) (hs : ∑ i, x i = 1) :
    ∑ S : Finset (Fin 6), (-1 : ℝ) ^ S.card * gT (∑ i ∈ S, x i)
      = 1 / 2 * ∑ S : Finset (Fin 6), (-1 : ℝ) ^ S.card * gB2 (∑ i ∈ S, x i) :=
  trunc_even (by decide) x hs

end Conf2Round27HalationTruncInst
