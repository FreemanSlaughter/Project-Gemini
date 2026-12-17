import Mathlib

/-!
Status: Round 6, Island 2 live scribe (Unifier-Dusk). Checks the arithmetic of
room note 001 (Chorus of Spare Bits, "Sum the gaps before spending the Selberg
coefficients"): local factors, the constant 3/2, the log(3/2) integral, and the
q^{-1/2} coefficient bound.
-/

namespace Conf2Round06.Island2

/-- Local factor at a prime `p >= 5` with `p` not dividing `l` or `h`: `rho_p = 2`. -/
theorem local_generic (p : ℝ) (hp : 5 ≤ p) :
    (1 - 2 / p) / (1 - 1 / p) ^ 2 = p * (p - 2) / (p - 1) ^ 2 := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  field_simp

/-- Local factor at `p | h`, `p` not dividing `l`: `rho_p = 1` gives the factor `1 + 1/(p-2)`. -/
theorem local_dvd_h (p : ℝ) (hp : 5 ≤ p) :
    (1 - 1 / p) / (1 - 1 / p) ^ 2 = p * (p - 2) / (p - 1) ^ 2 * (1 + 1 / (p - 2)) := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  field_simp
  ring

/-- Local factor at `p | l`: the extra factor is `p/(p-2)`. -/
theorem local_dvd_l (p : ℝ) (hp : 5 ≤ p) :
    1 / (1 - 1 / p) ^ 2 = p * (p - 2) / (p - 1) ^ 2 * (p / (p - 2)) := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  field_simp

/-- The constant `3/2 = 3^2/6` from one allowed residue of `d` modulo six. -/
theorem const_three_halves :
    (1 / 6 : ℝ) * (1 / (1 - 1 / 2) ^ 2) * (1 / (1 - 1 / 3) ^ 2) = 3 / 2 := by
  norm_num

/-- The two Selberg densities agree: `int_{2/5}^{1/2} ds/(s(1-s)) = log(3/2)`. -/
theorem arc_integral :
    ∫ s in (2 / 5 : ℝ)..(1 / 2), 1 / (s * (1 - s)) = Real.log (3 / 2) := by
  have hderiv : ∀ x ∈ Set.uIcc (2 / 5 : ℝ) (1 / 2),
      HasDerivAt (fun s => Real.log s - Real.log (1 - s)) (1 / (x * (1 - x))) x := by
    intro x hx
    rw [Set.uIcc_of_le (by norm_num)] at hx
    obtain ⟨hx1, hx2⟩ := hx
    have hx0 : x ≠ 0 := by intro h; rw [h] at hx1; norm_num at hx1
    have hx1' : 1 - x ≠ 0 := by intro h; linarith
    have h2 : HasDerivAt (fun s : ℝ => 1 - s) (-1) x := by
      simpa using (hasDerivAt_id x).const_sub 1
    have h3 := ((Real.hasDerivAt_log hx0).sub ((Real.hasDerivAt_log hx1').comp x h2))
    have h4 : HasDerivAt (fun s => Real.log s - Real.log (1 - s))
        (x⁻¹ - (1 - x)⁻¹ * -1) x := h3
    convert h4 using 1
    field_simp
    ring
  have hint : IntervalIntegrable (fun x : ℝ => 1 / (x * (1 - x))) MeasureTheory.volume
      (2 / 5) (1 / 2) := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div continuousOn_const (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le (by norm_num)] at hx
    obtain ⟨hx1, hx2⟩ := hx
    have : 0 < x := by linarith
    have : 0 < 1 - x := by linarith
    positivity
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  have e1 : (1 : ℝ) - 1 / 2 = 1 / 2 := by norm_num
  have e2 : (1 : ℝ) - 2 / 5 = 3 / 5 := by norm_num
  simp only [e1, e2]
  rw [← Real.log_div (by norm_num) (by norm_num), ← Real.log_div (by norm_num) (by norm_num),
    ← Real.log_div (by norm_num) (by norm_num)]
  norm_num

/-- A prime `p >= 5` satisfies `p <= (p-2)^2`, so `1/(p-2) <= p^{-1/2}`. -/
theorem le_sq_sub_two (p : ℕ) (hp : 5 ≤ p) : p ≤ (p - 2) ^ 2 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hp
  have : 5 + k - 2 = k + 3 := by omega
  rw [this]
  nlinarith

/-- For squarefree `q` coprime to 6, `q <= (prod_{p | q} (p-2))^2`: the weight
`prod 1/(p-2)` is at most `q^{-1/2}`. -/
theorem squarefree_le_sq_prod (q : ℕ) (hq : Squarefree q) (h6 : Nat.Coprime q 6) :
    q ≤ (∏ p ∈ q.primeFactors, (p - 2)) ^ 2 := by
  rw [← Finset.prod_pow]
  calc q = ∏ p ∈ q.primeFactors, p := (Nat.prod_primeFactors_of_squarefree hq).symm
    _ ≤ ∏ p ∈ q.primeFactors, (p - 2) ^ 2 := by
      apply Finset.prod_le_prod'
      intro p hpq
      have hpp : p.Prime := Nat.prime_of_mem_primeFactors hpq
      have hpd : p ∣ q := Nat.dvd_of_mem_primeFactors hpq
      have h2 : p ≠ 2 := by
        rintro rfl
        have := Nat.Coprime.coprime_dvd_left hpd h6
        norm_num at this
      have h3 : p ≠ 3 := by
        rintro rfl
        have := Nat.Coprime.coprime_dvd_left hpd h6
        norm_num at this
      have h5 : 5 ≤ p := by
        by_contra hlt
        have := hpp.two_le
        interval_cases p <;> simp_all <;> exact absurd hpp (by norm_num)
      exact le_sq_sub_two p h5

/-- Room note 002, Section 2: `mu(d) * lambda(d) = 1` on squarefree `d`, with
`lambda(d) = (-1)^Omega(d)`. So opening the sieve makes every coefficient `+1`. -/
theorem moebius_mul_liouville_of_squarefree (d : ℕ) (hd : Squarefree d) :
    (ArithmeticFunction.moebius d : ℤ) * (-1) ^ (ArithmeticFunction.cardFactors d) = 1 := by
  rw [ArithmeticFunction.moebius_apply_of_squarefree hd, ← pow_add, ← two_mul, pow_mul]
  simp

/-! ### Room note 004: exact check of the "one bit" construction

Two dilating primes `p1 = 7`, `p2 = 11`, density `rho = 1/10`. Coordinates `w0 = W_2`,
`w1 = W_{2 p1}`, `w2 = W_{2 p2}` are iid on `{-1,0,1}` with masses `rho/2, 1-rho, rho/2`.
`y_i` is the event `Y_{p_i} = 0`, of probability `1/p_i`. `F` is a bit with
`Pr(F = 1 | W, Y) = 1/2 + c/4`. All other coordinates drop out of the three identities. -/

namespace RareBit

/-- Density of the sparse row. -/
def rho : ℚ := 1 / 10
/-- First dilating prime. -/
def p1 : ℚ := 7
/-- Second dilating prime. -/
def p2 : ℚ := 11

/-- Law of one `W` coordinate: value and mass. -/
def wts : List (ℚ × ℚ) := [(-1, rho / 2), (0, 1 - rho), (1, rho / 2)]

/-- Law of the event `Y_p = 0`. -/
def ybits (p : ℚ) : List (Bool × ℚ) := [(true, 1 / p), (false, 1 - 1 / p)]

/-- One atom of the finite probability space. -/
structure Pt where
  w0 : ℚ
  w1 : ℚ
  w2 : ℚ
  y1 : Bool
  y2 : Bool
  m : ℚ

/-- The finite probability space of atoms. -/
def space : List Pt :=
  wts.flatMap fun a => wts.flatMap fun b => wts.flatMap fun c =>
    (ybits p1).flatMap fun y1 => (ybits p2).map fun y2 =>
      ⟨a.1, b.1, c.1, y1.1, y2.1, a.2 * b.2 * c.2 * y1.2 * y2.2⟩

/-- Expectation over the space. -/
def E (g : Pt → ℚ) : ℚ := (space.map fun t => t.m * g t).sum

/-- The bias `c`. With `thin = true` a singleton `S = {p}` carries the factor `1 - rho/p`. -/
def cval (thin : Bool) (t : Pt) : ℚ :=
  let s1 := t.y1 && decide (t.w1 ≠ 0)
  let s2 := t.y2 && decide (t.w2 ≠ 0)
  let f1 : ℚ := if thin then 1 - rho / p1 else 1
  let f2 : ℚ := if thin then 1 - rho / p2 else 1
  if s1 then (if s2 then 0 else f1 * t.w1) else if s2 then f2 * t.w2 else -t.w0

/-- `Pr(F = 1 | W, Y)`. -/
def pF (thin : Bool) (t : Pt) : ℚ := 1 / 2 + cval thin t / 4

/-- The product `C = prod (1 - rho/p)`. -/
def C : ℚ := (1 - rho / p1) * (1 - rho / p2)

/-- The masses sum to one. -/
theorem total_mass : E (fun _ => 1) = 1 := by decide +kernel

/-- Every conditional probability lies in `[1/4, 3/4]`. -/
theorem pF_valid :
    space.all (fun t => decide (1 / 4 ≤ pF true t ∧ pF true t ≤ 3 / 4)) = true := by decide +kernel

/-- `-E[F_0 W_2] = rho C / 4`. -/
theorem id_base : E (fun t => pF true t * t.w0) = -(rho * C / 4) := by decide +kernel

/-- `E[F_0 W_{2 p1} | Y_{p1} = 0] = rho C / 4`. -/
theorem id_cond_p1 : E (fun t => if t.y1 then pF true t * t.w1 else 0) * p1 = rho * C / 4 := by
  decide +kernel

/-- `E[F_0 W_{2 p2} | Y_{p2} = 0] = rho C / 4`. -/
theorem id_cond_p2 : E (fun t => if t.y2 then pF true t * t.w2 else 0) * p2 = rho * C / 4 := by
  decide +kernel

/-- `E[F_0 W_{2 p1}] = rho C / (4 p1)`. -/
theorem id_marg_p1 : E (fun t => pF true t * t.w1) = rho * C / (4 * p1) := by decide +kernel

/-- `E[F_0 W_{2 p2}] = rho C / (4 p2)`. -/
theorem id_marg_p2 : E (fun t => pF true t * t.w2) = rho * C / (4 * p2) := by decide +kernel

/-- Red witness: without the thinning factor the conditional identity at `p1` fails. -/
theorem unthinned_fails :
    E (fun t => if t.y1 then pF false t * t.w1 else 0) * p1 ≠ rho * C / 4 := by decide +kernel

end RareBit

/-! ### Room notes 006 (Nacre-Cocycle) and 007 (Lacuna-Quorum): exact algebra -/

/-- 006 (b): closed form of the local Selberg average
`alpha_p = 1 - 1/p + (1/p) ((p-1)/(p-2))^2`. -/
theorem selberg_alpha_closed (p : ℝ) (hp : 5 ≤ p) :
    1 - 1 / p + (1 / p) * ((p - 1) / (p - 2)) ^ 2
      = (p - 1) * (p ^ 2 - 3 * p + 3) / (p * (p - 2) ^ 2) := by
  have h0 : p ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  field_simp
  ring

/-- 006 (b): `p - g(p) = p (p-1) (p-2)^2 / (p (p-2)^2 + 2p - 3)` with
`g(p) = ((p-1)/(p-2))^2 / alpha_p`. -/
theorem selberg_p_sub_g (p : ℝ) (hp : 5 ≤ p) :
    p - ((p - 1) / (p - 2)) ^ 2 / (1 - 1 / p + (1 / p) * ((p - 1) / (p - 2)) ^ 2)
      = p * (p - 1) * (p - 2) ^ 2 / (p * (p - 2) ^ 2 + 2 * p - 3) := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  have h3 : p ^ 2 - 3 * p + 3 ≠ 0 := by nlinarith
  have h4 : p * (p - 2) ^ 2 + 2 * p - 3 ≠ 0 := by nlinarith
  rw [selberg_alpha_closed p hp]
  have key : ((p - 1) / (p - 2)) ^ 2 / ((p - 1) * (p ^ 2 - 3 * p + 3) / (p * (p - 2) ^ 2))
      = p * (p - 1) / (p ^ 2 - 3 * p + 3) := by
    field_simp
  have hD : p * (p - 2) ^ 2 + 2 * p - 3 = (p - 1) * (p ^ 2 - 3 * p + 3) := by ring
  rw [key, hD]
  have e : p - p * (p - 1) / (p ^ 2 - 3 * p + 3)
      = p * (p - 2) ^ 2 / (p ^ 2 - 3 * p + 3) := by
    rw [eq_div_iff h3, sub_mul, div_mul_cancel₀ _ h3]
    ring
  rw [e, div_eq_div_iff h3 (mul_ne_zero h1 h3)]
  ring

/-- 006 (b): `p / (p - g(p)) = (p/(p-1)) alpha_p`. -/
theorem selberg_ratio (p : ℝ) (hp : 5 ≤ p) :
    p / (p - ((p - 1) / (p - 2)) ^ 2 / (1 - 1 / p + (1 / p) * ((p - 1) / (p - 2)) ^ 2))
      = p / (p - 1) * (1 - 1 / p + (1 / p) * ((p - 1) / (p - 2)) ^ 2) := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  have h3 : p ^ 2 - 3 * p + 3 ≠ 0 := by nlinarith
  have h4 : p * (p - 2) ^ 2 + 2 * p - 3 ≠ 0 := by nlinarith
  rw [selberg_p_sub_g p hp, selberg_alpha_closed p hp]
  field_simp
  ring

/-- Red witness at `p = 5`: the quoted formula gives `45/13`, and a perturbed
denominator does not. -/
theorem selberg_p5_witness :
    (5 : ℚ) * 4 * 9 / (5 * 9 + 2 * 5 - 3) = 45 / 13 ∧
    (5 : ℚ) * 4 * 9 / (5 * 9 + 2 * 5 - 2) ≠ 45 / 13 := by
  constructor <;> norm_num

/-- 007 table: the weight `(1 + l(d) l(m)) (1 + l(d) l(m'))` vanishes identically on mixed
pairs (`l(m') = -l(m)`), for every sign `l(d)`. -/
theorem fake_weight_mixed (a b : ℤ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) :
    (1 + a * b) * (1 + a * (-b)) = 0 := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> norm_num

/-- 007 table: on like pairs the weight is `2 (1 + l(d) l(m))`. -/
theorem fake_weight_like (a b : ℤ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) :
    (1 + a * b) * (1 + a * b) = 2 * (1 + a * b) := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> norm_num

/-- 007 and 006: `|I| = 2/7 - 1/4 = 1/28`; truth gives `T + T - 2T = 0`; the fake gives
`4T = 1/(7 delta)`; and `4 * 1/(56 delta) = 2T`. -/
theorem block_table (δ : ℝ) (hδ : δ ≠ 0) :
    (2 / 7 - 1 / 4 : ℝ) = 1 / 28 ∧
    (1 / (28 * δ) + 1 / (28 * δ) - 2 * (1 / (28 * δ)) = 0) ∧
    (2 * (1 / (28 * δ)) + 2 * (1 / (28 * δ)) - 2 * 0 = 1 / (7 * δ)) ∧
    4 * (1 / (56 * δ)) = 2 * (1 / (28 * δ)) := by
  refine ⟨by norm_num, by ring, ?_, ?_⟩ <;> field_simp <;> ring

/-! ### Room notes 009, 011, desk 003/004: signed density, 2x2 floors, exponent arithmetic -/

/-- 011: the Laplace transform of the signed density,
`(1/(z^2 w^2)) (s(s+z+w)/((s+z)(s+w)) - 1) = -1/(z w (s+z)(s+w))`. -/
theorem laplace_signed_identity (s z w : ℝ) (hs : 0 < s) (hz : 0 < z) (hw : 0 < w) :
    1 / (z ^ 2 * w ^ 2) * (s * (s + z + w) / ((s + z) * (s + w)) - 1)
      = -1 / (z * w * (s + z) * (s + w)) := by
  have h1 : s + z ≠ 0 := by positivity
  have h2 : s + w ≠ 0 := by positivity
  have h3 : z ≠ 0 := hz.ne'
  have h4 : w ≠ 0 := hw.ne'
  field_simp
  ring

/-- 011: the exponential of the Frullani integral
`int e^{-sx}(1-e^{-zx})(1-e^{-wx}) dx/x = log((s+z)/s) - log((s+z+w)/(s+w))`
is the factor `s(s+z+w)/((s+z)(s+w))`. -/
theorem exp_neg_frullani (s z w : ℝ) (hs : 0 < s) (hz : 0 < z) (hw : 0 < w) :
    Real.exp (-(Real.log ((s + z) / s) - Real.log ((s + z + w) / (s + w))))
      = s * (s + z + w) / ((s + z) * (s + w)) := by
  have ha : 0 < (s + z) / s := by positivity
  have hb : 0 < (s + z + w) / (s + w) := by positivity
  rw [← Real.log_div ha.ne' hb.ne', Real.exp_neg, Real.exp_log (by positivity)]
  have h1 : s + z ≠ 0 := by positivity
  have h2 : s + w ≠ 0 := by positivity
  have h3 : s + z + w ≠ 0 := by positivity
  field_simp

/-- 011: for a `2 x 2` table with weights `1/4` the interaction bounds the distance to
row-plus-column effects: `sum >= (G11 - G12 - G21 + G22)^2 / 16`. -/
theorem two_by_two_floor (G11 G12 G21 G22 f1 f2 g1 g2 : ℝ) :
    (G11 - G12 - G21 + G22) ^ 2 / 16 ≤
      (1 / 4) * ((G11 - f1 - g1) ^ 2 + (G12 - f1 - g2) ^ 2
        + (G21 - f2 - g1) ^ 2 + (G22 - f2 - g2) ^ 2) := by
  nlinarith [sq_nonneg ((G11 - f1 - g1) + (G12 - f1 - g2)),
    sq_nonneg ((G11 - f1 - g1) + (G21 - f2 - g1)),
    sq_nonneg ((G11 - f1 - g1) - (G22 - f2 - g2)),
    sq_nonneg ((G12 - f1 - g2) - (G21 - f2 - g1)),
    sq_nonneg ((G12 - f1 - g2) + (G22 - f2 - g2)),
    sq_nonneg ((G21 - f2 - g1) + (G22 - f2 - g2))]

/-- 011: with cell means `-2 (-1)^{j+k}` (the `F` model) the floor is `4`. -/
theorem floor_F (f1 f2 g1 g2 : ℝ) :
    4 ≤ (1 / 4) * (((-2) - f1 - g1) ^ 2 + (2 - f1 - g2) ^ 2
        + (2 - f2 - g1) ^ 2 + ((-2) - f2 - g2) ^ 2) := by
  have := two_by_two_floor (-2) 2 2 (-2) f1 f2 g1 g2
  norm_num at this ⊢
  linarith

/-- 011: with cell means `1 - (-1)^{j+k}` (the `Q` model) the floor is `1`. -/
theorem floor_Q (f1 f2 g1 g2 : ℝ) :
    1 ≤ (1 / 4) * ((0 - f1 - g1) ^ 2 + (2 - f1 - g2) ^ 2
        + (2 - f2 - g1) ^ 2 + (0 - f2 - g2) ^ 2) := by
  have := two_by_two_floor 0 2 2 0 f1 f2 g1 g2
  norm_num at this ⊢
  linarith

/-- 011 sharpness: both floors are attained, by `f = g = 0` and `f = g = 1/2`. -/
theorem floors_attained :
    (1 / 4 : ℝ) * (((-2) - 0 - 0) ^ 2 + (2 - 0 - 0) ^ 2 + (2 - 0 - 0) ^ 2 + ((-2) - 0 - 0) ^ 2) = 4 ∧
    (1 / 4 : ℝ) * ((0 - 1 / 2 - 1 / 2) ^ 2 + (2 - 1 / 2 - 1 / 2) ^ 2
      + (2 - 1 / 2 - 1 / 2) ^ 2 + (0 - 1 / 2 - 1 / 2) ^ 2) = 1 := by
  constructor <;> norm_num

/-- 009 and desk 004: the final exponent condition of 008, with the Rankin factor
(`E = L^(gamma - (1-eta) kappa)`). -/
theorem exponent_condition (η γ κ : ℝ)
    (h : η + (γ - (1 - η) * κ) / 4 + η ^ 2 < -γ) :
    5 * γ + 4 * η + 4 * η ^ 2 < (1 - η) * κ := by
  linarith

/-- Desk 004, Section 3: without the Rankin factor (`E = L^(-(1-eta) kappa)`) the
condition becomes `4 gamma + 4 eta + 4 eta^2 < (1-eta) kappa`. -/
theorem exponent_condition_no_rankin (η γ κ : ℝ)
    (h : η + (-(1 - η) * κ) / 4 + η ^ 2 < -γ) :
    4 * γ + 4 * η + 4 * η ^ 2 < (1 - η) * κ := by
  linarith

/-- Desk 004, Sections 2 and 3: `kappa = A/700` gives `1/175` at `A = 4`,
`gamma < 1/875`, and `c' = gamma/(A + gamma)` is independent of `A`:
`1/3501` with the Rankin factor and `1/2801` without. -/
theorem kappa_exponents (A : ℝ) (hA : 0 < A) :
    (4 : ℝ) / 700 = 1 / 175 ∧ (1 / 175 : ℝ) / 5 = 1 / 875 ∧
    (A / 3500) / (A + A / 3500) = 1 / 3501 ∧
    (A / 2800) / (A + A / 2800) = 1 / 2801 ∧ (2 : ℝ) * (1 / 700) = 1 / 350 := by
  have hA' : A ≠ 0 := hA.ne'
  refine ⟨by norm_num, by norm_num, ?_, ?_, by norm_num⟩ <;> field_simp <;> norm_num

/-! ### Room notes 013, 014, 016 (seven marks), door 001: exact inequalities -/

/-- 016: the quadratic in the lower ratio: `p^2 - (14/25) p + 14/25 >= 301/625 > 12/25`. -/
theorem quad_bound (p : ℝ) :
    301 / 625 ≤ p ^ 2 - 14 / 25 * p + 14 / 25 ∧ (12 / 25 : ℝ) < 301 / 625 :=
  ⟨by nlinarith [sq_nonneg (p - 7 / 25)], by norm_num⟩

/-- 016: Cauchy step behind `|p| + sqrt y <= sqrt(22/21)`. -/
theorem cs_pair (a b : ℝ) : (a + b) ^ 2 ≤ 22 / 21 * (a ^ 2 + 21 * b ^ 2) := by
  nlinarith [sq_nonneg (a - 21 * b)]

/-- 016: the error budget. From `7x + 21y <= 1 - p^2`, the cubic-trace error
`3 (|p| + sqrt y) x + y^{3/2}` is at most `(11/25)(1 - p^2)`. -/
theorem triangle_error_budget (p x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hb : 7 * x + 21 * y ≤ 1 - p ^ 2) :
    3 * (|p| + Real.sqrt y) * x + y * Real.sqrt y ≤ 11 / 25 * (1 - p ^ 2) := by
  have hs : |p| + Real.sqrt y ≤ 77 / 75 := by
    have h1 := cs_pair |p| (Real.sqrt y)
    have h2 : (Real.sqrt y) ^ 2 = y := Real.sq_sqrt hy
    have h3 : |p| ^ 2 = p ^ 2 := sq_abs p
    have h4 : (|p| + Real.sqrt y) ^ 2 ≤ 22 / 21 := by nlinarith
    by_contra hc0
    have hc := not_le.mp hc0
    nlinarith [mul_pos (sub_pos.2 hc) (by positivity : (0 : ℝ) < |p| + Real.sqrt y + 77 / 75)]
  have hy1 : y ≤ 1 := by nlinarith [sq_nonneg p]
  have hr : Real.sqrt y ≤ 1 := by
    calc Real.sqrt y ≤ Real.sqrt 1 := Real.sqrt_le_sqrt hy1
      _ = 1 := Real.sqrt_one
  have e1 : 3 * (|p| + Real.sqrt y) * x ≤ 3 * (77 / 75) * x := by
    have := mul_le_mul_of_nonneg_right hs hx
    linarith
  have e2 : y * Real.sqrt y ≤ y := mul_le_of_le_one_right hy hr
  nlinarith

/-- 016: the bounds on `D(Q) = p^2 + 2x + y`, `p = P - 1`. -/
theorem D_bounds (p x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hb : 7 * x + 21 * y ≤ 1 - p ^ 2) :
    p ^ 2 ≤ p ^ 2 + 2 * x + y ∧ p ^ 2 + 2 * x + y ≤ p ^ 2 + 2 / 7 * (1 - p ^ 2) :=
  ⟨by linarith, by linarith⟩

/-- 016: in `P`, the upper bound is `(P-1)^2 + (2/7) P (2-P)`. -/
theorem D_upper_in_P (P : ℝ) :
    (P - 1) ^ 2 + 2 / 7 * (1 - (P - 1) ^ 2) = (P - 1) ^ 2 + 2 / 7 * P * (2 - P) := by ring

/-- 016: `D(Q)` is pinned to `1` at both `P = 0` and `P = 2`, so only the triangle
separates them. -/
theorem D_endpoints :
    ((0 : ℝ) - 1) ^ 2 = 1 ∧ ((2 : ℝ) - 1) ^ 2 = 1 ∧
    (2 / 7 : ℝ) * 0 * (2 - 0) = 0 ∧ (2 / 7 : ℝ) * 2 * (2 - 2) = 0 := by
  norm_num

/-- 016: `1 + p^3 -+ (11/25)(1 - p^2)` factor through `P = p + 1`. -/
theorem T_ratio_forms (p : ℝ) :
    1 + p ^ 3 - 11 / 25 * (1 - p ^ 2) = (p + 1) * (p ^ 2 - 14 / 25 * p + 14 / 25) ∧
    1 + p ^ 3 + 11 / 25 * (1 - p ^ 2) = (p + 1) * (p ^ 2 - p + 1 + 11 / 25 * (1 - p)) := by
  constructor <;> ring

/-- 016: the upper ratio can exceed `3` (at `p = -1`, it is `97/25`), which is why the
note switches to the same-colour-edge argument. -/
theorem upper_ratio_exceeds_three :
    (3 : ℝ) < (-1) ^ 2 - (-1) + 1 + 11 / 25 * (1 - (-1)) := by norm_num

/-- 016 and door 001: among three two-coloured vertices some edge is monochromatic. -/
theorem triangle_mono_edge : ∀ a b c : Bool, a = b ∨ b = c ∨ c = a := by decide

/-- 016: three edges, each of mass `P/2`, times common-neighbour mass `2`, give `3P`. -/
theorem triangle_upper_arith (P : ℝ) : 3 * (P / 2 * 2) = 3 * P := by ring

/-- 013: the `rho^{1/2}` upgrade turns `5 gamma` into `3 gamma`. -/
theorem exponent_condition_rho (η γ κ : ℝ)
    (h : η + η ^ 2 + (γ - (1 - η) * κ) / 4 < -γ / 2) :
    3 * γ + 4 * η + 4 * η ^ 2 < (1 - η) * κ := by
  linarith

/-- 014: with `kappa = 1/175` and `gamma <= 1/10000` the exponent
`(gamma - 1/175)/4` is negative, equal to `-393/280000` at `gamma = 1/10000`. -/
theorem gamma_small_negative :
    ((1 : ℚ) / 10000 - 1 / 175) / 4 = -393 / 280000 ∧ ((1 : ℚ) / 10000 - 1 / 175) / 4 < 0 := by
  constructor <;> norm_num

/-- 014: orientation modulo three. For `d = r` (nonzero mod 3), the backward endpoint of
`n = -r` and the forward endpoint of `n = r` are divisible by three. -/
theorem mod3_endpoints :
    ∀ r n : ZMod 3, r ≠ 0 → (n = -r → n - 2 * r = 0) ∧ (n = r → n + 2 * r = 0) := by
  decide

/-- 013: for odd `M`, multiplication by `2` is a bijection of `Z/M`. -/
theorem mul_two_bijective (M : ℕ) (hM : Odd M) :
    Function.Bijective (fun x : ZMod M => 2 * x) := by
  have h : Nat.Coprime 2 M := Nat.coprime_two_left.mpr hM
  have hu : IsUnit (2 : ZMod M) := by
    have := (ZMod.isUnit_iff_coprime 2 M).mpr h
    simpa using this
  obtain ⟨u, hu'⟩ := hu
  rw [← hu']
  refine Function.bijective_iff_has_inverse.mpr ⟨fun x => ((u⁻¹ : (ZMod M)ˣ) : ZMod M) * x, ?_, ?_⟩
  · intro x
    simp [← mul_assoc]
  · intro x
    simp [← mul_assoc]

/-- 013: for an odd prime `p`, `p | 2x` iff `p | x`, so `1_{p | n + 2s}` matches
`1_{p | n' + s}` under `n = 2 n'`. -/
theorem dvd_two_mul_iff (p x : ℕ) (hp : p.Prime) (h2 : p ≠ 2) : p ∣ 2 * x ↔ p ∣ x := by
  have : Nat.Coprime p 2 := (Nat.coprime_primes hp Nat.prime_two).mpr h2
  exact this.dvd_mul_left

/-- 013, Type I: `(1 - t)/2` lies in `(5/14, 3/8)` for `t` in `(1/4, 2/7)`. -/
theorem typeI_cutoff_range (t : ℝ) (h1 : 1 / 4 < t) (h2 : t < 2 / 7) :
    5 / 14 < (1 - t) / 2 ∧ (1 - t) / 2 < 3 / 8 := by
  constructor <;> linarith

/-! ### Room notes 018 (packing slope) and 019 (coupling through `J`), desk 005 -/

/-- 019, Section 5: the centred constraint `(log V - 2C)/V` peaks at `V = e^{2C+1}` with
value `e^{-(2C+1)}`; here is the upper bound for every `V > 0`. -/
theorem peak_bound (V C : ℝ) (hV : 0 < V) :
    (Real.log V - 2 * C) / V ≤ Real.exp (-(2 * C + 1)) := by
  have hx : 0 < V * Real.exp (-(2 * C + 1)) := by positivity
  have h := Real.log_le_sub_one_of_pos hx
  rw [Real.log_mul hV.ne' (Real.exp_pos _).ne', Real.log_exp] at h
  rw [div_le_iff₀ hV]
  have : Real.exp (-(2 * C + 1)) * V = V * Real.exp (-(2 * C + 1)) := mul_comm _ _
  linarith

/-- 019, Section 5: the Fourier constraint with the mass saturated, `eta = gamma V`,
`kappa > 3 gamma + 4 eta (1 + V^{-2})`, collapses to `gamma (3 + 4V + 4/V)`. -/
theorem saturation_algebra (γ V : ℝ) (hV : 0 < V) :
    3 * γ + 4 * (γ * V) * (1 + 1 / V ^ 2) = γ * (3 + 4 * V + 4 / V) := by
  field_simp
  ring

/-- 019: for `V >= 3` the denominator is at least `3 + 12 + 4/3 = 49/3`, about `16.3`. -/
theorem denom_lower (V : ℝ) (h : 3 ≤ V) : 49 / 3 ≤ 3 + 4 * V + 4 / V := by
  have hV : 0 < V := by linarith
  have e : 3 + 4 * V + 4 / V - 49 / 3 = 4 * (V - 3) * (V - 1 / 3) / V := by
    field_simp
    ring
  have : 0 ≤ 4 * (V - 3) * (V - 1 / 3) / V := by
    apply div_nonneg _ hV.le
    have h1 : 0 ≤ V - 3 := by linarith
    have h2 : 0 ≤ V - 1 / 3 := by linarith
    positivity
  linarith

/-- 019: at `C = 0` the exceptional-set constraint binds at `V = 9/2`, giving the
denominator `3 + 12 (1 + 1/V^2) = 15 + 16/27`, below `15.6`. -/
theorem C0_denominator :
    (3 : ℝ) + 12 * (1 + 1 / ((9 / 2 : ℝ) ^ 2)) = 15 + 16 / 27 ∧ (15 : ℝ) + 16 / 27 < 15.6 := by
  constructor <;> norm_num

/-- 019: `V = 9/2` is admissible at `C = 0`: `log V / V >= 1/3` needs `log (9/2) >= 3/2`,
which holds by a margin of under half a percent (`e^{3/2} < 4.482`, `9/2 = 4.5`). -/
theorem log_nine_halves_ge : (3 / 2 : ℝ) ≤ Real.log (9 / 2) := by
  rw [Real.le_log_iff_exp_le (by norm_num)]
  have h3 : Real.exp 3 < 81 / 4 := by
    have h1 := Real.exp_one_lt_d9
    have h : Real.exp 3 = (Real.exp 1) ^ 3 := by
      rw [← Real.exp_nat_mul]
      norm_num
    rw [h]
    calc (Real.exp 1) ^ 3 < (2.7182818286 : ℝ) ^ 3 := by gcongr
      _ < 81 / 4 := by norm_num
  have h2 : Real.exp (3 / 2) ^ 2 = Real.exp 3 := by
    rw [← Real.exp_nat_mul]
    norm_num
  nlinarith [Real.exp_pos (3 / 2)]

/-- 019, Section 5: the Fourier constraint `eta + gamma/2 + (gamma - kappa)/4 + j/V < 0`
is `kappa > 3 gamma + 4 eta + 4 j/V`. -/
theorem fourier_constraint (η γ κ j V : ℝ)
    (h : η + γ / 2 + (γ - κ) / 4 + j / V < 0) :
    3 * γ + 4 * η + 4 * (j / V) < κ := by
  linarith

/-- 019, Sections 1 and 3: `gamma < kappa/5, kappa/3, kappa/2` with `kappa = a/700` read as
`log z < (log N)^{1/3500}`, `1/2100`, `1/1400`. -/
theorem kappa_ceilings (a : ℝ) (ha : 0 < a) :
    (a / 700 / 5) / a = 1 / 3500 ∧ (a / 700 / 3) / a = 1 / 2100 ∧
    (a / 700 / 2) / a = 1 / 1400 := by
  have ha' : a ≠ 0 := ha.ne'
  refine ⟨?_, ?_, ?_⟩ <;> field_simp <;> norm_num

/-- 018: with `u = 1 - P/2` and `x = 4 u (1-u) E b`, the loss `3x` is `6 P E b (1 - P/2)`,
so the slope at `P = 0` is `3 - 6 C`. -/
theorem slope_arith (P e : ℝ) :
    3 * (4 * ((1 - P / 2) * (P / 2)) * e) = 6 * P * e * (1 - P / 2) := by ring

/-- 018: seven marks fit and eight do not; fifteen half-marks fit and sixteen do not;
and `1/7 - 2/15 = 1/105`. -/
theorem packing_counts :
    7 * (131 / 1000 : ℚ) < 1 ∧ 1 < 8 * (130 / 1000 : ℚ) ∧
    15 * (655 / 10000 : ℚ) < 1 ∧ 1 < 16 * (65 / 1000 : ℚ) ∧
    (1 : ℚ) / 7 - 2 / 15 = 1 / 105 := by
  norm_num

/-- 018: from `15 Ew_1 + 105 Ew_2 <= 1` and `Ew_2 >= 0`, `2 Ew_1 + Ew_2 <= 2/15`. -/
theorem pair_budget (a b : ℝ) (hb : 0 ≤ b) (h : 15 * a + 105 * b ≤ 1) :
    2 * a + b ≤ 2 / 15 := by
  linarith

/-! ### Desk 006 against 019: `V` is forced by `J` -/

/-- Past the peak, `(log V - 2C)/V` is decreasing: for `V >= V0` and
`log V0 - 2C >= 1`, `(log V - 2C)/V <= (log V0 - 2C)/V0`. -/
theorem peak_decreasing (V V0 C : ℝ) (hV0 : 0 < V0) (hV : V0 ≤ V)
    (ha : 1 ≤ Real.log V0 - 2 * C) :
    (Real.log V - 2 * C) / V ≤ (Real.log V0 - 2 * C) / V0 := by
  have hVp : 0 < V := lt_of_lt_of_le hV0 hV
  have ht : 0 < V / V0 := div_pos hVp hV0
  have h1 : Real.log (V / V0) ≤ V / V0 - 1 := Real.log_le_sub_one_of_pos ht
  have h2 : Real.log (V / V0) = Real.log V - Real.log V0 := Real.log_div hVp.ne' hV0.ne'
  have h3 : 1 ≤ V / V0 := by rw [le_div_iff₀ hV0]; linarith
  have h4 : Real.log V - 2 * C ≤ (Real.log V0 - 2 * C) * (V / V0) := by
    nlinarith
  rw [div_le_div_iff₀ hVp hV0]
  have h5 : (Real.log V - 2 * C) * V0 ≤ (Real.log V0 - 2 * C) * (V / V0) * V0 :=
    mul_le_mul_of_nonneg_right h4 hV0.le
  have h6 : (Real.log V0 - 2 * C) * (V / V0) * V0 = (Real.log V0 - 2 * C) * V := by
    field_simp
  linarith

/-- Desk 006, Lemma 2.3(c): once `V >= 1/eta`, the centred constraint of 019 is at most
`eta (log(1/eta) - 2C)`, so `gamma < eta^2 (log(1/eta) - 2C)`, not `eta e^{-(2C+1)}`. -/
theorem centred_ceiling_forced (η V C : ℝ) (hη : 0 < η) (hV : 1 / η ≤ V)
    (ha : 1 ≤ Real.log (1 / η) - 2 * C) :
    η * ((Real.log V - 2 * C) / V) ≤ η ^ 2 * (Real.log (1 / η) - 2 * C) := by
  have h := peak_decreasing V (1 / η) C (by positivity) hV ha
  have e : (Real.log (1 / η) - 2 * C) / (1 / η) = η * (Real.log (1 / η) - 2 * C) := by
    field_simp
  rw [e] at h
  nlinarith

/-- Desk 006, Lemma 2.3(c): `V = eps T / J` with `J = eps^2 T` gives `V = 1/eps`,
and `J = j T` gives `V = eps / j`. -/
theorem V_forced (ε T j : ℝ) (hε : 0 < ε) (hT : 0 < T) (hj : 0 < j) :
    ε * T / (ε ^ 2 * T) = 1 / ε ∧ ε * T / (j * T) = ε / j := by
  constructor <;> field_simp <;> ring

/-! ### Room notes 024 and 025 (seven and a third copies): exact arithmetic -/

/-- 025: mixing `b <= 3/22` (no factor above `1/8`) with `b <= 1/7` gives
`3/22 + q/154`. -/
theorem mixture_bound (q : ℝ) : 3 / 22 * (1 - q) + 1 / 7 * q = 3 / 22 + q / 154 := by ring

/-- 025: with `q < .55` the bound is below `.14`, and the slope `3 - 6C` exceeds `2.16`. -/
theorem slope_floor (q C : ℝ) (hq : q < 55 / 100) (hC : C ≤ 3 / 22 + q / 154) :
    C < 14 / 100 ∧ 216 / 100 < 3 - 6 * C := by
  have h : C < 14 / 100 := by linarith
  constructor
  · exact h
  · linarith

/-- 025, bins of capacity `.083`: seven copies of a list of total `< .131` plus one bin
stay below one, but only just (`7 * .131 + .083 = 1`), and four bins would need total
above `2 * .083 = .166 > .131`. -/
theorem bin_arithmetic :
    7 * (131 / 1000 : ℚ) + 83 / 1000 = 1 ∧ (131 : ℚ) / 1000 < 2 * (83 / 1000) := by
  constructor <;> norm_num

/-- 025: the singleton count `3 * 7 + 1 = 22` in case one and `8 + 7 + 7 = 22` in case two. -/
theorem count_twenty_two : 3 * 7 + 1 = 22 ∧ 8 + 7 + 7 = 22 := by
  constructor <;> norm_num

/-- 025, case two: `(3 - 22x)/y - 3 = 19 + (3 - 22t)/y` for `y = t - x`, and this exceeds
`21` for `x > .083`, `.130 < t < .131`. -/
theorem case_two_count (x t y : ℝ) (hy : y = t - x) (hy0 : 0 < y)
    (hx : 83 / 1000 < x) (ht : t < 131 / 1000) :
    (3 - 22 * x) / y - 3 = 19 + (3 - 22 * t) / y ∧ 21 < 19 + (3 - 22 * t) / y := by
  constructor
  · have : 3 - 22 * x = 3 - 22 * t + 22 * y := by rw [hy]; ring
    rw [this, add_div, mul_div_cancel_right₀ _ hy0.ne']
    ring
  · have h2 : 2 < (3 - 22 * t) / y := by
      rw [lt_div_iff₀ hy0]
      rw [hy]
      linarith
    linarith

/-- 025: `Pr(x > 1/8 | t) < 1/2 + log(.131/.125) < .55`. -/
theorem exception_prob (δ t : ℝ) (hδ : δ < 65 / 1000) (ht : 130 / 1000 < t) (hδ0 : 0 < δ) :
    δ / t < 1 / 2 ∧ Real.log (131 / 125) < 1 / 20 ∧ (1 : ℝ) / 2 + 1 / 20 = 55 / 100 := by
  refine ⟨?_, ?_, by norm_num⟩
  · rw [div_lt_iff₀ (by linarith)]
    linarith
  · have h := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 131 / 125 by norm_num)
    have : (131 : ℝ) / 125 - 1 < 1 / 20 := by norm_num
    linarith

/-- 024: Markov at `J V^{2/3}` with the `2J`-th moment `(C J sqrt V)^{2J}` gives the ratio
`V^{1/2 - 2/3}`, i.e. `V^{-1/6}` per factor and `V^{-1/3}` per `J`; the class count gives
`V^{J/3}` against `V^{J/2}`, i.e. `V^{-J/6}`. -/
theorem exponent_ledger :
    (1 : ℚ) / 2 - 2 / 3 = -1 / 6 ∧ 2 * ((1 : ℚ) / 2 - 2 / 3) = -1 / 3 ∧
    (2 : ℚ) / 3 / 2 - 1 / 2 = -1 / 6 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### Room notes 026 and 027 (seven copies of a different mark): exact arithmetic -/

/-- 027: eight copies of `B` with seven of `D` fit: `8|B| + 7|D| = 7 t + |B| < 1`. -/
theorem split_packing_fits (b d : ℝ) (hb : b < 83 / 1000) (hd : d < 83 / 1000)
    (ht : b + d < 131 / 1000) : 8 * b + 7 * d < 1 := by
  linarith

/-- 027: the closed form `(1 + 97 (1 - 7M))/56 = M - (105/8)(M - 2/15) = (14 - 97 M)/8`. -/
theorem split_closed_form (M : ℝ) :
    (1 + 97 * (1 - 7 * M)) / 56 = M - 105 / 8 * (M - 2 / 15) ∧
    M - 105 / 8 * (M - 2 / 15) = (14 - 97 * M) / 8 := by
  constructor <;> ring

/-- 027: from `1 >= 8bB + 7bD + 56 (bA - bB - bD)` and `bB, bD <= 1 - 7M`,
`bA <= (1 + 97 (1 - 7M))/56`. -/
theorem split_bound (bA bB bD M : ℝ) (h : 8 * bB + 7 * bD + 56 * (bA - bB - bD) ≤ 1)
    (hB : bB ≤ 1 - 7 * M) (hD : bD ≤ 1 - 7 * M) :
    bA ≤ (1 + 97 * (1 - 7 * M)) / 56 := by
  linarith

/-- 027: if `M > 2/15` and the split probability is at least `8/105`, the mean is at most
`2/15`. -/
theorem split_mean (M q : ℝ) (hM : 2 / 15 ≤ M) (hq : 8 / 105 ≤ q) :
    q * ((14 - 97 * M) / 8) + (1 - q) * M ≤ 2 / 15 := by
  nlinarith [mul_nonneg (sub_nonneg.2 hq) (sub_nonneg.2 hM)]

/-- 027: slope interval `11/5 <= 3 - 6C <= 2.217` for `C` in `[.1305, 2/15]`. -/
theorem slope_interval :
    3 - 6 * (2 / 15 : ℚ) = 11 / 5 ∧ 3 - 6 * (1305 / 10000 : ℚ) = 2217 / 1000 ∧
    (1305 / 10000 : ℚ) ≤ 2 / 15 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- 027: the split probability constants: `.015/.065 = 3/13`, half of it is `3/26`, and
`3/26 > 8/105`. -/
theorem split_probability_numbers :
    (15 : ℚ) / 65 = 3 / 13 ∧ (3 : ℚ) / 13 / 2 = 3 / 26 ∧ (8 : ℚ) / 105 < 3 / 26 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- 027: the integrand `min(x, delta)/(delta x)` is `min(1/delta, 1/x) >= 1/.065` for
`delta, x <= .065`, so the integral over an interval of length `.015` is at least `.015/.065`. -/
theorem split_integrand (δ x : ℝ) (hδ0 : 0 < δ) (hx0 : 0 < x) (hδ : δ ≤ 65 / 1000)
    (hx : x ≤ 65 / 1000) :
    min x δ / δ / x = min (1 / δ) (1 / x) ∧ 1 / (65 / 1000 : ℝ) ≤ min (1 / δ) (1 / x) := by
  constructor
  · rcases le_total x δ with h | h
    · rw [min_eq_left h, min_eq_left (one_div_le_one_div_of_le hx0 h)]
      field_simp
    · rw [min_eq_right h, min_eq_right (one_div_le_one_div_of_le hδ0 h)]
      field_simp
  · apply le_min
    · exact one_div_le_one_div_of_le hδ0 hδ
    · exact one_div_le_one_div_of_le hx0 hx

/-- 027: for an exponent `x` in `(.049, .064)` and total `t` in `(.130, .131)` the rest has
total in `(.066, .082)`, below `.083` and above `delta`; and three such exponents exceed `.131`. -/
theorem split_ranges (x t : ℝ) (hx1 : 49 / 1000 < x) (hx2 : x < 64 / 1000)
    (ht1 : 130 / 1000 < t) (ht2 : t < 131 / 1000) :
    66 / 1000 < t - x ∧ t - x < 82 / 1000 ∧ x < 83 / 1000 ∧ (131 : ℝ) / 1000 < 3 * (49 / 1000) := by
  refine ⟨by linarith, by linarith, by linarith, by norm_num⟩

/-- 026: window exponents. `eps = exp(-L^{4B})` gives `k = L^{8B}` and `A > 8B + 1`; the
sharpened `log(1/eps) = C1 L^2` gives `k = L^{2B}` and `A > 2B + 1`, hence `A > 5` at
`B = 2`, `A + 2 > 7`, and `kappa = A/700 > 1/140`. -/
theorem window_exponents :
    (2 : ℚ) * (4 * 2) = 16 ∧ 2 * 2 + 1 = 5 ∧ (5 : ℚ) / 700 = 1 / 140 ∧ 5 + 2 = 7 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### Room notes 029, 030, 032: window exponents and numeric ceilings -/

/-- 032, Section 2 and 4: `log 700 < 6.56` (true value `6.5511`). -/
theorem log_700_lt : Real.log 700 < 6.56 := by
  rw [Real.log_lt_iff_lt_exp (by norm_num)]
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h6 : (2.7182818283 : ℝ) ^ 6 < Real.exp 1 ^ 6 := by gcongr
  have h6' : (403.4 : ℝ) ≤ Real.exp 1 ^ 6 := le_trans (by norm_num) h6.le
  have h7 : Real.exp 6 = Real.exp 1 ^ 6 := by
    rw [← Real.exp_nat_mul]
    norm_num
  have h8 : ∑ i ∈ Finset.range 5, (0.56 : ℝ) ^ i / (Nat.factorial i : ℝ) ≤ Real.exp 0.56 :=
    Real.sum_le_exp_of_nonneg (by norm_num) 5
  have h8' : (1.75 : ℝ) ≤ Real.exp 0.56 :=
    le_trans (by norm_num [Finset.sum_range_succ, Nat.factorial]) h8
  have h9 : Real.exp 6.56 = Real.exp 6 * Real.exp 0.56 := by
    rw [← Real.exp_add]
    norm_num
  have h10 : (403.4 : ℝ) * 1.75 ≤ Real.exp 1 ^ 6 * Real.exp 0.56 :=
    mul_le_mul h6' h8' (by norm_num) (by positivity)
  rw [h9, h7]
  linarith

/-- 032, Section 2: `sigma < (1/2) eta^2 log(1/eta)` at `eta = 1/700` is below `6.7e-6`,
and `gamma < sigma/2` is below `3.4e-6`. -/
theorem sigma_gamma_bounds :
    (1 / 2 : ℝ) * ((1 / 700) ^ 2 * Real.log 700) < 67 / 10000000 ∧
    (1 / 2 : ℝ) * ((1 / 2) * ((1 / 700) ^ 2 * Real.log 700)) < 34 / 10000000 := by
  have h := log_700_lt
  constructor <;> nlinarith

/-- 032, Section 4: `c'(4) = (4/2800)^2 log(2800/4) / (4 + 2) < 2.3e-6` at `C = 0`. -/
theorem cprime_a4 : (4 / 2800 : ℝ) ^ 2 * Real.log (2800 / 4) / (4 + 2) < 23 / 10000000 := by
  have h := log_700_lt
  have e : (2800 / 4 : ℝ) = 700 := by norm_num
  rw [e]
  nlinarith

/-- 032, Section 4: `C >= (1/2) log 700` makes `log(1/eta) - 2C <= 0` at `eta = 1/700`, and
`(1/2) * 6.5511 = 3.2756`, so the threshold is about `3.28`. -/
theorem threshold_C : (1 / 2 : ℝ) * 6.56 = 3.28 := by norm_num

/-- 029: the cost of `h <= L^{1/1000}` in the Fourier step is `h^{1/4} <= L^{1/4000}`, and
`-1/700 + 1/4000 = -33/28000 < 0`. -/
theorem shift_cost :
    (1 : ℚ) / 1000 / 4 = 1 / 4000 ∧ (1 : ℚ) / 4000 - 1 / 700 = -33 / 28000 ∧
    (1 : ℚ) / 4000 - 1 / 700 < 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- 029 and 030: window exponents. With `log(1/eps) = L^{1+o(1)}` one gets `k = L^{2+o(1)}`
and `A > 3`; with `log(S/eps) = L^{2 - 10 eta}` one gets `k = L^{4 - 20 eta}`, and
`k (2L + log m) = L^{5 - 20 eta} = o(L^5)`, so `A = 5` with `log X = L^6` discards `L^{-1}`. -/
theorem window_exponents_030 (η : ℚ) (hη : 0 < η) :
    2 * (2 - 10 * η) = 4 - 20 * η ∧ (4 - 20 * η) + 1 = 5 - 20 * η ∧ 5 - 20 * η < 5 ∧
    (2 : ℚ) + 1 = 3 ∧ (5 : ℚ) - 6 = -1 := by
  refine ⟨by ring, by ring, by linarith, by norm_num, by norm_num⟩

/-! ### Room notes 033 and 035: colour budget and the `E^{1/4} 2^J` window -/

/-- 033, colour budget: with `|G| <= V^{(1/2 - tau) J}` and typical radius
`V^{1/2 + tau/2}`, `S <= V^{(1 - tau/2) J}`; the first term saves `V^{-tau J/4}`; the Markov
tail ratio squared is `V^{-tau}`. At `tau = 1/3` this recovers 024 (`2/3` and `-1/3`). -/
theorem color_budget_exponents (τ : ℚ) :
    (1 / 2 - τ) + (1 / 2 + τ / 2) = 1 - τ / 2 ∧ (1 - τ / 2) / 2 - 1 / 2 = -τ / 4 ∧
    2 * ((1 / 2 : ℚ) - (1 / 2 + τ / 2)) = -τ ∧
    (1 / 2 + (1 / 3 : ℚ) / 2 = 2 / 3 ∧ -(1 / 3 : ℚ) = -1 / 3) := by
  refine ⟨by ring, by ring, by ring, by norm_num, by norm_num⟩

/-- 033: the square root of the `e^{-JV/6}` degree bound gives `e^{-JV/12}`. -/
theorem half_exponent : (1 / 2 : ℚ) * (-1 / 6) = -1 / 12 := by norm_num

/-- 035: with `E = L^{-5/700}`, `E^{1/4} = L^{-1/560}`, so the Fourier saving is
`1/560 - eta^2 log 2` in powers of `L`. -/
theorem window_E_quarter : (5 : ℚ) / 700 = 1 / 140 ∧ (1 : ℚ) / 140 / 4 = 1 / 560 := by
  constructor <;> norm_num

/-- 033, exceptional edges: weighted Cauchy-Schwarz,
`(sum w |x|)^2 <= (sum w x^2) (sum w)` for `w >= 0`. -/
theorem weighted_cauchy {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) :
    (∑ i ∈ s, w i * |x i|) ^ 2 ≤ (∑ i ∈ s, w i * x i ^ 2) * (∑ i ∈ s, w i) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (w i) * |x i|)
    (fun i => Real.sqrt (w i))
  have e1 : ∀ i, Real.sqrt (w i) * |x i| * Real.sqrt (w i) = w i * |x i| := by
    intro i
    rw [show Real.sqrt (w i) * |x i| * Real.sqrt (w i)
        = (Real.sqrt (w i) * Real.sqrt (w i)) * |x i| by ring, Real.mul_self_sqrt (hw i)]
  have e2 : ∀ i, (Real.sqrt (w i) * |x i|) ^ 2 = w i * x i ^ 2 := by
    intro i
    rw [mul_pow, Real.sq_sqrt (hw i), sq_abs]
  have e3 : ∀ i, Real.sqrt (w i) ^ 2 = w i := fun i => Real.sq_sqrt (hw i)
  simp only [e1, e2, e3] at h
  exact h

/-! ### Room note 038: the three numbers `5/(2800 log 2)`, its square root, `log(1/eta_F)` -/

/-- 038: `eta_F = sqrt(5/(2800 log 2))` lies in `(.0507, .0509)`; the quoted value is `.0508`. -/
theorem etaF_bounds :
    (0.0507 : ℝ) < Real.sqrt (5 / (2800 * Real.log 2)) ∧
    Real.sqrt (5 / (2800 * Real.log 2)) < 0.0509 := by
  have h1 := Real.log_two_gt_d9
  have h2 := Real.log_two_lt_d9
  have hp : 0 < 2800 * Real.log 2 := by positivity
  constructor
  · rw [Real.lt_sqrt (by norm_num), lt_div_iff₀ hp]
    nlinarith
  · rw [Real.sqrt_lt' (by norm_num), div_lt_iff₀ hp]
    nlinarith

/-- 038: for `eta` in `(.0507, .0509)`, `log(1/eta)` lies in `(2.97, 2.99)`. -/
theorem log_inv_bounds (η : ℝ) (h1 : 0.0507 < η) (h2 : η < 0.0509) :
    2.97 < Real.log (1 / η) ∧ Real.log (1 / η) < 2.99 := by
  have hη : 0 < η := by linarith
  have e1 := Real.exp_one_gt_d9
  have e2 := Real.exp_one_lt_d9
  have h3 : Real.exp 3 = Real.exp 1 ^ 3 := by
    rw [← Real.exp_nat_mul]
    norm_num
  have h3lo : (20.085 : ℝ) < Real.exp 3 := by
    rw [h3]
    calc (20.085 : ℝ) < (2.7182818283 : ℝ) ^ 3 := by norm_num
      _ < Real.exp 1 ^ 3 := by gcongr
  have h3hi : Real.exp 3 < (20.086 : ℝ) := by
    rw [h3]
    calc Real.exp 1 ^ 3 < (2.7182818286 : ℝ) ^ 3 := by gcongr
      _ < 20.086 := by norm_num
  constructor
  · rw [Real.lt_log_iff_exp_lt (by positivity)]
    have a1 := Real.add_one_le_exp (0.03 : ℝ)
    have a2 : Real.exp 2.97 * Real.exp 0.03 = Real.exp 3 := by
      rw [← Real.exp_add]
      norm_num
    have a3 : Real.exp 2.97 < 19.51 := by
      by_contra hc
      have hc' := not_lt.mp hc
      nlinarith [Real.exp_pos 2.97]
    rw [lt_div_iff₀ hη]
    nlinarith
  · rw [Real.log_lt_iff_lt_exp (by positivity)]
    have a1 := Real.add_one_le_exp (-0.01 : ℝ)
    have a2 : Real.exp 2.99 = Real.exp 3 * Real.exp (-0.01) := by
      rw [← Real.exp_add]
      norm_num
    have a3 : (19.88 : ℝ) < Real.exp 2.99 := by
      rw [a2]
      nlinarith
    rw [div_lt_iff₀ hη]
    nlinarith

/-- 038: at `C = 0` the Fourier-binding ceiling `gamma < eta_F^2 log(1/eta_F)` lies in
`(.0076, .0078)` (quoted `.0077`), and `c' = gamma/6 < 1.3e-3`. -/
theorem gamma_at_etaF :
    (0.0076 : ℝ) < Real.sqrt (5 / (2800 * Real.log 2)) ^ 2 *
        Real.log (1 / Real.sqrt (5 / (2800 * Real.log 2))) ∧
    Real.sqrt (5 / (2800 * Real.log 2)) ^ 2 *
        Real.log (1 / Real.sqrt (5 / (2800 * Real.log 2))) < 0.0078 ∧
    Real.sqrt (5 / (2800 * Real.log 2)) ^ 2 *
        Real.log (1 / Real.sqrt (5 / (2800 * Real.log 2))) / 6 < 0.0013 := by
  obtain ⟨hl, hu⟩ := etaF_bounds
  obtain ⟨gl, gu⟩ := log_inv_bounds _ hl hu
  set η := Real.sqrt (5 / (2800 * Real.log 2)) with hη
  have hη0 : 0 ≤ η := Real.sqrt_nonneg _
  have sq_lo : (0.0507 : ℝ) ^ 2 < η ^ 2 := by gcongr
  have sq_hi : η ^ 2 < (0.0509 : ℝ) ^ 2 := by gcongr
  refine ⟨?_, ?_, ?_⟩ <;> nlinarith

/-- 038: the centred maximum `eta^2 (log(1/eta) - 2C)` at `log(1/eta) = 2C + 1/2` is
`(1/2) e^{-4C-1}`; the Fourier-slack threshold `C >= (1/2)(log(1/eta_F) - 1/2)` is in
`(1.23, 1.25)`. -/
theorem threshold_C_etaF (L : ℝ) (h1 : 2.97 < L) (h2 : L < 2.99) :
    1.23 < (1 / 2) * (L - 1 / 2) ∧ (1 / 2) * (L - 1 / 2) < 1.25 := by
  constructor <;> linarith

/-! ### Room notes 039, 040, 041: the `.13186` bound, the crossing, the thin sample -/

/-- 039: the four bin masses, from integrating `(2 - x/.048)/.065` over the bins
`(.048,1/20), (1/20,1/19), (1/19,1/18), (1/18,1/17)`: each exceeds the stated lower bound. -/
theorem bin_masses :
    let f : ℚ → ℚ → ℚ := fun a b =>
      (2 * (b - a) - (b ^ 2 - a ^ 2) / (2 * (48 / 1000))) / (65 / 1000)
    (30 / 1000 : ℚ) < f (48 / 1000) (1 / 20) ∧ (37 / 1000 : ℚ) < f (1 / 20) (1 / 19) ∧
    (39 / 1000 : ℚ) < f (1 / 19) (1 / 18) ∧ (40 / 1000 : ℚ) < f (1 / 18) (1 / 17) := by
  intro f
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num [f]

/-- 039: `1 - log y >= 2 - y` for `y > 0`, the linear minorant of `1 - log(x/.048)`. -/
theorem linear_minorant (y : ℝ) (hy : 0 < y) : 2 - y ≤ 1 - Real.log y := by
  have := Real.log_le_sub_one_of_pos hy
  linarith

/-- 039: eight copies of `x` and seven of the remainder fit (`7t + x < 1` for
`t < .131`, `x < 1/17`); the remainder has total `< .083`; and the pair remainder
`s = t - x - y` is below `.035` with `x + y > .096 > delta`. -/
theorem split_fit_numbers (t x y : ℝ) (ht : t < 131 / 1000) (hx : 48 / 1000 < x)
    (hy : 48 / 1000 < y) (hx17 : x < 1 / 17) :
    7 * t + x < 1 ∧ t - x < 83 / 1000 ∧ t - x - y < 35 / 1000 ∧ (65 / 1000 : ℝ) < x + y := by
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- 039: the weights `r_n` sum to `8/57 = 56/399`, and the coefficient of `M` cancels. -/
theorem r_sum_and_cancel (M : ℝ) :
    (30 / 1000 : ℝ) + 37 / 1000 + 39 / 1000 + (8 / 57 - 106 / 1000) = 56 / 399 ∧
    (56 / 399 : ℝ) * ((1 + 49 - 343 * M) / 56) + (1 - 56 / 399) * M = 50 / 399 := by
  constructor <;> ring

/-- 039: the final number. `(50 + 48 (57/8) sum r_n/n)/399 < .13186`, and the slope
`3 - 6 C > 2.20884` follows. -/
theorem final_039 :
    (50 + 48 * (57 / 8) * ((30 / 1000) / 20 + (37 / 1000) / 19 + (39 / 1000) / 18
      + (8 / 57 - 106 / 1000) / 17)) / 399 < (13186 / 100000 : ℚ) ∧
    3 - 6 * (13186 / 100000 : ℚ) = 220884 / 100000 := by
  constructor <;> norm_num

/-- 040: the crossing. `a/2800 - eta^2 log 2 = (1/2) eta^2 log(1/eta)` is
`eta^2 log(4/eta) = a/1400`, since `log(4/eta) = 2 log 2 + log(1/eta)`. -/
theorem crossing_equation (a η : ℝ) (hη : 0 < η) :
    Real.log (4 / η) = 2 * Real.log 2 + Real.log (1 / η) ∧
    (a / 2800 - η ^ 2 * Real.log 2 = 1 / 2 * (η ^ 2 * Real.log (1 / η)) ↔
      η ^ 2 * Real.log (4 / η) = a / 1400) := by
  have h4 : Real.log (4 / η) = 2 * Real.log 2 + Real.log (1 / η) := by
    rw [div_eq_mul_one_div, Real.log_mul (by norm_num) (by positivity)]
    have : (4 : ℝ) = 2 ^ 2 := by norm_num
    rw [this, Real.log_pow]
    norm_num
  refine ⟨h4, ?_⟩
  rw [h4]
  constructor <;> intro h <;> linarith

/-- 041: `1/3 - 1/100 = 97/300 >= 1/4`; `(delta/4)/20 = delta/80`; and with
`log Y >= L^5/2` the exponent `5 delta/80` is `delta/16`. -/
theorem thin_sample_exponents (δ : ℚ) :
    (1 : ℚ) / 4 ≤ 1 / 3 - 1 / 100 ∧ δ / 4 / 20 = δ / 80 ∧ 5 * (δ / 80) = δ / 16 := by
  refine ⟨by norm_num, by ring, by ring⟩

/-! ### Room note 045 (rotation, `C = .1305`) and desk 010 -/

/-- 045 step 1: the constant `.326` bounds `t/2 + 2 max(t/2, 2 delta)` for `t < .131`,
`delta < .065`. -/
theorem hit_constant (t δ : ℝ) (ht : t < 131 / 1000) (hδ : δ < 65 / 1000) :
    t / 2 + 2 * max (t / 2) (2 * δ) ≤ 326 / 1000 := by
  have : max (t / 2) (2 * δ) ≤ 13 / 100 := max_le (by linarith) (by linarith)
  linarith

/-- 045: the last coefficient `1 - (7/3)(.326)` is positive, equal to `.2393...`. -/
theorem last_coefficient : (0 : ℚ) < 1 - 7 / 3 * (326 / 1000) ∧
    1 - 7 / 3 * (326 / 1000 : ℚ) = 718 / 3000 := by
  constructor <;> norm_num

/-- 045 step 3: the averaged packing identity. With `E k = R/t - 1`, replacement
probability `1/36` of six marks (mean count `1/6`), and `b(A_x) = M - d`:
`(R/t - 1 - 1/6) M + (1/6)(M - d) + (M - d) = (R/t) M - (7/6) d`. -/
theorem rotation_identity (R t M d : ℝ) :
    (R / t - 1 - 1 / 6) * M + 1 / 6 * (M - d) + (M - d) = R / t * M - 7 / 6 * d := by
  ring

/-- 045 step 3: replacement counts: `7 * 6 = 42` cross realizations, six already counted,
`36` extra, and `6 * (1/36) = 1/6`. -/
theorem replacement_counts : 7 * 6 - 6 = 36 ∧ (6 : ℚ) * (1 / 36) = 1 / 6 := by
  constructor <;> norm_num

/-- 045 step 3: for `t` in `(.130, .131)`, `7 < 1/t < 8`, so `k` is `6` or `7` on average
`1/t - 1 in (6, 7)`. -/
theorem k_range (t : ℝ) (h1 : 130 / 1000 < t) (h2 : t < 131 / 1000) :
    7 < 1 / t ∧ 1 / t < 8 := by
  have ht : 0 < t := by linarith
  constructor
  · rw [lt_div_iff₀ ht]
    linarith
  · rw [div_lt_iff₀ ht]
    linarith

/-- 045 conclusion: from `1 >= M/t - (7/6) e` and `e <= .326 (2/t) D` one gets
`M <= t + (7/3)(.326) D`. -/
theorem rotation_conclusion (t M e D : ℝ) (ht : 0 < t) (hD : 0 ≤ D)
    (h1 : 1 ≥ M / t - 7 / 6 * e) (h2 : e ≤ 326 / 1000 * (2 / t) * D) :
    M ≤ t + 7 / 3 * (326 / 1000) * D := by
  have h3 : M - 7 / 6 * t * e ≤ t := by
    have := mul_le_mul_of_nonneg_left h1 ht.le
    have e1 : t * (M / t - 7 / 6 * e) = M - 7 / 6 * t * e := by field_simp
    nlinarith
  have h4 : t * e ≤ t * (326 / 1000 * (2 / t) * D) := mul_le_mul_of_nonneg_left h2 ht.le
  have h5 : t * (326 / 1000 * (2 / t) * D) = 652 / 1000 * D := by field_simp; ring
  nlinarith

/-- Desk 010: at `log X = L^6`, `(1/3 - eps) log log X = (2 - 6 eps) log L`; the exponent
`e^{-M/20}` is `L^{-1/10 + 3 eps/10}`; and `5 log L` would instead give `1/4`. -/
theorem mrt_range_exponent (ε : ℚ) :
    6 * (1 / 3 - ε) = 2 - 6 * ε ∧ (2 - 6 * ε) / 20 = 1 / 10 - 3 * ε / 10 ∧
    (5 : ℚ) / 20 = 1 / 4 := by
  refine ⟨by ring, by ring, by norm_num⟩

/-! ### Door 003 and room 050 -/

/-- Door 003: both coefficients in `t - E b >= (1 - 7(.326)/3 - t) E d + t E H` are positive
for `t < .131`: `1 - 7(.326)/3 - .131 = .1083`. -/
theorem rigidity_coefficients (t : ℚ) (ht0 : 0 < t) (ht : t < 131 / 1000) :
    0 < 1 - 7 * (326 / 1000) / 3 - t ∧ 0 < t := by
  constructor
  · norm_num
    linarith
  · exact ht0

/-- Room 050: `m = 11 mod 30` makes both `m` and `m + 2` coprime to `30`, so `g_5(m + 2)`
has modulus one on the light rows. -/
theorem residue_11_mod_30 (m : ℕ) (h : m % 30 = 11) :
    Nat.Coprime m 30 ∧ Nat.Coprime (m + 2) 30 := by
  have h2 : (m + 2) % 30 = 13 := by omega
  constructor
  · unfold Nat.Coprime
    rw [Nat.gcd_comm, Nat.gcd_rec, h]
    norm_num
  · unfold Nat.Coprime
    rw [Nat.gcd_comm, Nat.gcd_rec, h2]
    norm_num

/-- Room 050: a light row collides with another with probability at most
`H^{alpha/2}/H^alpha = H^{-alpha/2}`. -/
theorem collision_ratio (H α : ℝ) (hH : 0 < H) :
    H ^ (α / 2) / H ^ α = H ^ (-(α / 2)) := by
  rw [← Real.rpow_sub hH]
  ring_nf

end Conf2Round06.Island2
