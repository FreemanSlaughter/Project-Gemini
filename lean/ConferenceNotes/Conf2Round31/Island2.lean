import Mathlib

namespace Conf2Round31.Island2

/-- The overlap bound for the seventh-length weight in `s6_seven`: the product `P` of seven shares
has `P <= (7/2)(7/12)^6` on the giant region, and the fourth power of that bound is below `1/2000`. -/
theorem s6_seven_P4_bound : (((7 : ℚ) / 2) * (7 / 12) ^ 6) ^ 4 < 1 / 2000 := by
  norm_num

/-- The exact cap in `s6_seven.json` lies strictly between 1177 and 1178. -/
theorem s6_seven_cap_gate :
    (1177 : ℚ) < 2497204895157941578865540337953413 / 2119915925423755843558440960000 ∧
    (2497204895157941578865540337953413 : ℚ) / 2119915925423755843558440960000 < 1178 := by
  constructor <;> norm_num

/-- With the upper endpoints of the `y` and `z` intervals, the height on the giant region,
`y + z P^4`, stays below 1178, and the plain `z` and `x` heights are below it as well. -/
theorem s6_seven_heights (x y z : ℚ) (hx : x ≤ 1979814 / 10000) (hy : y ≤ 11776428 / 10000)
    (hz : z ≤ 9145950 / 10000) :
    y + z * (((7 : ℚ) / 2) * (7 / 12) ^ 6) ^ 4 < 1178 ∧ x < 1178 ∧ z < 1178 := by
  have hP := s6_seven_P4_bound
  have hP0 : (0 : ℚ) ≤ (((7 : ℚ) / 2) * (7 / 12) ^ 6) ^ 4 := by positivity
  refine ⟨?_, ?_, ?_⟩
  · have : z * (((7 : ℚ) / 2) * (7 / 12) ^ 6) ^ 4 ≤ (9145950 / 10000) * (1 / 2000) := by
      apply mul_le_mul hz hP.le hP0 (by norm_num)
    linarith
  · linarith
  · linarith

/-- Red control: the cap `1177` demanded by the `--red` flag fails, because the exact cap exceeds it. -/
theorem s6_seven_cap_not_below_1177 :
    ¬ ((2497204895157941578865540337953413 : ℚ) / 2119915925423755843558440960000 < 1177) := by
  norm_num

/-- The moment integral `A_n = ∫₀¹ (w + t (v - w))^n t^a dt` for a natural exponent `a`. -/
noncomputable def stickMoment (a n : ℕ) (v w : ℝ) : ℝ :=
  ∫ t in (0:ℝ)..1, (w + t * (v - w)) ^ n * t ^ a

/-- The seven-share stick recurrence: `(n + a + 2) A_{n+1} = v^(n+1) + (n+1) w A_n`. -/
theorem stick_moment_recurrence (a n : ℕ) (v w : ℝ) :
    ((n : ℝ) + a + 2) * stickMoment a (n + 1) v w
      = v ^ (n + 1) + (n + 1) * w * stickMoment a n v w := by
  set F : ℝ → ℝ := fun t => t ^ (a + 1) * (w + t * (v - w)) ^ (n + 1) with hF
  have hderiv : ∀ t ∈ Set.uIcc (0:ℝ) 1, HasDerivAt F
      (((a:ℝ) + 1) * t ^ a * (w + t * (v - w)) ^ (n + 1)
        + t ^ (a + 1) * (((n:ℝ) + 1) * (w + t * (v - w)) ^ n * (v - w))) t := by
    intro t _
    have h1 : HasDerivAt (fun t : ℝ => t ^ (a + 1)) (((a + 1 : ℕ) : ℝ) * t ^ a) t := by
      simpa using hasDerivAt_pow (a + 1) t
    have h2 : HasDerivAt (fun t : ℝ => w + t * (v - w)) (v - w) t := by
      simpa using ((hasDerivAt_id t).mul_const (v - w)).const_add w
    have h3 := h2.pow (n + 1)
    have := h1.mul h3
    convert this using 1
    simp only [Pi.pow_apply, Nat.add_sub_cancel]
    push_cast
    ring
  have hint : IntervalIntegrable (fun t : ℝ =>
      ((a:ℝ) + 1) * t ^ a * (w + t * (v - w)) ^ (n + 1)
        + t ^ (a + 1) * (((n:ℝ) + 1) * (w + t * (v - w)) ^ n * (v - w))) MeasureTheory.volume 0 1 := by
    apply Continuous.intervalIntegrable
    fun_prop
  have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint
  have hF1 : F 1 = v ^ (n + 1) := by simp [hF]
  have hF0 : F 0 = 0 := by simp [hF]
  rw [hF1, hF0] at hftc
  have hpt : ∀ t : ℝ, ((a:ℝ) + 1) * t ^ a * (w + t * (v - w)) ^ (n + 1)
        + t ^ (a + 1) * (((n:ℝ) + 1) * (w + t * (v - w)) ^ n * (v - w))
      = ((n:ℝ) + a + 2) * ((w + t * (v - w)) ^ (n + 1) * t ^ a)
        - ((n:ℝ) + 1) * w * ((w + t * (v - w)) ^ n * t ^ a) := by
    intro t
    ring
  simp_rw [hpt] at hftc
  have i1 : IntervalIntegrable (fun t : ℝ => (w + t * (v - w)) ^ (n + 1) * t ^ a) MeasureTheory.volume 0 1 := by
    apply Continuous.intervalIntegrable; fun_prop
  have i2 : IntervalIntegrable (fun t : ℝ => (w + t * (v - w)) ^ n * t ^ a) MeasureTheory.volume 0 1 := by
    apply Continuous.intervalIntegrable; fun_prop
  rw [intervalIntegral.integral_sub (i1.const_mul _) (i2.const_mul _),
    intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul] at hftc
  unfold stickMoment
  linarith

/-- The `r31_sticks` five-cosine fit: every height interval has upper endpoint below the cap
`1809/500 = 3.618`, and the first interval has lower endpoint above the red cap `903/250 = 3.612`. -/
theorem r31_sticks_five_gates :
    (904331 / 250000 : ℚ) < 1809 / 500 ∧ (282989 / 125000 : ℚ) < 1809 / 500 ∧
    (2175837 / 1000000 : ℚ) < 1809 / 500 ∧ (154343 / 100000 : ℚ) < 1809 / 500 ∧
    (903 / 250 : ℚ) < 72247 / 20000 := by
  norm_num

/-- The `r31_sticks` sine fit: every upper endpoint is below the cap `689`, and the first lower
endpoint is above the red cap `688`. -/
theorem r31_sticks_sine_gates :
    (688545613 / 1000000 : ℚ) < 689 ∧ (1720249 / 62500 : ℚ) < 689 ∧
    (846928 / 15625 : ℚ) < 689 ∧ (688 : ℚ) < 86067167 / 125000 := by
  norm_num

/-- The `r31_tangent` five-cosine fit through frequency nine: all upper endpoints are below the
cap `319/100 = 3.19`, and the first lower endpoint is above the red cap `637/200 = 3.185`. -/
theorem r31_tangent_five_gates :
    (1594819 / 500000 : ℚ) < 319 / 100 ∧ (223437 / 1000000 : ℚ) < 319 / 100 ∧
    (88069 / 500000 : ℚ) < 319 / 100 ∧ (16899 / 20000 : ℚ) < 319 / 100 ∧
    (637 / 200 : ℚ) < 796471 / 250000 := by
  norm_num

/-- The `r31_tangent` sine fit: all upper endpoints are below the cap `561`, and the first lower
endpoint is above the red cap `560`. -/
theorem r31_tangent_sine_gates :
    (1121917 / 2000 : ℚ) < 561 ∧ (47900739 / 1000000 : ℚ) < 561 ∧
    (17826637 / 250000 : ℚ) < 561 ∧ (560 : ℚ) < 7011907 / 12500 := by
  norm_num

/-- Red controls: the red caps `3.612`, `688`, `3.185` and `560` are each refuted, because the
first height interval lies entirely above them. -/
theorem r31_red_caps_refuted :
    ¬ ((904331 / 250000 : ℚ) ≤ 903 / 250) ∧ ¬ ((688545613 / 1000000 : ℚ) ≤ 688) ∧
    ¬ ((1594819 / 500000 : ℚ) ≤ 637 / 200) ∧ ¬ ((1121917 / 2000 : ℚ) ≤ 560) := by
  norm_num

/-- The tangent-plane weight factor: the degree-five Taylor polynomial of `exp` at zero equals
`1/15` at `-2`, and the degree-four one is `1/3`, so both are positive there. -/
theorem taylor5_at_neg2 :
    (1 + (-2) + (-2) ^ 2 / 2 + (-2) ^ 3 / 6 + (-2) ^ 4 / 24 + (-2) ^ 5 / 120 : ℚ) = 1 / 15 ∧
    (1 + (-2) + (-2) ^ 2 / 2 + (-2) ^ 3 / 6 + (-2) ^ 4 / 24 : ℚ) = 1 / 3 := by
  norm_num

/-- The degree-four Taylor polynomial of `exp` at zero is positive everywhere. -/
theorem taylor4_pos (x : ℝ) : 0 < 1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 := by
  nlinarith [sq_nonneg (x ^ 2 + 3 * x + 3), sq_nonneg (x + 1), sq_nonneg (x ^ 2 - 12),
    sq_nonneg (x ^ 2 + 6 * x + 12), sq_nonneg x]

/-- The degree-five Taylor polynomial of `exp` is positive for every `x >= -2`, so each tangent-plane
factor with argument at least `-2` is positive. -/
theorem taylor5_pos_of_ge_neg2 (x : ℝ) (hx : -2 ≤ x) :
    0 < 1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 := by
  nlinarith [mul_nonneg (sub_nonneg.2 hx) (le_of_lt (taylor4_pos x)), taylor4_pos x,
    sq_nonneg (x + 2), mul_nonneg (sq_nonneg (x + 2)) (sub_nonneg.2 hx),
    mul_nonneg (mul_nonneg (sq_nonneg (x + 2)) (sub_nonneg.2 hx)) (sub_nonneg.2 hx)]

/-- The ratio in the `r31_sineband` note: `3.77504514 / 0.141270795 = 83889892 / 3139351`, and it
lies strictly between `26.722` and `27`, so the red demand `27` fails. -/
theorem r31_sineband_ratio :
    (377504514 / 100000000 : ℚ) / (141270795 / 1000000000) = 83889892 / 3139351 ∧
    (26722 / 1000 : ℚ) < 83889892 / 3139351 ∧ (83889892 / 3139351 : ℚ) < 27 := by
  norm_num

/-- The scalar implication of the `(3,-4,1)` plus `2 S2/pi` profile: if
`4.24264069 p + 2 D >= 3.77504514 - 0.141270795 M` with `p = D = 0`, then `M >= 83889892/3139351`,
which exceeds `26.722`. -/
theorem r31_sineband_cap_floor (M : ℝ)
    (h : (0 : ℝ) ≥ 3.77504514 - 0.141270795 * M) : (26.722 : ℝ) < M := by
  norm_num at h ⊢
  linarith

/-- At `M = 3.262` the same implication forces `p > 0.78116` when `D = 0`. -/
theorem r31_sineband_p_floor (p : ℝ)
    (h : 4.24264069 * p + 2 * 0 ≥ 3.77504514 - 0.141270795 * 3.262) : (0.78116 : ℝ) < p := by
  norm_num at h ⊢
  linarith

/-- At `M = 3.262` the same implication forces `D > 1.65710` when `p = 0`. -/
theorem r31_sineband_D_floor (D : ℝ)
    (h : 4.24264069 * 0 + 2 * D ≥ 3.77504514 - 0.141270795 * 3.262) : (1.65710 : ℝ) < D := by
  norm_num at h ⊢
  linarith

/-- The ladder gates in `r31_ladder`: the `J = 3` and `J = 4` upper endpoints are below `2.30885`
and `2.8535`, and the improved `s6_twobrackets` upper endpoints `0.9087129` and `1.9219314` are
below the earlier `0.91127` and `1.92953`. -/
theorem r31_ladder_gates :
    (23088491 / 10000000 : ℚ) < 230885 / 100000 ∧ (28534365 / 10000000 : ℚ) < 28535 / 10000 ∧
    (18081919 / 10000000 : ℚ) < 230885 / 100000 ∧ (11788178 / 10000000 : ℚ) < 28535 / 10000 ∧
    (9087129 / 10000000 : ℚ) < 91127 / 100000 ∧ (19219314 / 10000000 : ℚ) < 192953 / 100000 := by
  norm_num

/-- The `r31_triples` rows: at `M = 4` the row `4.24264069 p + 6.35 T >= 7.77504514 - 4 * 0.316900541`
gives `p > 0.0371` at `T = 1` and `p > 0` for `T <= 1.0247`, while `T = 1.025` leaves no positive `p`. -/
theorem r31_triples_M4 (p T : ℝ)
    (h : 4.24264069 * p + 6.35 * T ≥ 7.77504514 - 4 * 0.316900541) :
    (T = 1 → (0.0371 : ℝ) < p) ∧ (T ≤ 1.0247 → 0 < p) := by
  constructor
  · intro hT; subst hT; norm_num at h ⊢; linarith
  · intro hT; norm_num at h hT ⊢; linarith

/-- The `r31_triples` rows at `M = 3.262`: `t = 6.05`, `C = 0.404166261`; `p > 0.0958` at `T = 1`,
and `p > 0` for `T <= 1.0672`. -/
theorem r31_triples_M3262 (p T : ℝ)
    (h : 4.24264069 * p + 6.05 * T ≥ 7.77504514 - 3.262 * 0.404166261) :
    (T = 1 → (0.0958 : ℝ) < p) ∧ (T ≤ 1.0672 → 0 < p) := by
  constructor
  · intro hT; subst hT; norm_num at h ⊢; linarith
  · intro hT; norm_num at h hT ⊢; linarith

/-- Red control: at `M = 4` the triple bound `T = 1.025` makes the left side of the row too small to
force `p > 0`: with `p = 0` the row fails. -/
theorem r31_triples_red : ¬ ((4.24264069 : ℝ) * 0 + 6.35 * 1.025 ≤ 7.77504514 - 4 * 0.316900541) := by
  norm_num

/-- The `r31_quarter` balanced-triple bound: at `U = 2`, `T = 1`, the inequality
`p + U + (4/3) T >= 4 - 4 (0.0947 + 0.0217326)` forces `p > 0.200936`. -/
theorem r31_quarter_p (p : ℝ) (h : p + 2 + 4 / 3 * 1 ≥ 4 - 4 * (0.0947 + 0.0217326)) :
    (0.200936 : ℝ) < p := by
  norm_num at h ⊢
  linarith

end Conf2Round31.Island2
