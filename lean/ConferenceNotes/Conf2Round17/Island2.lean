import Mathlib

/-!
# Conference 2, Round 17, Island 2 (live Lean scribe `@unifier-dusk`)

Forward theorems on the negative-triple-budget extremizer of R16 I2 072.
-/

namespace Conf2Round17.Island2

/-- The extremal value `e(k, b) = (1 - (k-2) b / 2) / (k (k-1))` of R16 I2 072. -/
noncomputable def eBud (k b : ℝ) : ℝ := (1 - (k - 2) * b / 2) / (k * (k - 1))

/-- The top of the admissible budget range: `b_max = 1 / (k^2 - k/2 - 1)` (R16 I2 054). -/
noncomputable def bMax (k : ℝ) : ℝ := 1 / (k ^ 2 - k / 2 - 1)

/-- Nonnegative triples cost exactly `1 / (k (k-1))` (budget `b = 0`). -/
theorem eBud_zero (k : ℝ) : eBud k 0 = 1 / (k * (k - 1)) := by
  unfold eBud; simp

/-- At the top of the budget range the signed optimum meets the unsigned one: `e(k, b_max) = b_max`. -/
theorem eBud_at_bMax (k : ℝ) (hk : 3 ≤ k) : eBud k (bMax k) = bMax k := by
  have h1 : 0 < k ^ 2 - k / 2 - 1 := by nlinarith
  have h2 : 0 < k * (k - 1) := by nlinarith
  have h3 : k ≠ 0 := by positivity
  have h4 : k - 1 ≠ 0 := by linarith
  have h5 : k ^ 2 - k / 2 - 1 ≠ 0 := h1.ne'
  unfold eBud bMax
  have hu : 1 / (k ^ 2 - k / 2 - 1) * (k ^ 2 - k / 2 - 1) = 1 := one_div_mul_cancel h5
  set u := 1 / (k ^ 2 - k / 2 - 1) with hudef
  have hkey : 1 - (k - 2) * u / 2 = k * (k - 1) * u := by linear_combination -hu
  rw [hkey]
  field_simp

/-- Each extra unit of budget lowers the cost linearly: `e` is antitone in `b` for `k >= 2`. -/
theorem eBud_anti (k b b' : ℝ) (hk : 2 ≤ k) (h : b ≤ b') : eBud k b' ≤ eBud k b := by
  have h2 : 0 < k * (k - 1) := by nlinarith
  unfold eBud
  apply div_le_div_of_nonneg_right _ h2.le
  nlinarith

/-- `k = 3`: `1/6` without budget, `2/13` at the top of the range (the numbers of 072/054). -/
theorem eBud_three : eBud 3 0 = 1 / 6 ∧ eBud 3 (bMax 3) = 2 / 13 := by
  constructor
  · unfold eBud; norm_num
  · rw [eBud_at_bMax 3 le_rfl]; unfold bMax; norm_num

/-- Triple check, one small entry `s*delta` and two middle entries: the sum
`-2 e s (1-s) + b s` lies in `[-e, b]` for `0 <= s <= 1`, `0 <= b`, `0 <= e`. -/
theorem triple_one_small (e b s : ℝ) (he : 0 ≤ e) (hb : 0 ≤ b) (hs0 : 0 ≤ s) (hs1 : s ≤ 1) :
    -e ≤ -2 * e * s * (1 - s) + b * s ∧ -2 * e * s * (1 - s) + b * s ≤ b := by
  constructor <;> nlinarith [mul_nonneg he (sq_nonneg (s - 1 / 2)), mul_nonneg hb hs0,
    mul_nonneg he (mul_nonneg hs0 (sub_nonneg.2 hs1)), mul_nonneg hb (sub_nonneg.2 hs1)]

/-- Triple check, two small entries `s delta`, `t delta` and one middle entry
(`1 <= s + t <= 2`): `-2 e (s(1-s) + t(1-t)) + b (s + t - 1)` lies in `[-e, b]`. -/
theorem triple_two_small (e b s t : ℝ) (he : 0 ≤ e) (hb : 0 ≤ b) (hs0 : 0 ≤ s) (hs1 : s ≤ 1)
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1) (hst : 1 ≤ s + t) :
    -e ≤ -2 * e * (s * (1 - s) + t * (1 - t)) + b * (s + t - 1) ∧
      -2 * e * (s * (1 - s) + t * (1 - t)) + b * (s + t - 1) ≤ b := by
  have hA : 0 ≤ e * (s * (1 - s) + t * (1 - t)) :=
    mul_nonneg he (add_nonneg (mul_nonneg hs0 (sub_nonneg.2 hs1)) (mul_nonneg ht0 (sub_nonneg.2 ht1)))
  have hB : 0 ≤ b * (s + t - 1) := mul_nonneg hb (by linarith)
  constructor
  · nlinarith [mul_nonneg he (sq_nonneg (s - 1 / 2)), mul_nonneg he (sq_nonneg (t - 1 / 2))]
  · have : b * (s + t - 1) ≤ b := by nlinarith
    nlinarith

/-! ### Corner leakage, Theorem A of room 002 (exact identity for every `f`) -/

open Finset

/-- sign of a Boolean. -/
def sg (b : Bool) : ℝ := if b then 1 else -1

/-- `D_r(f; a) = sum over sign vectors of (prod eps_i) f(sum eps_i a_i)`. -/
noncomputable def Dr (r : ℕ) (a : Fin r → ℝ) (f : ℝ → ℝ) : ℝ :=
  ∑ e : Fin r → Bool, (∏ i, sg (e i)) * f (∑ i, sg (e i) * a i)

/-- Peeling the first sign: `D_{r+1}(f;a) = sum_b sg b * D_r(f(. + sg b * a_0); a_tail)`. -/
theorem Dr_succ (r : ℕ) (a : Fin (r+1) → ℝ) (f : ℝ → ℝ) :
    Dr (r+1) a f = ∑ b : Bool, sg b * Dr r (fun i => a i.succ) (fun t => f (sg b * a 0 + t)) := by
  unfold Dr
  rw [← (Fin.consEquiv (fun _ => Bool)).sum_comp]
  rw [Fintype.sum_prod_type_right]
  simp [Fin.consEquiv, Fin.sum_univ_succ, Fin.prod_univ_succ, Finset.mul_sum, mul_assoc]
  rw [Finset.sum_add_distrib]

/-- `D_0(f) = f(0)`. -/
theorem Dr_zero (a : Fin 0 → ℝ) (f : ℝ → ℝ) : Dr 0 a f = f 0 := by
  simp [Dr]

/-- `E(x) = f(1-2x) + f(2x-1)`, symmetric about `1/2`. -/
def Ef (f : ℝ → ℝ) (x : ℝ) : ℝ := f (1 - 2 * x) + f (2 * x - 1)

/-- `M(v; a, b) = E(v) - E(v+a) - E(v+b) + E(v+a+b)`. -/
def Mf (f : ℝ → ℝ) (v a b : ℝ) : ℝ := Ef f v - Ef f (v + a) - Ef f (v + b) + Ef f (v + a + b)

/-- `E(1-x) = E(x)`. -/
theorem Ef_symm (f : ℝ → ℝ) (x : ℝ) : Ef f (1 - x) = Ef f x := by
  unfold Ef
  have h1 : 1 - 2 * (1 - x) = 2 * x - 1 := by ring
  have h2 : 2 * (1 - x) - 1 = 1 - 2 * x := by ring
  rw [h1, h2]; ring

/-- Four-prime row: `D_4(a,b,v,u) = M(0;a,b) - M(v;a,b)` when `u + v = 1 - a - b`. -/
theorem D4_step (f : ℝ → ℝ) (a b v u : ℝ) (h : u = 1 - a - b - v) :
    Dr 4 ![a, b, v, u] f = Mf f 0 a b - Mf f v a b := by
  subst h
  simp only [Dr_succ, Dr_zero, Fintype.sum_bool, sg, Mf, Ef]
  norm_num
  ring_nf

/-- Telescoping in steps of `a`: `sum_{j<N} M(ja;a,b) = E(0) - E(b) - E(Na) + E(Na+b)`. -/
theorem M_telescope (f : ℝ → ℝ) (a b : ℝ) (N : ℕ) :
    ∑ j ∈ range N, Mf f ((j : ℝ) * a) a b
      = Ef f 0 - Ef f b - Ef f ((N : ℝ) * a) + Ef f ((N : ℝ) * a + b) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    unfold Mf
    have e1 : ((n : ℝ) * a + a) = ((n + 1 : ℕ) : ℝ) * a := by push_cast; ring
    have e2 : ((n : ℝ) * a + a + b) = ((n + 1 : ℕ) : ℝ) * a + b := by push_cast; ring
    rw [e2, e1]
    ring

/-- **Theorem A** (room 002), exact for every `f`: with `N a + s + b = 1`,
`N M(0;a,b) + M(0;s,b) - 2 (E(0) - E(b)) = sum_{j<N} D_4(a, b, ja, 1-a-b-ja)`. -/
theorem corner_theorem_A (f : ℝ → ℝ) (a b s : ℝ) (N : ℕ) (hN : (N : ℝ) * a + s + b = 1) :
    (N : ℝ) * Mf f 0 a b + Mf f 0 s b - 2 * (Ef f 0 - Ef f b)
      = ∑ j ∈ range N, Dr 4 ![a, b, (j : ℝ) * a, 1 - a - b - (j : ℝ) * a] f := by
  have hstep : ∀ j ∈ range N, Dr 4 ![a, b, (j : ℝ) * a, 1 - a - b - (j : ℝ) * a] f
      = Mf f 0 a b - Mf f ((j : ℝ) * a) a b := fun j _ => D4_step f a b _ _ rfl
  rw [Finset.sum_congr rfl hstep, Finset.sum_sub_distrib, M_telescope]
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hNa : (N : ℝ) * a = 1 - b - s := by linarith
  have h1 : Ef f (1 - b - s) = Ef f (b + s) := by
    have := Ef_symm f (b + s); rwa [show 1 - (b + s) = 1 - b - s by ring] at this
  have h2 : Ef f (1 - b - s + b) = Ef f s := by
    have := Ef_symm f s; rwa [show 1 - s = 1 - b - s + b by ring] at this
  rw [hNa, h1, h2]
  unfold Mf
  simp only [zero_add]
  rw [show b + s = s + b by ring]
  ring

/-! ### Room 005: the `C^1` odd-cubic middle and the `k = 3` bump -/

/-- The even part `E(t) = 1 - (C/4)(1 - t^2)` of room 005. -/
noncomputable def Ecub (C t : ℝ) : ℝ := 1 - C / 4 * (1 - t ^ 2)

/-- Its derivative `E'(t) = (C/2) t`. -/
noncomputable def EcubD (C t : ℝ) : ℝ := C / 2 * t

/-- The odd cubic `a1 t + a3 t^3` matching `E(t0)` and `E'(t0)`: `a3 = (E' t0 - E)/(2 t0^3)`,
`a1 = E' - 3 a3 t0^2`. -/
noncomputable def a3c (C t0 : ℝ) : ℝ := (EcubD C t0 * t0 - Ecub C t0) / (2 * t0 ^ 3)

/-- The linear coefficient of the cubic. -/
noncomputable def a1c (C t0 : ℝ) : ℝ := EcubD C t0 - 3 * a3c C t0 * t0 ^ 2

/-- The odd cubic matches the value of `E` at `t0` (`C^0`). -/
theorem cubic_matches_value (C t0 : ℝ) (h : t0 ≠ 0) :
    a1c C t0 * t0 + a3c C t0 * t0 ^ 3 = Ecub C t0 := by
  unfold a1c a3c Ecub EcubD
  field_simp
  ring

/-- The odd cubic matches the slope of `E` at `t0` (`C^1`). -/
theorem cubic_matches_slope (C t0 : ℝ) :
    a1c C t0 + 3 * a3c C t0 * t0 ^ 2 = EcubD C t0 := by
  unfold a1c; ring

/-- The room's example at `theta = 2/3`, `C = 3`, `t0 = 1/3`: the cubic is `(5/4) t - (9/4) t^3`. -/
theorem cubic_example : a1c 3 (1 / 3) = 5 / 4 ∧ a3c 3 (1 / 3) = -9 / 4 := by
  unfold a1c a3c Ecub EcubD
  constructor <;> norm_num

/-- The `k = 3` middle bump of room 005: `3 (1/2 - x)(2x - 2/3) = -(1/2) g(1 - 2x)` with
`g(y) = -y + 3 y^2` (so `E = 1 - 3x(1-x)`), nonnegative on `[1/3, 1/2]`, with peak `1/24` at `x = 5/12`. -/
theorem k3_bump (x : ℝ) :
    3 * (1 / 2 - x) * (2 * x - 2 / 3) = -(1 / 2) * (-(1 - 2 * x) + 3 * (1 - 2 * x) ^ 2) := by
  ring

/-- The bump is nonnegative on `[1/3, 1/2]` and at most `1/24`, attained at `5/12`. -/
theorem k3_bump_range (x : ℝ) (h1 : 1 / 3 ≤ x) (h2 : x ≤ 1 / 2) :
    0 ≤ 3 * (1 / 2 - x) * (2 * x - 2 / 3) ∧ 3 * (1 / 2 - x) * (2 * x - 2 / 3) ≤ 1 / 24 := by
  constructor <;> nlinarith [sq_nonneg (x - 5 / 12)]

/-- The peak value at `x = 5/12`. -/
theorem k3_bump_peak : 3 * (1 / 2 - 5 / 12 : ℝ) * (2 * (5 / 12) - 2 / 3) = 1 / 24 := by norm_num

/-! ### Room 007: the corner integral `4 int_0^delta log((1-b)/(1-delta))/(1-b) db = 2 log^2 (1-delta)` -/

open intervalIntegral in
/-- For `0 < delta < 1`: `4 int_0^delta [log(1-b) - log(1-delta)]/(1-b) db = 2 (log (1-delta))^2`. -/
theorem corner_log_integral (δ : ℝ) (h0 : 0 < δ) (h1 : δ < 1) :
    ∫ b in (0 : ℝ)..δ, 4 * ((Real.log (1 - b) - Real.log (1 - δ)) / (1 - b))
      = 2 * Real.log (1 - δ) ^ 2 := by
  have hd : ∀ b ∈ Set.uIcc (0 : ℝ) δ,
      HasDerivAt (fun b : ℝ => 4 * (-(1 / 2) * Real.log (1 - b) ^ 2 + Real.log (1 - δ) * Real.log (1 - b)))
        (4 * ((Real.log (1 - b) - Real.log (1 - δ)) / (1 - b))) b := by
    intro b hb
    rw [Set.uIcc_of_le h0.le] at hb
    have hpos : 0 < 1 - b := by linarith [hb.2]
    have hl : HasDerivAt (fun b : ℝ => Real.log (1 - b)) (-1 / (1 - b)) b := by
      have := ((hasDerivAt_id b).const_sub 1).log hpos.ne'
      simpa using this
    have := (((hl.pow 2).const_mul (-(1 / 2))).add (hl.const_mul (Real.log (1 - δ)))).const_mul 4
    refine this.congr_deriv ?_
    field_simp
    ring
  have hint : IntervalIntegrable (fun b : ℝ => 4 * ((Real.log (1 - b) - Real.log (1 - δ)) / (1 - b)))
      MeasureTheory.volume 0 δ := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le h0.le]
    intro b hb
    have hpos : 0 < 1 - b := by linarith [hb.2]
    have hc : ContinuousAt (fun b : ℝ => Real.log (1 - b)) b :=
      ContinuousAt.log (continuousAt_const.sub continuousAt_id) hpos.ne'
    exact (continuousAt_const.mul ((hc.sub continuousAt_const).div
      (continuousAt_const.sub continuousAt_id) hpos.ne')).continuousWithinAt
  rw [integral_eq_sub_of_hasDerivAt hd hint]
  simp
  ring

/-! ### Theorem D of room 010 (wrap charges): `p = 1` for all `n`, and `p = 2`, `q = 5` -/

/-- Triple constraints `-e <= g x + g y + g z <= beta` for `x, y, z >= 0`, `x + y + z = 1`,
together with antisymmetry `g (1 - x) = - g x`. -/
def TripleBounds (g : ℝ → ℝ) (β e : ℝ) : Prop :=
  (∀ x y z : ℝ, 0 ≤ x → 0 ≤ y → 0 ≤ z → x + y + z = 1 → -e ≤ g x + g y + g z ∧ g x + g y + g z ≤ β) ∧
  (∀ x : ℝ, g (1 - x) = - g x)

/-- Chain along the multiples of `1/n`: `g (j/n) >= j g(1/n) - (j-1) beta` for `1 <= j <= n-1`. -/
theorem chain_multiples (g : ℝ → ℝ) (β e : ℝ) (hg : TripleBounds g β e) (n : ℕ) (hn : 2 ≤ n) :
    ∀ j : ℕ, 1 ≤ j → j ≤ n - 1 →
      (j : ℝ) * g (1 / n) - ((j : ℝ) - 1) * β ≤ g ((j : ℝ) / n) := by
  intro j hj1
  induction j, hj1 using Nat.le_induction with
  | base => intro _; simp
  | succ j hj ih =>
    intro hjn
    have hnpos : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
    have hjn' : ((j : ℝ) + 1) ≤ n - 1 + 0 := by
      have : ((j + 1 : ℕ) : ℝ) ≤ ((n - 1 : ℕ) : ℝ) := by exact_mod_cast hjn
      rw [Nat.cast_sub (by omega)] at this
      push_cast at this; linarith
    have ih' := ih (by omega)
    have hj0 : (0 : ℝ) ≤ j := Nat.cast_nonneg j
    have h1 : (0 : ℝ) ≤ (j : ℝ) / n := by positivity
    have h2 : (0 : ℝ) ≤ 1 / (n : ℝ) := by positivity
    have h3 : (0 : ℝ) ≤ 1 - ((j : ℝ) + 1) / n := by
      rw [sub_nonneg, div_le_one hnpos]; linarith
    have hsum : (j : ℝ) / n + 1 / n + (1 - ((j : ℝ) + 1) / n) = 1 := by field_simp; ring
    have ht := (hg.1 _ _ _ h1 h2 h3 hsum).2
    have hanti := hg.2 (((j : ℝ) + 1) / n)
    have : ((j + 1 : ℕ) : ℝ) / n = ((j : ℝ) + 1) / n := by push_cast; ring
    rw [this]
    push_cast
    linarith

/-- Room 072/010 at `p = 1`: `n g(1/n) <= (n-2) beta`. -/
theorem reciprocal_chain (g : ℝ → ℝ) (β e : ℝ) (hg : TripleBounds g β e) (n : ℕ) (hn : 2 ≤ n) :
    (n : ℝ) * g (1 / n) ≤ ((n : ℝ) - 2) * β := by
  have h := chain_multiples g β e hg n hn (n - 1) (by omega) le_rfl
  have hnpos : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hc : ((n - 1 : ℕ) : ℝ) = (n : ℝ) - 1 := by rw [Nat.cast_sub (by omega)]; simp
  rw [hc] at h
  have hx : ((n : ℝ) - 1) / n = 1 - 1 / n := by field_simp
  rw [hx, hg.2] at h
  linarith

/-- Theorem D at `p = 2`, `q = 5`: `g (2/5) <= (2 beta + e)/5`. -/
theorem theorem_D_two_fifths (g : ℝ → ℝ) (β e : ℝ) (hg : TripleBounds g β e) :
    g (2 / 5) ≤ (2 * β + e) / 5 := by
  have hT1 := (hg.1 (2 / 5) (2 / 5) (1 / 5) (by norm_num) (by norm_num) (by norm_num) (by norm_num)).2
  have hT2 := (hg.1 (1 / 5) (3 / 5) (1 / 5) (by norm_num) (by norm_num) (by norm_num) (by norm_num)).1
  have hA : g (3 / 5) = - g (2 / 5) := by
    have := hg.2 (2 / 5); rw [show (1 : ℝ) - 2 / 5 = 3 / 5 by norm_num] at this; exact this
  linarith

/-! ### Room 018: `Phi` in closed form -/

/-- The level identity `1 + row2 + e + p - n = F` and the even-world identity `2 row2 + 2 e = F`
give `row2 = 1 + p - n - e` (the dagger of room 018). -/
theorem row2_dagger (row2 e p n F : ℝ) (h1 : 1 + row2 + e + p - n = F) (h2 : 2 * row2 + 2 * e = F) :
    row2 = 1 + p - n - e := by linarith

/-- `Phi = (F - 2e - 2p)/row2 = 2 - 2 p / row2`. -/
theorem Phi_two_sub (row2 e p F : ℝ) (hr : 0 < row2) (h2 : 2 * row2 + 2 * e = F) :
    (F - 2 * e - 2 * p) / row2 = 2 - 2 * p / row2 := by
  have : F - 2 * e - 2 * p = 2 * row2 - 2 * p := by linarith
  rw [this]; field_simp

/-- The boxed formula: `Phi = 2 / (1 + p/(1 - e - n))` whenever `1 - e - n ≠ 0`. -/
theorem Phi_boxed (row2 e p n F : ℝ) (hr : 0 < row2) (h1 : 1 + row2 + e + p - n = F)
    (h2 : 2 * row2 + 2 * e = F) (hd : 1 - e - n ≠ 0) :
    (F - 2 * e - 2 * p) / row2 = 2 / (1 + p / (1 - e - n)) := by
  have hdag := row2_dagger row2 e p n F h1 h2
  rw [Phi_two_sub row2 e p F hr h2]
  have hden : 1 + p / (1 - e - n) ≠ 0 := by
    intro h
    have : (1 - e - n) + p = 0 := by
      have := congrArg (· * (1 - e - n)) h
      field_simp at this; linarith
    have hr' : 0 < 1 + p - n - e := by rw [← hdag]; exact hr
    linarith
  have hdp : 1 - e - n + p ≠ 0 := by
    have : 0 < 1 + p - n - e := by rw [← hdag]; exact hr
    intro h; linarith
  have e1 : row2 = 1 - e - n + p := by rw [hdag]; ring
  rw [e1]
  field_simp
  ring

/-- `Phi > 1` exactly when `2 p < row2` (the positive odd mass is under half of row 2). -/
theorem Phi_gt_one_iff (row2 p : ℝ) (hr : 0 < row2) : 1 < 2 - 2 * p / row2 ↔ 2 * p < row2 := by
  rw [show 2 - 2 * p / row2 = (2 * row2 - 2 * p) / row2 by field_simp]
  rw [lt_div_iff₀ hr]
  constructor <;> intro h <;> linarith

/-! ### Room 020: the threshold `C <= 2/(1 - delta^2)` for the two-small-entries triple -/

/-- For `d = C - 2 > 0` the two-small-entries triple sum is `C s^2/2 - d/2`; it is nonnegative for all
`s >= delta` exactly when `C (1 - delta^2) <= 2` (the break at `2/(1 - delta^2)` of room 020). -/
theorem two_small_threshold (C δ s : ℝ) (hC : 2 < C) (hδ : 0 < δ) (hs : δ ≤ s)
    (h : C * (1 - δ ^ 2) ≤ 2) : 0 ≤ C * s ^ 2 / 2 + ((C - 2) - (C - 2)) * s - (C - 2) / 2 := by
  nlinarith [mul_le_mul hs hs hδ.le (by linarith : (0 : ℝ) ≤ s)]

/-- Sharpness: at `s = delta` the sum is negative as soon as `C (1 - delta^2) > 2`. -/
theorem two_small_sharp (C δ : ℝ) (hC : 2 < C) (hδ : 0 < δ) (h : 2 < C * (1 - δ ^ 2)) :
    C * δ ^ 2 / 2 + ((C - 2) - (C - 2)) * δ - (C - 2) / 2 < 0 := by
  nlinarith

/-- The levels of room 020: `2 / (1 - delta^2)` is `9/4` at `delta = 1/3` and `32/15` at `delta = 1/4`. -/
theorem critical_values : (2 : ℝ) / (1 - (1 / 3) ^ 2) = 9 / 4 ∧ (2 : ℝ) / (1 - (1 / 4) ^ 2) = 32 / 15 := by
  constructor <;> norm_num

end Conf2Round17.Island2
