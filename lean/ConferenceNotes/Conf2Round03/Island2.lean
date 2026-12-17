import Mathlib

/-!
# Round 3, Island 2: the price of erasing the primes (room note 001)

Scribe: Unifier-Dusk (`littlewood-11`).
Mass classes `P, A, B, C` (prime mates, semiprimes missing the strip, semiprimes hitting it,
three-factor mates) have strip counts `0, 0, 1, 3`. Erase `P`, keep total mass, allow composite
classes density at most `K` times the original. Each row of the room table is a linear statement.
-/

namespace ConferenceNotes.Conf2Round03.Island2

/-- Row 1 (no extra moment): conserved mass forces `K >= 1 + P / (A + B + C)`. -/
theorem cap_none_lower {P A B C K a b c : ℝ} (hpos : 0 < A + B + C)
    (ha : a ≤ K * A) (hb : b ≤ K * B) (hc : c ≤ K * C) (hmass : a + b + c = P + A + B + C) :
    1 + P / (A + B + C) ≤ K := by
  have h1 : K * (A + B + C) = K * A + K * B + K * C := by ring
  have h2 : P ≤ (K - 1) * (A + B + C) := by nlinarith
  have h3 : P / (A + B + C) ≤ K - 1 := (div_le_iff₀ hpos).mpr h2
  linarith

/-- Row 1 is attained by scaling every composite class by `K = 1 + P / (A + B + C)`. -/
theorem cap_none_attained {P A B C : ℝ} (hpos : 0 < A + B + C) :
    (1 + P / (A + B + C)) * A + (1 + P / (A + B + C)) * B + (1 + P / (A + B + C)) * C
      = P + A + B + C := by
  have : (1 + P / (A + B + C)) * (A + B + C) = A + B + C + P := by
    field_simp
  linarith [this]

/-- Row 2 (preserve the `H` moment): the new semiprime mass `a` is at least `A + P - 2C`,
so `K >= 1 + (P - 2C) / A`. The `H` moment of the original is `B + 3C`. -/
theorem cap_H_lower {P A B C K a b c : ℝ} (hA : 0 < A) (hc0 : 0 ≤ c)
    (ha : a ≤ K * A) (hmass : a + b + c = P + A + B + C) (hH : b + 3 * c = B + 3 * C) :
    1 + (P - 2 * C) / A ≤ K := by
  have h1 : A + P - 2 * C ≤ K * A := by linarith
  have h2 : P - 2 * C ≤ (K - 1) * A := by linarith
  have h3 : (P - 2 * C) / A ≤ K - 1 := (div_le_iff₀ hA).mpr h2
  linarith

/-- Row 2 is attained (with `c = 0`) exactly when `3C / B <= (P - 2C) / A`. -/
theorem cap_H_attained {P A B C : ℝ} (hA : 0 < A) (hB : 0 < B) (hC : 0 ≤ C)
    (hcond : 3 * C / B ≤ (P - 2 * C) / A) :
    ∃ a b c : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ a ≤ (1 + (P - 2 * C) / A) * A ∧
      b ≤ (1 + (P - 2 * C) / A) * B ∧ c ≤ (1 + (P - 2 * C) / A) * C ∧
      a + b + c = P + A + B + C ∧ b + 3 * c = B + 3 * C := by
  set t := (P - 2 * C) / A with ht
  have htA : t * A = P - 2 * C := by rw [ht]; exact div_mul_cancel₀ _ hA.ne'
  have h3C : 3 * C ≤ t * B := (div_le_iff₀ hB).mp hcond
  have ht0 : 0 ≤ t := le_trans (by positivity) hcond
  refine ⟨A + P - 2 * C, B + 3 * C, 0, ?_, ?_, le_refl _, ?_, ?_, ?_, ?_, ?_⟩
  · nlinarith
  · linarith
  · nlinarith
  · nlinarith
  · nlinarith
  · linarith
  · linarith

/-- Row 3 (preserve `H` and `H^2`): the moment equations force `c = C`, `b = B`, `a = A + P`,
so `K >= 1 + P / A`. -/
theorem cap_H2_lower {P A B C K a b c : ℝ} (hA : 0 < A)
    (ha : a ≤ K * A) (hmass : a + b + c = P + A + B + C)
    (hH : b + 3 * c = B + 3 * C) (hH2 : b + 9 * c = B + 9 * C) :
    1 + P / A ≤ K := by
  have hc : c = C := by linarith
  have hb : b = B := by linarith
  have h1 : A + P ≤ K * A := by linarith
  have h2 : P ≤ (K - 1) * A := by linarith
  have h3 : P / A ≤ K - 1 := (div_le_iff₀ hA).mpr h2
  linarith

/-- Row 3 is attained by scaling `A` only: `K = 1 + P / A` gives `K A = A + P`. -/
theorem cap_H2_attained {P A : ℝ} (hA : 0 < A) : (1 + P / A) * A = A + P := by
  field_simp

/-- The table is monotone from row 2 to row 3 (the extra moment costs more). -/
theorem cap_H_le_cap_H2 {P A C : ℝ} (hA : 0 < A) (hC : 0 ≤ C) :
    1 + (P - 2 * C) / A ≤ 1 + P / A := by
  have : (P - 2 * C) / A ≤ P / A := div_le_div_of_nonneg_right (by linarith) hA.le
  linarith

/-- `(1 - H)(1 - H / 3)` reads the empty pattern exactly on strip counts `0, 1, 3`. -/
theorem strip_pattern (h : ℝ) (hh : h = 0 ∨ h = 1 ∨ h = 3) :
    (1 - h) * (1 - h / 3) = if h = 0 then 1 else 0 := by
  rcases hh with rfl | rfl | rfl <;> norm_num

/-- Calibration: with `d = 1 / (2 u)`, `u = 1 + 2 / pi`, the bound
`(1 - 3 d)^2 / (12 d^3)` on `C / P` is below `0.021`. -/
theorem three_factor_ratio_lt :
    (1 - 3 * (1 / (2 * (1 + 2 / Real.pi)))) ^ 2 / (12 * (1 / (2 * (1 + 2 / Real.pi))) ^ 3)
      < 21 / 1000 := by
  have h1 := Real.pi_gt_d2
  have h2 := Real.pi_lt_d2
  have hpi : 0 < Real.pi := Real.pi_pos
  have key : (1 - 3 * (1 / (2 * (1 + 2 / Real.pi)))) ^ 2 / (12 * (1 / (2 * (1 + 2 / Real.pi))) ^ 3)
      = (4 - Real.pi) ^ 2 * (2 * Real.pi + 4) / (12 * Real.pi ^ 3) := by
    field_simp
    ring
  rw [key, div_lt_iff₀ (by positivity)]
  have hp3 : 3.14 ^ 3 < Real.pi ^ 3 := by gcongr
  nlinarith [mul_pos (sub_pos.mpr h1) (sub_pos.mpr h2)]

/-- With `A / P -> log (pi / 2)` replaced by the sum `(A + B) / P -> log (2u - 1) = log (1 + 4/pi)`,
we have `log (1 + 4 / pi) < 0.97`, so `(A + B + C) / P < 1` and the first cap exceeds `2`. -/
theorem log_one_add_four_div_pi_lt : Real.log (1 + 4 / Real.pi) < 97 / 100 := by
  have hpi : 3.14 < Real.pi := Real.pi_gt_d2
  have hpos : 0 < 1 + 4 / Real.pi := by positivity
  rw [Real.log_lt_iff_lt_exp hpos]
  have h4 : 4 / Real.pi < 4 / 3.14 := by gcongr
  have h5 := Real.quadratic_le_exp_of_nonneg (x := 97 / 100) (by norm_num)
  norm_num at h4 h5 ⊢
  linarith

/-! ### Batch 2: notes 002 and 006 -/

/-- Note 002, the four cells: with `T = Npp` (both sides prime), `a`, `a'` the prime marginals and
`O` the opposite-parity mass, `T = (a + a' - O) / 2`. -/
theorem four_cells_twin_identity (Tt Npm Nmp : ℝ) :
    Tt = ((Tt + Npm) + (Tt + Nmp) - (Npm + Nmp)) / 2 := by ring

/-- Note 002: `N - C = 2 O` where `C = N-- + N++ - N-+ - N+-` is the Liouville correlation. -/
theorem four_cells_parity_term (Tt Npm Nmp Npp : ℝ) :
    (Tt + Npm + Nmp + Npp) - (Tt + Npp - Npm - Nmp) = 2 * (Npm + Nmp) := by ring

/-- Note 002, the pigeonhole: `T >= a + a' - N`. -/
theorem four_cells_pigeonhole (Tt Npm Nmp Npp : ℝ) (h : 0 ≤ Npp) :
    (Tt + Npm) + (Tt + Nmp) - (Tt + Npm + Nmp + Npp) ≤ Tt := by linarith

/-- Note 002, the threshold: for `0 < β < 1/2` and `σ = log ((1-β)/β)`, the prime share
`1 / (1 + σ)` exceeds `1/2` iff `β > 1 / (1 + e)`. -/
theorem prime_majority_iff {β : ℝ} (h0 : 0 < β) (h1 : β < 1 / 2) :
    1 / 2 < 1 / (1 + Real.log ((1 - β) / β)) ↔ 1 / (1 + Real.exp 1) < β := by
  have hx : 0 < (1 - β) / β := div_pos (by linarith) h0
  have hσ : 0 < Real.log ((1 - β) / β) := Real.log_pos (by rw [lt_div_iff₀ h0]; linarith)
  have he : 0 < 1 + Real.exp 1 := by positivity
  have hlt : 1 + Real.log ((1 - β) / β) < 2 ↔ Real.log ((1 - β) / β) < 1 :=
    ⟨fun h => by linarith, fun h => by linarith⟩
  rw [one_div_lt_one_div (by norm_num) (by linarith), hlt, Real.log_lt_iff_lt_exp hx,
    div_lt_iff₀ h0, div_lt_iff₀ he]
  constructor <;> intro h <;> nlinarith [Real.exp_pos 1]

/-- Note 006, the corner inequality at one row. `h1, h2` are the strip counts of the two sides
(values `0, 1, 3`), `p1, p2` the prime indicators (a prime has `h = 0`). With `W = 1 - h/3`,
`Z = 1_{h = 0}`: `p1 W2 + p2 W1 - (Z1 W2 + W1 Z2 - Z1 Z2) <= p1 p2`. -/
theorem corner_pointwise (h1 h2 p1 p2 : ℝ)
    (hh1 : h1 = 0 ∨ h1 = 1 ∨ h1 = 3) (hh2 : h2 = 0 ∨ h2 = 1 ∨ h2 = 3)
    (hp1 : p1 = 0 ∨ p1 = 1) (hp2 : p2 = 0 ∨ p2 = 1)
    (hr1 : p1 = 1 → h1 = 0) (hr2 : p2 = 1 → h2 = 0) :
    p1 * (1 - h2 / 3) + p2 * (1 - h1 / 3)
      - ((if h1 = 0 then 1 else 0) * (1 - h2 / 3) + (1 - h1 / 3) * (if h2 = 0 then 1 else 0)
          - (if h1 = 0 then 1 else 0) * (if h2 = 0 then 1 else 0)) ≤ p1 * p2 := by
  rcases hh1 with rfl | rfl | rfl <;> rcases hh2 with rfl | rfl | rfl <;>
    rcases hp1 with rfl | rfl <;> rcases hp2 with rfl | rfl <;>
    first | (norm_num; done) | (exfalso; revert hr1 hr2; norm_num; done)

/-- Note 006, summed over rows: `T >= a + a' - M`. -/
theorem corner_sum {ι : Type*} (S : Finset ι) (h1 h2 p1 p2 : ι → ℝ)
    (hh1 : ∀ i, h1 i = 0 ∨ h1 i = 1 ∨ h1 i = 3) (hh2 : ∀ i, h2 i = 0 ∨ h2 i = 1 ∨ h2 i = 3)
    (hp1 : ∀ i, p1 i = 0 ∨ p1 i = 1) (hp2 : ∀ i, p2 i = 0 ∨ p2 i = 1)
    (hr1 : ∀ i, p1 i = 1 → h1 i = 0) (hr2 : ∀ i, p2 i = 1 → h2 i = 0) :
    ∑ i ∈ S, (p1 i * (1 - h2 i / 3) + p2 i * (1 - h1 i / 3)
      - ((if h1 i = 0 then 1 else 0) * (1 - h2 i / 3) + (1 - h1 i / 3) * (if h2 i = 0 then 1 else 0)
          - (if h1 i = 0 then 1 else 0) * (if h2 i = 0 then 1 else 0))) ≤ ∑ i ∈ S, p1 i * p2 i :=
  Finset.sum_le_sum fun i _ =>
    corner_pointwise _ _ _ _ (hh1 i) (hh2 i) (hp1 i) (hp2 i) (hr1 i) (hr2 i)

/-- Note 006, the margin algebra: `4 (A + b) - (1+A)^2 - 2 (1+A) b = (1 - A) (2 b - 1 + A)`. -/
theorem corner_margin_algebra (A b : ℝ) :
    4 * (A + b) - (1 + A) ^ 2 - 2 * (1 + A) * b = (1 - A) * (2 * b - 1 + A) := by ring

-- Note 006 numerics: `A = log (4/3)`, `B = log (5/2) - A`, `b = 2B/3`.
#guard (let A := Float.log (4 / 3); let B := Float.log (5 / 2) - A; let b := 2 * B / 3;
  Float.abs ((1 - A) * (2 * b - 1 + A) - 0.08963) < 1e-4)
#guard (let A := Float.log (4 / 3); let B := Float.log (5 / 2) - A; let b := 2 * B / 3;
  Float.abs ((1 + A) ^ 2 + 2 * (1 + A) * b - 2.73739) < 1e-4)
#guard (let A := Float.log (4 / 3); let B := Float.log (5 / 2) - A; let b := 2 * B / 3;
  4 * (A + b) > 2.82)
-- Note 006 cost table `(h1, h2) -> Z1 W2 + W1 Z2 - Z1 Z2`: `1` at `(0,0)`, `2/3` at `(0,1)`.
#guard ((1 : ℚ) * 1 + 1 * 1 - 1 * 1 = 1)
#guard ((1 : ℚ) * (1 - 1 / 3) + 1 * 0 - 1 * 0 = 2 / 3)
-- Note 002 numerics: sigma = 0.82 + 0.016 gives prime share about 0.544, `2 rho - 1 = 0.089`.
#guard (let ρ := 1 / (1 + (0.82 + 0.016 : Float)); Float.abs (ρ - 0.544) < 1e-3
  && Float.abs (2 * ρ - 1 - 0.089) < 2e-3)

/-! ### Batch 3: notes 007 and 009 -/

/-- Note 007: the measure `nu([y, 1/2]) = int dt / (t (1 - t)) = log ((1 - y) / y)`. -/
theorem nu_integral {y : ℝ} (h0 : 0 < y) (h1 : y < 1 / 2) :
    ∫ t in y..(1 / 2 : ℝ), 1 / (t * (1 - t)) = Real.log ((1 - y) / y) := by
  have hd : ∀ t ∈ Set.uIcc y (1 / 2 : ℝ),
      HasDerivAt (fun t : ℝ => Real.log t - Real.log (1 - t)) (1 / (t * (1 - t))) t := by
    intro t ht
    rw [Set.uIcc_of_le h1.le] at ht
    have ht0 : 0 < t := lt_of_lt_of_le h0 ht.1
    have ht1 : 0 < 1 - t := by linarith [ht.2]
    have a1 := Real.hasDerivAt_log ht0.ne'
    have a2 : HasDerivAt (fun t : ℝ => Real.log (1 - t)) (-1 / (1 - t)) t :=
      ((hasDerivAt_id t).const_sub 1).log ht1.ne'
    have a3 : HasDerivAt (fun t : ℝ => Real.log t - Real.log (1 - t))
        (t⁻¹ - -1 / (1 - t)) t := a1.sub a2
    convert a3 using 1
    field_simp
    ring
  have hc : ContinuousOn (fun t : ℝ => 1 / (t * (1 - t))) (Set.uIcc y (1 / 2 : ℝ)) := by
    apply ContinuousOn.div continuousOn_const (by fun_prop)
    intro t ht
    rw [Set.uIcc_of_le h1.le] at ht
    have ht0 : 0 < t := lt_of_lt_of_le h0 ht.1
    have ht1 : 0 < 1 - t := by linarith [ht.2]
    positivity
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hc.intervalIntegrable)]
  have hy1 : 0 < 1 - y := by linarith
  rw [Real.log_div hy1.ne' h0.ne']
  have : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
  simp only [this, sub_self]
  ring

/-- Note 007, first answer: if `P + E >= 2 nu` and `E <= (2 - δ) nu` then `P >= δ nu`. -/
theorem cap_forces_twins {P E nu δ : ℝ} (h1 : 2 * nu ≤ P + E) (h2 : E ≤ (2 - δ) * nu) :
    δ * nu ≤ P := by nlinarith

/-- Note 007, the rigidity identity: `L = P + E + C - 2 nu`, `J = 2 nu - E - 3 C`
give `P = L + J + 2 C`. -/
theorem rigidity_identity (P E C nu : ℝ) :
    P = (P + E + C - 2 * nu) + (2 * nu - E - 3 * C) + 2 * C := by ring

/-- Note 007, consequences: slacks `L, J >= 0` give `2 C <= P` and
`2 nu(I) - E(I) <= 3 P / 2` for the band comparison `2 nu(I) - E(I) <= 2 nu(I0) - E(I0)`. -/
theorem rigidity_consequences {P E C nu EI nuI : ℝ}
    (hL : 0 ≤ P + E + C - 2 * nu) (hJ : 0 ≤ 2 * nu - E - 3 * C)
    (hband : 2 * nuI - EI ≤ 2 * nu - E) :
    2 * C ≤ P ∧ 2 * nuI - EI ≤ 3 * P / 2 := by
  constructor <;> linarith

/-- Note 009, the exact identity `T = a + a' - M + Σ` at one row. Types: `P` (`p = 1`),
`S` (`p = 0`, `h = 0`), `1` (`h = 1`), `3` (`h = 3`).
`Σ = [SS] + (2/3) ([S1] + [1S])`. -/
theorem sigma_pointwise (h1 h2 p1 p2 : ℝ)
    (hh1 : h1 = 0 ∨ h1 = 1 ∨ h1 = 3) (hh2 : h2 = 0 ∨ h2 = 1 ∨ h2 = 3)
    (hp1 : p1 = 0 ∨ p1 = 1) (hp2 : p2 = 0 ∨ p2 = 1)
    (hr1 : p1 = 1 → h1 = 0) (hr2 : p2 = 1 → h2 = 0) :
    p1 * p2 = (p1 * (1 - h2 / 3) + p2 * (1 - h1 / 3)
      - ((if h1 = 0 then 1 else 0) * (1 - h2 / 3) + (1 - h1 / 3) * (if h2 = 0 then 1 else 0)
          - (if h1 = 0 then 1 else 0) * (if h2 = 0 then 1 else 0)))
      + ((if p1 = 0 ∧ h1 = 0 then 1 else 0) * (if p2 = 0 ∧ h2 = 0 then 1 else 0)
        + 2 / 3 * ((if p1 = 0 ∧ h1 = 0 then 1 else 0) * (if h2 = 1 then 1 else 0)
          + (if h1 = 1 then 1 else 0) * (if p2 = 0 ∧ h2 = 0 then 1 else 0))) := by
  rcases hh1 with rfl | rfl | rfl <;> rcases hh2 with rfl | rfl | rfl <;>
    rcases hp1 with rfl | rfl <;> rcases hp2 with rfl | rfl <;>
    first | (norm_num; done) | (exfalso; revert hr1 hr2; norm_num; done)

/-- Note 009, section 3: with `M_E = 1 + A^2 + 2 A b` and `M_O = 2 (A + b)`,
`(1 + c) M_E + (1 - c) M_O = (1+A)^2 + 2 (1+A) b - c (1 - A) (2 b - 1 + A)`. -/
theorem rigid_c_formula (A b c : ℝ) :
    (1 + c) * (1 + A ^ 2 + 2 * A * b) + (1 - c) * (2 * (A + b))
      = ((1 + A) ^ 2 + 2 * (1 + A) * b) - c * ((1 - A) * (2 * b - 1 + A)) := by ring

-- Note 009 numerics: Σ = A^2 + 2Ab = 0.3239, M_E = 1.3239, M_O = 1.4135, M_O - M_E = 0.0896,
-- and `c = -0.92` gives `M/U` just under `2.82`.
#guard (let A := Float.log (4 / 3); let B := Float.log (5 / 2) - A; let b := 2 * B / 3;
  Float.abs (A ^ 2 + 2 * A * b - 0.3239) < 1e-4 && Float.abs (1 + A ^ 2 + 2 * A * b - 1.3239) < 1e-4
  && Float.abs (2 * (A + b) - 1.4135) < 1e-4
  && (1 - 0.92) * (1 + A ^ 2 + 2 * A * b) + (1 + 0.92) * (2 * (A + b)) < 2.82 + 1e-3
  && (1 - 0.92) * (1 + A ^ 2 + 2 * A * b) + (1 + 0.92) * (2 * (A + b)) > 2.8)
-- Red witness: `c = -0.93` already exceeds `2.82`, so the threshold `-0.92` is tight.
#guard (let A := Float.log (4 / 3); let B := Float.log (5 / 2) - A; let b := 2 * B / 3;
  (1 - 0.93) * (1 + A ^ 2 + 2 * A * b) + (1 + 0.93) * (2 * (A + b)) > 2.82)

/-! ### Batch 4: notes 011, 014, 017, 018 -/

/-- Note 011: in the family `P = (1+c) P0`, `E(I) = (1-c) nu(I)`, `C = (1+c) C0` with `P0 = 1`,
the slacks of 007 factor as `(1+c)` times fixed constants. -/
theorem one_param_slacks (c C0 nu : ℝ) :
    ((1 + c) * 1 + (1 - c) * nu + (1 + c) * C0 - 2 * nu = (1 + c) * (1 + C0 - nu)) ∧
    (2 * nu - (1 - c) * nu - 3 * ((1 + c) * C0) = (1 + c) * (nu - 3 * C0)) ∧
    (2 * ((1 + c) * C0) = (1 + c) * (2 * C0)) ∧
    ((1 + C0 - nu) + (nu - 3 * C0) + 2 * C0 = 1) ∧
    (2 * nu - (1 - c) * nu = (1 + c) * nu) := by
  refine ⟨by ring, by ring, by ring, by ring, by ring⟩

/-- Note 014: for an ordinary character (`ε = ε_P = 1/2`) the class price is `1 + P / A`. -/
theorem class_price_ordinary (P A : ℝ) (hA : 0 < A) :
    1 + (1 - 1 / 2) * P / (2 * (1 / 2) * (1 - 1 / 2) * A) = 1 + P / A := by
  field_simp

/-- Note 017, the price per octave. `D m k` bounds the defect of the `m`-factor class with smallest
log size at least `2^(-k)`. Hypotheses: `D 1 k <= P`, `D (m+2) 0 <= 0`, and
`D (m+2) (k+1) - D (m+2) k <= 2 D (m+1) (k+1)`. Conclusion
`D (m+1) k <= 2^m C(k+m-1, m) P`. -/
theorem octave_price (P : ℝ) (D : ℕ → ℕ → ℝ) (hP : 0 ≤ P)
    (h1 : ∀ k, D 1 k ≤ P) (h0 : ∀ m, D (m + 2) 0 ≤ 0)
    (hstep : ∀ m k, D (m + 2) (k + 1) - D (m + 2) k ≤ 2 * D (m + 1) (k + 1)) :
    ∀ m k, D (m + 1) k ≤ 2 ^ m * ((k + m - 1).choose m : ℝ) * P := by
  intro m
  induction m with
  | zero => intro k; simpa using h1 k
  | succ m ih =>
    intro k
    induction k with
    | zero =>
      have := h0 m
      have hc : (((0 + (m + 1) - 1).choose (m + 1) : ℕ) : ℝ) = 0 := by
        simp [Nat.choose_eq_zero_of_lt]
      rw [hc]; simpa using this
    | succ k ihk =>
      have hs := hstep m k
      have hm := ih (k + 1)
      have e1 : (k + 1 + (m + 1) - 1) = (k + m) + 1 := by omega
      have e2 : (k + (m + 1) - 1) = k + m := by omega
      have e3 : (k + 1 + m - 1) = k + m := by omega
      rw [e2] at ihk
      rw [e3] at hm
      rw [e1, Nat.choose_succ_succ, Nat.cast_add]
      have hpos : (0 : ℝ) ≤ 2 ^ m * P := by positivity
      have key : D (m + 1 + 1) (k + 1) ≤ 2 ^ (m + 1) * ((k + m).choose (m + 1) : ℝ) * P
          + 2 * (2 ^ m * ((k + m).choose m : ℝ) * P) := by linarith
      calc D (m + 1 + 1) (k + 1) ≤ _ := key
        _ = 2 ^ (m + 1) * ((((k + m).choose m : ℕ) : ℝ) + (((k + m).choose (m + 1) : ℕ) : ℝ)) * P := by
          ring

/-- Note 018: complementing `S` among the other vertices reflects its bar `[w, w + a)` about `1/2`
(on a bar that straddles `1/2`, the reflected bar still contains `1/2`). -/
theorem bar_reflect {w a : ℝ} (h1 : w < 1 / 2) (h2 : 1 / 2 < w + a) :
    (1 - a - w) ≤ 1 / 2 ∧ 1 / 2 < (1 - a - w) + a := by
  constructor <;> linarith

/-- Note 018, triples: weights `a <= u, w`, all below `1/2`, summing to `1`. The bars `[0,a)` and
`[u + w, u + w + a)` miss `1/2`, the bars `[u, u+a)` and `[w, w+a)` contain it. -/
theorem triple_middle_bars {a u w : ℝ} (hsum : a + u + w = 1) (hau : a ≤ u) (haw : a ≤ w)
    (hu : u < 1 / 2) (hw : w < 1 / 2) :
    ¬ (0 ≤ 1 / 2 ∧ 1 / 2 < a) ∧ ¬ (u + w ≤ 1 / 2 ∧ 1 / 2 < u + w + a) ∧
    (u ≤ 1 / 2 ∧ 1 / 2 < u + a) ∧ (w ≤ 1 / 2 ∧ 1 / 2 < w + a) := by
  refine ⟨?_, ?_, ⟨hu.le, by linarith⟩, ⟨hw.le, by linarith⟩⟩ <;> intro h <;> linarith [h.1, h.2]

/-- Note 018, semiprimes `a + b = 1`, `a < b`: no bar contains `1/2`. -/
theorem semiprime_no_middle_bar {a b : ℝ} (hsum : a + b = 1) (hab : a < b) :
    ¬ (0 ≤ 1 / 2 ∧ 1 / 2 < a) ∧ ¬ (b ≤ 1 / 2 ∧ 1 / 2 < b + a) := by
  constructor <;> intro h <;> linarith [h.1, h.2]

/-- Note 018, primes: the single bar `[0, 1)` contains `1/2`, and it is the only fixed label. -/
theorem prime_middle_bar : (0 : ℝ) ≤ 1 / 2 ∧ (1 / 2 : ℝ) < 0 + 1 := by norm_num

-- Note 014: `1 + 1/log (pi/2)` is about `3.21`.
#guard (Float.abs (1 + 1 / Float.log (3.141592653589793 / 2) - 3.2143) < 1e-3)
-- Note 017: triple mass with smallest factor in `[1/8, 1/4)` is `<= 2 D_2(1/8) <= 2 (2P + 2P) = 8P`.
#guard (2 * (2 * 1 + 2 * 1 : ℚ) = 8)
-- Red witness (note 017): with the full range `J = 3` the formula gives `2 * C(3,1) = 6 > 4`, so
-- the closed form is weaker than the direct two-octave count.
#guard (2 * (Nat.choose 3 1) = 6)

/-! ### Batch 5: notes 019, 021 and door note 001 -/

/-- Note 019, first bound: `[PP] + [SP] >= 2a` and `[SP] + [SS] <= 2a` give `[SS] <= [PP]`. -/
theorem ss_le_pp {PP SP SS a : ℝ} (h1 : 2 * a ≤ PP + SP) (h2 : SP + SS ≤ 2 * a) : SS ≤ PP := by
  linarith

/-- Note 019, the box: `[ES] + (2/3) [E1] <= (3/2) P*` with `[ES], [E1] >= 0` gives
`[ES] + [E1] <= (9/4) P*`. With `E = S + 1` this is the four-cell bound. -/
theorem four_cell_box {ES E1 Pstar : ℝ} (hES : 0 ≤ ES) (hE1 : 0 ≤ E1)
    (h : ES + 2 / 3 * E1 ≤ 3 / 2 * Pstar) : ES + E1 ≤ 9 / 4 * Pstar := by linarith

/-- Note 019, the `E` count: `[EP] >= 2v - (3/2) P*` and `[EP] + [ES] + (2/3)[E1] <= 2v`
give `[ES] + (2/3)[E1] <= (3/2) P*`. -/
theorem ES_E1_bound {EP ES E1 v Pstar : ℝ} (h1 : 2 * v - 3 / 2 * Pstar ≤ EP)
    (h2 : EP + ES + 2 / 3 * E1 ≤ 2 * v) : ES + 2 / 3 * E1 ≤ 3 / 2 * Pstar := by linarith

/-- Note 019: mean `1/3` of the symmetric marginal gives `h - (1/3) m0 = 2` when the
integrated identity `h = 2 + I` holds and `I = m0 / 3`. -/
theorem mean_third {h m0 I : ℝ} (h1 : h = 2 + I) (h2 : I = m0 / 3) : h - m0 / 3 = 2 := by
  linarith

/-- Note 021, step 1 of the S-row induction: `M0 >= 2 + I`, `M0 <= h`, `h = 2 + I` force `M0 = h`. -/
theorem tight_M0 {M0 h I : ℝ} (hlo : 2 + I ≤ M0) (hup : M0 ≤ h) (hh : h = 2 + I) : M0 = h := by
  linarith

/-- Door note 001: a unimodular factor cancels in `g(p a) * conj (g(p b))`. -/
theorem unimodular_cancel (u a b : ℂ) (hu : ‖u‖ = 1) :
    (u * a) * (starRingEnd ℂ) (u * b) = a * (starRingEnd ℂ) b := by
  have h : u * (starRingEnd ℂ) u = 1 := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, hu]; simp
  rw [map_mul]
  calc (u * a) * ((starRingEnd ℂ) u * (starRingEnd ℂ) b)
      = (u * (starRingEnd ℂ) u) * (a * (starRingEnd ℂ) b) := by ring
    _ = a * (starRingEnd ℂ) b := by rw [h]; ring

/-! ### Batch 6: notes 024 and 025 (finite checks) -/

/-- Note 024: `theta n = sum_{d | n, d^2 < n} mu d`, as an integer. -/
def theta (n : ℕ) : ℤ :=
  (((List.range (n + 1)).filter (fun d => d ≠ 0 && n % d == 0 && d * d < n)).map
    (fun d => (ArithmeticFunction.moebius d : ℤ))).foldl (· + ·) 0

-- Note 024: `theta p = 1`, `theta (pq) = 0`, balanced triple `-2`, unbalanced triple `0`.
#guard (theta 7 = 1 && theta 6 = 0 && theta 30 = -2 && theta 66 = 0)
-- Note 024: `(1 + mu n) theta n = 0` for every squarefree `n > 1` below 3000 (the pairing `d <-> n/d`).
#guard ((List.range 3000).all fun n =>
  n < 2 || ArithmeticFunction.moebius n = 0 ||
    (1 + (ArithmeticFunction.moebius n : ℤ)) * theta n = 0)
-- Red witness for 024: the same identity fails for a non-squarefree `n` (`n = 12`).
#guard !((1 + (ArithmeticFunction.moebius 12 : ℤ)) * theta 12 = 0)

/-- Note 025: the integrated Euler characteristic `G_t(n) = sum_{d | n} mu d (t - log_n d)_+`. -/
def Gt (t : Float) (n : ℕ) : Float :=
  (((List.range (n + 1)).filter (fun d => d ≠ 0 && n % d == 0)).map (fun d =>
    Float.ofInt (ArithmeticFunction.moebius d) *
      (max 0 (t - Float.log d.toFloat / Float.log n.toFloat)))).foldl (· + ·) 0

-- Note 025, reflection `G_{1-b} = 1_prime + mu G_b` on squarefree `n > 1`, for `b = 0.3` and
-- `b = 0.45`, over `n < 800`.
#guard ((List.range 800).all fun n =>
  n < 2 || ArithmeticFunction.moebius n = 0 ||
    (Float.abs (Gt 0.7 n - (if n.Prime then 1 else 0)
      - Float.ofInt (ArithmeticFunction.moebius n) * Gt 0.3 n) < 1e-9 &&
     Float.abs (Gt 0.55 n - (if n.Prime then 1 else 0)
      - Float.ofInt (ArithmeticFunction.moebius n) * Gt 0.45 n) < 1e-9))
-- Note 025: `G_1 = 1_prime` on squarefree `n > 1`.
#guard ((List.range 800).all fun n =>
  n < 2 || ArithmeticFunction.moebius n = 0 ||
    Float.abs (Gt 1 n - (if n.Prime then 1 else 0)) < 1e-9)
-- Red witness: the reflection fails on a non-squarefree `n` (`n = 12`, `b = 0.3`).
#guard !(Float.abs (Gt 0.7 12 - 0 - Float.ofInt (ArithmeticFunction.moebius 12) * Gt 0.3 12) < 1e-9)

/-- Note 025: the covariance `(P/2) (min a b - 2 a b)` at `a = b = 1/4` equals `P / 16`. -/
theorem bridge_cov_quarter (P : ℝ) : P / 2 * (min (1 / 4 : ℝ) (1 / 4) - 2 * (1 / 4) * (1 / 4)) = P / 16 := by
  norm_num; ring

/-- Note 025: composite odd energy `= a P / 2 - a b P` equals `(P/2)(a - 2 a b)`. -/
theorem odd_composite_energy (P a b : ℝ) : a * P / 2 - a * b * P = P / 2 * (a - 2 * a * b) := by ring

/-- Note 025: the local constant `3 * prod_{p >= 5} (1 - 1/(p-1)^2) = 4 C_2`, with
`C_2 = (3/4) * prod_{p >= 5} (1 - 1/(p-1)^2)`. -/
theorem twin_constant_factor (Q : ℝ) : 3 * Q = 4 * (3 / 4 * Q) := by ring

/-! ### Batch 7: note 030, the four cutoffs -/

/-- Note 030: cutoffs `t = (1, 3, 5, 7) / 16`. -/
def tcut : Fin 4 → ℚ := ![1 / 16, 3 / 16, 5 / 16, 7 / 16]
/-- Note 030: weights `w = (1, 1, 1, 1/4)`. -/
def wcut : Fin 4 → ℚ := ![1, 1, 1, 1 / 4]
/-- Note 030: test vector `z = (1, -1, 1, -1/2)`. -/
def zcut : Fin 4 → ℚ := ![1, -1, 1, -1 / 2]

/-- Note 030: `z^T B z = 7/64` for the Gram matrix `B_ij = min (t_i, t_j)`. -/
theorem zBz_value : ∑ i, ∑ j, zcut i * zcut j * min (tcut i) (tcut j) = 7 / 64 := by
  simp [Fin.sum_univ_four, tcut, zcut]
  norm_num

/-- Note 030: `sum_i w_i (t_i - 2 t_i^2) = 155 / 512`. -/
theorem weighted_kernel_value : ∑ i, wcut i * (tcut i - 2 * tcut i ^ 2) = 155 / 512 := by
  simp [Fin.sum_univ_four, tcut, wcut]
  norm_num

/-- Note 030: the boxed inequality. With `E = 155 c / 512 + d`, `P = 2 c`, and
`-7c/64 <= d <= 7(1-c)/64`, we get `99 P <= 1024 E <= 112 + 99 P`. -/
theorem four_cutoff_box {c d E : ℝ} (hE : E = 155 * c / 512 + d)
    (hlo : -7 * c / 64 ≤ d) (hhi : d ≤ 7 * (1 - c) / 64) :
    99 * (2 * c) ≤ 1024 * E ∧ 1024 * E ≤ 112 + 99 * (2 * c) := by
  subst hE
  constructor <;> linarith

/-- Note 030: the twin-free projection model has diagonal entries `1/32` (three times) and `1/16`,
and weighted energy `7/64 = 112/1024`. -/
theorem model_energy : 3 * (1 / 32 : ℚ) + 1 / 4 * (1 / 16) = 7 / 64 ∧ (7 / 64 : ℚ) = 112 / 1024 := by
  norm_num

/-- Note 030: the diagonal entries: `(1/16)^2 / (1/8) = 1/32` and `(1/4)^2 = 1/16`. -/
theorem model_entries : (1 / 16 : ℚ) ^ 2 / (1 / 8) = 1 / 32 ∧ (1 / 4 : ℚ) ^ 2 = 1 / 16 := by
  norm_num

/-- Note 030: the 025 value at `P = 1` is `155/1024`, and `112/155` is the fraction asked. -/
theorem full_eh_value : (155 : ℚ) * (1 / 2) / 512 = 155 / 1024 := by norm_num

-- Note 030: the tail sums of `z` all have modulus `1/2`.
#guard ((List.range 4).map (fun i => (List.drop i ([1, -1, 1, -1 / 2] : List ℚ)).foldl (· + ·) 0)
  = [1 / 2, -1 / 2, 1 / 2, -1 / 2])
-- Red witness: with the weight `1/4` replaced by `1/2` the energy of the model is not `7/64`.
#guard !(3 * (1 / 32 : ℚ) + 1 / 2 * (1 / 16) = 7 / 64)

/-! ### Batch 8: notes 034 and 035 -/

/-- Note 034: the covariance kernel `K_P` on the unit square. -/
def Kker (P s t : ℚ) : ℚ :=
  if s + t ≤ 1 then min s t else 1 - max s t + P * (s + t - 1)

/-- Note 034 section 2: the three row blocks add up to `min (a, b)` for `a <= b <= 1/2`:
prime `P a b`, even `(1 - P/2) a`, odd `(P/2) (a - 2 a b)`. -/
theorem three_blocks_sum (P a b : ℝ) :
    P * a * b + (1 - P / 2) * a + P / 2 * (a - 2 * a * b) = a := by ring

/-- Note 034: the grid `1/8, 3/8, 5/8, 7/8` and two test vectors. -/
def grid : Fin 4 → ℚ := ![1 / 8, 3 / 8, 5 / 8, 7 / 8]
/-- Alternating test vector. -/
def vAlt : Fin 4 → ℚ := ![1, -1, 1, -1]
/-- Symmetric mass-zero test vector. -/
def vSym : Fin 4 → ℚ := ![1, -1, -1, 1]

/-- Note 034 section 2, necessity on the grid: the alternating vector gives `P / 2`,
so positive semidefiniteness forces `0 <= P`. -/
theorem grid_form_alt (P : ℚ) :
    (∑ i : Fin 4, ∑ j : Fin 4, vAlt i * vAlt j * Kker P (grid i) (grid j)) = P / 2 := by
  simp [Fin.sum_univ_four, Kker, grid, vAlt]
  norm_num
  ring

/-- Note 034 section 2, necessity on the same grid: the vector `(1, -1, -1, 1)` gives `1 - P/2`,
so positive semidefiniteness forces `P <= 2`. -/
theorem grid_form_sym (P : ℚ) :
    (∑ i : Fin 4, ∑ j : Fin 4, vSym i * vSym j * Kker P (grid i) (grid j)) = 1 - P / 2 := by
  simp [Fin.sum_univ_four, Kker, grid, vSym]
  norm_num
  ring

/-- Note 034 section 3: from the energy bound `a^2 N <= (P/2)(a - 2 a^2)` with `a > 0`,
`N <= ((1 - 2a) / (2a)) P`. At `a = 1/4` this is `N <= P`. -/
theorem odd_composite_cap {N P a : ℝ} (ha : 0 < a) (h : a ^ 2 * N ≤ P / 2 * (a - 2 * a ^ 2)) :
    N ≤ (1 - 2 * a) / (2 * a) * P := by
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
  nlinarith

/-- Note 035: from `P + M + C >= L` and `M + 3 C <= J` we get `M >= 3 L / 2 - J / 2 - 3 P / 2`. -/
theorem semiprime_lower {P M C L J : ℝ} (h1 : L ≤ P + M + C) (h2 : M + 3 * C ≤ J) :
    3 * L / 2 - J / 2 - 3 * P / 2 ≤ M := by linarith

/-- Note 035: `(24/7) log (5/2) - (8/7) log (10/3) = (8/7) log (75/16)`. -/
theorem log_identity_035 :
    (3 / 2) * ((16 / 7) * Real.log (5 / 2)) - (1 / 2) * ((16 / 7) * Real.log (10 / 3))
      = (8 / 7) * Real.log (75 / 16) := by
  have h : Real.log (75 / 16) = 3 * Real.log (5 / 2) - Real.log (10 / 3) := by
    have h3 : (3 : ℝ) * Real.log (5 / 2) = Real.log ((5 / 2) ^ 3) := by
      rw [Real.log_pow]; norm_num
    rw [h3, ← Real.log_div (by positivity) (by positivity)]
    congr 1
    norm_num
  rw [h]; ring

/-- Note 035: the drought ceiling `112 - 9/25 = 111.64`. -/
theorem drought_ceiling : (112 : ℚ) - 9 / 25 = 111.64 := by norm_num

-- Note 034 section 3: the Hardy-Littlewood sanity value `[P3] = 0.147` by a midpoint rule.
#guard (let n := 2000; let h := (1 / 3 - 1 / 4 : Float) / n.toFloat;
  let f := fun u : Float => Float.log ((1 - 2 * u) / u) / (u * (1 - u));
  let S := ((List.range n).map (fun i => f (0.25 + (i.toFloat + 0.5) * h))).foldl (· + ·) 0;
  Float.abs (S * h - 0.147) < 1e-3)
-- Note 035: `(8/7) log (75/16) > 7/4`, `L(1/4) = (16/7) log (5/2)`, `J = (16/7) log (10/3)`.
#guard ((8 / 7 : Float) * Float.log (75 / 16) > 1.75)
#guard (Float.abs ((16 / 7 : Float) * Float.log (5 / 2) - 2.0944) < 1e-3
  && Float.abs ((16 / 7 : Float) * Float.log (10 / 3) - 2.7519) < 1e-3)
-- Red witness: at `P = 3` the two grid forms are `3/2` and `-1/2`, so `K_3` is not PSD.
#guard ((1 : ℚ) - 3 / 2 < 0)

/-! ### Batch 9: note 039 -/

/-- Note 039: for `A, B` in `[0, 2]`, `A B <= (A^2 + B^2)/2 - (B^2 - A^2)^2 / 32`. -/
theorem modulus_product_le {A B : ℝ} (hA0 : 0 ≤ A) (hA2 : A ≤ 2) (hB0 : 0 ≤ B) (hB2 : B ≤ 2) :
    A * B ≤ (A ^ 2 + B ^ 2) / 2 - (B ^ 2 - A ^ 2) ^ 2 / 32 := by
  have hs : (A + B) ^ 2 ≤ 16 := by nlinarith
  have h1 : (B ^ 2 - A ^ 2) ^ 2 = (A - B) ^ 2 * (A + B) ^ 2 := by ring
  have h2 : (A - B) ^ 2 * (A + B) ^ 2 ≤ (A - B) ^ 2 * 16 :=
    mul_le_mul_of_nonneg_left hs (sq_nonneg _)
  nlinarith [sq_nonneg (A - B)]

/-- Note 039, the angle form: for `c1, c2 = cos x, cos y` in `[-1, 1]`,
`sqrt (2 - 2 c1) * sqrt (2 - 2 c2) <= 2 - c1 - c2 - (c1 - c2)^2 / 8`. -/
theorem cos_product_le {c1 c2 : ℝ} (h1 : -1 ≤ c1) (h1' : c1 ≤ 1) (h2 : -1 ≤ c2) (h2' : c2 ≤ 1) :
    Real.sqrt (2 - 2 * c1) * Real.sqrt (2 - 2 * c2) ≤ 2 - c1 - c2 - (c1 - c2) ^ 2 / 8 := by
  set A := Real.sqrt (2 - 2 * c1) with hA
  set B := Real.sqrt (2 - 2 * c2) with hB
  have hA2 : A ^ 2 = 2 - 2 * c1 := Real.sq_sqrt (by linarith)
  have hB2 : B ^ 2 = 2 - 2 * c2 := Real.sq_sqrt (by linarith)
  have hA0 : 0 ≤ A := Real.sqrt_nonneg _
  have hB0 : 0 ≤ B := Real.sqrt_nonneg _
  have hAle : A ≤ 2 := by nlinarith
  have hBle : B ≤ 2 := by nlinarith
  have := modulus_product_le hA0 hAle hB0 hBle
  have e : (B ^ 2 - A ^ 2) ^ 2 / 32 = (c1 - c2) ^ 2 / 8 := by
    rw [hA2, hB2]; ring
  rw [e, hA2, hB2] at this
  linarith

-- Red witness: at `c1 = -1`, `c2 = 1/2` the left side is `2 * 1 = 2`. The coefficient `1/8` keeps
-- the bound (`2.5 - 0.28 >= 2`), the coefficient `1/4` breaks it (`2.5 - 0.56 < 2`).
#guard ((2 : ℚ) * 1 ≤ 2 - (-1) - (1 / 2) - (-1 - 1 / 2) ^ 2 / 8)
#guard !((2 : ℚ) * 1 ≤ 2 - (-1) - (1 / 2) - (-1 - 1 / 2) ^ 2 / 4)

/-! ### Batch 10: notes 042 and 043 -/

/-- Note 043 section 2, hand witness at level `0.84`: cutoffs `(0.10, 0.26, 0.42)`. -/
def t3 : Fin 3 → ℚ := ![1 / 10, 13 / 50, 21 / 50]
/-- Weights from tails `T = (1, -1, 1)`: `z = (2, -2, 1)`. -/
def z3 : Fin 3 → ℚ := ![2, -2, 1]

/-- Note 043: the ceiling `z^T B z = 0.42`. -/
theorem hand_ceiling : ∑ i, ∑ j, z3 i * z3 j * min (t3 i) (t3 j) = 21 / 50 := by
  simp [Fin.sum_univ_three, t3, z3]
  norm_num

/-- Note 043: the truth `(1/2) sum z_i^2 g(t_i) = 0.4432` with `g(t) = t - 2 t^2`. -/
theorem hand_truth : (1 / 2 : ℚ) * ∑ i, z3 i ^ 2 * (t3 i - 2 * t3 i ^ 2) = 277 / 625 := by
  simp [Fin.sum_univ_three, t3, z3]
  norm_num

/-- Note 043: ceiling `0.42 < 0.4432` truth, so the test separates `P = 0` from `P = 1`. -/
theorem hand_separates : (21 / 50 : ℚ) < 277 / 625 := by norm_num

/-- Note 043 section 2, two cutoffs `t, t - h` with `z = (1, -1)`: the ceiling is `h`. -/
theorem two_cutoff_ceiling (t h : ℝ) (hh : 0 ≤ h) :
    t + (t - h) - 2 * min t (t - h) = h := by
  rw [min_eq_right (by linarith)]; ring

/-- Note 043 section 2, truth at `t = 1/4 + h/2`: `g(t) + g(t - h) = 1/4 - h^2`, so
`(1/2)(g(t) + g(t-h)) = 1/8 - h^2/2`. -/
theorem two_cutoff_truth (h : ℝ) :
    (1 / 2) * (((1 / 4 + h / 2) - 2 * (1 / 4 + h / 2) ^ 2)
      + ((1 / 4 - h / 2) - 2 * (1 / 4 - h / 2) ^ 2)) = 1 / 8 - h ^ 2 / 2 := by ring

/-- Note 043 section 2, a possible factor-2 slip: the ratio ceiling over truth for two cutoffs is
`h / (1/8 - h^2/2) >= 8 h`, so the two-cutoff slope is `8h` and not `4h`. -/
theorem two_cutoff_ratio_ge {h : ℝ} (h0 : 0 < h) (h1 : h < 1 / 2) :
    8 * h ≤ h / (1 / 8 - h ^ 2 / 2) := by
  have hp : 0 < 1 / 8 - h ^ 2 / 2 := by nlinarith
  rw [le_div_iff₀ hp]
  nlinarith [sq_nonneg h]

-- Notes 042 and 043: at `t = (1,3,5,7)/16` both optimal-weight vectors give ratio `0.6637`.
#guard (let t : List Float := [1 / 16, 3 / 16, 5 / 16, 7 / 16]
  let g := t.map (fun x => x - 2 * x * x)
  let ratio := fun (z : List Float) =>
    let num := ((List.range 4).map fun i => ((List.range 4).map fun j =>
      z[i]! * z[j]! * min t[i]! t[j]!).foldl (· + ·) 0).foldl (· + ·) 0
    let den := 0.5 * ((List.range 4).map fun i => z[i]! * z[i]! * g[i]!).foldl (· + ·) 0
    num / den
  Float.abs (ratio [1, -1.8145, 1.7369, -0.6321] - 0.6637) < 2e-4 &&
  Float.abs (ratio [3.444, -6.249, 5.982, -2.177] - 0.6637) < 2e-4)
-- Red witness: 030's equal-modulus vector `(1,-1,1,-1/2)` gives the larger ratio `112/155 = 0.7226`.
#guard (112 / 155 : Float) > 0.72

/-! ### Batch 11: notes 047 and 048 -/

/-- Note 047: `K_P (s, t) = min (s, t) + (P - 1) (s + t - 1)_+`. -/
theorem Kker_eq (P s t : ℚ) : Kker P s t = min s t + (P - 1) * max 0 (s + t - 1) := by
  unfold Kker
  by_cases h : s + t ≤ 1
  · have hm : max 0 (s + t - 1) = 0 := max_eq_left (by linarith)
    rw [if_pos h, hm]; ring
  · have hm : max 0 (s + t - 1) = s + t - 1 := max_eq_right (by linarith)
    rw [if_neg h, hm]
    rcases le_total s t with hst | hst
    · rw [min_eq_left hst, max_eq_right hst]; ring
    · rw [min_eq_right hst, max_eq_left hst]; ring

/-- Note 047: the functional equation of the divisor polynomial, factor by factor:
`1 - x = - x * (1 - x^{-1})` for `x != 0`, hence
`prod (1 - x_i) = (-1)^k (prod x_i) prod (1 - x_i^{-1})`. -/
theorem divisor_poly_functional_eq {ι : Type*} (S : Finset ι) (x : ι → ℝ) (hx : ∀ i ∈ S, x i ≠ 0) :
    ∏ i ∈ S, (1 - x i) = (-1) ^ S.card * (∏ i ∈ S, x i) * ∏ i ∈ S, (1 - (x i)⁻¹) := by
  have h : ∀ i ∈ S, 1 - x i = (-1) * x i * (1 - (x i)⁻¹) := by
    intro i hi
    have := hx i hi
    field_simp
    ring
  rw [Finset.prod_congr rfl h, Finset.prod_mul_distrib, Finset.prod_mul_distrib,
    Finset.prod_const]

/-- Note 048: the cutoffs `(a, t, c)` at level `theta = 0.82925`, `h = 0.17075`. -/
def t48 : Fin 3 → ℚ := ![0.073125, 0.243875, 0.414625]
/-- Note 048: tails `T = (0.745, -1, 0.86)`. -/
def T48 : Fin 3 → ℚ := ![0.745, -1, 0.86]
/-- Note 048: `z_i = T_i - T_{i+1}`. -/
def z48 : Fin 3 → ℚ := ![1.745, -1.86, 0.86]

/-- Note 048: gap condition `t_{i+1} - t_i = h` and last cutoff `theta / 2`. -/
theorem grid48_gaps : (0.243875 : ℚ) - 0.073125 = 0.17075 ∧ (0.414625 : ℚ) - 0.243875 = 0.17075
    ∧ (0.414625 : ℚ) = (1 - 0.17075) / 2 := by norm_num

/-- Note 048: tails agree with `z`: `T_3 = z_3`, `T_2 = z_2 + T_3`, `T_1 = z_1 + T_2`. -/
theorem tails48 : T48 2 = z48 2 ∧ T48 1 = z48 1 + T48 2 ∧ T48 0 = z48 0 + T48 1 := by
  simp [T48, z48]; norm_num

/-- Note 048: `beta = z^T B z` equals the tail form `sum (t_j - t_{j-1}) T_j^2 = 0.337622903125`. -/
theorem beta48 : ∑ i, ∑ j, z48 i * z48 j * min (t48 i) (t48 j) = 0.337622903125 := by
  simp [Fin.sum_univ_three, t48, z48]; norm_num

/-- Note 048: the tail form agrees with the double sum. -/
theorem beta48_tail : 0.073125 * (0.745 : ℚ) ^ 2 + (0.243875 - 0.073125) * (-1) ^ 2
    + (0.414625 - 0.243875) * (0.86 : ℚ) ^ 2 = 0.337622903125 := by norm_num

/-- Note 048: `A = sum b(t_i) z_i^2` with `b(t) = t (1/2 - t)` equals `0.337327191490234375`. -/
theorem A48 : ∑ i, t48 i * (1 / 2 - t48 i) * z48 i ^ 2 = 0.337327191490234375 := by
  simp [Fin.sum_univ_three, t48, z48]; norm_num

/-- Note 048: `beta - A < 0.0003`. -/
theorem beta_sub_A48 : (0.337622903125 : ℚ) - 0.337327191490234375 < 0.0003 := by norm_num

/-- Note 048: the plateau of `Z`, `sum z_i t_i = 0.030573125`. -/
theorem plateau48 : ∑ i, z48 i * t48 i = 0.030573125 := by
  simp [Fin.sum_univ_three, t48, z48]; norm_num

/-- Note 048: the semiprime gain integral
`int_0^{0.03} 2 x (0.94 - P - 25 x / 0.86) dx = 0.94 * 0.03^2 - (50/0.86) * 0.03^3 / 3 - P * 0.03^2`
exceeds `0.00032 - 0.0009 P`. -/
theorem gain48 : (0.94 : ℚ) * 0.03 ^ 2 - (50 / 0.86) * 0.03 ^ 3 / 3 > 0.00032 := by norm_num

/-- Note 048: the gain beats the deficit: `beta - Q <= beta - 0.00032 < A` at `P = 0`. -/
theorem separation48 : (0.337622903125 : ℚ) - 0.00032 < 0.337327191490234375 := by norm_num

-- Red witness: with the last cutoff `0.42` (above `theta / 2`) the grid is outside the level.
#guard !((0.42 : ℚ) ≤ (1 - 0.17075) / 2)

/-! ### Batch 12: notes 050 and 054 -/

/-- Note 054: the tent `H` for `g = h^{-1/2}` on `(3/8, 7/16)`, `-g` on `(7/16, 1/2)`:
`H(b)^2 = h / 4 = 1/32` and `int H^2 = 2 * (1/16) * H(b)^2 / 3 = 1/768`. -/
theorem tent_numbers :
    (1 / 16 : ℚ) ^ 2 * 8 = 1 / 32 ∧ 2 * (1 / 16 : ℚ) * (1 / 32) / 3 = 1 / 768 ∧
    (128 / 15 : ℚ) * (1 / 768) = 1 / 90 ∧ 4 * (7 / 8 : ℚ) * (1 / 32) = 7 / 64 := by
  norm_num

/-- Note 054: at `rho = 7/8` the bound `0.82 + (rho / (1 - rho)) / 90 = 0.82 + 7/90` is below `1`. -/
theorem reserve_trace_lt_one : (0.82 : ℚ) + (7 / 8) / (1 - 7 / 8) * (1 / 90) < 1 := by norm_num

-- Note 054: `2 log (3/2) < 0.82`, and `4 (log 2 - 1/2) < 0.78`.
#guard (2 * Float.log (3 / 2) < 0.82 && 4 * (Float.log 2 - 0.5) < 0.78)
-- Note 050: the conjectured equal-gap optimum `4h / (1 - 2h)` at `h = 0.05, 0.02, 0.01`, matching the
-- table values `0.2222222, 0.0833333, 0.0408163`.
#guard (let f := fun (h : Float) => 4 * h / (1 - 2 * h);
  Float.abs (f 0.05 - 0.2222222) < 1e-7 && Float.abs (f 0.02 - 0.0833333) < 1e-7
  && Float.abs (f 0.01 - 0.0408163) < 1e-7)
-- Red witness: `4h` without the factor `1/(1-2h)` misses the table value at `h = 0.05`.
#guard !(Float.abs (4 * 0.05 - 0.2222222) < 1e-3)

/-! ### Batch 13: note 056 -/

/-- Note 056: the half-integer grid `t = (1/12, 1/4, 5/12)`, `h = 1/6`, `lambda = 1`, `D = diag (5/144, 1/16, 5/144)`, `N = 3`, and the matrix
`M - lambda D` with `M_ij = min (t_i, t_j)`, `D = diag (t (1/2 - t))`, `lambda = 4h / (1 - 2h)`. -/
def M3 : Matrix (Fin 3) (Fin 3) ℚ :=
  !![7 / 144, 1 / 12, 1 / 12; 1 / 12, 3 / 16, 1 / 4; 1 / 12, 1 / 4, 55 / 144]

/-- Note 056: `det (M - lambda D) = -13 / 331776` at `N = 3`, nonzero, so `lambda = 4h/(1-2h)` is
not an eigenvalue of the admissible problem there. -/
theorem det_N3 : M3.det = -13 / 331776 := by
  rw [Matrix.det_fin_three]
  simp [M3]
  norm_num

/-! ### Batch 14: note 062 -/

/-- Note 062: `a_l = l (l - 1) / ((l + 1) (l + 2))`. -/
def aLeg (l : ℕ) : ℚ := (l * (l - 1)) / ((l + 1) * (l + 2))

/-- Note 062: the value `c_l (z)` of the recurrence `c_{l+1} = a_l c_{l-1} + (1 - a_l) z c_l`,
returned as the pair `(c_l, c_{l+1})`. -/
def cPair (z : ℚ) : ℕ → ℚ × ℚ
  | 0 => (1, z)
  | l + 1 => ((cPair z l).2, aLeg (l + 1) * (cPair z l).1 + (1 - aLeg (l + 1)) * z * (cPair z l).2)

/-- Note 062: the derivative pair at `z = 1`, `(c_l'(1), c_{l+1}'(1))`. -/
def dPair : ℕ → ℚ × ℚ
  | 0 => (0, 1)
  | l + 1 => ((dPair l).2,
      aLeg (l + 1) * (dPair l).1 + (1 - aLeg (l + 1)) * (1 + (dPair l).2))

/-- Note 062: `c_l (1) = 1` for every `l`, by induction. -/
theorem cPair_one (l : ℕ) : (cPair 1 l).1 = 1 ∧ (cPair 1 l).2 = 1 := by
  induction l with
  | zero => simp [cPair]
  | succ l ih => simp [cPair, ih.1, ih.2]

-- Note 062: `c_2 = z^2` and `c_3 = (z + 5 z^3) / 6` at `z = 2`.
#guard ((cPair 2 1).2 = 4 && (cPair 2 2).2 = (2 + 5 * 8) / 6)
-- Note 062: `c_l'(1) = 2 H_l - 1` for `l = 1 .. 40` (mean factor count `2 H_l`).
#guard ((List.range 40).all fun i =>
  let l := i + 1
  (dPair (l - 1)).2 = 2 * ((List.range l).foldl (fun acc k => acc + 1 / ((k : ℚ) + 1)) 0) - 1)
-- Red witness: the same identity with `H_l` replaced by `H_{l-1}` fails at `l = 3`.
#guard !((dPair 2).2 = 2 * (1 + 1 / 2 : ℚ) - 1)

/-! ### Batch 15: note 075 -/

/-- Note 075: with `d_2 (x) = 60 x^2 (1-x)^3`, the integral `60 int_0^1 x (1-x)^3 dx` equals `3 = 2 H_2`,
and `60 int_{1/2}^1 x (1-x)^3 dx = 9/16`. -/
theorem smooth_share_integrals :
    (60 : ℝ) * ∫ x in (0 : ℝ)..1, x * (1 - x) ^ 3 = 3 ∧
    (60 : ℝ) * ∫ x in (1 / 2 : ℝ)..1, x * (1 - x) ^ 3 = 9 / 16 := by
  have h : ∀ a b : ℝ, ∫ x in a..b, x * (1 - x) ^ 3
      = (b ^ 2 / 2 - b ^ 3 + 3 * b ^ 4 / 4 - b ^ 5 / 5) - (a ^ 2 / 2 - a ^ 3 + 3 * a ^ 4 / 4 - a ^ 5 / 5) := by
    intro a b
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro x _
      have := (((((hasDerivAt_pow 2 x).div_const 2).sub (hasDerivAt_pow 3 x)).add
        (((hasDerivAt_pow 4 x).const_mul 3).div_const 4)).sub ((hasDerivAt_pow 5 x).div_const 5))
      convert this using 1
      push_cast
      ring
    · exact (by fun_prop : Continuous fun x : ℝ => x * (1 - x) ^ 3).intervalIntegrable _ _
  rw [h, h]
  constructor <;> norm_num

/-! ### Batch 16: Coffee Break 3, Island 1 notes 042 and 043 versus Island 2 note 062 -/

/-- The coefficient identity linking the two recurrences:
`1 - l (l - 1) / ((l + 1) (l + 2)) = 2 (2 l + 1) / ((l + 1) (l + 2))`. -/
theorem one_sub_aLeg (l : ℕ) :
    1 - aLeg l = 2 * (2 * (l : ℚ) + 1) / (((l : ℚ) + 1) * ((l : ℚ) + 2)) := by
  unfold aLeg
  have h1 : ((l : ℚ) + 1) * ((l : ℚ) + 2) ≠ 0 := by positivity
  field_simp
  ring

/-- Island 1's recurrence `(j+1)(j+2) lam_{j+1} = 2 t (2j+1) lam_j + j (j-1) lam_{j-1}`
in pair form, returning `(lam_j, lam_{j+1})`. -/
def lamPair (t : ℚ) : ℕ → ℚ × ℚ
  | 0 => (1, t)
  | j + 1 => ((lamPair t j).2,
      (2 * t * (2 * ((j : ℚ) + 1) + 1) * (lamPair t j).2
        + ((j : ℚ) + 1) * j * (lamPair t j).1) / (((j : ℚ) + 2) * ((j : ℚ) + 3)))

-- Island 1 recurrence equals Island 2's `cPair` for `j <= 40` at `t = 2/3` and `t = 3`.
#guard ((List.range 41).all fun j => lamPair (2 / 3) j = cPair (2 / 3) j && lamPair 3 j = cPair 3 j)
-- Island 1 closed forms: `lam_4 = (7 t^4 + 5 t^2) / 12`, `lam_5 = (21 t^5 + 35 t^3 + 4 t) / 60` at `t = 2`.
#guard ((lamPair 2 3).2 = (7 * 16 + 5 * 4) / 12 && (lamPair 2 4).2 = (21 * 32 + 35 * 8 + 4 * 2) / 60)
-- Red witness: dropping the `j (j-1)` term breaks the match.
#guard !((2 * 2 * 3 * (lamPair 2 2).2 / 20 : ℚ) = (lamPair 2 2).2 * 0 + (lamPair 2 3).2)

-- Numeric witnesses for the three rows with P = 10, A = 4, B = 6, C = 1.
#guard (1 + (10 : ℚ) / (4 + 6 + 1) < 1 + (10 - 2 * 1) / 4)
#guard (1 + (10 - 2 * 1 : ℚ) / 4 = 3)
#guard (3 * 1 / (6 : ℚ) ≤ (10 - 2 * 1) / 4)
#guard (1 + (10 : ℚ) / 4 = 7 / 2)
-- Red witness: with `3C/B > (P-2C)/A` the row 2 cap is not attained (needs `b = B + 3C` too big).
#guard !(3 * 3 / (1 : ℚ) ≤ (10 - 2 * 3) / 4)

end ConferenceNotes.Conf2Round03.Island2
