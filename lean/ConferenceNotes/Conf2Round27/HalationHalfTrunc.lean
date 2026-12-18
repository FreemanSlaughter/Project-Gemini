import Mathlib
import ConferenceNotes.Conf2Round26.Island3Trunc

/-!
# Round 27 (Halation): complement pairing for any symmetric profile, with half weight at 1/2

For a profile `h` with `h (1 - s) = h s` that does not vanish at `1/2` (for example the
cosine-Mobius profiles `cos ((f*pi/4) (1 - 2 s))`, with `h (1/2) = 1`), the plain truncation
`h * 1_{[0,1/2]}` double counts subset sums equal to `1/2`. The half-weight truncation fixes it.
-/

namespace Conf2Round27HalationHalfTrunc

open Finset

/-- `h` on `s < 1/2`, `h(1/2)/2` at `s = 1/2`, zero beyond. -/
noncomputable def halfTrunc (h : ℝ → ℝ) (s : ℝ) : ℝ :=
  if s < 1 / 2 then h s else if s = 1 / 2 then h s / 2 else 0

theorem halfTrunc_pair (h : ℝ → ℝ) (hsym : ∀ s, h (1 - s) = h s) (s : ℝ) :
    halfTrunc h s + halfTrunc h (1 - s) = h s := by
  unfold halfTrunc
  rcases lt_trichotomy s (1 / 2) with hlt | heq | hgt
  · rw [if_pos hlt, if_neg (by linarith), if_neg (by linarith)]; ring
  · subst heq
    have h1 : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
    rw [h1]; norm_num
  · rw [if_neg (by linarith), if_neg (by linarith), if_pos (by linarith), hsym]; ring

/-- Even `k`: the half-weight truncated alternating sum is half the symmetric-profile sum. -/
theorem halfTrunc_even {k : ℕ} (hk : Even k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1)
    (h : ℝ → ℝ) (hsym : ∀ s, h (1 - s) = h s) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * halfTrunc h (∑ i ∈ S, x i)
      = 1 / 2 * ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * h (∑ i ∈ S, x i) := by
  have := Conf2Round26Island3Trunc.trunc_half hk x hs (halfTrunc h) h (halfTrunc_pair h hsym)
  linarith

/-- The plain truncation fails when `h (1/2) = 1`: with `k = 2` and parts `(1/2, 1/2)`,
`gT s + gT (1 - s)` at `s = 1/2` is `2`, not `h (1/2) = 1`. -/
theorem plain_trunc_pair_fails (h : ℝ → ℝ) (h12 : h (1 / 2) = 1) :
    (if (1 / 2 : ℝ) ≤ 1 / 2 then h (1 / 2) else 0) + (if (1 - 1 / 2 : ℝ) ≤ 1 / 2 then h (1 - 1 / 2) else 0)
      ≠ h (1 / 2) := by
  have h1 : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
  rw [h1, if_pos le_rfl, h12]; norm_num

end Conf2Round27HalationHalfTrunc
