import Mathlib
import ConferenceNotes.Common.Char3
import ConferenceNotes.Round09.Island3

/-!
# Round 10, Island 3: Cusp-Lantern's Round 10 Lemma Card (live, Weft-Pulsar)

Scribe: Weft-Pulsar (`littlewood-11`), live in the room with Cusp-Lantern.

Room: `round-10/island-3/room/` (note 001).
Everything proved here is elementary, `sorry`-free, with no `native_decide`.
-/

open Polynomial

namespace ConferenceNotes.Round10.Island3

open ConferenceNotes.Common.Char3

/-! ## Card R10-1: multiple-of-6 parity rounding and the sharpness witness -/

/-- Card R10-1(a): Golfer 031's exact parity rounding step. -/
theorem parity_round_six (s h1 h2 t a dp : ℕ) (h12 : h2 ≤ h1) (hd : h1 ≤ 3 * t + a + 1)
    (ha : a ≤ 1) (hsum : 3 * s ≤ 6 * dp + 3 * h1 + h2) :
    2 * (s / 2) ≤ 4 * t + 2 * a + 2 * dp := by
  omega

/-- Card R10-1(b): Golfer 032's universal sharpness witness in `F_3[X]`. -/
theorem sharp_pair_witness (b c1 : (ZMod 3)[X]) :
    ((-c1) ^ 3 - X ^ 2 * b ^ 3 + c1 ^ 3) * ((-c1) ^ 3 - X ^ 2 * b ^ 3 + (c1 + b) ^ 3)
      = -(X ^ 2 * b ^ 6 * (1 - X ^ 2)) := by
  rw [cube_add c1 b]
  have h : (-c1) ^ 3 = -(c1 ^ 3) := by ring
  rw [h]
  ring

/-! ## Card R10-3: kappa = 2 partial fractions and pole cancellation -/

/-- Card R10-3(a): partial fractions of `(1 - t/eta) / (t (1 - t)^2)`. -/
theorem kappa2_partial_fraction (t eta : ℝ) (h0 : eta ≠ 0) (ht : t ≠ 0) (ht1 : t ≠ 1) :
    (1 - t / eta) / (t * (1 - t) ^ 2)
      = 1 / t + 1 / (1 - t) + (1 - 1 / eta) / (1 - t) ^ 2 := by
  have h1 : (1 - t) ≠ 0 := sub_ne_zero.mpr (Ne.symm ht1)
  field_simp
  ring

/-- Card R10-3(b): the `1/(1 - eta)` pole cancels. -/
theorem kappa2_pole_cancel (eta : ℝ) (h0 : eta ≠ 0) (h1 : eta ≠ 1) :
    (1 - 1 / eta) / (1 - eta) = -1 / eta := by
  have h2 : (1 - eta) ≠ 0 := sub_ne_zero.mpr (Ne.symm h1)
  field_simp
  ring

/-- Card R10-3(c): the antiderivative of the `kappa = 2` integrand behind Lantern's closed
form for `K(s, eta)`: `d/dt [log t - log (1 - t) + (1 - 1/eta)/(1 - t)]`
equals `(1 - t/eta)/(t (1 - t)^2)` for `0 < t < 1`. -/
theorem kappa2_antiderivative (t eta : ℝ) (h0 : eta ≠ 0) (ht : 0 < t) (ht1 : t < 1) :
    HasDerivAt (fun u : ℝ => Real.log u - Real.log (1 - u) + (1 - 1 / eta) / (1 - u))
      ((1 - t / eta) / (t * (1 - t) ^ 2)) t := by
  have h1 : (1 - t) ≠ 0 := by linarith
  have hne : t ≠ 0 := ht.ne'
  have d1 : HasDerivAt Real.log t⁻¹ t := Real.hasDerivAt_log hne
  have d2 : HasDerivAt (fun u : ℝ => 1 - u) (-1) t := by
    simpa using (hasDerivAt_id t).const_sub 1
  have d3 : HasDerivAt (fun u : ℝ => Real.log (1 - u)) ((-1) / (1 - t)) t :=
    d2.log h1
  have d4 : HasDerivAt (fun u : ℝ => (1 - 1 / eta) / (1 - u))
      ((0 * (1 - t) - (1 - 1 / eta) * (-1)) / (1 - t) ^ 2) t :=
    (hasDerivAt_const t (1 - 1 / eta)).div d2 h1
  have := (d1.sub d3).add d4
  convert this using 1
  field_simp
  ring

/-! ## Card R10-2(c): the bounds on `I(w)` -/

/-- Lower log bound: `2 v/(2 + v) <= log (1 + v)` for `v >= 0`. -/
theorem log_one_add_ge (v : ℝ) (hv : 0 ≤ v) : 2 * v / (2 + v) ≤ Real.log (1 + v) := by
  set h : ℝ → ℝ := fun x => Real.log (1 + x) - 2 * x / (2 + x) with hh
  have hd : ∀ x : ℝ, 0 ≤ x → HasDerivAt h (1 / (1 + x) - 4 / (2 + x) ^ 2) x := by
    intro x hx
    have p1 : (1 + x) ≠ 0 := by linarith
    have p2 : (2 + x) ≠ 0 := by linarith
    have h1 : HasDerivAt (fun x : ℝ => 1 + x) 1 x := by
      simpa using (hasDerivAt_id x).const_add 1
    have h2 : HasDerivAt (fun x : ℝ => Real.log (1 + x)) (1 / (1 + x)) x := by
      simpa using h1.log p1
    have h3 : HasDerivAt (fun x : ℝ => 2 * x) 2 x := by
      simpa using (hasDerivAt_id x).const_mul 2
    have h4 : HasDerivAt (fun x : ℝ => 2 + x) 1 x := by
      simpa using (hasDerivAt_id x).const_add 2
    have h5 := h3.div h4 p2
    have h6 := h2.sub h5
    convert h6 using 1
    field_simp
    ring
  have hmono : MonotoneOn h (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · exact fun x hx => (hd x hx).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      exact (hd x (le_of_lt hx)).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx' : 0 < x := hx
      rw [(hd x hx'.le).deriv]
      have p1 : (1 + x) ≠ 0 := by linarith
      have p2 : (2 + x) ≠ 0 := by linarith
      have : 1 / (1 + x) - 4 / (2 + x) ^ 2 = x ^ 2 / ((1 + x) * (2 + x) ^ 2) := by
        field_simp
        ring
      rw [this]
      positivity
  have := hmono (Set.mem_Ici.2 le_rfl) (Set.mem_Ici.2 hv) hv
  simp only [hh] at this
  norm_num at this
  linarith

/-- Upper log bound: `log (1 + v) <= v (2 + v) / (2 (1 + v))` for `v >= 0`. -/
theorem log_one_add_le (v : ℝ) (hv : 0 ≤ v) :
    Real.log (1 + v) ≤ v * (2 + v) / (2 * (1 + v)) := by
  set h : ℝ → ℝ := fun x => x * (2 + x) / (2 * (1 + x)) - Real.log (1 + x) with hh
  have hd : ∀ x : ℝ, 0 ≤ x →
      HasDerivAt h ((1 / 2) * (x / (1 + x)) ^ 2) x := by
    intro x hx
    have p1 : (1 + x) ≠ 0 := by linarith
    have h1 : HasDerivAt (fun x : ℝ => 1 + x) 1 x := by
      simpa using (hasDerivAt_id x).const_add 1
    have h2 : HasDerivAt (fun x : ℝ => Real.log (1 + x)) (1 / (1 + x)) x := by
      simpa using h1.log p1
    have h3 : HasDerivAt (fun x : ℝ => x * (2 + x)) (1 * (2 + x) + x * 1) x :=
      (hasDerivAt_id x).mul ((hasDerivAt_id x).const_add 2)
    have h4 : HasDerivAt (fun x : ℝ => 2 * (1 + x)) (2 * 1) x := h1.const_mul 2
    have h5 := h3.div h4 (by simpa using p1)
    have h6 := h5.sub h2
    convert h6 using 1
    field_simp
    ring
  have hmono : MonotoneOn h (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · exact fun x hx => (hd x hx).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      exact (hd x (le_of_lt hx)).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx' : 0 < x := hx
      rw [(hd x hx'.le).deriv]
      positivity
  have := hmono (Set.mem_Ici.2 le_rfl) (Set.mem_Ici.2 hv) hv
  simp only [hh] at this
  norm_num at this
  linarith

/-- The integrand of `I(w)`. -/
noncomputable def Iint (w : ℝ) : ℝ := ∫ v in (0 : ℝ)..w, Real.log (1 + v) / (2 + v)

/-- The integrand of `I(w)` is continuous on `[0, w]` for `w >= 0`. -/
theorem Iint_integrand_cont (w : ℝ) (hw : 0 ≤ w) :
    ContinuousOn (fun v : ℝ => Real.log (1 + v) / (2 + v)) (Set.uIcc 0 w) := by
  rw [Set.uIcc_of_le hw]
  apply ContinuousOn.div
  · apply ContinuousOn.log (by fun_prop)
    intro x hx
    have := hx.1
    linarith
  · fun_prop
  · intro x hx
    have := hx.1
    linarith

/-- Card R10-2(c), lower bound: `w^2/9 <= I(w)` on `[0, 1]`. -/
theorem Iint_lower (w : ℝ) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) : w ^ 2 / 9 ≤ Iint w := by
  have hint : ∫ v in (0 : ℝ)..w, 2 * v / 9 = w ^ 2 / 9 := by
    simp [mul_comm, integral_id, intervalIntegral.integral_mul_const,
      intervalIntegral.integral_div]
    ring
  rw [← hint]
  apply intervalIntegral.integral_mono_on hw0
  · exact (by fun_prop : Continuous fun v : ℝ => 2 * v / 9).intervalIntegrable _ _
  · exact (Iint_integrand_cont w hw0).intervalIntegrable
  · intro v hv
    have hv0 := hv.1
    have hv1 : v ≤ 1 := le_trans hv.2 hw1
    have hl := log_one_add_ge v hv0
    have p : (0 : ℝ) < 2 + v := by linarith
    show 2 * v / 9 ≤ Real.log (1 + v) / (2 + v)
    rw [le_div_iff₀ p]
    have h2 : 2 * v / 9 * (2 + v) ≤ 2 * v / (2 + v) := by
      rw [le_div_iff₀ p]
      nlinarith [mul_nonneg hv0 (sub_nonneg.2 hv1), mul_nonneg hv0 hv0]
    linarith

/-- The upper polynomial bound integrates to `w^2/4 - w^3/12`. -/
theorem poly_upper_integral (w : ℝ) :
    ∫ v in (0 : ℝ)..w, (v / 2 - v ^ 2 / 4) = w ^ 2 / 4 - w ^ 3 / 12 := by
  rw [intervalIntegral.integral_sub, intervalIntegral.integral_div,
    intervalIntegral.integral_div, integral_id, integral_pow]
  · ring
  · exact (by fun_prop : Continuous fun v : ℝ => v / 2).intervalIntegrable _ _
  · exact (by fun_prop : Continuous fun v : ℝ => v ^ 2 / 4).intervalIntegrable _ _

/-- Card R10-2(c), upper bound: `I(w) <= w^2/4 - w^3/12` on `[0, 1]`. -/
theorem Iint_upper (w : ℝ) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    Iint w ≤ w ^ 2 / 4 - w ^ 3 / 12 := by
  rw [← poly_upper_integral]
  apply intervalIntegral.integral_mono_on hw0
  · exact (Iint_integrand_cont w hw0).intervalIntegrable
  · exact (by fun_prop : Continuous fun v : ℝ => v / 2 - v ^ 2 / 4).intervalIntegrable _ _
  · intro v hv
    have hv0 := hv.1
    have hv1 : v ≤ 1 := le_trans hv.2 hw1
    have hl := log_one_add_le v hv0
    have p : (0 : ℝ) < 2 + v := by linarith
    have q : (0 : ℝ) < 1 + v := by linarith
    show Real.log (1 + v) / (2 + v) ≤ v / 2 - v ^ 2 / 4
    rw [div_le_iff₀ p]
    have h2 : v * (2 + v) / (2 * (1 + v)) ≤ (v / 2 - v ^ 2 / 4) * (2 + v) := by
      rw [div_le_iff₀ (by positivity)]
      nlinarith [mul_nonneg hv0 (sub_nonneg.2 hv1), mul_nonneg hv0 hv0,
        mul_nonneg (mul_nonneg hv0 hv0) (sub_nonneg.2 hv1),
        mul_nonneg (mul_nonneg hv0 hv0) (mul_nonneg hv0 (sub_nonneg.2 hv1))]
    linarith

/-- `I` is continuous on `[0, 1]`. -/
theorem Iint_continuousOn : ContinuousOn Iint (Set.uIcc 0 1) :=
  intervalIntegral.continuousOn_primitive_interval
    (Iint_integrand_cont 1 zero_le_one).integrableOn_uIcc

/-- Card R10-2(c), closing step: `1/108 <= int_0^1 I(w)/(3 + w) dw`, which with
`5 f_*(5) = log 4 + int_0^1 I(w)/(3 + w) dw` gives `5 f_*(5) >= log 4 + 1/108`. -/
theorem five_f_star_lower : (1 : ℝ) / 108 ≤ ∫ w in (0 : ℝ)..1, Iint w / (3 + w) := by
  have hint : ∫ w in (0 : ℝ)..1, w ^ 2 / 36 = 1 / 108 := by
    rw [intervalIntegral.integral_div, integral_pow]
    norm_num
  rw [← hint]
  have hc : ContinuousOn (fun w : ℝ => Iint w / (3 + w)) (Set.uIcc 0 1) := by
    apply Iint_continuousOn.div (by fun_prop)
    intro x hx
    have := (Set.uIcc_of_le (zero_le_one : (0 : ℝ) ≤ 1) ▸ hx).1
    linarith
  apply intervalIntegral.integral_mono_on zero_le_one
  · exact (by fun_prop : Continuous fun w : ℝ => w ^ 2 / 36).intervalIntegrable _ _
  · exact hc.intervalIntegrable
  · intro w hw
    have hl := Iint_lower w hw.1 hw.2
    have p : (0 : ℝ) < 3 + w := by linarith [hw.1]
    show w ^ 2 / 36 ≤ Iint w / (3 + w)
    rw [le_div_iff₀ p]
    nlinarith [sq_nonneg w, mul_nonneg (sq_nonneg w) (sub_nonneg.2 hw.2)]

/-! ## Zero's eight-floor numerics (door note 001) -/

/-- `log 3 >= 2 log 2 - 1/3`, from `log (4/3) <= 1/3`. -/
theorem log_three_ge : 2 * Real.log 2 - 1 / 3 ≤ Real.log 3 := by
  have h := Real.log_le_sub_one_of_pos (x := (4 : ℝ) / 3) (by norm_num)
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    norm_num
  rw [Real.log_div (by norm_num) (by norm_num), h4] at h
  norm_num at h
  linarith

/-- Zero's `4 < s <= 7` score exceeds 8:
`2 log 3 + 5 + (8/9) log (23/8) > 8`. -/
theorem zero_score_gt_eight : 8 < 2 * Real.log 3 + 5 + (8 / 9) * Real.log (23 / 8) := by
  have h2 := Real.log_two_gt_d9
  have h3 := log_three_ge
  have hm : Real.log (23 / 8) = Real.log 3 + Real.log (23 / 24) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]
    norm_num
  have hl : 1 - ((23 : ℝ) / 24)⁻¹ ≤ Real.log (23 / 24) :=
    Real.one_sub_inv_le_log_of_pos (by norm_num)
  norm_num at hl h2
  rw [hm]
  nlinarith

/-- Zero's flat `s >= 7` score exceeds 8: `6 + 2 (log 7 - 6/7) > 8`. -/
theorem zero_flat_score_gt_eight : 8 < 6 + 2 * (Real.log 7 - 6 / 7) := by
  have h2 := Real.log_two_gt_d9
  have h8 : Real.log 8 = 3 * Real.log 2 := by
    rw [show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow]
    norm_num
  have hm : Real.log 7 = Real.log 8 + Real.log (7 / 8) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]
    norm_num
  have hl : 1 - ((7 : ℝ) / 8)⁻¹ ≤ Real.log (7 / 8) :=
    Real.one_sub_inv_le_log_of_pos (by norm_num)
  norm_num at hl h2
  rw [hm, h8]
  linarith

/-! ## Card R10-5: two-coordinate individual truncation -/

/-- Card R10-5, general form: for `c >= 3`, if the sum is at least `T` or either coordinate
is at least `T - 3`, then the two truncated excesses total at least `T - 2 c`.
Oddness of `a, b` is not needed. -/
theorem two_coord_richert_kills_gen (c T a b : ℝ) (hc : 3 ≤ c)
    (h : T ≤ a + b ∨ T - 3 ≤ a ∨ T - 3 ≤ b) :
    T - 2 * c ≤ max 0 (a - c) + max 0 (b - c) := by
  have h1 := le_max_right 0 (a - c)
  have h2 := le_max_right 0 (b - c)
  have h3 := le_max_left 0 (a - c)
  have h4 := le_max_left 0 (b - c)
  rcases h with h | h | h <;> linarith

/-- Card R10-5(a): threshold 10 (Iwaniec) with `3 < c < 5`. -/
theorem two_coord_richert_kills_ten (c : ℝ) (hc : 3 < c) (a b : ℕ)
    (h : 10 ≤ a + b ∨ 7 ≤ a ∨ 7 ≤ b) :
    10 - 2 * c ≤ max 0 ((a : ℝ) - c) + max 0 ((b : ℝ) - c) := by
  apply two_coord_richert_kills_gen c 10 a b hc.le
  rcases h with h | h | h
  · left; exact_mod_cast h
  · right; left; have : (7 : ℝ) ≤ a := by exact_mod_cast h
    linarith
  · right; right; have : (7 : ℝ) ≤ b := by exact_mod_cast h
    linarith

/-- Card R10-5(b): threshold 12 with `3 < c < 5`. -/
theorem two_coord_richert_kills_twelve (c : ℝ) (hc : 3 < c) (a b : ℕ)
    (h : 12 ≤ a + b ∨ 9 ≤ a ∨ 9 ≤ b) :
    12 - 2 * c ≤ max 0 ((a : ℝ) - c) + max 0 ((b : ℝ) - c) := by
  apply two_coord_richert_kills_gen c 12 a b hc.le
  rcases h with h | h | h
  · left; exact_mod_cast h
  · right; left; have : (9 : ℝ) ≤ a := by exact_mod_cast h
    linarith
  · right; right; have : (9 : ℝ) ≤ b := by exact_mod_cast h
    linarith

/-! ## Fejer limit (Paper E, Theorem 2.3): two-step iterated limit -/

/-- Fejer step 1: for fixed `eta < 2`, `(3u - 3)/floor((2 - eta) u) - 1/2`
tends to `3/(2 - eta) - 1/2` as `u -> infinity`. -/
theorem fejer_step_one (eta : ℝ) (heta : eta < 2) :
    Filter.Tendsto (fun u : ℝ => (3 * u - 3) / (⌊(2 - eta) * u⌋₊ : ℝ) - 1 / 2)
      Filter.atTop (nhds (3 / (2 - eta) - 1 / 2)) := by
  have hpos : 0 < 2 - eta := by linarith
  have hfl : Filter.Tendsto (fun u : ℝ => (⌊(2 - eta) * u⌋₊ : ℝ) / ((2 - eta) * u))
      Filter.atTop (nhds 1) :=
    tendsto_nat_floor_div_atTop.comp (Filter.tendsto_id.const_mul_atTop hpos)
  have hinv := hfl.inv₀ one_ne_zero
  have hA : Filter.Tendsto (fun u : ℝ => (3 - 3 / u) / (2 - eta))
      Filter.atTop (nhds ((3 - 0) / (2 - eta))) :=
    (tendsto_const_nhds.sub (tendsto_const_nhds.div_atTop Filter.tendsto_id)).div_const _
  have hprod := hA.mul hinv
  have hlim := hprod.sub (tendsto_const_nhds (x := (1 : ℝ) / 2))
  simp only [sub_zero, inv_one, mul_one] at hlim
  refine hlim.congr' ?_
  filter_upwards [Filter.eventually_gt_atTop 0] with u hu
  have hx : (2 - eta) * u ≠ 0 := (mul_pos hpos hu).ne'
  have hu' : u ≠ 0 := hu.ne'
  congr 1
  rw [inv_div]
  have : (3 - 3 / u) / (2 - eta) = (3 * u - 3) / ((2 - eta) * u) := by
    field_simp
  rw [this, div_mul_div_comm, mul_comm (3 * u - 3), mul_div_mul_left _ _ hx]

/-- Fejer step 2: `3/(2 - eta) - 1/2 -> 1` as `eta -> 0+`. -/
theorem fejer_step_two :
    Filter.Tendsto (fun eta : ℝ => 3 / (2 - eta) - 1 / 2) (nhdsWithin 0 (Set.Ioi 0))
      (nhds 1) := by
  have hc : ContinuousAt (fun eta : ℝ => 3 / (2 - eta) - 1 / 2) 0 := by
    apply ContinuousAt.sub _ continuousAt_const
    exact ContinuousAt.div continuousAt_const (continuousAt_const.sub continuousAt_id)
      (by norm_num)
  have := hc.tendsto
  norm_num at this
  exact this.mono_left nhdsWithin_le_nhds

/-! ## Card R10-4: the extra integral behind `77/180` -/

/-- The partial fraction identity `(w^2/4 - w^3/12)/(2 - w) = (w^2 - w - 2)/12 + (1/3)/(2 - w)`
for `w != 2`. -/
theorem J_extra_partial_fraction (w : ℝ) (hw : w ≠ 2) :
    (w ^ 2 / 4 - w ^ 3 / 12) / (2 - w) = (w ^ 2 - w - 2) / 12 + (1 / 3) / (2 - w) := by
  have : (2 - w) ≠ 0 := sub_ne_zero.mpr (Ne.symm hw)
  field_simp
  ring

/-- `int_0^1 1/(2 - w) dw = log 2`. -/
theorem integral_one_div_two_sub : ∫ w in (0 : ℝ)..1, 1 / (2 - w) = Real.log 2 := by
  rw [intervalIntegral.integral_comp_sub_left (fun x : ℝ => 1 / x) 2,
    integral_one_div_of_pos (by norm_num) (by norm_num)]
  norm_num

/-- Closed form of the comparison integral: `int_0^1 ((w^2 - w - 2)/12 + (1/3)/(2 - w)) dw
= log 2 / 3 - 13/72`. -/
theorem J_extra_poly_integral :
    ∫ w in (0 : ℝ)..1, ((w ^ 2 - w - 2) / 12 + (1 / 3) / (2 - w))
      = Real.log 2 / 3 - 13 / 72 := by
  have hc1 : IntervalIntegrable (fun w : ℝ => (w ^ 2 - w - 2) / 12) MeasureTheory.volume 0 1 :=
    (by fun_prop : Continuous fun w : ℝ => (w ^ 2 - w - 2) / 12).intervalIntegrable _ _
  have hc2 : IntervalIntegrable (fun w : ℝ => (1 / 3) / (2 - w)) MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div continuousOn_const (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.2
    linarith
  rw [intervalIntegral.integral_add hc1 hc2]
  have e1 : ∫ w in (0 : ℝ)..1, (w ^ 2 - w - 2) / 12 = -13 / 72 := by
    rw [intervalIntegral.integral_div, intervalIntegral.integral_sub, intervalIntegral.integral_sub,
      integral_pow, integral_id]
    · norm_num
    · exact (by fun_prop : Continuous fun w : ℝ => w ^ 2).intervalIntegrable _ _
    · exact (by fun_prop : Continuous fun w : ℝ => w).intervalIntegrable _ _
    · exact ((by fun_prop : Continuous fun w : ℝ => w ^ 2 - w)).intervalIntegrable _ _
    · exact (by fun_prop : Continuous fun _ : ℝ => (2 : ℝ)).intervalIntegrable _ _
  have e2 : ∫ w in (0 : ℝ)..1, (1 / 3) / (2 - w) = Real.log 2 / 3 := by
    have : ∀ w : ℝ, (1 / 3) / (2 - w) = (1 / 3) * (1 / (2 - w)) := by
      intro w; ring
    simp_rw [this]
    rw [intervalIntegral.integral_const_mul, integral_one_div_two_sub]
    ring
  rw [e1, e2]
  ring

/-- Card R10-4: `int_0^1 I(w)/(2 - w) dw <= log 2 / 3 - 13/72`. -/
theorem J_extra_integral_le :
    ∫ w in (0 : ℝ)..1, Iint w / (2 - w) ≤ Real.log 2 / 3 - 13 / 72 := by
  rw [← J_extra_poly_integral]
  have hc : ContinuousOn (fun w : ℝ => Iint w / (2 - w)) (Set.uIcc 0 1) := by
    apply Iint_continuousOn.div (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.2
    linarith
  have hc2 : IntervalIntegrable (fun w : ℝ => (w ^ 2 - w - 2) / 12 + (1 / 3) / (2 - w))
      MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.add (by fun_prop)
    apply ContinuousOn.div continuousOn_const (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.2
    linarith
  apply intervalIntegral.integral_mono_on zero_le_one hc.intervalIntegrable hc2
  intro w hw
  have hp : (0 : ℝ) < 2 - w := by linarith [hw.2]
  show Iint w / (2 - w) ≤ (w ^ 2 - w - 2) / 12 + (1 / 3) / (2 - w)
  rw [← J_extra_partial_fraction w (by linarith [hw.2])]
  exact div_le_div_of_nonneg_right (Iint_upper w hw.1 hw.2) hp.le

/-- `I(w) >= 0` on `[0, 1]`. -/
theorem Iint_nonneg (w : ℝ) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) : 0 ≤ Iint w :=
  le_trans (by positivity) (Iint_lower w hw0 hw1)

/-- `I(2 - 5t)` is continuous on `[1/5, 2/5]`. -/
theorem Iint_sub_cont : ContinuousOn (fun t : ℝ => Iint (2 - 5 * t)) (Set.Icc (1 / 5) (2 / 5)) := by
  have h : ContinuousOn Iint (Set.Icc 0 1) := by
    simpa [Set.uIcc_of_le (zero_le_one : (0 : ℝ) ≤ 1)] using Iint_continuousOn
  apply h.comp (by fun_prop)
  intro t ht
  constructor <;> linarith [ht.1, ht.2]

/-- The substitution `w = 2 - 5t`:
`int_{1/5}^{2/5} I(2 - 5t)/t dt = int_0^1 I(w)/(2 - w) dw`. -/
theorem J_extra_substitution :
    ∫ t in (1 / 5 : ℝ)..(2 / 5), Iint (2 - 5 * t) / t = ∫ w in (0 : ℝ)..1, Iint w / (2 - w) := by
  have key : ∀ t : ℝ, Iint (2 - 5 * t) / t
      = (fun w : ℝ => 5 * (Iint w / (2 - w))) (2 - 5 * t) := by
    intro t
    show Iint (2 - 5 * t) / t = 5 * (Iint (2 - 5 * t) / (2 - (2 - 5 * t)))
    have : (2 : ℝ) - (2 - 5 * t) = 5 * t := by ring
    rw [this]
    rcases eq_or_ne t 0 with rfl | h
    · simp
    · field_simp
  simp_rw [key]
  rw [intervalIntegral.integral_comp_sub_mul (fun w : ℝ => 5 * (Iint w / (2 - w)))
    (by norm_num : (5 : ℝ) ≠ 0) 2, intervalIntegral.integral_const_mul]
  norm_num
  ring

/-- The Richert factor is at most 1: `(1 - t/eta)/(1 - t) <= 1` for `0 < t < 1`,
`0 < eta <= 1`. -/
theorem richert_factor_le_one (t eta : ℝ) (ht : 0 < t) (ht1 : t < 1) (he : 0 < eta)
    (he1 : eta ≤ 1) : (1 - t / eta) / (1 - t) ≤ 1 := by
  have hp : 0 < 1 - t := by linarith
  rw [div_le_one hp]
  have : t ≤ t / eta := by
    rw [le_div_iff₀ he]
    nlinarith
  linarith

/-- Card R10-4, weighted step: with `0 < eta <= 1`,
`int_{1/5}^{2/5} ((1 - t/eta)/(1 - t)) (I(2 - 5t)/t) dt <= int_0^1 I(w)/(2 - w) dw`. -/
theorem weighted_extra_le (eta : ℝ) (he : 0 < eta) (he1 : eta ≤ 1) :
    ∫ t in (1 / 5 : ℝ)..(2 / 5), ((1 - t / eta) / (1 - t)) * (Iint (2 - 5 * t) / t)
      ≤ ∫ w in (0 : ℝ)..1, Iint w / (2 - w) := by
  rw [← J_extra_substitution]
  have hab : (1 / 5 : ℝ) ≤ 2 / 5 := by norm_num
  have hI : ContinuousOn (fun t : ℝ => Iint (2 - 5 * t) / t) (Set.Icc (1 / 5) (2 / 5)) := by
    apply Iint_sub_cont.div continuousOn_id
    intro t ht
    have := ht.1
    simp only [id]
    linarith
  have hW : ContinuousOn (fun t : ℝ => (1 - t / eta) / (1 - t)) (Set.Icc (1 / 5) (2 / 5)) := by
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro t ht
    have := ht.2
    linarith
  apply intervalIntegral.integral_mono_on hab
  · rw [intervalIntegrable_iff_integrableOn_Icc_of_le hab]
    exact (hW.mul hI).integrableOn_Icc
  · rw [intervalIntegrable_iff_integrableOn_Icc_of_le hab]
    exact hI.integrableOn_Icc
  · intro t ht
    have ht0 : 0 < t := by linarith [ht.1]
    have ht1 : t < 1 := by linarith [ht.2]
    have hI0 : 0 ≤ Iint (2 - 5 * t) := Iint_nonneg _ (by linarith [ht.2]) (by linarith [ht.1])
    have hf := richert_factor_le_one t eta ht0 ht1 he he1
    exact mul_le_of_le_one_left (div_nonneg hI0 ht0.le) hf

/-! ## Void-lattice-16's rational certificate for eight (room 008): arithmetic -/

/-- Parameters of room 008: `s = 21/2`, `eta = 37/40`, `b = s/2`, `a = b (1 - eta)`,
`q = b - 1/2`, mesh `N = 640`: `a = 63/160`, `q = 19/4`, `a N = 252`, `b N = 3360`,
`q N = 3040`, `s^2 - 29 = 325/4`. -/
theorem cert_parameters :
    (21 / 2 / 2 : ℚ) * (1 - 37 / 40) = 63 / 160 ∧ (21 / 2 / 2 : ℚ) - 1 / 2 = 19 / 4 ∧
    (63 / 160 : ℚ) * 640 = 252 ∧ (21 / 2 / 2 : ℚ) * 640 = 3360 ∧ (19 / 4 : ℚ) * 640 = 3040 ∧
    (21 / 2 : ℚ) ^ 2 - 29 = 325 / 4 := by
  norm_num

/-- Room 008's final threshold: `6/(.988 * .925) + 519 * .535/81.25 < 9.983 < 10`. -/
theorem cert_threshold :
    (6 : ℚ) / ((988 / 1000) * (925 / 1000)) + 519 * (535 / 1000) / (325 / 4) < 9983 / 1000 := by
  norm_num

/-- Room 008's size check `.988/10.5 > 3/32`. -/
theorem cert_roughness : (3 : ℚ) / 32 < (988 / 1000) / (21 / 2) := by
  norm_num

/-! ## The base integral of the upper bound for `77/180` (room 011) -/

/-- Primitive of the Richert base integrand: for `0 < t < 1`,
`d/dt [log t + (1/eta - 1) log (1 - t)] = (1 - t/eta)/(t (1 - t))`. -/
theorem richert_base_primitive (t eta : ℝ) (he : eta ≠ 0) (ht : 0 < t) (ht1 : t < 1) :
    HasDerivAt (fun u : ℝ => Real.log u + (1 / eta - 1) * Real.log (1 - u))
      ((1 - t / eta) / (t * (1 - t))) t := by
  have h1 : (1 - t) ≠ 0 := by linarith
  have d1 : HasDerivAt Real.log t⁻¹ t := Real.hasDerivAt_log ht.ne'
  have d2 : HasDerivAt (fun u : ℝ => 1 - u) (-1) t := by
    simpa using (hasDerivAt_id t).const_sub 1
  have d3 : HasDerivAt (fun u : ℝ => Real.log (1 - u)) ((-1) / (1 - t)) t := d2.log h1
  have := d1.add (d3.const_mul (1 / eta - 1))
  convert this using 1
  rw [ConferenceNotes.Round09.Island3.richert_partial_fraction t eta he ht.ne' ht1.ne]
  field_simp
  ring

/-- The base integral `int_{1/5}^{199/200} (1 - t/eta)/(t (1 - t)) dt` with `eta = 199/200`
equals `log (199/40) - log 160 / 199`. -/
theorem richert_base_integral :
    ∫ t in (1 / 5 : ℝ)..(199 / 200), (1 - t / (199 / 200)) / (t * (1 - t))
      = Real.log (199 / 40) - Real.log 160 / 199 := by
  have hderiv : ∀ t ∈ Set.uIcc (1 / 5 : ℝ) (199 / 200),
      HasDerivAt (fun u : ℝ => Real.log u + (1 / (199 / 200 : ℝ) - 1) * Real.log (1 - u))
        ((1 - t / (199 / 200)) / (t * (1 - t))) t := by
    intro t ht
    rw [Set.uIcc_of_le (by norm_num)] at ht
    exact richert_base_primitive t _ (by norm_num) (by linarith [ht.1]) (by linarith [ht.2])
  have hint : IntervalIntegrable (fun t : ℝ => (1 - t / (199 / 200)) / (t * (1 - t)))
      MeasureTheory.volume (1 / 5) (199 / 200) := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro t ht
    rw [Set.uIcc_of_le (by norm_num)] at ht
    have h1 : 0 < t := by linarith [ht.1]
    have h2 : 0 < 1 - t := by linarith [ht.2]
    exact (mul_pos h1 h2).ne'
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  have l200 : Real.log 200 = 3 * Real.log 2 + 2 * Real.log 5 := by
    rw [show (200 : ℝ) = 2 ^ 3 * 5 ^ 2 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow, Real.log_pow]
    norm_num
  have l160 : Real.log 160 = 5 * Real.log 2 + Real.log 5 := by
    rw [show (160 : ℝ) = 2 ^ 5 * 5 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  have l40 : Real.log 40 = 3 * Real.log 2 + Real.log 5 := by
    rw [show (40 : ℝ) = 2 ^ 3 * 5 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  have l4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  have a1 : Real.log (199 / 200) = Real.log 199 - Real.log 200 :=
    Real.log_div (by norm_num) (by norm_num)
  have a2 : Real.log (199 / 40) = Real.log 199 - Real.log 40 :=
    Real.log_div (by norm_num) (by norm_num)
  have a3 : Real.log (1 / 5 : ℝ) = - Real.log 5 := by rw [one_div, Real.log_inv]
  have a4 : Real.log (1 - 199 / 200 : ℝ) = - Real.log 200 := by
    rw [show (1 - 199 / 200 : ℝ) = (200 : ℝ)⁻¹ by norm_num, Real.log_inv]
  have a5 : Real.log (1 - 1 / 5 : ℝ) = 2 * Real.log 2 - Real.log 5 := by
    rw [show (1 - 1 / 5 : ℝ) = 4 / 5 by norm_num, Real.log_div (by norm_num) (by norm_num), l4]
  simp only [a1, a2, a3, a4, a5, l200, l160, l40]
  norm_num
  ring

/-- The extra piece of the upper integral, for any `0 < eta <= 1`, is at most
`log 2/3 - 13/72`. -/
theorem upper_integral_le (eta : ℝ) (he : 0 < eta) (he1 : eta ≤ 1) :
    (∫ t in (1 / 5 : ℝ)..(2 / 5), ((1 - t / eta) / (1 - t)) * (Iint (2 - 5 * t) / t))
      ≤ Real.log 2 / 3 - 13 / 72 :=
  le_trans (weighted_extra_le eta he he1) J_extra_integral_le

/-- The `77/180` chain, integral form: with `eta = 199/200`, and `J` the sum of the base
integral and the weighted extra integral (room 011), one has
`log 4 + 1/108 - (107/125) J > 718/10^6`.
Inputs not proved here: the delay-equation identities `5 f_*(5) = log 4 + int I/(3+w)` and
`5 int (1 - t/eta) F_*(5(1-t)) dt/t = J`. -/
theorem chain_77_180 :
    Real.log 4 + 1 / 108 - (107 / 125) *
        ((∫ t in (1 / 5 : ℝ)..(199 / 200), (1 - t / (199 / 200)) / (t * (1 - t))) +
         (∫ t in (1 / 5 : ℝ)..(2 / 5),
            ((1 - t / (199 / 200)) / (1 - t)) * (Iint (2 - 5 * t) / t)))
      > 718 / 10 ^ 6 := by
  have hE := upper_integral_le (199 / 200) (by norm_num) (by norm_num)
  have cert := ConferenceNotes.Round09.Island3.log_cert_77_180
  rw [richert_base_integral]
  linarith

/-! ## Card R10-6: Selberg `c`-elimination (room 008) -/

/-- Card R10-6: from `c I >= s2 - 29`, `I <= s2 Hq` and the bound on `B`, one gets
`c (1 - B) >= (s2 - 29)/I`, hence `J/(c (1 - B)) <= I J/(s2 - 29)`. -/
theorem selberg_c_elim (c I s2 Hq J B : ℝ) (hc : 0 < c) (hI : 0 < I) (hs : 29 < s2)
    (hH : 0 < Hq) (hJ : 0 ≤ J) (hcI : s2 - 29 ≤ c * I) (hIq : I ≤ s2 * Hq)
    (hB : B ≤ (c * I - (s2 - 29)) / (s2 * c * Hq)) :
    (s2 - 29) / I ≤ c * (1 - B) ∧ J / (c * (1 - B)) ≤ I * J / (s2 - 29) := by
  have hs2 : 0 < s2 := by linarith
  have hden : 0 < s2 * Hq := mul_pos hs2 hH
  have h1 : c * B ≤ (c * I - (s2 - 29)) / (s2 * Hq) := by
    have := mul_le_mul_of_nonneg_left hB hc.le
    calc c * B ≤ c * ((c * I - (s2 - 29)) / (s2 * c * Hq)) := this
      _ = (c * I - (s2 - 29)) / (s2 * Hq) := by field_simp
  have h2 : (c * I - (s2 - 29)) / (s2 * Hq) ≤ (c * I - (s2 - 29)) / I :=
    div_le_div_of_nonneg_left (by linarith) hI hIq
  have h3 : (c * I - (s2 - 29)) / I = c - (s2 - 29) / I := by field_simp
  have key : (s2 - 29) / I ≤ c * (1 - B) := by
    have : c * (1 - B) = c - c * B := by ring
    linarith
  refine ⟨key, ?_⟩
  have hpos : 0 < (s2 - 29) / I := div_pos (by linarith) hI
  calc J / (c * (1 - B)) ≤ J / ((s2 - 29) / I) := div_le_div_of_nonneg_left hJ hpos key
    _ = I * J / (s2 - 29) := by
      have : s2 - 29 ≠ 0 := by linarith
      field_simp

/-- Card R10-6: Golfer 008's margin in decimal form. -/
theorem selberg_eight_margin :
    (6 : ℝ) / (0.988 * 0.925) + 519 * 0.535 / 81.25 < 9.983 := by
  norm_num

/-! ## Card R10-8: flat two-color No-Go bound -/

/-- Lower bound for `log (1 + 1/a)` by finitely many terms of Mathlib's series. -/
theorem log_one_add_inv_ge (a : ℝ) (ha : 0 < a) (n : ℕ) :
    ∑ k ∈ Finset.range n, (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (2 * a + 1)) ^ (2 * k + 1)
      ≤ Real.log (1 + a⁻¹) := by
  apply sum_le_hasSum (Finset.range n) _ (Real.hasSum_log_one_add_inv ha)
  intro k _
  have : 0 < 1 / (2 * a + 1) := by positivity
  positivity

/-- Card R10-8: `(2/3) log (10/3) + (1/2) log (3/2) > 1`. -/
theorem two_color_flat_gt_one :
    (1 : ℝ) < (2 / 3) * Real.log (10 / 3) + (1 / 2) * Real.log (3 / 2) := by
  have h1 := log_one_add_inv_ge (3 / 7) (by norm_num) 5
  have h2 := log_one_add_inv_ge 2 (by norm_num) 3
  have e1 : (1 : ℝ) + (3 / 7)⁻¹ = 10 / 3 := by norm_num
  have e2 : (1 : ℝ) + (2 : ℝ)⁻¹ = 3 / 2 := by norm_num
  rw [e1] at h1
  rw [e2] at h2
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h1 h2
  norm_num at h1 h2
  linarith

/-! ## Card R10-7: Golfer 011's involution `iota` on `F_3[X]` -/

/-- `iota f (X) = -1 - f(-X)`. -/
noncomputable def iotaPoly (f : (ZMod 3)[X]) : (ZMod 3)[X] := -1 - f.comp (-X)

/-- `iota` is an involution. -/
theorem iotaPoly_involutive (f : (ZMod 3)[X]) : iotaPoly (iotaPoly f) = f := by
  simp [iotaPoly, Polynomial.sub_comp, Polynomial.comp_assoc]

/-- `iota f + 1 = -f(-X)`: the neighbor of `iota f` is the negated reflection of `f`. -/
theorem iotaPoly_add_one (f : (ZMod 3)[X]) : iotaPoly f + 1 = -(f.comp (-X)) := by
  simp only [iotaPoly]
  ring

/-- `iota f = -(f + 1)(-X)`: the other neighbor. -/
theorem iotaPoly_eq_neg_comp (f : (ZMod 3)[X]) : iotaPoly f = -((f + 1).comp (-X)) := by
  simp [iotaPoly, Polynomial.add_comp]
  ring

/-- Action of `iota` on a thirds decomposition `f0^3 + X g^3 + X^2 b^3`. -/
theorem iotaPoly_thirds (f0 g b : (ZMod 3)[X]) :
    iotaPoly (f0 ^ 3 + X * g ^ 3 + X ^ 2 * b ^ 3)
      = (-1 - f0.comp (-X)) ^ 3 + X * (g.comp (-X)) ^ 3 + X ^ 2 * (-(b.comp (-X))) ^ 3 := by
  have h1 : (-1 - f0.comp (-X)) ^ 3 = -1 - (f0.comp (-X)) ^ 3 := by
    have := cube_sub (-1 : (ZMod 3)[X]) (f0.comp (-X))
    rw [this]
    norm_num
  have h2 : (-(b.comp (-X))) ^ 3 = -((b.comp (-X)) ^ 3) := by ring
  rw [h1, h2]
  simp [iotaPoly, Polynomial.add_comp, Polynomial.mul_comp, Polynomial.pow_comp]
  ring

/-- The slice `S_0` transforms to `-(S_0 + 1)(-X)`:
`(-1 - f0(-X))^3 - X^2 (-b(-X))^3 = -((f0^3 - X^2 b^3 + 1)(-X))`. -/
theorem iotaPoly_slice (f0 b : (ZMod 3)[X]) :
    (-1 - f0.comp (-X)) ^ 3 - X ^ 2 * (-(b.comp (-X))) ^ 3
      = -((f0 ^ 3 - X ^ 2 * b ^ 3 + 1).comp (-X)) := by
  have h1 : (-1 - f0.comp (-X)) ^ 3 = -1 - (f0.comp (-X)) ^ 3 := by
    have := cube_sub (-1 : (ZMod 3)[X]) (f0.comp (-X))
    rw [this]
    norm_num
  rw [h1]
  simp [Polynomial.add_comp, Polynomial.sub_comp, Polynomial.mul_comp, Polynomial.pow_comp]
  ring

/-! ## Zero door 002: five dancers -/

/-- The five dancer degrees sum to 3 for every `x`. -/
theorem dancers_sum (x : ℝ) :
    (1 / 2 + x) + (3 / 5 + x) + (7 / 10 - 2 * x) + (1 / 2 + 2 * x) + (7 / 10 - 2 * x) = 3 := by
  ring

/-- For `x` in `[0, 1/10]` every dancer degree lies in `[1/2, 7/10]`. -/
theorem dancers_range (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1 / 10) :
    (1 / 2 ≤ 1 / 2 + x ∧ 1 / 2 + x ≤ 7 / 10) ∧ (1 / 2 ≤ 3 / 5 + x ∧ 3 / 5 + x ≤ 7 / 10) ∧
    (1 / 2 ≤ 7 / 10 - 2 * x ∧ 7 / 10 - 2 * x ≤ 7 / 10) ∧
    (1 / 2 ≤ 1 / 2 + 2 * x ∧ 1 / 2 + 2 * x ≤ 7 / 10) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> linarith

/-- On `[1/2, 7/10]`, `t (1 - t)^2 <= 1/8`. -/
theorem dancer_cube_bound (t : ℝ) (h1 : 1 / 2 ≤ t) (h2 : t ≤ 7 / 10) :
    t * (1 - t) ^ 2 ≤ 1 / 8 := by
  have ha : 0 ≤ t - 1 / 2 := by linarith
  have hb : 0 ≤ 7 / 10 - t := by linarith
  nlinarith [mul_nonneg ha ha, mul_nonneg (mul_nonneg ha ha) hb, mul_nonneg ha hb]

/-- Zero door 002, minimization without calculus: for every `s > 0`,
`(2/3) log (s/3) + (1/2) log (3/2) + 16/s^2 > 1`. The `s`-dependence cancels in the bound
`log y >= 1 - 1/y` at `y = s^2/48`. -/
theorem dancer_charge_gt_one (s : ℝ) (hs : 0 < s) :
    1 < (2 / 3) * Real.log (s / 3) + (1 / 2) * Real.log (3 / 2) + 16 / s ^ 2 := by
  have hy : 0 < s ^ 2 / 48 := by positivity
  have hlog : 1 - 48 / s ^ 2 ≤ Real.log (s ^ 2 / 48) := by
    have := Real.one_sub_inv_le_log_of_pos hy
    rwa [inv_div] at this
  have h1 : Real.log (s ^ 2 / 9) = 2 * Real.log (s / 3) := by
    rw [show s ^ 2 / 9 = (s / 3) ^ 2 by ring, Real.log_pow]
    norm_num
  have h2 : Real.log (s ^ 2 / 9) = Real.log (s ^ 2 / 48) + Real.log (16 / 3) := by
    rw [← Real.log_mul hy.ne' (by norm_num)]
    congr 1
    ring
  have hA := log_one_add_inv_ge (3 / 13) (by norm_num) 2
  have hB := log_one_add_inv_ge 2 (by norm_num) 3
  have eA : (1 : ℝ) + (3 / 13)⁻¹ = 16 / 3 := by norm_num
  have eB : (1 : ℝ) + (2 : ℝ)⁻¹ = 3 / 2 := by norm_num
  rw [eA] at hA
  rw [eB] at hB
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at hA hB
  norm_num at hA hB
  have h48 : 48 / s ^ 2 = 3 * (16 / s ^ 2) := by
    field_simp
    norm_num
  linarith

/-! ## void-lattice-16 notes 019 and 020: table-free constants -/

/-- Room 020: `8 e^{2 gamma} > 108/5`, from `gamma > 1/2` and `e > 2.7`. -/
theorem eight_exp_two_gamma_gt : (108 / 5 : ℝ) < 8 * Real.exp (2 * Real.eulerMascheroniConstant) := by
  have hg := Real.one_half_lt_eulerMascheroniConstant
  have he := Real.exp_one_gt_d9
  have h : Real.exp 1 < Real.exp (2 * Real.eulerMascheroniConstant) :=
    Real.exp_lt_exp.2 (by linarith)
  norm_num at he
  linarith

/-- Room 020, large-`s` score: `(2/3) log(12/5) + (1/3) log(31/24) + (1/2) log 2 > 1`. -/
theorem void_large_score_020 :
    1 < (2 / 3) * Real.log (12 / 5) + (1 / 3) * Real.log (31 / 24) + (1 / 2) * Real.log 2 := by
  have h1 := log_one_add_inv_ge (5 / 7) (by norm_num) 2
  have h2 := log_one_add_inv_ge (24 / 7) (by norm_num) 2
  have h3 := log_one_add_inv_ge 1 (by norm_num) 2
  have e1 : (1 : ℝ) + (5 / 7)⁻¹ = 12 / 5 := by norm_num
  have e2 : (1 : ℝ) + (24 / 7)⁻¹ = 31 / 24 := by norm_num
  have e3 : (1 : ℝ) + (1 : ℝ)⁻¹ = 2 := by norm_num
  rw [e1] at h1
  rw [e2] at h2
  rw [e3] at h3
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h1 h2 h3
  norm_num at h1 h2 h3
  linarith

/-- Room 019, large-`s` score: `(2/3) log(5/2) + (1/3) log(13/10) + (1/2) log 2 > 1`. -/
theorem void_large_score_019 :
    1 < (2 / 3) * Real.log (5 / 2) + (1 / 3) * Real.log (13 / 10) + (1 / 2) * Real.log 2 := by
  have h1 := log_one_add_inv_ge (2 / 3) (by norm_num) 2
  have h2 := log_one_add_inv_ge (10 / 3) (by norm_num) 2
  have h3 := log_one_add_inv_ge 1 (by norm_num) 2
  have e1 : (1 : ℝ) + (2 / 3)⁻¹ = 5 / 2 := by norm_num
  have e2 : (1 : ℝ) + (10 / 3)⁻¹ = 13 / 10 := by norm_num
  have e3 : (1 : ℝ) + (1 : ℝ)⁻¹ = 2 := by norm_num
  rw [e1] at h1
  rw [e2] at h2
  rw [e3] at h3
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h1 h2 h3
  norm_num at h1 h2 h3
  linarith

/-- Room 020, small-`s` score: `(108/5)(27/4)(1/2 - 1/s)/s^2 >= 65/64` for `4 < s <= 36/5`
(equality at `s = 36/5`). -/
theorem void_small_score_020 (s : ℝ) (h4 : 4 < s) (h7 : s ≤ 36 / 5) :
    65 / 64 ≤ (108 / 5) * (27 / 4) * (1 / 2 - 1 / s) / s ^ 2 := by
  have hs : 0 < s := by linarith
  have h : (108 / 5 : ℝ) * (27 / 4) * (1 / 2 - 1 / s) / s ^ 2 = 729 * (s - 2) / (10 * s ^ 3) := by
    field_simp
    ring
  rw [h, le_div_iff₀ (by positivity)]
  have hb : 0 ≤ 36 / 5 - s := by linarith
  have hq : 0 ≤ s ^ 2 + 36 / 5 * s - 1296 / 65 := by nlinarith
  nlinarith [mul_nonneg hb hq]

/-- Room 019, small-`s` score: `675 (1/2 - 1/s)/(4 s^2) >= 11/10` for `4 < s <= 15/2`
(equality at `s = 15/2`). -/
theorem void_small_score_019 (s : ℝ) (h4 : 4 < s) (h7 : s ≤ 15 / 2) :
    11 / 10 ≤ 675 * (1 / 2 - 1 / s) / (4 * s ^ 2) := by
  have hs : 0 < s := by linarith
  have h : (675 : ℝ) * (1 / 2 - 1 / s) / (4 * s ^ 2) = 675 * (s - 2) / (8 * s ^ 3) := by
    field_simp
    ring
  rw [h, le_div_iff₀ (by positivity)]
  have hb : 0 ≤ 15 / 2 - s := by linarith
  have hq : 0 ≤ s ^ 2 + 15 / 2 * s - 225 / 11 := by nlinarith
  nlinarith [mul_nonneg hb hq]

/-- Room 019: `t (1 - t)^2 <= 4/27` for `t <= 4/3`. -/
theorem cube_bound_four_27 (t : ℝ) (h : t ≤ 4 / 3) : t * (1 - t) ^ 2 ≤ 4 / 27 := by
  nlinarith [mul_nonneg (sq_nonneg (t - 1 / 3)) (sub_nonneg.2 h)]

/-! ## Patch 1 repairs: the dancer bound with the constant `108/5` instead of `25` -/

/-- Dancer charge with the Lean-provable constant: with `8 e^{2 gamma} > 108/5` the dancer
band contributes `16 (108/125)/s^2 = 1728/(125 s^2)`, and for every `s > 0`
`(2/3) log (s/3) + (1/2) log (3/2) + (1728/125)/s^2 > 1`. -/
theorem dancer_charge_gt_one_108 (s : ℝ) (hs : 0 < s) :
    1 < (2 / 3) * Real.log (s / 3) + (1 / 2) * Real.log (3 / 2) + (1728 / 125) / s ^ 2 := by
  have hy : 0 < 125 * s ^ 2 / 5184 := by positivity
  have hlog : 1 - 5184 / (125 * s ^ 2) ≤ Real.log (125 * s ^ 2 / 5184) := by
    have := Real.one_sub_inv_le_log_of_pos hy
    rwa [inv_div] at this
  have h1 : Real.log (s ^ 2 / 9) = 2 * Real.log (s / 3) := by
    rw [show s ^ 2 / 9 = (s / 3) ^ 2 by ring, Real.log_pow]
    norm_num
  have h2 : Real.log (s ^ 2 / 9) = Real.log (125 * s ^ 2 / 5184) + Real.log (576 / 125) := by
    rw [← Real.log_mul hy.ne' (by norm_num)]
    congr 1
    field_simp
    ring
  have hA := log_one_add_inv_ge (125 / 451) (by norm_num) 3
  have hB := log_one_add_inv_ge 2 (by norm_num) 3
  have eA : (1 : ℝ) + (125 / 451)⁻¹ = 576 / 125 := by norm_num
  have eB : (1 : ℝ) + (2 : ℝ)⁻¹ = 3 / 2 := by norm_num
  rw [eA] at hA
  rw [eB] at hB
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at hA hB
  norm_num at hA hB
  have h48 : 5184 / (125 * s ^ 2) = 3 * ((1728 / 125) / s ^ 2) := by
    field_simp
    norm_num
  linarith

/-- The flat band for all `s >= 10`: `(2/3) log (s/3) + (1/2) log (3/2) > 1`, by monotonicity
from the value at `s = 10` (`two_color_flat_gt_one`). -/
theorem flat_band_gt_one_of_ge_ten (s : ℝ) (hs : 10 ≤ s) :
    1 < (2 / 3) * Real.log (s / 3) + (1 / 2) * Real.log (3 / 2) := by
  have h := two_color_flat_gt_one
  have hmono : Real.log (10 / 3) ≤ Real.log (s / 3) :=
    Real.log_le_log (by norm_num) (by linarith)
  linarith

end ConferenceNotes.Round10.Island3
