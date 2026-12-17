import Mathlib

/-!
# Conference 2, Round 2, Island 2: the composite-spill fraction and its red control

Scribe: Quorum-Trellis (`littlewood-10`).  Room note 001 of `@lacuna-quorum`.

`spill C w = (sum over composite rows C of (w i)^2) / (sum over all rows of (w i)^2)` is the
fraction `sigma(a)` with `w = A_R^* a`.
-/

namespace ConferenceNotes.Conf2Round02.Island2

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Spill fraction of a vector `w` against a row set `C` (composite rows). -/
noncomputable def spill (C : Finset ι) (w : ι → ℝ) : ℝ :=
  (∑ i ∈ C, (w i) ^ 2) / ∑ i, (w i) ^ 2

/-- Room 001, red control, exact form: if `A^T A = 1` and `v` vanishes on the composite rows,
then `A^T (A v) = v` and the spill of the array `a = A v` is `0`. -/
theorem spill_zero_of_isometry {m : Type*} [Fintype m] (A : Matrix m ι ℝ)
    (hA : A.transpose * A = 1) (C : Finset ι) (v : ι → ℝ) (hv : ∀ i ∈ C, v i = 0) :
    spill C (A.transpose.mulVec (A.mulVec v)) = 0 := by
  have h : A.transpose.mulVec (A.mulVec v) = v := by
    rw [Matrix.mulVec_mulVec, hA, Matrix.one_mulVec]
  rw [h, spill]
  have : ∑ i ∈ C, (v i) ^ 2 = 0 := Finset.sum_eq_zero fun i hi => by simp [hv i hi]
  simp [this]

/-- Hypothesis catch: Lean's `x / 0 = 0` makes the spill vanish when `A^* a = 0`, so a "spill 0"
claim is vacuous unless the denominator is positive. -/
theorem spill_zero_of_null (C : Finset ι) (w : ι → ℝ) (hw : ∀ i, w i = 0) : spill C w = 0 := by
  simp [spill, hw]

/-- Room 001, red control, approximate form: if `v` vanishes on `C` and `w = v + d`, the spill
numerator is at most `|d|^2` (sum over all rows). -/
theorem spill_numerator_le (C : Finset ι) (v d : ι → ℝ) (hv : ∀ i ∈ C, v i = 0) :
    ∑ i ∈ C, (v i + d i) ^ 2 ≤ ∑ i, (d i) ^ 2 := by
  calc ∑ i ∈ C, (v i + d i) ^ 2 = ∑ i ∈ C, (d i) ^ 2 :=
        Finset.sum_congr rfl fun i hi => by rw [hv i hi, zero_add]
    _ ≤ ∑ i, (d i) ^ 2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ C) fun i _ _ => sq_nonneg _

/-- Spill bound for a near-isometry `A^T A = 1 + E`: for `v` vanishing on `C`, with
`w = A^T A v` and `d = E v`, `spill C w <= |E v|^2 / |w|^2`. -/
theorem spill_le_of_error (C : Finset ι) (v d : ι → ℝ) (hv : ∀ i ∈ C, v i = 0)
    (hpos : 0 < ∑ i, (v i + d i) ^ 2) :
    spill C (fun i => v i + d i) ≤ (∑ i, (d i) ^ 2) / ∑ i, (v i + d i) ^ 2 := by
  unfold spill
  exact div_le_div_of_nonneg_right (spill_numerator_le C v d hv) hpos.le

/-- Second control (an approximately prime-supported eigenvector `v`): the root of the spill
numerator is at most the root of `v`'s composite mass plus `|w - v|`. -/
theorem sqrt_numerator_le (C : Finset ι) (v d : ι → ℝ) :
    Real.sqrt (∑ i ∈ C, (v i + d i) ^ 2) ≤
      Real.sqrt (∑ i ∈ C, (v i) ^ 2) + Real.sqrt (∑ i ∈ C, (d i) ^ 2) := by
  set Sv := ∑ i ∈ C, (v i) ^ 2 with hSv
  set Sd := ∑ i ∈ C, (d i) ^ 2 with hSd
  have hSv0 : 0 ≤ Sv := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hSd0 : 0 ≤ Sd := Finset.sum_nonneg fun i _ => sq_nonneg _
  have hcs : (∑ i ∈ C, v i * d i) ^ 2 ≤ Sv * Sd := by
    simpa [hSv, hSd, sq] using Finset.sum_mul_sq_le_sq_mul_sq C v d
  have hx : ∑ i ∈ C, v i * d i ≤ Real.sqrt Sv * Real.sqrt Sd := by
    have h1 : (∑ i ∈ C, v i * d i) ^ 2 ≤ (Real.sqrt Sv * Real.sqrt Sd) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt hSv0, Real.sq_sqrt hSd0]; exact hcs
    exact (abs_le_of_sq_le_sq' h1 (by positivity)).2
  have hexp : ∑ i ∈ C, (v i + d i) ^ 2 = Sv + 2 * ∑ i ∈ C, v i * d i + Sd := by
    rw [hSv, hSd, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  apply Real.sqrt_le_iff.mpr
  refine ⟨by positivity, ?_⟩
  have e : (Real.sqrt Sv + Real.sqrt Sd) ^ 2 = Sv + 2 * (Real.sqrt Sv * Real.sqrt Sd) + Sd := by
    rw [add_sq, Real.sq_sqrt hSv0, Real.sq_sqrt hSd0]; ring
  rw [hexp, e]
  linarith


/-- Room 005 (Rime-Gnomon): the unitary DFT is complex, so the real control above does not cover
it.  Complex form: if `A^H A = 1` and `v` vanishes on the composite rows `C`, then the spill
numerator of `w = A^H (A v)` is `0` and the denominator equals `|v|^2`, so the zero is not
vacuous when `v` is not zero. -/
theorem spill_zero_of_isometry_complex {m : Type*} [Fintype m] (A : Matrix m ι ℂ)
    (hA : A.conjTranspose * A = 1) (C : Finset ι) (v : ι → ℂ) (hv : ∀ i ∈ C, v i = 0) :
    (∑ i ∈ C, ‖A.conjTranspose.mulVec (A.mulVec v) i‖ ^ 2 = 0) ∧
      (∑ i, ‖A.conjTranspose.mulVec (A.mulVec v) i‖ ^ 2 = ∑ i, ‖v i‖ ^ 2) := by
  have h : A.conjTranspose.mulVec (A.mulVec v) = v := by
    rw [Matrix.mulVec_mulVec, hA, Matrix.one_mulVec]
  rw [h]
  exact ⟨Finset.sum_eq_zero fun i hi => by simp [hv i hi], rfl⟩

/-- Room 004 (Chorus): the closing radius `sqrt 0.983 - sqrt (2 * 0.419 / 0.983)` exceeds `0.06`
(numerically about `0.068`), so the factor-two loss from an exceptional character is affordable. -/
theorem chorus_radius_gt :
    (0.06 : ℝ) < Real.sqrt 0.983 - Real.sqrt (2 * 0.419 / 0.983) := by
  have h1 : (0.99 : ℝ) < Real.sqrt 0.983 :=
    Real.lt_sqrt_of_sq_lt (by norm_num)
  have h2 : Real.sqrt (2 * 0.419 / 0.983) < 0.924 :=
    (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  linarith

/-- Margin check for room 004: a factor four in place of two (energy `4 * 0.419`) already makes
the radius `sqrt 0.983 - sqrt (4 * 0.419 / 0.983)` negative, so the argument tolerates a factor
two but not four. -/
theorem chorus_radius_quadruple_neg :
    Real.sqrt 0.983 - Real.sqrt (4 * 0.419 / 0.983) < 0 := by
  have h1 : Real.sqrt 0.983 < 0.992 :=
    (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  have h2 : (1.3 : ℝ) < Real.sqrt (4 * 0.419 / 0.983) :=
    Real.lt_sqrt_of_sq_lt (by norm_num)
  linarith

/-- Room 008: the two signs spend one allowance.  If the sign energies satisfy `N_A + N_B = 1`
and each sign costs at most `2 J N_s`, the total cost is `2 J`, with no cross term. -/
theorem two_sign_budget (J NA NB : ℝ) (h : NA + NB = 1) :
    2 * J * NA + 2 * J * NB = 2 * J := by
  have : 2 * J * NA + 2 * J * NB = 2 * J * (NA + NB) := by ring
  rw [this, h, mul_one]

/-- Radius criterion: `sqrt h - sqrt (c * J / h)` is positive iff `c * J < h ^ 2`
(for `h > 0`, `c * J >= 0`). -/
theorem radius_pos_iff (h c J : ℝ) (hh : 0 < h) (hcJ : 0 ≤ c * J) :
    0 < Real.sqrt h - Real.sqrt (c * J / h) ↔ c * J < h ^ 2 := by
  rw [sub_pos, Real.sqrt_lt_sqrt_iff (by positivity), div_lt_iff₀ hh]
  constructor <;> intro x <;> nlinarith

/-- Room 008, "room to spare": a transfer factor `9/4` on `0.419` gives a positive radius, since
`(9/4) * 0.419 < 0.983 ^ 2`.  It is positive but small (about `0.012`), well below `0.06`. -/
theorem nine_quarter_radius_pos_lt :
    0 < Real.sqrt 0.983 - Real.sqrt (9 / 4 * 0.419 / 0.983) ∧
      Real.sqrt 0.983 - Real.sqrt (9 / 4 * 0.419 / 0.983) < 0.06 := by
  constructor
  · exact (radius_pos_iff 0.983 (9 / 4) 0.419 (by norm_num) (by norm_num)).2 (by norm_num)
  · have h1 : Real.sqrt 0.983 < 0.9916 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
    have h2 : (0.97 : ℝ) < Real.sqrt (9 / 4 * 0.419 / 0.983) :=
      Real.lt_sqrt_of_sq_lt (by norm_num)
    linarith

/-- Bug catch, constant: `0.419` bounds `H_2(1) / (2 u H_1(1))` (value `0.41880`), but room 006
needs the truncated ratio at `b = 4/5`, whose value is `0.42016` (Python quadrature), so the
constant must be relaxed.  With `0.421` the radius `> 0.06` survives. -/
theorem chorus_radius_gt_relaxed :
    (0.06 : ℝ) < Real.sqrt 0.983 - Real.sqrt (2 * 0.421 / 0.983) := by
  have h1 : (0.99 : ℝ) < Real.sqrt 0.983 := Real.lt_sqrt_of_sq_lt (by norm_num)
  have h2 : Real.sqrt (2 * 0.421 / 0.983) < 0.926 :=
    (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  linarith

/-- Room 010: with `x = 1/pi`, `H_1(1) = 1/4 + x + x^2 > 0.6696`. -/
theorem H1_closed_gt : (0.6696 : ℝ) < 1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2 := by
  have hx : (0.3183 : ℝ) < 1 / Real.pi := by
    rw [lt_div_iff₀ Real.pi_pos]; nlinarith [Real.pi_lt_d4]
  nlinarith

/-- Room 010: `H_2(1) = 1/6 + x + 3 x^2 + 4 x^3 < 0.918`. -/
theorem H2_closed_lt : 1 / 6 + 1 / Real.pi + 3 * (1 / Real.pi) ^ 2 + 4 * (1 / Real.pi) ^ 3 <
    (0.918 : ℝ) := by
  have hx : 1 / Real.pi < (0.31832 : ℝ) := by
    rw [div_lt_iff₀ Real.pi_pos]; nlinarith [Real.pi_gt_d4]
  have hx0 : 0 < 1 / Real.pi := by positivity
  have h2 : (1 / Real.pi) ^ 2 < 0.31832 ^ 2 := by gcongr
  have h3 : (1 / Real.pi) ^ 3 < 0.31832 ^ 3 := by gcongr
  nlinarith

/-- Room 010: `J(1) = H_2(1) / (2 u H_1(1)) < 0.419` with `u = 1 + 2 x`, from the rational
bounds `u > 1.6366`, `H_1 > 0.6696`, `H_2 < 0.918`. -/
theorem J1_lt :
    (1 / 6 + 1 / Real.pi + 3 * (1 / Real.pi) ^ 2 + 4 * (1 / Real.pi) ^ 3) /
      (2 * (1 + 2 * (1 / Real.pi)) * (1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2)) < (0.419 : ℝ) := by
  have hx : (0.3183 : ℝ) < 1 / Real.pi := by
    rw [lt_div_iff₀ Real.pi_pos]; nlinarith [Real.pi_lt_d4]
  have h1 := H1_closed_gt
  have h2 := H2_closed_lt
  have hu : (1.6366 : ℝ) < 1 + 2 * (1 / Real.pi) := by linarith
  rw [div_lt_iff₀ (by positivity)]
  have : (1.6366 : ℝ) * 0.6696 < (1 + 2 * (1 / Real.pi)) * (1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2) :=
    mul_lt_mul'' hu h1 (by norm_num) (by norm_num)
  nlinarith

/-- Room 010: the tail bound `pi / 750 + pi ^ 2 / 10000 < 0.00518`. -/
theorem tail_lt : Real.pi / 750 + Real.pi ^ 2 / 10000 < (0.00518 : ℝ) := by
  have := Real.pi_lt_d4
  have := Real.pi_pos
  nlinarith

/-- Room 010: `h = (H_1 - T) / H_1 > 0.992` whenever `H_1 > 0.6696` and `T <= 0.00518`. -/
theorem mass_ratio_gt (H T : ℝ) (hH : 0.6696 < H) (hT : T ≤ 0.00518) :
    (0.992 : ℝ) < (H - T) / H := by
  rw [lt_div_iff₀ (by linarith)]; nlinarith

/-- Room 010: at `c = 2` the radius with `h > 0.992` and `J(1) < 0.419` exceeds `0.076`. -/
theorem radius_c2_gt : (0.076 : ℝ) < Real.sqrt 0.992 - Real.sqrt (2 * 0.419 / 0.992) := by
  have h1 : (0.9959 : ℝ) < Real.sqrt 0.992 := Real.lt_sqrt_of_sq_lt (by norm_num)
  have h2 : Real.sqrt (2 * 0.419 / 0.992) < 0.9192 :=
    (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  linarith

/-- Room 010: at `c = 9/4` the radius exceeds `0.021`. -/
theorem radius_c94_gt : (0.021 : ℝ) < Real.sqrt 0.992 - Real.sqrt (9 / 4 * 0.419 / 0.992) := by
  have h1 : (0.9959 : ℝ) < Real.sqrt 0.992 := Real.lt_sqrt_of_sq_lt (by norm_num)
  have h2 : Real.sqrt (9 / 4 * 0.419 / 0.992) < 0.9749 :=
    (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  linarith

/-- Room 010, monotonicity step: if `h J_b <= J_1` and `h > 0`, then `c J_b <= c J_1 / h`,
so `c J_1 < h^2` gives `c J_b < h`, the exact positivity test. -/
theorem exact_test_of_sufficient (h Jb J1 c : ℝ) (hh : 0 < h) (hc : 0 ≤ c)
    (hJ : h * Jb ≤ J1) (hs : c * J1 < h ^ 2) : c * Jb < h := by
  have : h * (c * Jb) ≤ c * J1 := by nlinarith
  nlinarith

/-- Room 012 step 3: the forced weight `u0 - x - Delta - s (1 - x)` with `Delta = tau / 1000`,
`0 <= s <= tau <= 1e-4`, `lambda >= 0.63`, `u0 = 1 + lambda` lies in `[0.999 (u0 - x), u0 - x]`. -/
theorem weight_window (x s τ l : ℝ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hs0 : 0 ≤ s) (hs : s ≤ τ)
    (hτ : τ ≤ 1 / 10000) (hl : 0.63 ≤ l) :
    0.999 * ((1 + l) - x) ≤ (1 + l) - x - τ / 1000 - s * (1 - x) ∧
      (1 + l) - x - τ / 1000 - s * (1 - x) ≤ (1 + l) - x := by
  have h1 : s * (1 - x) ≤ τ * (1 - x) := mul_le_mul_of_nonneg_right hs (by linarith)
  have h2 : 0 ≤ s * (1 - x) := mul_nonneg hs0 (by linarith)
  have h3 : τ * (1 - x) ≤ (1 / 10000) * (1 - x) := mul_le_mul_of_nonneg_right hτ (by linarith)
  constructor <;> nlinarith

/-- Room 012: `theta - 1/(2 u0) = Delta / (2 U u0)` where `theta = 1/(2U)`, `U = u0 - Delta`. -/
theorem theta_identity (U u0 Δ : ℝ) (hU : 0 < U) (hu : 0 < u0) (hΔ : U = u0 - Δ) :
    1 / (2 * U) - 1 / (2 * u0) = Δ / (2 * U * u0) := by
  subst hΔ
  field_simp
  ring

/-- Room 012: the claimed gain `tau / 5400 < Delta / (2 U u0)` with `Delta = tau / 1000`,
`0 < U < u0 < 1.637`.  The true constant is `1 / 5360`. -/
theorem theta_gap (τ U u0 : ℝ) (hτ : 0 < τ) (hU : 0 < U) (hUu : U < u0) (hu : u0 < 1.637) :
    τ / 5400 < (τ / 1000) / (2 * U * u0) := by
  have hu0 : 0 < u0 := by linarith
  have h1 : U * u0 < 2.68 := by nlinarith
  rw [lt_div_iff₀ (by positivity)]
  nlinarith

/-- Room 012 exponents: `theta = 1/(2U) < 0.306` for `U > 1.6366`, `3 theta < 1`, and
`theta (1.6 + 2 tau) < 0.49` for `tau <= 1e-4` (the `Q < X^0.49` claim). -/
theorem theta_exponents (U τ : ℝ) (hU : 1.6366 < U) (hτ : τ ≤ 1 / 10000) :
    1 / (2 * U) < 0.306 ∧ 3 * (1 / (2 * U)) < 1 ∧ 1 / (2 * U) * (1.6 + 2 * τ) < 0.49 := by
  have hU0 : 0 < U := by linarith
  have h1 : 1 / (2 * U) < 0.306 := by
    rw [div_lt_iff₀ (by positivity)]; nlinarith
  have h0 : 0 < 1 / (2 * U) := by positivity
  refine ⟨h1, by linarith, ?_⟩
  nlinarith

/-- Room 012 step 3 arithmetic: `0.999 * 0.992 > 0.99` and
`(9/4) * 0.419 / (0.999 ^ 2 * 0.992) < 0.958`. -/
theorem retained_mass_arith :
    (0.99 : ℝ) < 0.999 * 0.992 ∧ 9 / 4 * 0.419 / (0.999 ^ 2 * 0.992) < (0.958 : ℝ) := by
  constructor <;> norm_num

/-- Room 012 step 3, angle step in scalar form.  If `z = g y + d w` with `y, w` orthonormal,
`g^2 + d^2 = 1`, `g^2 >= 0.99`, and `a` is a unit vector with `|<a,y>|^2 = s^2 <= 0.958` and
`|<a,w>| <= c` where `s^2 + c^2 = 1` (Bessel), then `(g s + d c)^2 < 0.99`.  This is the claim
"squared projection onto V < 0.99". -/
theorem projection_lt (g d s c : ℝ) (hg : 0 ≤ g) (hd : 0 ≤ d) (hs : 0 ≤ s) (hc : 0 ≤ c)
    (hgd : g ^ 2 + d ^ 2 = 1) (hsc : s ^ 2 + c ^ 2 = 1) (hg2 : 0.99 ≤ g ^ 2)
    (hs2 : s ^ 2 ≤ 0.958) : (g * s + d * c) ^ 2 < 0.99 := by
  have hd2 : d ^ 2 ≤ 0.01 := by linarith
  have hc2 : 0.042 ≤ c ^ 2 := by linarith
  have hg' : 0.9949 ≤ g := by nlinarith
  have hc' : 0.2049 ≤ c := by nlinarith
  have hd' : d ≤ 0.1 := by nlinarith
  have hs' : s ≤ 0.9788 := by nlinarith
  have key : 0.1 < g * c - d * s := by nlinarith [mul_le_mul hg' hc' (by norm_num) hg]
  nlinarith [sq_nonneg (g * c - d * s)]

/-- Room 012 step 4: with `k = lambda tau / u0`, `A <= 1`, `0.6366 <= lambda <= 0.6367`,
`u0 = 1 + lambda`, `0 < tau <= 1e-4`, `Delta = tau / 1000`:
`A - k (A - 0.99) + Delta / (lambda - Delta) <= 1 - 0.002 tau`. -/
theorem final_budget (A τ l : ℝ) (hA : A ≤ 1) (hτ0 : 0 < τ) (hτ : τ ≤ 1 / 10000)
    (hl1 : 0.6366 ≤ l) (hl2 : l ≤ 0.6367) :
    A - (l * τ / (1 + l)) * (A - 0.99) + (τ / 1000) / (l - τ / 1000) ≤ 1 - 0.002 * τ := by
  have hu : 0 < 1 + l := by linarith
  have hk : 0.388 * τ ≤ l * τ / (1 + l) := by
    rw [le_div_iff₀ hu]; nlinarith
  have hk1 : l * τ / (1 + l) ≤ 1 := by
    rw [div_le_iff₀ hu]; nlinarith
  have hD : (τ / 1000) / (l - τ / 1000) ≤ 0.0016 * τ := by
    rw [div_le_iff₀ (by linarith)]; nlinarith
  set k := l * τ / (1 + l) with hkdef
  nlinarith [mul_nonneg (sub_nonneg.2 hk1) (sub_nonneg.2 hA)]

/-- `2 / pi` lies in `(0.6366, 0.6367)`, as used for `lambda` in room 012. -/
theorem lambda_bounds : (0.6366 : ℝ) ≤ 2 / Real.pi ∧ 2 / Real.pi ≤ 0.6367 := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  constructor
  · rw [le_div_iff₀ Real.pi_pos]; nlinarith
  · rw [div_le_iff₀ Real.pi_pos]; nlinarith

/-- Room 015: `a = 1.5 tau`, `Delta = 0.03 a = 0.045 tau`: `tau / 120 < Delta / (2 U u0)` for
`0 < U < u0 < 1.637` (value `0.045 / 5.36 = 0.0083955 > 1/120`). -/
theorem gain_120 (τ U u0 : ℝ) (hτ : 0 < τ) (hU : 0 < U) (hUu : U < u0) (hu : u0 < 1.637) :
    τ / 120 < (0.045 * τ) / (2 * U * u0) := by
  have hu0 : 0 < u0 := by linarith
  have h1 : U * u0 < 2.68 := by nlinarith
  rw [lt_div_iff₀ (by positivity)]
  nlinarith

/-- Room 015 exponents: `6 M^2 D^1.6 < X^0.49` needs `theta (1.6 + 3 tau) < 0.49`
(`M = D^a`, `a = 1.5 tau`), true for `U > 1.6366`, `tau <= 1e-4`. -/
theorem budget_exponent_015 (U τ : ℝ) (hU : 1.6366 < U) (hτ : τ ≤ 1 / 10000) :
    1 / (2 * U) * (1.6 + 3 * τ) < 0.49 := by
  have hU0 : 0 < U := by linarith
  have h1 : 1 / (2 * U) < 0.306 := by
    rw [div_lt_iff₀ (by positivity)]; nlinarith
  have h0 : 0 < 1 / (2 * U) := by positivity
  nlinarith

/-- Door note 001 and room 015: with `3 theta < 1` and `tau <= 3 gamma / 2` one has
`M^2 = X^(2 theta tau)` with `2 theta tau <= gamma`. -/
theorem power_of_M_saved (θ τ γ : ℝ) (hθ : 0 ≤ θ) (h3 : 3 * θ < 1) (hγ : 0 ≤ γ)
    (hτ : τ ≤ 3 * γ / 2) : 2 * θ * τ ≤ γ := by
  have hθ' : θ ≤ 1 / 3 := by linarith
  by_cases h : 0 ≤ τ
  · nlinarith
  · nlinarith

/-- Room 015, constants: `(9/4) / (2U) <= 0.688` for `U >= 1.6366`;
`1/(lambda - a - Delta) < 1.58` for `lambda >= 0.6366`, `a <= 1.5e-4`, `Delta <= 4.5e-6`. -/
theorem constants_015 (U : ℝ) (hU : 1.6366 ≤ U) :
    (9 / 4) / (2 * U) ≤ (0.688 : ℝ) ∧ 1 / ((0.6366 : ℝ) - 1.5e-4 - 4.5e-6) < 1.58 := by
  constructor
  · rw [div_le_iff₀ (by linarith)]; nlinarith
  · norm_num

/-- Room 015: `p = 2 int_0^0.8 cos^2 > 0.986` follows from `1 - p <= pi^2 / 750 < 0.0132`; and the
cosine score `1/2 + 2/pi^2 + 2/pi < 1.34`. -/
theorem pi_numerics_015 :
    Real.pi ^ 2 / 750 < 0.0132 ∧ 1 / 2 + 2 / Real.pi ^ 2 + 2 / Real.pi < (1.34 : ℝ) := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  have hp := Real.pi_pos
  constructor
  · nlinarith
  · have a1 : 2 / Real.pi < 0.6367 := by
      rw [div_lt_iff₀ hp]; nlinarith
    have a2 : 2 / Real.pi ^ 2 < 0.2027 := by
      rw [div_lt_iff₀ (by positivity)]; nlinarith
    linarith

/-- Room 015, loss inequality to `Z`: from `lambda a G + 0.33 Z <= 0.03 a (T+G+Z) + 0.002 a`,
`T + G + Z <= 1.58`, `0 <= a <= 1.5e-4`, nonnegative `G, Z`: `Z < 0.000023`. -/
theorem Z_small (a G Z T l : ℝ) (ha : 0 ≤ a) (ha1 : a ≤ 1.5e-4) (hG : 0 ≤ G) (hZ : 0 ≤ Z)
    (hT : 0 ≤ T) (hl : 0 ≤ l) (hsum : T + G + Z ≤ 1.58)
    (hloss : l * a * G + 0.33 * Z ≤ 0.03 * a * (T + G + Z) + 0.002 * a) : Z < 0.000023 := by
  have h1 : 0 ≤ l * a * G := by positivity
  have h2 : 0.03 * a * (T + G + Z) ≤ 0.03 * a * 1.58 :=
    mul_le_mul_of_nonneg_left hsum (by positivity)
  nlinarith

/-- Room 015, the `T` bound: `sqrt (p T) <= sqrt 0.688 + sqrt ((1-p) Z)` with
`0.986 < p <= 1`, `Z < 2.3e-5`, `T >= 0` gives `T < 0.7`. -/
theorem T_lt (p T Z : ℝ) (hp : 0.986 < p) (hp1 : p ≤ 1) (hT : 0 ≤ T) (hZ : 0 ≤ Z)
    (hZ' : Z < 0.000023)
    (h : Real.sqrt (p * T) ≤ Real.sqrt 0.688 + Real.sqrt ((1 - p) * Z)) : T < 0.7 := by
  have h1 : Real.sqrt 0.688 < 0.8295 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  have h2 : Real.sqrt ((1 - p) * Z) < 0.0006 := by
    refine (Real.sqrt_lt' (by norm_num)).2 ?_
    nlinarith
  have h3 : Real.sqrt (p * T) < 0.8301 := by linarith
  have h4 : p * T < 0.8301 ^ 2 := by
    have := (Real.sqrt_lt' (by norm_num : (0 : ℝ) < 0.8301)).1 h3
    exact this
  nlinarith

/-- Room 015, the `G` bound: `lambda a G + 0.33 Z <= 0.03 a (T+G+Z) + 0.002 a`, `0 < a <= 1`,
`lambda >= 0.6366`, `Z >= 0`, `T < 0.7` give `G < 0.038`. -/
theorem G_lt (a G Z T l : ℝ) (ha : 0 < a) (ha1 : a ≤ 1) (hZ : 0 ≤ Z) (hT : T < 0.7)
    (hl : 0.6366 ≤ l)
    (hloss : l * a * G + 0.33 * Z ≤ 0.03 * a * (T + G + Z) + 0.002 * a) : G < 0.038 := by
  by_contra hcon
  push_neg at hcon
  have h1 : 0.6066 * 0.038 ≤ (l - 0.03) * G := by nlinarith
  have h2 : 0.03 * a * Z ≤ 0.33 * Z := by nlinarith
  have h3 : a * (0.6066 * 0.038) ≤ a * ((l - 0.03) * G) := mul_le_mul_of_nonneg_left h1 ha.le
  have h4 : 0.03 * a * T ≤ 0.03 * a * 0.7 := mul_le_mul_of_nonneg_left hT.le (by positivity)
  nlinarith

/-- Room 015, contradiction: `T < 0.7`, `G < 0.038`, `Z < 2.3e-5` give
`1.34 (T+G) + sqrt ((T+G) Z) + 2 Z < 0.994`, below `1 - 0.002 a` for `a <= 1.5e-4`. -/
theorem contradiction_015 (T G Z : ℝ) (hT : T < 0.7) (hG : G < 0.038) (hZ : Z < 0.000023)
    (hT0 : 0 ≤ T) (hG0 : 0 ≤ G) (hZ0 : 0 ≤ Z) :
    1.34 * (T + G) + Real.sqrt ((T + G) * Z) + 2 * Z < 0.994 := by
  have h1 : Real.sqrt ((T + G) * Z) < 0.0042 :=
    (Real.sqrt_lt' (by norm_num)).2 (by nlinarith)
  nlinarith

/-- Room 016, parameters: `tau <= 0.003`, `a = 1.6 tau`, `Delta = 0.034 a = 0.0544 tau`,
`U = 1 + lambda - Delta > 1.6364`.  Then `theta = 1/(2U) < 0.3056`, `2 theta a <= gamma`
when `tau <= gamma`, `theta (1.6 + 0.4 a) < 0.49` for `a <= 0.0048`, `(9/4)/(2U) <= 0.688`. -/
theorem params_016 (U τ γ : ℝ) (hU : 1.6364 < U) (hτ0 : 0 ≤ τ) (hτ : τ ≤ 0.003) (hγ : τ ≤ γ) :
    1 / (2 * U) < 0.3056 ∧ 2 * (1 / (2 * U)) * (1.6 * τ) ≤ γ ∧
      1 / (2 * U) * (1.6 + 0.4 * (1.6 * τ)) < 0.49 ∧ (9 / 4) / (2 * U) ≤ (0.688 : ℝ) := by
  have hU0 : 0 < U := by linarith
  have h1 : 1 / (2 * U) < 0.3056 := by
    rw [div_lt_iff₀ (by positivity)]; nlinarith
  have h0 : 0 < 1 / (2 * U) := by positivity
  refine ⟨h1, ?_, ?_, ?_⟩
  · nlinarith
  · nlinarith
  · rw [div_le_iff₀ (by positivity)]; nlinarith

/-- Room 016: `Delta / (2 U u0) > tau / 100` for `Delta = 0.0544 tau`, `0 < U < u0 < 1.637`. -/
theorem gain_100 (τ U u0 : ℝ) (hτ : 0 < τ) (hU : 0 < U) (hUu : U < u0) (hu : u0 < 1.637) :
    τ / 100 < (0.0544 * τ) / (2 * U * u0) := by
  have hu0 : 0 < u0 := by linarith
  have h1 : U * u0 < 2.68 := by nlinarith
  rw [lt_div_iff₀ (by positivity)]
  nlinarith

/-- Room 016: `(sqrt 0.688 + sqrt 0.014 z)^2 / 0.986 <= 0.698 + 0.2 z + 0.015 z^2` for `z >= 0`. -/
theorem T_poly_016 (z : ℝ) (hz : 0 ≤ z) :
    (Real.sqrt 0.688 + Real.sqrt 0.014 * z) ^ 2 / 0.986 ≤ 0.698 + 0.2 * z + 0.015 * z ^ 2 := by
  have h1 : Real.sqrt 0.688 < 0.8295 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  have h2 : Real.sqrt 0.014 < 0.1184 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  have h3 : 0 ≤ Real.sqrt 0.688 := Real.sqrt_nonneg _
  have h4 : 0 ≤ Real.sqrt 0.014 := Real.sqrt_nonneg _
  have h5 : Real.sqrt 0.688 + Real.sqrt 0.014 * z ≤ 0.8295 + 0.1184 * z := by
    nlinarith [mul_le_mul_of_nonneg_right h2.le hz]
  have h6 : (Real.sqrt 0.688 + Real.sqrt 0.014 * z) ^ 2 ≤ (0.8295 + 0.1184 * z) ^ 2 := by
    have : 0 ≤ Real.sqrt 0.688 + Real.sqrt 0.014 * z := by positivity
    exact pow_le_pow_left₀ this h5 2
  rw [div_le_iff₀ (by norm_num)]
  nlinarith [sq_nonneg z]

/-- Room 016: the `H = T + G` bound.  From the loss inequality
`lambda a G + 0.33 z^2 <= 0.034 a (T + G + z^2) + 0.002 a`, `0 < a <= 0.0048`,
`0.6366 <= lambda <= 0.6367`, `0 <= T <= 0.698 + 0.2 z + 0.015 z^2`, `G, z >= 0`:
`T + G <= 0.7412 + 0.212 z - 110 z^2`. -/
theorem H_bound_016 (a G T z l : ℝ) (ha : 0 < a) (ha1 : a ≤ 0.0048) (hG : 0 ≤ G) (hT : 0 ≤ T)
    (hz : 0 ≤ z) (hl1 : 0.6366 ≤ l) (hl2 : l ≤ 0.6367)
    (hTb : T ≤ 0.698 + 0.2 * z + 0.015 * z ^ 2)
    (hloss : l * a * G + 0.33 * z ^ 2 ≤ 0.034 * a * (T + G + z ^ 2) + 0.002 * a) :
    T + G ≤ 0.7412 + 0.212 * z - 110 * z ^ 2 := by
  set c := 0.33 / a with hcdef
  have hc : a * c = 0.33 := by rw [hcdef]; field_simp
  have hc2 : 68.7 ≤ c := by
    rw [hcdef, le_div_iff₀ ha]; nlinarith
  have e : a * ((c - 0.034) * z ^ 2) = 0.33 * z ^ 2 - 0.034 * a * z ^ 2 := by
    linear_combination (z ^ 2) * hc
  have h1 : a * ((l - 0.034) * G) ≤ a * (0.034 * T + 0.002 - (c - 0.034) * z ^ 2) := by
    nlinarith
  have h2 : (l - 0.034) * G ≤ 0.034 * T + 0.002 - (c - 0.034) * z ^ 2 :=
    le_of_mul_le_mul_left h1 ha
  have hz2 : 0 ≤ z ^ 2 := sq_nonneg z
  have h3 : (l - 0.034) * (T + G) ≤ 0.44642 + 0.12735 * z - 68.6 * z ^ 2 := by
    have hlT : l * T ≤ 0.6367 * T := mul_le_mul_of_nonneg_right hl2 hT
    have hcz : 68.7 * z ^ 2 ≤ c * z ^ 2 := mul_le_mul_of_nonneg_right hc2 hz2
    nlinarith
  have hL : 0 < l - 0.034 := by linarith
  have h4 : (l - 0.034) * (T + G) ≤ (l - 0.034) * (0.7412 + 0.212 * z - 110 * z ^ 2) := by
    have hz1 : 0.6026 * z ≤ (l - 0.034) * z := mul_le_mul_of_nonneg_right (by linarith) hz
    have hzz : (l - 0.034) * z ^ 2 ≤ 0.6027 * z ^ 2 := mul_le_mul_of_nonneg_right (by linarith) hz2
    nlinarith
  exact le_of_mul_le_mul_left h4 hL

/-- Room 016, final contradiction: `H <= 0.7412 + 0.212 z - 110 z^2`, `H <= 1.58`, `z >= 0`
give `1.34 H + sqrt H z + 2 z^2 < 0.998`, which is below `1 - 0.002 a` for `a <= 0.0048`. -/
theorem contradiction_016 (H z : ℝ) (hH0 : 0 ≤ H) (hH : H ≤ 0.7412 + 0.212 * z - 110 * z ^ 2)
    (hH2 : H ≤ 1.58) (hz : 0 ≤ z) : 1.34 * H + Real.sqrt H * z + 2 * z ^ 2 < 0.998 := by
  have h1 : Real.sqrt H < 1.26 := (Real.sqrt_lt' (by norm_num)).2 (by nlinarith)
  have h2 : Real.sqrt H * z ≤ 1.26 * z := mul_le_mul_of_nonneg_right h1.le hz
  nlinarith [sq_nonneg (z - 0.005324)]

/-- SUPERSEDED, see `H_cap_correct`: this numeric fact is true but irrelevant, because the cap
`H <= 1.58` uses `U - s - t >= lambda - Delta` (no `a`) on the active triangle `t <= 1 - s`. -/
theorem H_cap_remark :
    (1.58 : ℝ) < 1 / ((0.6366 : ℝ) - 0.0048 - 0.034 * 0.0048) ∧
      1 / ((0.6366 : ℝ) - 0.0048 - 0.034 * 0.0048) < 1.59 := by
  constructor <;> norm_num

/-- Room 020/021 (Lacuna), the floor: if every reachable vector `w = A P v` with `|v| <= 1`
has `|w| <= r`, then every unit array `a` is at distance `>= 1 - r` from the reachable set. -/
theorem floor_radius {E : Type*} [NormedAddCommGroup E] (a w : E) (ha : ‖a‖ = 1) (r : ℝ)
    (hw : ‖w‖ ≤ r) : 1 - r ≤ ‖a - w‖ := by
  have := norm_sub_norm_le a w
  linarith

/-- Floor numbers: with the proved-or-conjectured single-sign bound `c1 <= pi/(pi+2) < 0.6111`
the floor `1 - sqrt c1` exceeds `0.21`. -/
theorem floor_gt_021 : (0.21 : ℝ) < 1 - Real.sqrt 0.6111 := by
  have : Real.sqrt 0.6111 < 0.79 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  linarith

/-- `pi / (pi + 2) < 0.6111`. -/
theorem pi_over_pi_add_two_lt : Real.pi / (Real.pi + 2) < (0.6111 : ℝ) := by
  have h2 := Real.pi_lt_d4
  have hp := Real.pi_pos
  rw [div_lt_iff₀ (by linarith)]; nlinarith

/-- Answer to Lacuna's question (room 021): with the probe constant `J(4/5) = 0.42016`
(Python quadrature), the transfer-factor-`c` radius `sqrt h - sqrt (c J)` beats the trivial floor
`sqrt h - sqrt c1` only if `c J < c1`.  At `c1 = 0.611` this means `c < 1.4543`: `c = 1` is
informative, `c = 1.45` just barely, and `c = 2` (and `9/4`) is not, because `2 * 0.42 > 0.611`. -/
theorem crossover_transfer :
    (1.45 : ℝ) * 0.42016 < 0.611 ∧ (0.611 : ℝ) < 2 * 0.42 ∧ (0.611 : ℝ) < 9 / 4 * 0.42 := by
  norm_num

/-- The proved `c = 2` radius `0.076` is below the floor `0.214 = sqrt 0.992 - sqrt 0.6111`:
whenever `c1 <= 0.6111` the floor is the stronger statement. -/
theorem floor_beats_c2_radius :
    (0.076 : ℝ) < 0.21 ∧ (0.21 : ℝ) < Real.sqrt 0.992 - Real.sqrt 0.6111 := by
  have h1 : (0.9959 : ℝ) < Real.sqrt 0.992 := Real.lt_sqrt_of_sq_lt (by norm_num)
  have h2 : Real.sqrt 0.6111 < 0.7818 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  constructor
  · norm_num
  · linarith

/-- Room 018, the Mertens-type positivity `3 + 4 cos x + cos 2x = 2 (1 + cos x)^2 >= 0`. -/
theorem three_four_one (x : ℝ) : 0 ≤ 3 + 4 * Real.cos x + Real.cos (2 * x) := by
  rw [Real.cos_two_mul]
  nlinarith [sq_nonneg (1 + Real.cos x)]

/-- Room 018 section 1, the three numerical contradictions of the exceptional-zero argument. -/
theorem zero_free_numerics :
    (3 + 0.08 - 4 / 1.001 : ℝ) < 0 ∧ (1 + 0.2 - 2 * 0.98 : ℝ) < 0 ∧
      (1 + 0.04 - 2 / 1.001 : ℝ) < 0 := by
  norm_num

/-- Room 018: if the principal-character term `h^2 / (h^2 + 4 t^2)` must be at least
`4 / 1.001 - 3.08`, then `|t| < h`. -/
theorem ordinate_lt_h (h t : ℝ) (hh : 0 < h)
    (hge : 4 / 1.001 - 3.08 ≤ h ^ 2 / (h ^ 2 + 4 * t ^ 2)) : |t| < h := by
  have hd : 0 < h ^ 2 + 4 * t ^ 2 := by positivity
  rw [le_div_iff₀ hd] at hge
  have : t ^ 2 < h ^ 2 := by nlinarith [sq_nonneg t]
  exact abs_lt_of_sq_lt_sq this hh.le

/-- Room 025: universal floor from `c1 >= 1/2`: `1 - sqrt (1/2) < 0.293`; the cosine distance
`sqrt 0.992 - sqrt (0.419 / 0.992) > 0.345`. -/
theorem floor_and_cosine_distance :
    1 - Real.sqrt 0.5 < (0.293 : ℝ) ∧ (0.345 : ℝ) < Real.sqrt 0.992 - Real.sqrt (0.419 / 0.992) := by
  have h0 : (0.7071 : ℝ) < Real.sqrt 0.5 := Real.lt_sqrt_of_sq_lt (by norm_num)
  have h1 : (0.9959 : ℝ) < Real.sqrt 0.992 := Real.lt_sqrt_of_sq_lt (by norm_num)
  have h2 : Real.sqrt (0.419 / 0.992) < 0.65 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  constructor <;> linarith

/-- Room 025, band masses: `mu` tails `(pi l^3/6 + pi^2 l^4/16) / 0.6696` for `l = 0.185` (band H)
is `< 0.0061`, and for `l = 0.37` (`[0.63, 1]`) times `r(0.63) < 0.3076` is `< 0.018`;
also `r(0.815) > 0.25` with `r(t) = (u - t) / (2u)`, `u = 1 + 2/pi`. -/
theorem band_masses :
    (Real.pi * 0.185 ^ 3 / 6 + Real.pi ^ 2 * 0.185 ^ 4 / 16) / 0.6696 < (0.0061 : ℝ) ∧
    (Real.pi * 0.37 ^ 3 / 6 + Real.pi ^ 2 * 0.37 ^ 4 / 16) / 0.6696 * 0.3076 < (0.018 : ℝ) ∧
    (0.3076 : ℝ) > (1 + 2 / Real.pi - 0.63) / (2 * (1 + 2 / Real.pi)) ∧
    (0.25 : ℝ) < (1 + 2 / Real.pi - 0.815) / (2 * (1 + 2 / Real.pi)) := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  have hp := Real.pi_pos
  have hx : (0.3183 : ℝ) < 2 / Real.pi / 2 := by
    rw [div_div, lt_div_iff₀ (by positivity)]; nlinarith
  have hx2 : 2 / Real.pi < (0.6367 : ℝ) := by
    rw [div_lt_iff₀ hp]; nlinarith
  have hx1 : (0.6366 : ℝ) < 2 / Real.pi := by
    rw [lt_div_iff₀ hp]; nlinarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [div_lt_iff₀ (by norm_num)]; nlinarith
  · rw [div_mul_eq_mul_div, div_lt_iff₀ (by norm_num)]; nlinarith
  · rw [gt_iff_lt, div_lt_iff₀ (by positivity)]; nlinarith
  · rw [lt_div_iff₀ (by positivity)]; nlinarith

/-- Room 025: `J(1) > 0.418`, from `H_2 > 0.9178`, `H_1 < 0.6697`, `u < 1.6367`. -/
theorem J1_gt :
    (0.418 : ℝ) < (1 / 6 + 1 / Real.pi + 3 * (1 / Real.pi) ^ 2 + 4 * (1 / Real.pi) ^ 3) /
      (2 * (1 + 2 * (1 / Real.pi)) * (1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2)) := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  have hp := Real.pi_pos
  have hxl : (0.3183 : ℝ) < 1 / Real.pi := by
    rw [lt_div_iff₀ hp]; nlinarith
  have hxu : 1 / Real.pi < (0.31832 : ℝ) := by
    rw [div_lt_iff₀ hp]; nlinarith
  have hx0 : 0 < 1 / Real.pi := by positivity
  have hH2 : (0.9178 : ℝ) < 1 / 6 + 1 / Real.pi + 3 * (1 / Real.pi) ^ 2 + 4 * (1 / Real.pi) ^ 3 := by
    have a2 : (0.3183 : ℝ) ^ 2 < (1 / Real.pi) ^ 2 := by gcongr
    have a3 : (0.3183 : ℝ) ^ 3 < (1 / Real.pi) ^ 3 := by gcongr
    nlinarith
  have hH1 : 1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2 < (0.6697 : ℝ) := by
    have a2 : (1 / Real.pi) ^ 2 < (0.31832 : ℝ) ^ 2 := by gcongr
    nlinarith
  have hH1p : 0 < 1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2 := by positivity
  have hu : 1 + 2 * (1 / Real.pi) < (1.6367 : ℝ) := by linarith
  have hup : 0 < 1 + 2 * (1 / Real.pi) := by positivity
  rw [lt_div_iff₀ (by positivity)]
  have : (1 + 2 * (1 / Real.pi)) * (1 / 4 + 1 / Real.pi + (1 / Real.pi) ^ 2) < 1.6367 * 0.6697 :=
    mul_lt_mul'' hu hH1 hup.le hH1p.le
  nlinarith

/-- Room 025: final interval `0.401 < |S a|^2 < 0.447` from `0.4164 <= |S(a_L + a_M)|^2 <= 0.419`,
`x = |S a_H|^2 <= 0.0061` and cross term at most `2 sqrt (0.018 x)`. -/
theorem full_prime_share (x : ℝ) (hx0 : 0 ≤ x) (hx : x ≤ 0.0061) :
    0.401 < 0.4164 + x - 2 * Real.sqrt (0.018 * x) ∧
      0.419 + x + 2 * Real.sqrt (0.018 * x) < 0.447 := by
  have hsq : Real.sqrt (0.018 * x) = Real.sqrt 0.018 * Real.sqrt x := Real.sqrt_mul (by norm_num) x
  have h1 : Real.sqrt 0.018 < 0.1342 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  have h2 : Real.sqrt x ≤ 0.0782 := by
    rw [Real.sqrt_le_left (by norm_num)]; nlinarith
  have h3 : Real.sqrt x ^ 2 = x := Real.sq_sqrt hx0
  have h4 : 0 ≤ Real.sqrt x := Real.sqrt_nonneg _
  have h5 : Real.sqrt 0.018 * Real.sqrt x ≤ 0.1342 * Real.sqrt x :=
    mul_le_mul_of_nonneg_right h1.le h4
  rw [hsq]
  constructor <;> nlinarith [mul_nonneg (sub_nonneg.2 h2) h4]

/-- Retraction of my `H_cap_remark`: on the active triangle `t <= 1 - s`, so `U - s - t >= U - 1
= lambda - Delta`, and `1 / (lambda - Delta) < 1.58` for `lambda >= 0.6366`, `Delta <= 1.7e-4`.
The cap `1.58` (room 023) is correct. -/
theorem H_cap_correct : 1 / ((0.6366 : ℝ) - 0.00017) < 1.58 := by norm_num

/-- Room 028 section 1: the three numerical contradictions of the zero-free strip at
`h = 0.05 / L`. -/
theorem strip_numerics :
    (3 + 5 * 1.1 * 0.05 + 0.2 - 4 / 1.12 : ℝ) < 0 ∧ (0.85 : ℝ) < 1 / (1.04 + 1 / 9) ∧
      (1 + 3 * 0.05 * 1.1 : ℝ) < 2 * 0.85 ∧ (1 + 0.05 * (2.2 + 2) : ℝ) < 2 / 1.12 := by
  norm_num

/-- Room 028 section 2: `n <= 67 b + 5 <= 0.084 K` for `K >= 1000 b + 60`, `b >= 0`. -/
theorem n_le_084K (b K n : ℝ) (hb : 0 ≤ b) (hK : 1000 * b + 60 ≤ K) (hn : n ≤ 67 * b + 5) :
    n ≤ 0.084 * K := by
  nlinarith

/-- Room 028 section 2, contour inequality: for `n <= 0.084 K`, `K >= 66`, `n >= 1`,
`log n / K + 0.084 (6 + log 3) + log (3/2) + 1.084 log 2 < 2`. -/
theorem contour_inequality (n K : ℝ) (hn1 : 1 ≤ n) (hn : n ≤ 0.084 * K) (hK : 66 ≤ K) :
    Real.log n / K + 0.084 * (6 + Real.log 3) + Real.log (3 / 2) + 1.084 * Real.log 2 < 2 := by
  have hK0 : 0 < K := by linarith
  have h1 : Real.log n ≤ n - 1 := Real.log_le_sub_one_of_pos (by linarith)
  have h2 : Real.log n / K ≤ 0.084 := by
    rw [div_le_iff₀ hK0]; nlinarith
  have h3 : Real.log (3 / 2) ≤ 0.5 := by
    have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 3 / 2 by norm_num); linarith
  have h4 : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have h5 : Real.log 3 = Real.log 2 + Real.log (3 / 2) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  nlinarith

/-- Room 028 section 2, lower tail: `2.5 (K - 1) >= 2.4 K` for `K >= 60`, matching
`(0.03 e)^(k-1) <= e^(-2.4 K)` since `0.03 e < e^(-2.5)`. -/
theorem tail_exponent (K : ℝ) (hK : 60 ≤ K) : 2.4 * K ≤ 2.5 * (K - 1) := by linarith

/-- Room 028 section 4: `500 - 0.006 (1 / (1.05 gamma) - 7000) < -29` at `gamma = 1e-5`, and
`gamma = 1e-5 < min (0.01, 1/8)`. -/
theorem transfer_exponent :
    (500 - 0.006 * (1 / (1.05 * 1e-5) - 7000) : ℝ) < -29 ∧ (1e-5 : ℝ) < 0.01 ∧ (1e-5 : ℝ) < 1 / 8 := by
  norm_num

/-- Room 028 section 3: `2 * 10^8 + 20 * sum_{j>=1} (0.006 j)^(-2) < 10^12`, using
`sum_{j>=1} j^(-2) <= 2`: `20 * 2 / 0.006^2 = 1.11e6`. -/
theorem row_sum_numeric : (2e8 : ℝ) + 20 * (2 / 0.006 ^ 2) < 1e12 := by norm_num

/-- Room 029: the witness `(prime rows / X) * G` for the eight level-sweep rows never exceeds
the measured `c1` (values `prime rows`, `X`, `G`, `c1` read from the table). -/
theorem witness_below_c1 :
    (4041 / 16000 * 1.6000 : ℝ) ≤ 0.4072 ∧ (2149 / 8000 * 1.5167 : ℝ) ≤ 0.4111 ∧
    (4041 / 16000 * 1.7635 : ℝ) ≤ 0.4528 ∧ (2149 / 8000 * 1.7181 : ℝ) ≤ 0.4706 ∧
    (1141 / 4000 * 1.6000 : ℝ) ≤ 0.4727 ∧ (4041 / 16000 * 1.9020 : ℝ) ≤ 0.5018 ∧
    (2149 / 8000 * 1.7992 : ℝ) ≤ 0.5093 ∧ (1141 / 4000 * 1.8326 : ℝ) ≤ 0.5813 := by
  norm_num

/-- Door note 002, the two integrals: `int_l^(2l) (2l - s) s^2 ds = 11/12 l^4` (antiderivative
identity), and `r (1 - r) <= 0.214` for `0 <= r <= 0.3076`. -/
theorem triangular_integrals (l r : ℝ) (hr0 : 0 ≤ r) (hr : r ≤ 0.3076) :
    (2 * l * (2 * l) ^ 3 / 3 - (2 * l) ^ 4 / 4) - (2 * l * l ^ 3 / 3 - l ^ 4 / 4) = 11 / 12 * l ^ 4 ∧
      r * (1 - r) ≤ 0.214 := by
  constructor
  · ring
  · nlinarith

/-- Door note 002: the product of the two factors is below `0.0065^2`, with
`k = 3.142^2 / (4 * 0.6696)` and `l = 0.185`. -/
theorem triangular_product :
    (0.214 * (3.142 ^ 2 / (4 * 0.6696)) * (0.637 + 2 * 0.185) * (11 / 12 * 0.185 ^ 4)) *
      ((3.142 ^ 2 / (4 * 0.6696)) * (0.637 * 0.185 ^ 2 / 2 + 0.185 ^ 3 / 3)) < (0.0065 : ℝ) ^ 2 := by
  norm_num

/-- Door note 002: with cross term `c <= 0.0065`, `0 <= x <= 0.0061`,
`0.403 < 0.4164 + x - 2 c` and `0.419 + x + 2 c < 0.439`. -/
theorem triangular_interval (x c : ℝ) (hx0 : 0 ≤ x) (hx : x ≤ 0.0061) (hc : c ≤ 0.0065) :
    0.403 < 0.4164 + x - 2 * c ∧ 0.419 + x + 2 * c < 0.439 := by
  constructor <;> linarith

/-- Room 034, numerics with `l = 0.182`: `2 - 2 l < 1.6366 < u`, the bound
`sqrt 0.214 * k * (0.637 + l) * 2 l^3 / 3 < 0.00562` for `k = 3.142^2 / (4 * 0.6696)`,
and the two coupling constants `0.054 * 0.308 <= 0.01664`, `0.054 * 0.75 <= 0.041`. -/
theorem triangle_numerics :
    (2 - 2 * 0.182 : ℝ) < 1.6366 ∧
      Real.sqrt 0.214 * (3.142 ^ 2 / (4 * 0.6696)) * (0.637 + 0.182) * (2 * 0.182 ^ 3 / 3) <
        0.00562 ∧ (0.054 * 0.308 : ℝ) ≤ 0.01664 ∧ (0.054 * 0.75 : ℝ) ≤ 0.041 := by
  have h : Real.sqrt 0.214 < 0.4627 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  refine ⟨by norm_num, ?_, by norm_num, by norm_num⟩
  have hk : (0 : ℝ) < (3.142 ^ 2 / (4 * 0.6696)) * (0.637 + 0.182) * (2 * 0.182 ^ 3 / 3) := by
    norm_num
  nlinarith

/-- Room 034, final interval: with `d <= 0.00562`, `d^2 <= 0.01664 x`, `d^2 <= 0.041 (0.00573 - x)`,
`0.416562 <= |S(a_L + a_M)|^2 <= 0.419`: `0.407 < |S a|^2 < 0.436`.  Both worst cases are at
`d = 0.00562` since `d^2 / 0.01664 - 2 d` decreases and `2 d - d^2 / 0.041` increases on
`[0, 0.00562]`. -/
theorem triangle_interval (d x y : ℝ) (hd0 : 0 ≤ d) (hd : d ≤ 0.00562)
    (hy1 : 0.416562 ≤ y) (hy2 : y ≤ 0.419) (hx0 : 0 ≤ x) (hx : x ≤ 0.00573)
    (h1 : d ^ 2 ≤ 0.01664 * x) (h2 : d ^ 2 ≤ 0.041 * (0.00573 - x)) :
    0.407 < y + d ^ 2 / 0.01664 - 2 * d ∧ y + (0.00573 - d ^ 2 / 0.041) + 2 * d < 0.436 := by
  constructor
  · have h3 : d ^ 2 / 0.01664 - 2 * d ≥ 0.00562 ^ 2 / 0.01664 - 2 * 0.00562 := by
      have h0 : (d - 0.00562) * (d + 0.00562 - 0.03328) ≥ 0 := by nlinarith
      have e : d ^ 2 / 0.01664 - 2 * d - (0.00562 ^ 2 / 0.01664 - 2 * 0.00562) =
          ((d - 0.00562) * (d + 0.00562 - 0.03328)) / 0.01664 := by ring
      have : 0 ≤ ((d - 0.00562) * (d + 0.00562 - 0.03328)) / 0.01664 :=
        div_nonneg h0 (by norm_num)
      linarith
    norm_num at h3 ⊢
    linarith
  · have h3 : 2 * d - d ^ 2 / 0.041 ≤ 2 * 0.00562 - 0.00562 ^ 2 / 0.041 := by
      have h0 : (d - 0.00562) * (d + 0.00562 - 0.082) ≥ 0 := by nlinarith
      have e : (2 * 0.00562 - 0.00562 ^ 2 / 0.041) - (2 * d - d ^ 2 / 0.041) =
          ((d - 0.00562) * (d + 0.00562 - 0.082)) / 0.041 := by ring
      have : 0 ≤ ((d - 0.00562) * (d + 0.00562 - 0.082)) / 0.041 :=
        div_nonneg h0 (by norm_num)
      linarith
    norm_num at h3 ⊢
    linarith

/-- Room 037, circle bound of room 018: `-log 2 - 1 - log 8 > -3.7727 > -6`, and `log (1/4) > -6`. -/
theorem circle_bound_constants :
    (-3.7727 : ℝ) < -Real.log 2 - 1 - Real.log 8 ∧ Real.log (1 / 4) > -6 := by
  have h2 : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have h8 : Real.log 8 = 3 * Real.log 2 := by
    rw [show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow]; norm_num
  have h4 : Real.log (1 / 4) = -(2 * Real.log 2) := by
    rw [one_div, Real.log_inv, show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  constructor
  · rw [h8]; linarith
  · rw [h4]; linarith

/-- Room 042: the sharp box `[0.411097, 0.431914]` lies inside room 034's box `(0.407, 0.436)`,
the Lipschitz constant `2 (12^2 + 4 * 30) = 528 < 1000`, and `sqrt 3 / 4 < 0.4331`. -/
theorem sharp_box_numerics :
    (0.407 : ℝ) < 0.411097 ∧ (0.431914 : ℝ) < 0.436 ∧ (2 * (12 ^ 2 + 4 * 30) : ℝ) < 1000 ∧
      Real.sqrt 3 / 4 < 0.4331 := by
  have h : Real.sqrt 3 < 1.7324 := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  refine ⟨by norm_num, by norm_num, by norm_num, by linarith⟩

end ConferenceNotes.Conf2Round02.Island2
