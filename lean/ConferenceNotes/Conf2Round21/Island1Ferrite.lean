import Mathlib
import ConferenceNotes.Conf2Round20.Island1Ferrite

namespace Conf2Round21Island1Ferrite

open Conf2Round20Island1Ferrite

/-- Room 109 target (b), `psi_cap_y`: truncating the layer budget `c` to `min c (y^2)` only
increases the `PSI2` value after capping at `y`. -/
theorem psi_cap_y (W c d u y : ℝ) (hW : 0 < W) (hc : 0 < c) (hd : 0 < d) (hu0 : 0 ≤ u)
    (hud : u ≤ d) (hy : 0 < y) :
    min (psiPhi W c d u) y ≤ psiPhi W (min c (y ^ 2)) d u := by
  by_cases hcy : c ≤ y ^ 2
  · rw [min_eq_left hcy]
    exact min_le_left _ _
  · push_neg at hcy
    rw [min_eq_right hcy.le]
    have hsy : Real.sqrt (y ^ 2) = y := Real.sqrt_sq hy.le
    have hr : 0 < Real.sqrt d := Real.sqrt_pos.mpr hd
    have ht : 0 < Real.sqrt c := Real.sqrt_pos.mpr hc
    have hyc : y ≤ Real.sqrt c := by
      rw [← hsy]; exact Real.sqrt_le_sqrt hcy.le
    unfold psiPhi
    by_cases hWd : W * d < y ^ 2
    · have hWc : W * d < c := by linarith
      rw [if_pos hWd, if_pos hWc]
      exact min_le_left _ _
    · push_neg at hWd
      rw [if_neg (not_lt.mpr hWd), hsy]
      refine le_min (min_le_right _ _) ?_
      by_cases hWc : W * d < c
      · rw [if_pos hWc]
        have ha : 0 < Real.sqrt W := Real.sqrt_pos.mpr hW
        have hr2 : Real.sqrt d * Real.sqrt d = d := Real.mul_self_sqrt hd.le
        have ha2 : Real.sqrt W * Real.sqrt W = W := Real.mul_self_sqrt hW.le
        have hyab : y ≤ Real.sqrt W * Real.sqrt d := by
          by_contra h
          push_neg at h
          have := mul_self_lt_mul_self (by positivity) h
          have e : (Real.sqrt W * Real.sqrt d) * (Real.sqrt W * Real.sqrt d) = W * d := by
            calc (Real.sqrt W * Real.sqrt d) * (Real.sqrt W * Real.sqrt d)
                = (Real.sqrt W * Real.sqrt W) * (Real.sqrt d * Real.sqrt d) := by ring
              _ = W * d := by rw [ha2, hr2]
          nlinarith
        refine le_trans (min_le_left _ _) ?_
        rw [div_le_div_iff₀ hr hy]
        have := mul_le_mul_of_nonneg_left hyab (mul_nonneg ha.le hu0)
        have e2 : Real.sqrt W * u * (Real.sqrt W * Real.sqrt d) = W * u * Real.sqrt d := by
          calc Real.sqrt W * u * (Real.sqrt W * Real.sqrt d)
              = (Real.sqrt W * Real.sqrt W) * u * Real.sqrt d := by ring
            _ = W * u * Real.sqrt d := by rw [ha2]
        linarith
      · rw [if_neg hWc]
        refine le_trans (min_le_left _ _) (le_trans (min_le_right _ _) ?_)
        exact div_le_div_of_nonneg_left (mul_nonneg hW.le hu0) hy hyc

/-- Core of room 109 target (c): for `0 < q <= s <= t` and `u >= 0`,
`min s (u / s) <= u / t + t^2 / q - t`. -/
theorem min_sqrt_core (q s t u : ℝ) (hq : 0 < q) (hqs : q ≤ s) (hst : s ≤ t) (hu : 0 ≤ u) :
    min s (u / s) ≤ u / t + t ^ 2 / q - t := by
  have hs : 0 < s := lt_of_lt_of_le hq hqs
  have ht : 0 < t := lt_of_lt_of_le hs hst
  have key : s * (t - s) / t ≤ t ^ 2 / q - t := by
    rw [div_le_iff₀ ht]
    have : t ^ 2 / q - t = t * (t - q) / q := by field_simp
    rw [this, div_mul_eq_mul_div, le_div_iff₀ hq]
    have h1 : s * q ≤ t * t := mul_le_mul hst (le_trans hqs hst) hq.le ht.le
    have h2 : s * q * (t - s) ≤ t * t * (t - s) :=
      mul_le_mul_of_nonneg_right h1 (sub_nonneg.mpr hst)
    have h3 : t * t * (t - s) ≤ t * t * (t - q) :=
      mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg ht.le ht.le)
    nlinarith
  by_cases hus : u ≤ s ^ 2
  · refine le_trans (min_le_right _ _) ?_
    have h1 : u / s - u / t = u * (t - s) / (s * t) := by field_simp
    have h2 : u * (t - s) / (s * t) ≤ s * (t - s) / t := by
      rw [div_le_div_iff₀ (by positivity) ht]
      nlinarith [mul_nonneg (sub_nonneg.mpr hst) ht.le, mul_nonneg (sub_nonneg.mpr hst) hs.le,
        mul_nonneg (mul_nonneg (sub_nonneg.mpr hst) ht.le) (sub_nonneg.mpr hus)]
    linarith
  · push_neg at hus
    refine le_trans (min_le_left _ _) ?_
    have h3 : s ^ 2 / t ≤ u / t := div_le_div_of_nonneg_right hus.le ht.le
    have h4 : s - s ^ 2 / t = s * (t - s) / t := by field_simp
    linarith

/-- Room 109 target (c), Mode 1: for `0 < m_lo <= M`, `m_lo <= d`, `0 <= u <= d`,
`(u/sqrt d) 1_{d<M} + min (sqrt M) (u / sqrt M) 1_{d>=M} <= sqrt d (sqrt (d/m_lo) - (1 - u/d))`.
The hypothesis `m_lo <= d` is needed: without it the claim fails (for example `d` near 0). -/
theorem psi_mode1 (m_lo M d u : ℝ) (hm : 0 < m_lo) (hmM : m_lo ≤ M) (hmd : m_lo ≤ d)
    (hu0 : 0 ≤ u) (hud : u ≤ d) :
    (if d < M then u / Real.sqrt d else min (Real.sqrt M) (u / Real.sqrt M))
      ≤ Real.sqrt d * (Real.sqrt (d / m_lo) - (1 - u / d)) := by
  have hd : 0 < d := lt_of_lt_of_le hm hmd
  have hq : 0 < Real.sqrt m_lo := Real.sqrt_pos.mpr hm
  have ht : 0 < Real.sqrt d := Real.sqrt_pos.mpr hd
  have ht2 : Real.sqrt d ^ 2 = d := Real.sq_sqrt hd.le
  have hqd : Real.sqrt m_lo ≤ Real.sqrt d := Real.sqrt_le_sqrt hmd
  have hrhs : Real.sqrt d * (Real.sqrt (d / m_lo) - (1 - u / d))
      = u / Real.sqrt d + Real.sqrt d ^ 2 / Real.sqrt m_lo - Real.sqrt d := by
    rw [Real.sqrt_div hd.le]
    field_simp
    have h3 : Real.sqrt d ^ 3 = d * Real.sqrt d := by rw [pow_succ, ht2]
    rw [ht2, h3]
    ring
  rw [hrhs]
  by_cases hdM : d < M
  · rw [if_pos hdM]
    have : Real.sqrt d ≤ Real.sqrt d ^ 2 / Real.sqrt m_lo := by
      rw [le_div_iff₀ hq]; nlinarith
    linarith
  · rw [if_neg hdM]
    push_neg at hdM
    exact min_sqrt_core _ _ _ u hq (Real.sqrt_le_sqrt hmM) (Real.sqrt_le_sqrt hdM) hu0

/-- Room 024 target (d), `psi_tangent_kink`: for `r in (0,1]`, `c in [0,1]`, `X in [0,1]`,
`min r (X/r) <= (r + c (1 - r^2)) - c (1 - X)`. -/
theorem psi_tangent_kink (r c X : ℝ) (hr0 : 0 < r) (hr1 : r ≤ 1) (hc0 : 0 ≤ c) (hc1 : c ≤ 1)
    (hX0 : 0 ≤ X) (hX1 : X ≤ 1) :
    min r (X / r) ≤ (r + c * (1 - r ^ 2)) - c * (1 - X) := by
  by_cases h : r ^ 2 ≤ X
  · refine le_trans (min_le_left _ _) ?_
    nlinarith [mul_nonneg hc0 (sub_nonneg.mpr h)]
  · push_neg at h
    refine le_trans (min_le_right _ _) ?_
    have h1 : c * (r ^ 2 - X) ≤ r - X / r := by
      have e : r - X / r = (r ^ 2 - X) / r := by field_simp
      rw [e, le_div_iff₀ hr0]
      have hpos : 0 ≤ r ^ 2 - X := by linarith
      nlinarith [mul_nonneg hpos (sub_nonneg.mpr hc1), mul_nonneg hpos (sub_nonneg.mpr hr1),
        mul_nonneg (mul_nonneg hpos hc0) (sub_nonneg.mpr hr1)]
    nlinarith

/-- Room 024 target (e), `psi_quad_max`, part 1: if `2 c r_hi <= 1` then
`r + c (1 - r^2) <= r_hi + c (1 - r_hi^2)` for `0 <= r <= r_hi`. -/
theorem psi_quad_max_hi (r rhi c : ℝ) (hr : 0 ≤ r) (hrh : r ≤ rhi) (hc : 0 < c)
    (h : 2 * c * rhi ≤ 1) : r + c * (1 - r ^ 2) ≤ rhi + c * (1 - rhi ^ 2) := by
  have h1 : c * (rhi + r) ≤ 1 := by nlinarith
  have : 0 ≤ (rhi - r) * (1 - c * (rhi + r)) := mul_nonneg (by linarith) (by linarith)
  nlinarith

/-- Room 024 target (e), part 2: if `2 c r_lo >= 1` then
`r + c (1 - r^2) <= r_lo + c (1 - r_lo^2)` for `r_lo <= r`. -/
theorem psi_quad_max_lo (r rlo c : ℝ) (hrl : rlo ≤ r) (hc : 0 < c) (hlo : 0 ≤ rlo)
    (h : 1 ≤ 2 * c * rlo) : r + c * (1 - r ^ 2) ≤ rlo + c * (1 - rlo ^ 2) := by
  have h1 : 1 ≤ c * (r + rlo) := by nlinarith
  have : 0 ≤ (r - rlo) * (c * (r + rlo) - 1) := mul_nonneg (by linarith) (by linarith)
  nlinarith

/-- Room 024 target (e), part 3: unconditionally `r + c (1 - r^2) <= c + 1/(4c)` for `c > 0`. -/
theorem psi_quad_max_abs (r c : ℝ) (hc : 0 < c) : r + c * (1 - r ^ 2) ≤ c + 1 / (4 * c) := by
  have e : c + 1 / (4 * c) - (r + c * (1 - r ^ 2)) = (2 * c * r - 1) ^ 2 / (4 * c) := by
    field_simp
    ring
  have : 0 ≤ (2 * c * r - 1) ^ 2 / (4 * c) := by positivity
  linarith

end Conf2Round21Island1Ferrite
