import Mathlib
import ConferenceNotes.Conf2Round34.Island2

/-!
# Conference 2, Round 35, Island 2

Scalar gates for the Room 2 finale: joint consistency of the `030` tilt across the eighth cut,
and the certification bricks behind the room's integer upper and lower sums.

## Main statements

* `monotone_mesh_sandwich`: for a function monotone on `[a, a + N h]`, the left-endpoint sum with
  mesh `h` is a lower bound for the integral and the right-endpoint sum an upper bound. Every
  "integer upper sum" of rounds 33 to 35 is an instance, with the rounding done in the safe
  direction on top.
-/

namespace Conf2Round35.Island2

/-- The mesh-`h` sum-integral sandwich for a monotone integrand:
`h ∑_{i<N} f(a + i h) ≤ ∫_a^{a+Nh} f ≤ h ∑_{i<N} f(a + (i+1) h)`. -/
theorem monotone_mesh_sandwich (f : ℝ → ℝ) (a h : ℝ) (hh : 0 < h) (N : ℕ)
    (hf : MonotoneOn f (Set.Icc a (a + N * h))) :
    h * ∑ i ∈ Finset.range N, f (a + i * h) ≤ ∫ x in a..a + N * h, f x ∧
      ∫ x in a..a + N * h, f x ≤ h * ∑ i ∈ Finset.range N, f (a + (i + 1) * h) := by
  set g : ℝ → ℝ := fun t => f (h * t + a)
  have hg : MonotoneOn g (Set.Icc 0 (0 + N)) := by
    intro s hs t ht hst
    apply hf
    · constructor <;> nlinarith [hs.1, hs.2]
    · constructor <;> nlinarith [ht.1, ht.2]
    · nlinarith
  have hsub : ∫ x in a..a + N * h, f x = h * ∫ t in (0 : ℝ)..0 + N, g t := by
    have := intervalIntegral.integral_comp_mul_add (a := 0) (b := 0 + N) f hh.ne' a
    simp only [g]
    rw [this, smul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hh.ne', one_mul]
    congr 1 <;> ring
  have h1 := hg.sum_le_integral
  have h2 := hg.integral_le_sum
  simp only [g, zero_add] at h1 h2 hsub
  rw [hsub]
  constructor
  · have e : ∀ i ∈ Finset.range N, f (a + i * h) = f (h * (i : ℝ) + a) := by
      intro i _; congr 1; ring
    rw [Finset.sum_congr rfl e]
    exact mul_le_mul_of_nonneg_left h1 hh.le
  · have e : ∀ i ∈ Finset.range N, f (a + (i + 1) * h) = f (h * ((i + 1 : ℕ) : ℝ) + a) := by
      intro i _; congr 1; push_cast; ring
    rw [Finset.sum_congr rfl e]
    exact mul_le_mul_of_nonneg_left h2 hh.le

/-- One cell of the delay-equation lower sums ("low numerator, high denominator"): if `f` is
nondecreasing and `g` nonincreasing on `[s, s + h]`, both nonnegative there, then
`h f(s) g(s + h) ≤ ∫_s^{s+h} f g`, and symmetrically `∫_s^{s+h} f g ≤ h f(s + h) g(s)`. -/
theorem cell_product_sandwich (f g : ℝ → ℝ) (s h : ℝ) (hh : 0 ≤ h)
    (hf : MonotoneOn f (Set.Icc s (s + h))) (hg : AntitoneOn g (Set.Icc s (s + h)))
    (hf0 : 0 ≤ f s) (hg0 : 0 ≤ g (s + h))
    (hint : IntervalIntegrable (fun x => f x * g x) MeasureTheory.volume s (s + h)) :
    h * (f s * g (s + h)) ≤ ∫ x in s..s + h, f x * g x ∧
      ∫ x in s..s + h, f x * g x ≤ h * (f (s + h) * g s) := by
  have hsh : s ≤ s + h := by linarith
  have mem : ∀ x ∈ Set.Icc s (s + h), s ∈ Set.Icc s (s + h) ∧ s + h ∈ Set.Icc s (s + h) :=
    fun x hx => ⟨⟨le_rfl, hsh⟩, ⟨hsh, le_rfl⟩⟩
  constructor
  · have := intervalIntegral.integral_mono_on hsh intervalIntegrable_const hint
      (f := fun _ => f s * g (s + h)) (fun x hx => by
        have ⟨m1, m2⟩ := mem x hx
        have hfx : f s ≤ f x := hf m1 hx hx.1
        have hgx : g (s + h) ≤ g x := hg hx m2 hx.2
        exact mul_le_mul hfx hgx hg0 (le_trans hf0 hfx))
    simp at this
    linarith
  · have := intervalIntegral.integral_mono_on hsh hint intervalIntegrable_const
      (g := fun _ => f (s + h) * g s) (fun x hx => by
        have ⟨m1, m2⟩ := mem x hx
        have hfx : f x ≤ f (s + h) := hf hx m2 hx.2
        have hgx : g x ≤ g s := hg m1 hx hx.1
        have hgx0 : 0 ≤ g x := le_trans hg0 (hg hx m2 hx.2)
        have hfx0 : 0 ≤ f x := le_trans hf0 (hf m1 hx hx.1)
        exact mul_le_mul hfx hgx hgx0 (le_trans hfx0 hfx))
    simp at this
    linarith

/-- The tangent price switch of `r35_cut`: for `u > 0`, any `κ`, and `r ≥ 1`, the price with `r` is at most
the price with `r + 1`, `κu/(4r) + (r+1)/u ≤ κu/(4(r+1)) + (r+2)/u`, exactly when
`κ u² ≤ 4 r (r+1)`. So the optimal switches sit at `u = 2 √(r(r+1)/κ)`. -/
theorem tangent_price_switch (u κ r : ℝ) (hu : 0 < u) (hr : 1 ≤ r) :
    κ * u / (4 * r) + (r + 1) / u ≤ κ * u / (4 * (r + 1)) + (r + 2) / u ↔
      κ * u ^ 2 ≤ 4 * r * (r + 1) := by
  have hr0 : 0 < r := by linarith
  have key : κ * u / (4 * (r + 1)) + (r + 2) / u - (κ * u / (4 * r) + (r + 1) / u)
      = (4 * r * (r + 1) - κ * u ^ 2) / (4 * r * (r + 1) * u) := by
    field_simp; ring
  have hden : 0 < 4 * r * (r + 1) * u := by positivity
  constructor
  · intro h
    have : 0 ≤ (4 * r * (r + 1) - κ * u ^ 2) / (4 * r * (r + 1) * u) := by linarith
    have := (div_nonneg_iff.mp this)
    rcases this with ⟨h1, _⟩ | ⟨_, h2⟩
    · linarith
    · linarith
  · intro h
    have : 0 ≤ (4 * r * (r + 1) - κ * u ^ 2) / (4 * r * (r + 1) * u) :=
      div_nonneg (by linarith) hden.le
    linarith

/-! ### Moving cut, signed score, and full level (room note 001) -/

/-- The signed score `F = 1 - N + (1 - λ) X` is nonpositive on every composite list, in the three
cases of note 001: an even list (`λ = 1`, `N ≥ 1`); an odd list with all `k ≥ 3` shares below half
(`N = k`, `X = 1`); an odd list with a share at least half (`N ≥ 2`, `X ≤ 1/2`). -/
theorem signed_score_nonpos (N X k : ℝ) :
    (1 ≤ N → 1 - N + (1 - 1) * X ≤ 0) ∧
      (3 ≤ k → 1 - k + (1 - (-1)) * 1 ≤ 0) ∧
      (2 ≤ N → X ≤ 1 / 2 → 1 - N + (1 - (-1)) * X ≤ 0) := by
  refine ⟨fun h => by linarith, fun h => by linarith, fun h1 h2 => by linarith⟩

/-- The `s = 3` closed form of note 001: `2 log 2 - 3 log(4/3) - (κ/8)(1 + log 2)` vanishes at a
`κ` strictly between `2.47` and `2.48`: it is positive at `2.47` and negative at `2.48`. -/
theorem cut_three_root :
    0 < 2 * Real.log 2 - 3 * Real.log (4 / 3) - 2.47 / 8 * (1 + Real.log 2) ∧
      2 * Real.log 2 - 3 * Real.log (4 / 3) - 2.48 / 8 * (1 + Real.log 2) < 0 := by
  have h43 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; push_cast; ring
  rw [h43]
  have l2a := Real.log_two_gt_d9
  have l2b := Real.log_two_lt_d9
  have l3u := Conf2Round34.Island2.log_three_lt
  have l3l := Conf2Round33.Island2.log_three_partial_le 12
  norm_num [Finset.sum_range_succ] at l3l l2a l2b l3u
  constructor <;> nlinarith

/-- The parity world on a semiprime row (note 001): a row of doubled density with design mean
`μ ∈ [1, 3/2]` has least factorial second moment `g(2μ) = 2(2·2μ - 3) ≥ (2μ)(2μ - 1)`, a ratio
`4 - 2/μ ∈ [2, 8/3]` to `μ²`. The gap is `-2(2μ - 3)(μ - 1) ≥ 0`. -/
theorem parity_row_pairs (μ : ℝ) (h1 : 1 ≤ μ) (h2 : μ ≤ 3 / 2) :
    (2 * μ) * (2 * μ - 1) ≤ 2 * (2 * (2 * μ) - 2 - 1) ∧
      (2 * μ) * (2 * μ - 1) = (4 - 2 / μ) * μ ^ 2 ∧ 2 ≤ 4 - 2 / μ ∧ 4 - 2 / μ ≤ 8 / 3 := by
  have hμ : 0 < μ := by linarith
  refine ⟨by nlinarith, by field_simp; ring, ?_, ?_⟩
  · have : 2 / μ ≤ 2 := by rw [div_le_iff₀ hμ]; linarith
    linarith
  · have : 4 / 3 ≤ 2 / μ := by rw [le_div_iff₀ hμ]; linarith
    linarith

/-- The real-`r` price under full level (note 001): `κu/(4r) + r/u ≥ √κ` for `u, r > 0`, `κ ≥ 0`;
the gap is `(√κ u - 2r)² / (4ru)`, so equality holds at `r = u √κ / 2`. -/
theorem full_level_price (κ u r : ℝ) (hκ : 0 ≤ κ) (hu : 0 < u) (hr : 0 < r) :
    Real.sqrt κ ≤ κ * u / (4 * r) + r / u := by
  have hs := Real.sq_sqrt hκ
  have key : κ * u / (4 * r) + r / u - Real.sqrt κ
      = (Real.sqrt κ * u - 2 * r) ^ 2 / (4 * r * u) := by
    field_simp
    first
    | linear_combination (u ^ 2) * hs
    | linear_combination (-u ^ 2) * hs
  have : 0 ≤ (Real.sqrt κ * u - 2 * r) ^ 2 / (4 * r * u) := by positivity
  linarith

/-- The full-level floor of note 001 before integer rounding:
`2 - 2 ∫_0^{1/2} (√κ + x) dx = 7/4 - √κ`. -/
theorem full_level_floor (κ : ℝ) :
    2 - 2 * ∫ x in (0 : ℝ)..1 / 2, (Real.sqrt κ + x) = 7 / 4 - Real.sqrt κ := by
  rw [intervalIntegral.integral_add (f := fun _ => Real.sqrt κ) (g := fun x => x)
    intervalIntegrable_const (continuous_id.intervalIntegrable _ _)]
  simp [integral_id]
  ring

/-! ### Strip weights (room notes 003 to 008)

Binomial coefficients are written as polynomials, `C(n,2) = n(n-1)/2` and
`C(n,3) = n(n-1)(n-2)/6`, which agree with `Nat.choose` at natural `n`. -/

/-- The four-error identity of note 003, per row count `n`: `1 - n + C(n,2) - C(n,3) = -C(n-1,3)`.
Summed against `H_n - H*_n` (with `H*_n = 0` for `n > 3`) this is `e = d₀ + d₁ + d₂ + d₃ + d₄`. -/
theorem strip_four_error_identity (n : ℝ) :
    1 - n + n * (n - 1) / 2 - n * (n - 1) * (n - 2) / 6 = -((n - 1) * (n - 2) * (n - 3) / 6) := by
  ring

/-- The corrected cubic of note 004: `p(n) = (3-n)(4-n)(5-n)/60 = 1 - 3n/5 + 3C(n,2)/10 - C(n,3)/10`,
with values `1, 2/5, 1/10, 0, 0, 0` at `n = 0, …, 5` and `p(n) ≤ 0` for real `n ≥ 5`, hence at
every integer `n ≥ 3`. (On the real interval `(4, 5)` it is positive; only integers matter.) -/
theorem strip_cubic_corrected (n : ℝ) :
    (3 - n) * (4 - n) * (5 - n) / 60
        = 1 - 3 * n / 5 + 3 * (n * (n - 1) / 2) / 10 - n * (n - 1) * (n - 2) / 6 / 10 ∧
      (5 ≤ n → (3 - n) * (4 - n) * (5 - n) / 60 ≤ 0) := by
  refine ⟨by ring, fun h => ?_⟩
  have : 0 ≤ (n - 3) * (n - 4) := by nlinarith
  nlinarith

/-- The values of the corrected cubic at `n = 0, …, 5`. -/
theorem strip_cubic_values :
    ((3 : ℚ) - 0) * (4 - 0) * (5 - 0) / 60 = 1 ∧ ((3 : ℚ) - 1) * (4 - 1) * (5 - 1) / 60 = 2 / 5 ∧
      ((3 : ℚ) - 2) * (4 - 2) * (5 - 2) / 60 = 1 / 10 ∧ ((3 : ℚ) - 3) * (4 - 3) * (5 - 3) / 60 = 0 ∧
      ((3 : ℚ) - 4) * (4 - 4) * (5 - 4) / 60 = 0 ∧ ((3 : ℚ) - 5) * (4 - 5) * (5 - 5) / 60 = 0 := by
  norm_num

/-- The singleton cubic of note 006: `p(n) = (2-n)(3-n)(4-n)/24 = 1 - 3n/4 + C(n,2)/2 - C(n,3)/4`,
with `p(0) = 1`, `p(1) = 1/4`, and `p(n) ≤ 0` for `n ≥ 4` (and `p(2) = p(3) = 0`), so it lies below
the desired weights `1, 1/4, 0, 0, …` at every integer. -/
theorem singleton_cubic (n : ℝ) :
    (2 - n) * (3 - n) * (4 - n) / 24
        = 1 - 3 * n / 4 + (n * (n - 1) / 2) / 2 - n * (n - 1) * (n - 2) / 6 / 4 ∧
      (4 ≤ n → (2 - n) * (3 - n) * (4 - n) / 24 ≤ 0) := by
  refine ⟨by ring, fun h => ?_⟩
  have : 0 ≤ (n - 2) * (n - 3) := by nlinarith
  nlinarith

/-- The crowded-row quadratic of note 007: `(N-j)(N-j-1)/(j(j+1)) = 1 - A N + B C(N,2)` with
`A = 2/(j+1)`, `B = 2/(j(j+1))`, for `j > 0`; at `j = 2` and `m = N - 1` it is `(m-1)(m-2)/6`. -/
theorem crowded_quadratic (N j : ℝ) (hj : 0 < j) :
    (N - j) * (N - j - 1) / (j * (j + 1))
        = 1 - 2 / (j + 1) * N + 2 / (j * (j + 1)) * (N * (N - 1) / 2) ∧
      (N - 2) * (N - 2 - 1) / (2 * (2 + 1)) = ((N - 1) - 1) * ((N - 1) - 2) / 6 := by
  constructor
  · field_simp; ring
  · ring

/-- The band weight of note 008: `p(N) = (N-2)(N-3)/6 = 1 - 2N/3 + C(N,2)/3`; two or three band
factors are free, four cost as one (`1/3`), five cost as none (`1`). -/
theorem band_weight :
    (∀ N : ℝ, (N - 2) * (N - 3) / 6 = 1 - 2 * N / 3 + (N * (N - 1) / 2) / 3) ∧
      ((0 : ℚ) - 2) * (0 - 3) / 6 = 1 ∧ ((1 : ℚ) - 2) * (1 - 3) / 6 = 1 / 3 ∧
      ((2 : ℚ) - 2) * (2 - 3) / 6 = 0 ∧ ((3 : ℚ) - 2) * (3 - 3) / 6 = 0 ∧
      ((4 : ℚ) - 2) * (4 - 3) / 6 = 1 / 3 ∧ ((5 : ℚ) - 2) * (5 - 3) / 6 = 1 := by
  refine ⟨fun N => by ring, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num⟩

/-- The integer assembly of note 008 (units `10^-12`): with `2Q ≥ 11228740402236`,
`I₁ ≤ 15568269932741` and `I₂ ≥ 10647124775879`, the lower mass `2Q - 2I₁/3 + I₂/3` exceeds
`4398935372367`; against upper costs `4231256673152` (`k = 1.01`) and `4384540943357` (`k = 1.10`),
the floors exceed `.16767` and `.01439` (scaled by `10^12`). -/
theorem band_assembly (Q2 I1 I2 M C : ℝ) (hQ : 11228740402236 ≤ Q2) (h1 : I1 ≤ 15568269932741)
    (h2 : 10647124775879 ≤ I2) (hM : M = Q2 - 2 * I1 / 3 + I2 / 3) :
    4398935372367 ≤ M ∧ (C ≤ 4231256673152 → 167670000000 < M - C) ∧
      (C ≤ 4384540943357 → 14390000000 < M - C) := by
  subst hM
  refine ⟨by linarith, fun hC => by linarith, fun hC => by linarith⟩

/-! ### Harmonic splitting and Ink's singleton credit (note 010, door notes 001 and 002) -/

/-- Power solutions of the splitting equation `ρφ' = φ(ρ) - φ(ρ/2)` (note 010): `φ = ρ^a` needs
`a = 1 - 2^{-a}`, satisfied by `a = 0` and `a = -1`. -/
theorem split_power_roots : (0 : ℝ) = 1 - 2 ^ (0 : ℕ) ∧ (-1 : ℝ) = 1 - 2 ^ (1 : ℕ) := by
  norm_num

/-- The `τ` test of note 010: the root `a = -1` would need `2[(τ - 1/2)/τ + log(1/τ)] = 1`, but the
left side exceeds one at `τ = 1/2` (it is `2 log 2 ≈ 1.386`) and at `τ = 3/4` (`≈ 1.242`). -/
theorem split_tau_test :
    1 < 2 * ((1 / 2 - 1 / 2) / (1 / 2) + Real.log (1 / (1 / 2))) ∧
      1 < 2 * ((3 / 4 - 1 / 2) / (3 / 4) + Real.log (1 / (3 / 4))) := by
  have l2 := Real.log_two_gt_d9
  have l3 := Conf2Round34.Island2.log_three_lt
  have h43 : Real.log (1 / (3 / 4)) = 2 * Real.log 2 - Real.log 3 := by
    rw [show (1 : ℝ) / (3 / 4) = 2 ^ 2 / 3 by norm_num, Real.log_div (by norm_num) (by norm_num),
      Real.log_pow]; push_cast; ring
  have h2 : Real.log (1 / (1 / 2)) = Real.log 2 := by norm_num
  rw [h43, h2]
  norm_num at l2 l3 ⊢
  constructor <;> linarith

/-- The `u = 8` row of note 010 at `κ = 1.01`: the price `c(8) = 1.01·8/16 + 5/8 = 1.13` (at `r = 4`)
is below the `r = 3` and `r = 5` prices, and the floor is `2 - c(8) = 0.87`. -/
theorem harmonic_row_eight :
    (1.01 : ℚ) * 8 / (4 * 4) + 5 / 8 = 1.13 ∧ (1.13 : ℚ) ≤ 1.01 * 8 / (4 * 3) + 4 / 8 ∧
      (1.13 : ℚ) ≤ 1.01 * 8 / (4 * 5) + 6 / 8 ∧ (2 : ℚ) - 1.13 = 0.87 := by
  norm_num

/-- Ink's upper-sieve credit at `B = 8.8` (door note 002): `(32/27)((B-8)/(B-2))³ > .001929`. -/
theorem ink_credit_gain : (0.001929 : ℚ) < 32 / 27 * ((8.8 - 8) / (8.8 - 2)) ^ 3 := by
  norm_num

/-- Ink's increment at `B = 8.8`, `κ = 1.022` (door note 002): with `I₂/2 < .003609` and the credit
`.001929`, `2 log(6.8/6) - 4(.56149)[κ(B-8)/16 + 5(1/8 - 1/B)] - .003609 + .001929 > .00626`.
`log(17/15)` is bounded below by eight terms of its series with Mathlib's error bound. -/
theorem ink_singleton_increment :
    (0.00626 : ℝ) < 2 * Real.log (6.8 / 6) - 4 * 0.56149 * (1.022 * (8.8 - 8) / 16
      + 5 * (1 / 8 - 1 / 8.8)) - 0.003609 + 0.001929 := by
  have hx : |(-2 / 15 : ℝ)| < 1 := by norm_num [abs_of_neg]
  have h := Real.abs_log_sub_add_sum_range_le hx 8
  have e : (1 : ℝ) - (-2 / 15) = 6.8 / 6 := by norm_num
  rw [e] at h
  rw [abs_le] at h
  norm_num [Finset.sum_range_succ, abs_of_neg] at h ⊢
  linarith [h.1, h.2]

/-- Ink's closing line (door note 002): with `4 log 3`, `E ≤ 1.73710`, `G ≤ 2.62527` and the
increment `.00626`, `4 log 3 - 1.022 E - G + .00626 > .00012`. -/
theorem ink_singleton_floor (E G : ℝ) (hE : E ≤ 1.73710) (hG : G ≤ 2.62527) :
    (0.00012 : ℝ) < 4 * Real.log 3 - 1.022 * E - G + 0.00626 := by
  have hl := Conf2Round33.Island2.log_three_partial_le 12
  norm_num [Finset.sum_range_succ] at hl
  linarith

/-- The `τ` test of note 010 on the whole interval: for `1/2 < τ < 1`,
`2[(τ - 1/2)/τ + log(1/τ)] > 1`, since `log(1/τ) ≥ 1 - τ` and `3 - 1/τ - 2τ = -(2τ-1)(τ-1)/τ > 0`.
The margin tends to zero as `τ → 1`. -/
theorem split_tau_all (τ : ℝ) (h1 : 1 / 2 < τ) (h2 : τ < 1) :
    1 < 2 * ((τ - 1 / 2) / τ + Real.log (1 / τ)) := by
  have hτ : 0 < τ := by linarith
  have hl : 1 - τ ≤ Real.log (1 / τ) := by
    rw [one_div, Real.log_inv]
    linarith [Real.log_le_sub_one_of_pos hτ]
  have hp : 0 < (3 - 1 / τ - 2 * τ) := by
    have e : 3 - 1 / τ - 2 * τ = -((2 * τ - 1) * (τ - 1)) / τ := by field_simp; ring
    rw [e]
    apply div_pos _ hτ
    nlinarith
  have e2 : (τ - 1 / 2) / τ = 1 - 1 / (2 * τ) := by field_simp
  have e3 : 1 / (2 * τ) = (1 / τ) / 2 := by field_simp
  rw [e2, e3]
  linarith

/-! ### Bombieri's parity corollary and the weight ceiling (room note 012) -/

/-- The corollary of note 012: if even rows carry density `2 - δ`, the pair tangent bounds it by
the band price `c̄`, and twins have density `δ`, then twins `≥ 2 - c̄`. -/
theorem bombieri_band_floor (δ cbar : ℝ) (h : 2 - δ ≤ cbar) : 2 - cbar ≤ δ := by linarith

/-- The band prices of note 012 at `κ = 1.01`: `c(4) = 1.255` (at `r = 2`, below `r = 1, 3`) and
`c(20) = 1.055` (at `r = 10`, below `r = 9, 11`), giving floors `.745` and `.945`. -/
theorem bombieri_band_prices :
    (1.01 : ℚ) * 4 / (4 * 2) + 3 / 4 = 1.255 ∧ (1.255 : ℚ) ≤ 1.01 * 4 / 4 + 2 / 4 ∧
      (1.255 : ℚ) ≤ 1.01 * 4 / (4 * 3) + 4 / 4 ∧
      (1.01 : ℚ) * 20 / (4 * 10) + 11 / 20 = 1.055 ∧ (1.055 : ℚ) ≤ 1.01 * 20 / (4 * 9) + 10 / 20 ∧
      (1.055 : ℚ) ≤ 1.01 * 20 / (4 * 11) + 12 / 20 := by
  norm_num

/-- The weight ceiling of note 012: if a nonnegative weight equal to one on primes has composite
mass at least `3` (the Selberg count at level one half), all priced at least `c̄ ≥ 1`, then the floor
`1 + M - c̄ M` is at most `1 - 3(c̄ - 1)`; at `c̄ = 1.13` and `1.055` this is `.61` and `.835`. -/
theorem weight_ceiling (M cbar : ℝ) (hM : 3 ≤ M) (hc : 1 ≤ cbar) :
    1 + M - cbar * M ≤ 1 - 3 * (cbar - 1) ∧
      (1 : ℚ) - 3 * (1.13 - 1) = 0.61 ∧ (1 : ℚ) - 3 * (1.055 - 1) = 0.835 := by
  refine ⟨by nlinarith, by norm_num, by norm_num⟩

/-! ### The quarter Selberg square (room note 016) -/

/-- The sign gate of note 016: on `[4, 8]` put `j = u/4 ∈ [1, 2]` and `A = 1/j`. For
`0 ≤ h ≤ 1 - A` (the range of `h(v) = 1 - v/j` on `[1, j]`) the single cofactor term
`h² - 2Ah` is nonpositive. It needs only `j ≤ 3`. -/
theorem quarter_sign_gate (j h : ℝ) (hj1 : 1 ≤ j) (hj2 : j ≤ 2) (h0 : 0 ≤ h) (h1 : h ≤ 1 - 1 / j) :
    h ^ 2 - 2 * (1 / j) * h ≤ 0 := by
  have hj : 0 < j := by linarith
  have hA : 1 / 2 ≤ 1 / j := by rw [div_le_div_iff₀ (by norm_num) hj]; linarith
  have : h ≤ 2 * (1 / j) := by linarith
  nlinarith

/-- Monotonicity on a minimizing branch (note 016): for `0 < u₁ ≤ u₂` and `k u₂² ≤ 4 r (r+1)`,
the branch price `k u/(4r) + (r+1)/u` does not increase from `u₁` to `u₂`. -/
theorem branch_price_antitone (k r u1 u2 : ℝ) (hr : 0 < r) (hu1 : 0 < u1) (h12 : u1 ≤ u2)
    (hk : k * u2 ^ 2 ≤ 4 * r * (r + 1)) :
    k * u2 / (4 * r) + (r + 1) / u2 ≤ k * u1 / (4 * r) + (r + 1) / u1 := by
  have hu2 : 0 < u2 := by linarith
  have key : k * u1 / (4 * r) + (r + 1) / u1 - (k * u2 / (4 * r) + (r + 1) / u2)
      = (u2 - u1) * (4 * r * (r + 1) - k * u1 * u2) / (4 * r * u1 * u2) := by
    field_simp; ring
  have hprod : k * u1 * u2 ≤ 4 * r * (r + 1) := by
    rcases le_or_gt k 0 with hk0 | hk0
    · have : k * u1 * u2 ≤ 0 := by
        have := mul_nonneg hu1.le hu2.le
        nlinarith
      nlinarith
    · have : k * u1 * u2 ≤ k * u2 ^ 2 := by
        have := mul_le_mul_of_nonneg_left h12 (le_of_lt (mul_pos hk0 hu2))
        nlinarith
      linarith
  have : 0 ≤ (u2 - u1) * (4 * r * (r + 1) - k * u1 * u2) / (4 * r * u1 * u2) :=
    div_nonneg (mul_nonneg (by linarith) (by linarith)) (by positivity)
  linarith

/-- The base charge of note 016 at `k = 1.01`: `c(13)` is attained at `r = 7` (below `r = 6, 8`) and
`3(c(13) - 1) = 9207/36400 ≈ .2529395604`, which the replay's `252939560442 · 10^-12` bounds above. -/
theorem quarter_base_charge :
    (1.01 : ℚ) * 13 / (4 * 7) + 8 / 13 ≤ 1.01 * 13 / (4 * 6) + 7 / 13 ∧
      (1.01 : ℚ) * 13 / (4 * 7) + 8 / 13 ≤ 1.01 * 13 / (4 * 8) + 9 / 13 ∧
      3 * ((1.01 : ℚ) * 13 / (4 * 7) + 8 / 13 - 1) = 9207 / 36400 ∧
      (9207 : ℚ) / 36400 ≤ 252939560442 / 10 ^ 12 := by
  norm_num

/-- The assembly of note 016 (units `10^-12`): one minus the base and the three surcharges, all
upper bounds, gives floors above `.23927` at `k = 1.01` and above `0` at `k = 1.17`. -/
theorem quarter_assembly (b s1 s2 s3 : ℝ) :
    (b ≤ 252939560442 → s1 ≤ 370443005313 → s2 ≤ 119362399652 → s3 ≤ 17977318517 →
      239270000000 < 10 ^ 12 - b - s1 - s2 - s3) ∧
    (b ≤ 475796703297 → s1 ≤ 375487214949 → s2 ≤ 122801988022 → s3 ≤ 19928439516 →
      0 < 10 ^ 12 - b - s1 - s2 - s3) := by
  constructor <;> intros <;> norm_num <;> linarith

/-! ### Ink's half-density bound (door notes 003 and 004) -/

/-- The pointwise step of door note 003: for `T ≥ 0`, `1_{T = 0} ≤ (1 - T/2)²`. -/
theorem palm_indicator_le (T : ℝ) (hT : 0 ≤ T) : (if T = 0 then (1 : ℝ) else 0) ≤ (1 - T / 2) ^ 2 := by
  split_ifs with h
  · subst h; norm_num
  · positivity

/-- The moment chain of door note 003: with `E T = 1` and `E T² ≤ 2/3 + 4/3 = 2`,
`E(1 - T/2)² = 1 - E T + E T²/4 ≤ 1/2`, so at least half of the marked mass has a smaller factor,
and the least density `16/u²` halves to `8/u²`. -/
theorem palm_moment_chain (m1 m2 : ℝ) (h1 : m1 = 1) (h2 : m2 ≤ 2 / 3 + 4 / 3) :
    1 - m1 + m2 / 4 ≤ 1 / 2 ∧ (16 : ℝ) / 2 = 8 := by
  constructor
  · subst h1; linarith
  · norm_num

/-- The base charges of door note 004 at the base `u = 30`: `3(c(30) - 1) = .115` at `κ = 1.01`
(`r = 15`, below `r = 14, 16`) and `= .3678125` at `κ = 1.186` (`r = 16`, below `r = 15, 17`). -/
theorem palm_base_charges :
    3 * ((1.01 : ℚ) * 30 / (4 * 15) + 16 / 30 - 1) = 0.115 ∧
      (1.01 : ℚ) * 30 / (4 * 15) + 16 / 30 ≤ 1.01 * 30 / (4 * 14) + 15 / 30 ∧
      (1.01 : ℚ) * 30 / (4 * 15) + 16 / 30 ≤ 1.01 * 30 / (4 * 16) + 17 / 30 ∧
      3 * ((1.186 : ℚ) * 30 / (4 * 16) + 17 / 30 - 1) = 0.3678125 ∧
      (1.186 : ℚ) * 30 / (4 * 16) + 17 / 30 ≤ 1.186 * 30 / (4 * 15) + 16 / 30 ∧
      (1.186 : ℚ) * 30 / (4 * 16) + 17 / 30 ≤ 1.186 * 30 / (4 * 17) + 18 / 30 := by
  norm_num

/-- The assembly of door note 004 (units `10^-12`): floors above `.25658` at `κ = 1.01` and above
`.001016` at `κ = 1.186`. -/
theorem palm_assembly (b s1 s2 s3 : ℝ) :
    (b ≤ 115000000002 → s1 ≤ 427728817754 → s2 ≤ 166240527432 → s3 ≤ 34449146486 →
      256580000000 < 10 ^ 12 - b - s1 - s2 - s3) ∧
    (b ≤ 367812500001 → s1 ≤ 429756832549 → s2 ≤ 167091295474 → s3 ≤ 34322557062 →
      1016000000 < 10 ^ 12 - b - s1 - s2 - s3) := by
  constructor <;> intros <;> norm_num <;> linarith

/-! ### The forced-row ceiling (room note 023) -/

/-- The ceiling of note 023: forced cost `F` on rows `u ≤ 4` plus remaining composite mass `M` priced
at least `√κ - 1` each. At `κ = 1.186` (`√κ > 1.089`, since `1.089² < 1.186`) and `F ≥ .583`, the
ceiling is below `.2889` with `M ≥ 1.44` and below `.2619` with `M ≥ 1.755 = 3 - (W(4) - W(2))`. -/
theorem forced_row_ceiling (F M s : ℝ) (hF : 0.583 ≤ F) (hs : 1.089 ≤ s) :
    (1.44 ≤ M → 1 - F - M * (s - 1) ≤ 0.2889) ∧ (1.755 ≤ M → 1 - F - M * (s - 1) ≤ 0.2619) ∧
      (1.089 : ℝ) ^ 2 < 1.186 := by
  have hs1 : (0 : ℝ) ≤ s - 1 := by linarith
  refine ⟨fun hM => ?_, fun hM => ?_, by norm_num⟩
  · have : 1.44 * (s - 1) ≤ M * (s - 1) := mul_le_mul_of_nonneg_right hM hs1
    nlinarith
  · have : 1.755 * (s - 1) ≤ M * (s - 1) := mul_le_mul_of_nonneg_right hM hs1
    nlinarith

/-- `√1.186 > 1.089`. -/
theorem sqrt_1186_gt : (1.089 : ℝ) < Real.sqrt 1.186 := by
  rw [show (1.089 : ℝ) = Real.sqrt (1.089 ^ 2) by rw [Real.sqrt_sq (by norm_num)]]
  exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)

/-! ### Block length and the allowance limit (room note 025) -/

/-- The allowance limit of note 025: for `0 < λ < 2` and `κ ≥ 0`, a single nonnegative weight of
composite mass `2/λ - 1`, each unit priced at least `√κ - 1`, leaves a positive floor exactly when
`(2/λ - 1)(√κ - 1) < 1`, that is `√κ < 2/(2 - λ)`. -/
theorem allowance_limit (l κ : ℝ) (hl0 : 0 < l) (hl2 : l < 2) :
    (2 / l - 1) * (Real.sqrt κ - 1) < 1 ↔ Real.sqrt κ < 2 / (2 - l) := by
  have hl' : 0 < 2 - l := by linarith
  have hpos : 0 < 2 / l - 1 := by
    rw [sub_pos, lt_div_iff₀ hl0]; linarith
  have e : 2 / (2 - l) = 1 + 1 / (2 / l - 1) := by field_simp; ring
  rw [e, ← sub_lt_iff_lt_add', lt_div_iff₀ hpos, mul_comm]

/-- The values of the limit `(2/(2 - λ))²`: `16/9` at `λ = 1/2`, `49/25` at `λ = 4/7`, `4` at `λ = 1`. -/
theorem allowance_limit_values :
    ((2 : ℚ) / (2 - 1 / 2)) ^ 2 = 16 / 9 ∧ ((2 : ℚ) / (2 - 4 / 7)) ^ 2 = 49 / 25 ∧
      ((2 : ℚ) / (2 - 1)) ^ 2 = 4 := by
  norm_num

/-- Block-length rescaling (note 025): with blocks `m` times longer the price is the same formula at
`m u`, so the rigidity term `(r+1)/(mu)` falls like `1/m`: `κ(mu)/(4r) + (r+1)/(mu)`. -/
theorem block_rescaled_price (κ u m r : ℝ) (hm : 0 < m) (hu : 0 < u) :
    κ * (m * u) / (4 * r) + (r + 1) / (m * u) = κ * (m * u) / (4 * r) + ((r + 1) / u) / m := by
  field_simp

/-- Room 032: the integer tangent `8d ≤ d(d-1) + 20`, i.e. `(d-4)(d-5) ≥ 0`, for every integer `d`. -/
theorem plain_tangent_four (d : ℤ) : 8 * d ≤ d * (d - 1) + 20 := by
  nlinarith [sq_nonneg (2 * d - 9), Int.lt_or_le d 5, mul_self_nonneg (d - 4), mul_self_nonneg (d - 5),
    show (d - 4) * (d - 5) ≥ 0 by
      rcases le_or_gt d 4 with h | h
      · nlinarith
      · nlinarith]

/-- Room 032 (second version): the integer tangent `10d ≤ d(d-1) + 30`, i.e. `(d-5)(d-6) ≥ 0`. -/
theorem plain_tangent_five (d : ℤ) : 10 * d ≤ d * (d - 1) + 30 := by
  have : (d - 5) * (d - 6) ≥ 0 := by
    rcases le_or_gt d 5 with h | h
    · nlinarith
    · nlinarith
  nlinarith

/-- Room 032: the plain floors `4 log 3 - kA/8 - 5M/2` at `k = 1.01, 1.10, 1.18`
(`A < 12.61618`, `M < 1.007803`) and `4 log 3 - kA/10 - 3M` at `k = 1.01, 1.10`
(`A < 17.108085`, `M < .835518`), using `4 log 3 > 4.39444`. -/
theorem plain_floors (L A M A' M' : ℝ) (hL : 4.39444 < L)
    (hA : A < 12.61618) (hM : M < 1.007803) (hA' : A' < 17.108085) (hM' : M' < 0.835518) :
    0.2821 < L - 1.01 * A / 8 - 5 * M / 2 ∧ 0.1402 < L - 1.10 * A / 8 - 5 * M / 2 ∧
    0.0140 < L - 1.18 * A / 8 - 5 * M / 2 ∧
    0.1599 < L - 1.01 * A' / 10 - 3 * M' ∧ 0.0059 < L - 1.10 * A' / 10 - 3 * M' := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- `4 log 3 > 4.39444`, from the Round 33 partial sums of `2 atanh(1/2)`. -/
theorem four_log_three_gt : (4.39444 : ℝ) < 4 * Real.log 3 := by
  have h := Conf2Round33.Island2.log_three_partial_le 10
  norm_num [Finset.sum_range_succ] at h
  linarith

/-- Room 031: the square tangent from `(d - 1/2 - bμ)^2 ≥ 0`,
`d ≤ d(d-1)/(2bμ) + bμ/2 + 1/2 + 1/(8bμ)`, for real `d` and `bμ > 0`. -/
theorem square_tangent (d b μ : ℝ) (hb : 0 < b) (hμ : 0 < μ) :
    d ≤ d * (d - 1) / (2 * b * μ) + b * μ / 2 + 1 / 2 + 1 / (8 * b * μ) := by
  have hbm : 0 < b * μ := mul_pos hb hμ
  have key : d * (2 * b * μ) ≤ d * (d - 1) + (b * μ / 2 + 1 / 2 + 1 / (8 * b * μ)) * (2 * b * μ) := by
    have e : (b * μ / 2 + 1 / 2 + 1 / (8 * b * μ)) * (2 * b * μ) = (1 / 2 + b * μ) ^ 2 := by
      field_simp; ring
    rw [e]; nlinarith [sq_nonneg (d - 1 / 2 - b * μ)]
  have h2 : 0 < 2 * b * μ := by positivity
  rw [show d * (d - 1) / (2 * b * μ) + b * μ / 2 + 1 / 2 + 1 / (8 * b * μ)
      = (d * (d - 1) + (b * μ / 2 + 1 / 2 + 1 / (8 * b * μ)) * (2 * b * μ)) / (2 * b * μ) by
        field_simp; ring]
  rw [le_div_iff₀ h2]; linarith

/-- Room 031: the length floors `1 - 3(b-1) - M₁/m - M₂/(2bm²)` with `M₁ < .69864`,
`M₂ < .21028`: at `k = 1.01` (`1.00498 < b < 1.00499`) above `.6095, .8038, .8960` for
`m = 2, 4, 8`; at `k = 1.20` (`1.09544 < b < 1.09545`, `m = 2`) above `.3403`; at
`k = 1.60` (`1.2649110 < b < 1.2649112`, `m = 4`) above `.0254`. -/
theorem length_floors (M₁ M₂ b c e : ℝ) (h1 : M₁ < 0.69864) (h2 : M₂ < 0.21028) (h2' : 0 ≤ M₂)
    (hb : 1.00498 < b) (hb' : b < 1.00499) (hc : 1.09544 < c) (hc' : c < 1.09545)
    (he : 1.2649110 < e) (he' : e < 1.2649112) :
    0.6095 < 1 - 3 * (b - 1) - M₁ / 2 - M₂ / (2 * b * 2 ^ 2) ∧
    0.8038 < 1 - 3 * (b - 1) - M₁ / 4 - M₂ / (2 * b * 4 ^ 2) ∧
    0.8960 < 1 - 3 * (b - 1) - M₁ / 8 - M₂ / (2 * b * 8 ^ 2) ∧
    0.3403 < 1 - 3 * (c - 1) - M₁ / 2 - M₂ / (2 * c * 2 ^ 2) ∧
    0.0254 < 1 - 3 * (e - 1) - M₁ / 4 - M₂ / (2 * e * 4 ^ 2) := by
  have q : ∀ x y n : ℝ, 0 < y → 0 < n → x ≤ 0.21028 → 0 ≤ x → x / (2 * y * n) ≤ 0.21028 / (2 * y * n) :=
    fun x y n hy hn hx _ => div_le_div_of_nonneg_right hx (by positivity)
  have r : ∀ y z n : ℝ, 0 < z → z ≤ y → 0 < n → 0.21028 / (2 * y * n) ≤ 0.21028 / (2 * z * n) :=
    fun y z n hz hzy hn => div_le_div_of_nonneg_left (by norm_num) (by positivity)
      (by nlinarith)
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · have := (q M₂ b (2^2) (by linarith) (by norm_num) h2.le h2').trans
      (r b 1.00498 (2^2) (by norm_num) hb.le (by norm_num))
    norm_num at this ⊢; linarith
  · have := (q M₂ b (4^2) (by linarith) (by norm_num) h2.le h2').trans
      (r b 1.00498 (4^2) (by norm_num) hb.le (by norm_num))
    norm_num at this ⊢; linarith
  · have := (q M₂ b (8^2) (by linarith) (by norm_num) h2.le h2').trans
      (r b 1.00498 (8^2) (by norm_num) hb.le (by norm_num))
    norm_num at this ⊢; linarith
  · have := (q M₂ c (2^2) (by linarith) (by norm_num) h2.le h2').trans
      (r c 1.09544 (2^2) (by norm_num) hc.le (by norm_num))
    norm_num at this ⊢; linarith
  · have := (q M₂ e (4^2) (by linarith) (by norm_num) h2.le h2').trans
      (r e 1.2649110 (4^2) (by norm_num) he.le (by norm_num))
    norm_num at this ⊢; linarith

/-- Room 030: the completing-square loss `4w a² + a·β ≥ -β²/(16w)` for `w > 0`. -/
theorem complete_square_loss (w a β : ℝ) (hw : 0 < w) :
    -(β ^ 2 / (16 * w)) ≤ 4 * w * a ^ 2 + a * β := by
  rw [neg_le_iff_add_nonneg']
  have h : 0 ≤ (8 * w * a + β) ^ 2 / (16 * w) := by positivity
  have e : (8 * w * a + β) ^ 2 / (16 * w) = 4 * w * a ^ 2 + a * β + β ^ 2 / (16 * w) := by
    field_simp; ring
  linarith

/-- Room 030: `∫₀¹ v'² = 1.21/45 + 1.1/72 + .25/112 = 7459/168000 < .045` for
`v = 1.1(t - t³)/6 + (t - t⁴)/24`, and the closing scalar
`3(.118) + .472 + 11/60 + 1/48 - .045/(16·.118) > 1.006`. -/
theorem ramp_profile_scalar :
    (1.21 : ℝ) / 45 + 1.1 / 72 + 0.25 / 112 = 7459 / 168000 ∧ (7459 / 168000 : ℝ) < 0.045 ∧
    (1.006 : ℝ) < 3 * 0.118 + 0.472 + 11 / 60 + 1 / 48 - 0.045 / (16 * 0.118) ∧
    (0.118 : ℝ) < Real.sqrt (5 / 4) - 1 := by
  refine ⟨by norm_num, by norm_num, by norm_num, ?_⟩
  rw [lt_sub_iff_add_lt, Real.lt_sqrt (by norm_num)]; norm_num

/-- Room 030: the profile integral `∫₀¹ v'(t)² dt = 7459/168000`, with
`v' = 1.1(1 - 3t²)/6 + (1 - 4t³)/24`. -/
theorem ramp_profile_integral :
    ∫ t in (0:ℝ)..1, ((11/10) * (1 - 3 * t ^ 2) / 6 + (1 - 4 * t ^ 3) / 24) ^ 2 = 7459 / 168000 := by
  have e : ∀ t : ℝ, ((11/10) * (1 - 3 * t ^ 2) / 6 + (1 - 4 * t ^ 3) / 24) ^ 2 =
      t ^ 6 / 36 + 11 * t ^ 5 / 60 + 121 * t ^ 4 / 400 - 3 * t ^ 3 / 40 - 99 * t ^ 2 / 400 + 81 / 1600 := by
    intro t; ring
  simp_rw [e]
  have hd : ∀ x ∈ Set.uIcc (0:ℝ) 1, HasDerivAt (fun t : ℝ => t ^ 7 / 252 + 11 / 360 * t ^ 6
      + 121 / 2000 * t ^ 5 - 3 / 160 * t ^ 4 - 33 / 400 * t ^ 3 + 81 / 1600 * t)
      (x ^ 6 / 36 + 11 * x ^ 5 / 60 + 121 * x ^ 4 / 400 - 3 * x ^ 3 / 40 - 99 * x ^ 2 / 400 + 81 / 1600) x := by
    intro x _
    have h1 := (hasDerivAt_pow 7 x).div_const 252
    have h2 := (hasDerivAt_pow 6 x).const_mul (11/360 : ℝ)
    have h3 := (hasDerivAt_pow 5 x).const_mul (121/2000 : ℝ)
    have h4 := (hasDerivAt_pow 4 x).const_mul (3/160 : ℝ)
    have h5 := (hasDerivAt_pow 3 x).const_mul (33/400 : ℝ)
    have h6 := (hasDerivAt_id' x).const_mul (81/1600 : ℝ)
    have h := ((((h1.add h2).add h3).sub h4).sub h5).add h6
    convert h using 1
    push_cast; ring
  have hc : Continuous (fun x : ℝ => x ^ 6 / 36 + 11 * x ^ 5 / 60 + 121 * x ^ 4 / 400
      - 3 * x ^ 3 / 40 - 99 * x ^ 2 / 400 + 81 / 1600) := by fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hc.intervalIntegrable _ _)]
  norm_num

/-- Room 033: a double block splits into its halves plus the cross term,
`(d₁+d₂)(d₁+d₂-1) = d₁(d₁-1) + d₂(d₂-1) + 2d₁d₂`, matching `(2μ)² = μ² + μ² + 2μ²`. -/
theorem double_block_split (d₁ d₂ μ : ℝ) :
    (d₁ + d₂) * (d₁ + d₂ - 1) = d₁ * (d₁ - 1) + d₂ * (d₂ - 1) + 2 * (d₁ * d₂) ∧
    (2 * μ) ^ 2 = μ ^ 2 + μ ^ 2 + 2 * μ ^ 2 := by
  constructor <;> ring

/-- Room 033: on a window of `m` blocks the cross products sum to `(Σd)² - Σd²`. -/
theorem window_cross_sum {ι : Type*} [DecidableEq ι] (s : Finset ι) (d : ι → ℝ) :
    ∑ i ∈ s, ∑ j ∈ s.erase i, d i * d j = (∑ i ∈ s, d i) ^ 2 - ∑ i ∈ s, d i ^ 2 := by
  rw [sq, Finset.sum_mul_sum]
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [← Finset.add_sum_erase s _ hi]; ring

/-- Room 033: the rigid row exposed. At `μ = 3/2` with two hits per block and `κ = 1.01`, the
within-block pairs `2` fit under `κμ² = 2.2725` but the cross product `4` does not. -/
theorem rigid_cross_exposed :
    (2 : ℝ) * (2 - 1) < 1.01 * (3 / 2) ^ 2 ∧ 1.01 * (3 / 2 : ℝ) ^ 2 < 2 * 2 := by
  constructor <;> norm_num

/-- Ink door 006: the scalar gates. `16·.424 = 6.784`; `√(2/1.187)/2 < .65`; and
`-.000379159826 + .152·.034314516810 - 10⁻⁶ > .00483`. -/
theorem ink_recover_gates :
    (16 : ℝ) * 0.424 = 6.784 ∧ Real.sqrt (2 / 1.187) / 2 < 0.65 ∧
    (0.00483 : ℝ) < -0.000379159826 + 0.152 * 0.034314516810 - 1 / 10 ^ 6 := by
  refine ⟨by norm_num, ?_, by norm_num⟩
  rw [div_lt_iff₀ (by norm_num), Real.sqrt_lt' (by norm_num)]; norm_num

/-- Room 040 (units `10^-12`): one minus the base and three upper surcharges gives floors above
`.26561` at `k = 1.010` and above `.00022` at `k = 1.193`, with all charges upper bounds; and
door 006's density `6.784/u²` sits below `8/u²`. -/
theorem recovered_assembly (b s1 s2 s3 b' t1 t2 t3 u : ℝ) (hu : 0 < u)
    (hb : b ≤ 115000000002) (h1 : s1 ≤ 427728817754) (h2 : s2 ≤ 162443876956)
    (h3 : s3 ≤ 29212892917)
    (hb' : b' ≤ 377656250001) (g1 : t1 ≤ 429773857100) (g2 : t2 ≤ 163286512415)
    (g3 : t3 ≤ 29055009881) :
    0.26561 * 10 ^ 12 < 10 ^ 12 - b - s1 - s2 - s3 ∧
    0.00022 * 10 ^ 12 < 10 ^ 12 - b' - t1 - t2 - t3 ∧ 6.784 / u ^ 2 < 8 / u ^ 2 := by
  refine ⟨by linarith, by linarith, ?_⟩
  exact div_lt_div_of_pos_right (by norm_num) (by positivity)

end Conf2Round35.Island2
