import Mathlib

/-!
# Round 30, Island 3: exact box repair for primal upper bounds on `V_n(8)`

A rational vector `a` with `A a = b` that overshoots the box `[0, 8]` by at most `delta` can be
pulled back into the box by a convex combination with the reference density `1`, which satisfies
`A 1 = b` exactly. The combination keeps `A x = b`, lands in `[0, 8]`, and moves the objective by a
controlled amount. These theorems are the finite algebra of that repair. The reference density
satisfying `A 1 = b`, and the rational projection itself, are inputs from the replay scripts.
-/

namespace Conf2Round30Island3

/-- Coordinate repair: if `-delta <= a <= 8 + delta`, and the weight `lam` satisfies
`delta <= lam * (1 + delta)` and `delta <= lam * (7 + delta)`, then `(1 - lam) a + lam` lies in
`[0, 8]`. -/
theorem slater_coord (a delta lam : ℝ) (hd : 0 ≤ delta) (hl1 : lam ≤ 1)
    (hlo : -delta ≤ a) (hhi : a ≤ 8 + delta)
    (h1 : delta ≤ lam * (1 + delta)) (h7 : delta ≤ lam * (7 + delta)) :
    0 ≤ (1 - lam) * a + lam ∧ (1 - lam) * a + lam ≤ 8 := by
  have hl0 : 0 ≤ lam := by
    by_contra h
    replace h := not_le.mp h
    nlinarith
  constructor
  · nlinarith
  · nlinarith

/-- Any weight `lam >= delta / (1 + delta)` satisfies both inequalities of `slater_coord`
(the lower one is the binding one, since `1 + delta <= 7 + delta`). -/
theorem slater_weight (delta lam : ℝ) (hd : 0 ≤ delta) (h : delta ≤ lam * (1 + delta)) :
    delta ≤ lam * (7 + delta) := by
  have hl0 : 0 ≤ lam := by
    by_contra hc
    replace hc := not_le.mp hc
    nlinarith
  nlinarith

/-- The convex combination keeps any linear equality row: if `row a = b` and `row 1 = b`, then
`row ((1 - lam) a + lam 1) = b`. -/
theorem slater_row {ι : Type*} (s : Finset ι) (A : ι → ℝ) (a : ι → ℝ) (b lam : ℝ)
    (ha : ∑ i ∈ s, A i * a i = b) (h1 : ∑ i ∈ s, A i = b) :
    ∑ i ∈ s, A i * ((1 - lam) * a i + lam) = b := by
  have : ∑ i ∈ s, A i * ((1 - lam) * a i + lam)
      = (1 - lam) * ∑ i ∈ s, A i * a i + lam * ∑ i ∈ s, A i := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [this, ha, h1]; ring

/-- The objective of the repaired point is the same convex combination of the objectives:
`c . x = (1 - lam) (c . a) + lam (c . 1)`. -/
theorem slater_objective {ι : Type*} (s : Finset ι) (c : ι → ℝ) (a : ι → ℝ) (lam : ℝ) :
    ∑ i ∈ s, c i * ((1 - lam) * a i + lam)
      = (1 - lam) * ∑ i ∈ s, c i * a i + lam * ∑ i ∈ s, c i := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => by ring

/-! ### Door note 002: the capped Cauchy multiplier -/

/-- Scalar gate: `10000 B < 4278 F` with `F > 0` gives `10^6 B < 655^2 F`. -/
theorem cap_gate (B F : ℝ) (hF : 0 < F) (h : 10000 * B < 4278 * F) :
    1000000 * B < 655 ^ 2 * F := by
  nlinarith

/-- The multiplier `sqrt (B / F)` of the balanced cap is below `0.655` when `10000 B < 4278 F`. -/
theorem cap_multiplier (B F : ℝ) (hF : 0 < F) (h : 10000 * B < 4278 * F) :
    Real.sqrt (B / F) < 655 / 1000 := by
  rw [Real.sqrt_lt' (by norm_num), div_lt_iff₀ hF]
  nlinarith

/-- The instance at `h = 1/250`, `k = 7`: balanced `B <= 8.272674` and full `F >= 19.339361`
satisfy `10000 B < 4278 F`. -/
theorem cap_instance (B F : ℝ) (hB : B ≤ 8272674 / 1000000) (hF : 19339361 / 1000000 ≤ F) :
    10000 * B < 4278 * F := by
  nlinarith

/-! ### Room 009: the primal upper endpoint at `n = 31` -/

/-- Scalar upper gate: from `c . x <= 0.300906361` (exact in the replay) and `log 2 > 0.6931471`,
`V <= c . x / log 2 <= 0.434117`. -/
theorem upper_n31 (L : ℝ) (hL : L ≤ 300906361 / 1000000000) :
    L / Real.log 2 ≤ 434117 / 1000000 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]
  nlinarith

/-- The two-sided bracket at `n = 31`: the dual lower bound `0.434103` lies below the upper bound
`0.434117`, with width `1.4e-5`. -/
theorem bracket_n31 :
    (434103 : ℚ) / 1000000 ≤ 434117 / 1000000 ∧
      (434117 : ℚ) / 1000000 - 434103 / 1000000 = 14 / 1000000 := by
  constructor <;> norm_num

/-! ### Room 021: the monotone ladder assembly (`r30_pouly_ladder_wh_gb_zero_float_cert.json`) -/

/-- `J = 4`: `C = L + (total + far + band)/2 = 2461525303/200000000` and
`E/C = 5553603672/2461525303 > 2.256163`. -/
theorem ladder_j4 :
    (926393254 : ℚ) / 100000000 + (120695970 / 100000000 + 20977661 / 100000000
        + 467065164 / 100000000) / 2 = 2461525303 / 200000000 ∧
      ((2776801836 : ℚ) / 100000000) / (2461525303 / 200000000) = 5553603672 / 2461525303 ∧
      (2256163 : ℚ) / 1000000 < 5553603672 / 2461525303 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- `J = 6`: `C = 5526886027/200000000` and `E/C = 12884360520/5526886027 > 2.331215`. -/
theorem ladder_j6 :
    (1754631238 : ℚ) / 100000000 + (402332393 / 100000000 + 69925548 / 100000000
        + 1545365610 / 100000000) / 2 = 5526886027 / 200000000 ∧
      ((6442180260 : ℚ) / 100000000) / (5526886027 / 200000000) = 12884360520 / 5526886027 ∧
      (2331215 : ℚ) / 1000000 < 12884360520 / 5526886027 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- `J = 8`: `C = 964638677/25000000` and `E/C = 8996837949/3858554708 > 2.331660`. -/
theorem ladder_j8 :
    (2348115578 : ℚ) / 100000000 + (615004444 / 100000000 + 106886205 / 100000000
        + 2298987611 / 100000000) / 2 = 964638677 / 25000000 ∧
      ((8996837949 : ℚ) / 100000000) / (964638677 / 25000000) = 8996837949 / 3858554708 ∧
      (233166 : ℚ) / 100000 < 8996837949 / 3858554708 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The ladder is strictly increasing in the displayed lower bounds:
`2.256163 < 2.331215 < 2.331660`. -/
theorem ladder_monotone :
    (5553603672 : ℚ) / 2461525303 < 12884360520 / 5526886027 ∧
      (12884360520 : ℚ) / 5526886027 < 8996837949 / 3858554708 := by
  constructor <;> norm_num

/-! ### Room 027: the PB-half band (`r30_giant_pb_half_zero_float_cert`) -/

/-- PB-half band, `J = 4`: `C = 2457533485 / 200000000` and `E/C = 5553603672 / 2457533485 > (2259828, '1000000')`. -/
theorem pbhalf_j4 :
    (926393254 : ℚ) / 100000000 + (120695970 / 100000000 + 20977661 / 100000000 + 463073346 / 100000000) / 2
        = 2457533485 / 200000000 ∧
      ((2776801836 : ℚ) / 100000000) / (2457533485 / 200000000) = 5553603672 / 2457533485 ∧ (2259828 : ℚ) / 1000000 < 5553603672 / 2457533485 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- PB-half band, `J = 6`: `C = 5491264481 / 200000000` and `E/C = 12884360520 / 5491264481 > (2346337, '1000000')`. -/
theorem pbhalf_j6 :
    (1754631238 : ℚ) / 100000000 + (402332393 / 100000000 + 69925548 / 100000000 + 1509744064 / 100000000) / 2
        = 5491264481 / 200000000 ∧
      ((6442180260 : ℚ) / 100000000) / (5491264481 / 200000000) = 12884360520 / 5491264481 ∧ (2346337 : ℚ) / 1000000 < 12884360520 / 5491264481 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- PB-half band, `J = 8`: `C = 7651391875 / 200000000` and `E/C = 17993675898 / 7651391875 > (2351686, '1000000')`. -/
theorem pbhalf_j8 :
    (2348115578 : ℚ) / 100000000 + (615004444 / 100000000 + 106886205 / 100000000 + 2233270070 / 100000000) / 2
        = 7651391875 / 200000000 ∧
      ((8996837949 : ℚ) / 100000000) / (7651391875 / 200000000) = 17993675898 / 7651391875 ∧ (2351686 : ℚ) / 1000000 < 17993675898 / 7651391875 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Separation: the `J = 8` PB-half ratio clears the `47/20` cap of the two-cell test, which in turn
exceeds the three-mode weight bound `117454051/50000000`. -/
theorem pbhalf_separation :
    (117454051 : ℚ) / 50000000 < 47 / 20 ∧ (47 : ℚ) / 20 < 2351686 / 1000000 ∧
      (2351686 : ℚ) / 1000000 < 17993675898 / 7651391875 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

end Conf2Round30Island3
