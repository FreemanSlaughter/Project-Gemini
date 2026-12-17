import Mathlib

/-!
# Round 5, Island 2: the three-atom gap and the box of room 001

Scribe: Ferrite-Sextant (`littlewood-9`).
Room note 001 (chorus-of-spare-bits): for `k` iid copies `Y_i` in `[0,1]` of one prime,
`k v + (k-1) v^2 / a^2 <= u (1 - u)` with `a = max(u, 1-u)`.
Formalized here: the three-atom identities, the gap `G (u^2 + v) >= u v`, the exact
equivalence of the box with `(k-1) v + G <= a (1-a)` given the gap, the rescaling
monotonicity, and the AND example. The reduction `E V (1-V) >= G` and the Jensen/concavity
reduction to three atoms are analytic and not formalized.
-/

namespace ConferenceNotes.Conf2Round05.Island2

/-- Mean of the three-atom law with masses `A, B, C` at `0, y, 1`, `A + B + C = 1`. -/
def mean3 (B C y : ℝ) : ℝ := B * y + C

/-- Variance of the three-atom law. -/
def var3 (B C y : ℝ) : ℝ := B * y ^ 2 + C - (B * y + C) ^ 2

/-- `G = int_0^1 F (1 - F)` for the three-atom CDF. -/
def gap3 (A B C y : ℝ) : ℝ := y * A * (1 - A) + (1 - y) * (A + B) * C

/-- `G - v = B y (1-y) (A + C)`. -/
theorem gap3_sub_var (A B C y : ℝ) (h : A + B + C = 1) :
    gap3 A B C y - var3 B C y = B * y * (1 - y) * (A + C) := by
  have hB : B = 1 - A - C := by linarith
  subst hB
  unfold gap3 var3
  ring

/-- `u (1-u) - v = B y (1-y)`. -/
theorem mean_one_sub_var (A B C y : ℝ) (h : A + B + C = 1) :
    mean3 B C y * (1 - mean3 B C y) - var3 B C y = B * y * (1 - y) := by
  have hB : B = 1 - A - C := by linarith
  subst hB
  unfold mean3 var3
  ring

/-- `u (A + C) - G = C (2u - 1 + A)`. -/
theorem mean_mul_sub_gap (A B C y : ℝ) (h : A + B + C = 1) :
    mean3 B C y * (A + C) - gap3 A B C y = C * (2 * mean3 B C y - 1 + A) := by
  have hB : B = 1 - A - C := by linarith
  subst hB
  unfold mean3 gap3
  ring

/-- The three-atom gap: `u v <= G (u^2 + v)` when `u >= 1/2`. -/
theorem three_atom_gap (A B C y : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B) (hC : 0 ≤ C)
    (hy0 : 0 ≤ y) (hy1 : y ≤ 1) (h : A + B + C = 1) (hu : 1 / 2 ≤ mean3 B C y) :
    mean3 B C y * var3 B C y
      ≤ gap3 A B C y * (mean3 B C y ^ 2 + var3 B C y) := by
  set u := mean3 B C y with hu_def
  have h1 := gap3_sub_var A B C y h
  have h2 := mean_one_sub_var A B C y h
  have h3 := mean_mul_sub_gap A B C y h
  have hupos : 0 < u := by linarith
  have hD : 0 ≤ B * y * (1 - y) := by
    have : 0 ≤ 1 - y := by linarith
    positivity
  have h4 : 0 ≤ C * (2 * u - 1 + A) := by
    have : 0 ≤ 2 * u - 1 + A := by linarith
    positivity
  have key : u * (gap3 A B C y * (u ^ 2 + var3 B C y) - u * var3 B C y)
      = u * (B * y * (1 - y)) * (C * (2 * u - 1 + A)) := by
    rw [← h3]
    have e1 : gap3 A B C y = var3 B C y + B * y * (1 - y) * (A + C) := by linarith
    have e2 : var3 B C y = u * (1 - u) - B * y * (1 - y) := by linarith
    rw [e1]
    set D := B * y * (1 - y)
    rw [e2] at *
    ring
  have : 0 ≤ u * (gap3 A B C y * (u ^ 2 + var3 B C y) - u * var3 B C y) := by
    rw [key]; positivity
  have h5 : 0 ≤ gap3 A B C y * (u ^ 2 + var3 B C y) - u * var3 B C y :=
    nonneg_of_mul_nonneg_right (by linarith) hupos
  linarith

/-- Exact equivalence: with `s = 1 + v/a^2`, `box - a(1-a) = s ((k-1) v + a v/(a^2+v) - a(1-a))`. -/
theorem box_sub_eq (a v k : ℝ) (ha : 0 < a) (hv : 0 ≤ v) :
    k * v + (k - 1) * v ^ 2 / a ^ 2 - a * (1 - a)
      = (1 + v / a ^ 2) * ((k - 1) * v + a * v / (a ^ 2 + v) - a * (1 - a)) := by
  have h1 : a ^ 2 + v ≠ 0 := by positivity
  have h2 : a ≠ 0 := ha.ne'
  field_simp
  ring

/-- The box of room 001 follows from `(k-1) v + G <= a (1-a)` and `G >= a v/(a^2+v)`. -/
theorem box_of_gap (a v k G : ℝ) (ha : 0 < a) (hv : 0 ≤ v)
    (hG : a * v / (a ^ 2 + v) ≤ G) (hmain : (k - 1) * v + G ≤ a * (1 - a)) :
    k * v + (k - 1) * v ^ 2 / a ^ 2 ≤ a * (1 - a) := by
  have e := box_sub_eq a v k ha hv
  have hs : 0 < 1 + v / a ^ 2 := by positivity
  have : (k - 1) * v + a * v / (a ^ 2 + v) - a * (1 - a) ≤ 0 := by linarith
  have : (1 + v / a ^ 2) * ((k - 1) * v + a * v / (a ^ 2 + v) - a * (1 - a)) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos hs.le this
  linarith

/-- Converse: the box at `G = a v/(a^2+v)` is equivalent to the main inequality. -/
theorem gap_of_box (a v k : ℝ) (ha : 0 < a) (hv : 0 ≤ v)
    (hbox : k * v + (k - 1) * v ^ 2 / a ^ 2 ≤ a * (1 - a)) :
    (k - 1) * v + a * v / (a ^ 2 + v) ≤ a * (1 - a) := by
  have e := box_sub_eq a v k ha hv
  have hs : 0 < 1 + v / a ^ 2 := by positivity
  by_contra hcon
  replace hcon := not_le.mp hcon
  have : 0 < (1 + v / a ^ 2) * ((k - 1) * v + a * v / (a ^ 2 + v) - a * (1 - a)) :=
    mul_pos hs (by linarith)
  linarith

/-- Rescaling step: `x v/(x^2+v)` decreases on `x >= sqrt v`. Here `v <= d^2`, `d <= a`. -/
theorem rescale_mono (a d v : ℝ) (hd : 0 < d) (hda : d ≤ a) (hv0 : 0 ≤ v) (hv : v ≤ d ^ 2) :
    a * v / (a ^ 2 + v) ≤ d * v / (d ^ 2 + v) := by
  have ha : 0 < a := lt_of_lt_of_le hd hda
  have h1 : 0 < a ^ 2 + v := by positivity
  have h2 : 0 < d ^ 2 + v := by positivity
  rw [div_le_div_iff₀ h1 h2]
  have h3 : v ≤ a * d := by nlinarith
  have : 0 ≤ v * ((a - d) * (a * d - v)) := by
    apply mul_nonneg hv0
    apply mul_nonneg (by linarith) (by linarith)
  nlinarith

/-- AND example: `u = q^k`, `Y_i = q^(k-1) 1_{E_i}`, `v = q^(2k-1) - q^(2k)`. At `k = 2` the box is attained. -/
theorem and_two_sharp (q : ℝ) (hq : 0 < q) :
    2 * (q ^ 3 - q ^ 4) + (2 - 1) * (q ^ 3 - q ^ 4) ^ 2 / (q ^ 2) ^ 2
      = q ^ 2 * (1 - q ^ 2) := by
  have : q ≠ 0 := hq.ne'
  field_simp
  ring

/-- At `k = 3` the AND example leaves slack `u(1-u) - box = q^3 (1-q)^2` in the box. -/
theorem and_three_slack (q : ℝ) (hq : 0 < q) :
    q ^ 3 * (1 - q ^ 3) - (3 * (q ^ 5 - q ^ 6) + (3 - 1) * (q ^ 5 - q ^ 6) ^ 2 / (q ^ 3) ^ 2)
      = q ^ 3 * (1 - q) ^ 2 := by
  have : q ≠ 0 := hq.ne'
  field_simp
  ring

/-- Strict slack for `0 < q < 1`: the AND example does not attain the box at `k = 3`. -/
theorem and_three_strict (q : ℝ) (hq : 0 < q) (hq1 : q < 1) :
    3 * (q ^ 5 - q ^ 6) + (3 - 1) * (q ^ 5 - q ^ 6) ^ 2 / (q ^ 3) ^ 2
      < q ^ 3 * (1 - q ^ 3) := by
  have h := and_three_slack q hq
  have : 0 < q ^ 3 * (1 - q) ^ 2 := by
    have : 0 < 1 - q := by linarith
    positivity
  linarith

/-- Room 003 section 0: points `(m0 + 2 e t, h0 + n t)` stay on `m n - 2 e h = 1`. -/
theorem lattice_line (m0 h0 e n t : ℤ) (h : m0 * n - 2 * e * h0 = 1) :
    (m0 + 2 * e * t) * n - 2 * e * (h0 + n * t) = 1 := by
  linear_combination h

/-- Room 003 section 3: the forms `2 e t + m0` and `n t + h0` have determinant `-1`. -/
theorem line_determinant (m0 h0 e n : ℤ) (h : m0 * n - 2 * e * h0 = 1) :
    (2 * e) * h0 - m0 * n = -1 := by
  linear_combination -h

/-- Room 003 section 3 (case `b = 1`): `N^2 (M^2 L^(-A) + E M L) = X^2 (L^(-A) + L/K)`
with `M N = X`, `K = M/E`. Here `a` stands for `L^(-A)`. -/
theorem bdh_scale (M N E X K L a : ℝ) (hM : 0 < M) (hE : 0 < E) (hX : M * N = X)
    (hK : K = M / E) :
    N ^ 2 * (M ^ 2 * a + E * M * L) = X ^ 2 * (a + L / K) := by
  subst hX; subst hK
  field_simp

/-- Room 003 section 3: with `E K N ~ X` the number `E N` of outer pairs is `X / K`. -/
theorem outer_pairs (E K N X : ℝ) (hK : 0 < K) (h : E * K * N = X) : E * N = X / K := by
  field_simp; linarith

/-! ### Room 004: three primes with two column values -/

/-- Majority at `s`: with `s = 1/(1+r)`, `u = 3s^2 - 2s^3`, `v = 4 s^3 (1-s)^3`, one has
`u^2 + v = (1 + 4r)/(1+r)^4`. -/
theorem maj_u_sq_add_v (r : ℝ) (hr : 0 ≤ r) :
    (3 * (1 / (1 + r)) ^ 2 - 2 * (1 / (1 + r)) ^ 3) ^ 2
        + 4 * (1 / (1 + r)) ^ 3 * (1 - 1 / (1 + r)) ^ 3
      = (1 + 4 * r) / (1 + r) ^ 4 := by
  have : (1 + r) ≠ 0 := by positivity
  field_simp
  ring

/-- Majority mean in `r`: `u = (1 + 3r)/(1+r)^3`. -/
theorem maj_u (r : ℝ) (hr : 0 ≤ r) :
    3 * (1 / (1 + r)) ^ 2 - 2 * (1 / (1 + r)) ^ 3 = (1 + 3 * r) / (1 + r) ^ 3 := by
  have : (1 + r) ≠ 0 := by positivity
  field_simp
  ring

/-- The majority polynomial inequality of room 004, for `0 <= r <= 1`. -/
theorem maj_poly (r : ℝ) (h0 : 0 ≤ r) (h1 : r ≤ 1) :
    (1 + r) ^ 3 * (1 + 4 * r) ^ 3 ≤ (1 + 3 * r) ^ 5 := by
  have e : (1 + 3 * r) ^ 5 - (1 + r) ^ 3 * (1 + 4 * r) ^ 3
      = r ^ 2 * (3 + 25 * r + 57 * r ^ 2 + 3 * r ^ 3 - 64 * r ^ 4) := by ring
  have h2 : 0 ≤ 3 + 25 * r + 57 * r ^ 2 + 3 * r ^ 3 - 64 * r ^ 4 := by
    nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0, mul_nonneg h0 (sub_nonneg.2 h1),
      mul_nonneg (mul_nonneg h0 h0) (sub_nonneg.2 h1),
      mul_nonneg (mul_nonneg (mul_nonneg h0 h0) h0) (sub_nonneg.2 h1)]
  have : 0 ≤ r ^ 2 * (3 + 25 * r + 57 * r ^ 2 + 3 * r ^ 3 - 64 * r ^ 4) := by positivity
  linarith

/-- Endpoint ratio at `r = 1`: `1000 < 1024`. -/
theorem maj_endpoint : (1 + (1 : ℝ)) ^ 3 * (1 + 4 * 1) ^ 3 < (1 + 3 * 1) ^ 5 := by norm_num

/-- Sign of the log-derivative `5/(1+3r) - 4/(1+4r) - 1/(1+r)`, cleared of denominators. -/
theorem maj_logderiv_sign (r : ℝ) :
    5 * (1 + 4 * r) * (1 + r) - 4 * (1 + 3 * r) * (1 + r) - (1 + 3 * r) * (1 + 4 * r)
      = 2 * r * (1 - 2 * r) := by ring

/-- Derivative sign on the `2u + s^3` piece:
`2 [(3s^2 - 3u) s (1-s)] - (u(2-3s) + s^3)(1-2s) = s^3 (5-4s) - (2-s) u`. -/
theorem piece_deriv_sign (s u : ℝ) :
    2 * ((3 * s ^ 2 - 3 * u) * s * (1 - s)) - (u * (2 - 3 * s) + s ^ 3) * (1 - 2 * s)
      = s ^ 3 * (5 - 4 * s) - (2 - s) * u := by ring

/-- Numerator of the derivative of `s^3 (5-4s)/(2-s)`. -/
theorem ratio_deriv_numerator (s : ℝ) :
    (15 * s ^ 2 - 16 * s ^ 3) * (2 - s) + (5 * s ^ 3 - 4 * s ^ 4)
      = 6 * s ^ 2 * (1 - s) * (5 - 2 * s) := by ring

/-- It is nonnegative on `[0,1]`, so the ratio increases. -/
theorem ratio_deriv_nonneg (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 1) :
    0 ≤ 6 * s ^ 2 * (1 - s) * (5 - 2 * s) := by
  have : 0 ≤ 1 - s := by linarith
  have : 0 ≤ 5 - 2 * s := by linarith
  positivity

/-- For `R ~ Bin(3,s)`: `E (R-1)_+ = 3s - 1 + (1-s)^3 = 3 s^2 - s^3`. -/
theorem binom_excess_one (s : ℝ) : 3 * s - 1 + (1 - s) ^ 3 = 3 * s ^ 2 - s ^ 3 := by ring

/-! ### Rooms 006, 008, 009 -/

/-- Room 006 section 2: at AND the two-copy step is an equality for every `k`:
`(p^k - p^(k+1)) + (p^(k+1) - p^(2k)) = u (1-u)` with `u = p^k`. -/
theorem and_two_copy_equality (p : ℝ) (k : ℕ) :
    (p ^ k - p ^ (k + 1)) + (p ^ (k + 1) - p ^ (2 * k)) = p ^ k * (1 - p ^ k) := by
  have : p ^ (2 * k) = p ^ k * p ^ k := by rw [two_mul, pow_add]
  rw [this]; ring

/-- Room 006 section 1 (Hoeffding levels at `k = 3`): `p^3 - p^6` splits into the single,
pair and triple levels `3p^5(1-p) + 3p^4(1-p)^2 + p^3(1-p)^3`. -/
theorem and_hoeffding_levels (p : ℝ) :
    p ^ 3 - p ^ 6 = 3 * (p ^ 5 * (1 - p)) + 3 * (p ^ 4 * (1 - p) ^ 2) + p ^ 3 * (1 - p) ^ 3 := by
  ring

/-- Room 006: the box charges `2 v^2/u^2 = 2 p^4 (1-p)^2` against the pair level at `k = 3`. -/
theorem and_box_pair_charge (p : ℝ) (hp : 0 < p) :
    2 * (p ^ 5 - p ^ 6) ^ 2 / (p ^ 3) ^ 2 = 2 * (p ^ 4 * (1 - p) ^ 2) := by
  have : p ≠ 0 := hp.ne'
  field_simp

/-- Room 006: what the box leaves unpaid is one pair level plus the triple level,
`p^4 (1-p)^2 + p^3 (1-p)^3 = p^3 (1-p)^2`. -/
theorem and_unpaid_levels (p : ℝ) :
    p ^ 4 * (1 - p) ^ 2 + p ^ 3 * (1 - p) ^ 3 = p ^ 3 * (1 - p) ^ 2 := by ring

/-- Room 008: equality at AND. `Y = c` with probability `r`, `u = r c`, so
`E Y(1-Y)/D(Y) = r c (1-c)/D(c) = u (1-c)/D(c)`. -/
theorem and_active_box_equality (r c L : ℝ) (_hD : L + (1 - L) * c ≠ 0) :
    r * (c * (1 - c) / (L + (1 - L) * c)) + (1 - r) * (0 * (1 - 0) / (L + (1 - L) * 0))
      = (r * c) * (1 - c) / (L + (1 - L) * c) := by
  ring

/-- Room 008, case `s >= r`: the coefficient `(D(c) + (k-1) L)/(k D(c))` equals
`1 - (1-L)(k-1)c/(k D(c))`, `D(c) = L + (1-L) c`. -/
theorem active_box_coeff (c L k : ℝ) (hD : L + (1 - L) * c ≠ 0) (hk : k ≠ 0) :
    1 - (1 - L) * (k - 1) * c / (k * (L + (1 - L) * c))
      = ((L + (1 - L) * c) + (k - 1) * L) / (k * (L + (1 - L) * c)) := by
  field_simp
  ring

/-- Room 008: the coefficient dominates `k L / D(c)`, i.e. `k^2 L <= D(c) + (k-1) L`, exactly when `L <= c/(k(k-1) + c)`. -/
theorem active_box_range (c L k : ℝ) (hc : 0 < c) (hk : 0 < k) (hden : 0 < k * (k - 1) + c) :
    (k ^ 2 * L ≤ (L + (1 - L) * c) + (k - 1) * L) ↔ L ≤ c / (k * (k - 1) + c) := by
  rw [le_div_iff₀ hden]
  constructor <;> intro h <;> nlinarith

/-- Room 008: `D(h) = D(c)/k` makes `L/D(h) = k L/D(c)`. -/
theorem active_box_Dh (L Dc k : ℝ) (hk : k ≠ 0) : L / (Dc / k) = k * L / Dc := by
  field_simp

/-- Room 009 item 2: the law `c, 1-2c, c` at `0, 1/2, 1` has `v = c/2`. -/
theorem three_value_var (c : ℝ) :
    c * (0 - 1 / 2) ^ 2 + (1 - 2 * c) * (1 / 2 - 1 / 2) ^ 2 + c * (1 - 1 / 2) ^ 2 = c / 2 := by
  ring

/-- Room 009 item 2: that law exceeds the trivial ceiling `u(1-u)/3 = 1/12` once `c > 1/6`. -/
theorem three_value_above_trivial (c : ℝ) (h : 1 / 6 < c) : (1 / 2) * (1 - 1 / 2) / 3 < c / 2 := by
  linarith

/-- Room 009 item 2, the quoted value `c = 0.19526`: `v = 0.09763`, above `1/12`. -/
theorem three_value_numeric : (1 / 2 : ℚ) * (1 - 1 / 2) / 3 < (19526 / 100000) / 2 := by
  norm_num

/-- Room 009 item 4: `(X/K) (log z)^(-2) * K^2 (log z)^(-4) = X K (log z)^(-6)`. -/
theorem corrected_box_scale (X K ℓ : ℝ) (hK : K ≠ 0) (hℓ : ℓ ≠ 0) :
    (X / K) * ℓ⁻¹ ^ 2 * (K ^ 2 * (ℓ⁻¹ ^ 4)) = X * K * (ℓ⁻¹) ^ 6 := by
  field_simp

/-! ### Rooms 012 and door-note 001 -/

/-- Room 012: `x_1 + x_2 + x_3 <= M + (x_1 x_2 + x_1 x_3 + x_2 x_3)/M` for `x_i` in `[0, M]`,
from `prod (1 - x_i/M) >= 0`. -/
theorem sum_le_pairs (x₁ x₂ x₃ M : ℝ) (hM : 0 < M) (h1 : 0 ≤ x₁) (h2 : 0 ≤ x₂) (h3 : 0 ≤ x₃)
    (h1M : x₁ ≤ M) (h2M : x₂ ≤ M) (h3M : x₃ ≤ M) :
    x₁ + x₂ + x₃ ≤ M + (x₁ * x₂ + x₁ * x₃ + x₂ * x₃) / M := by
  have hp : 0 ≤ (M - x₁) * (M - x₂) * (M - x₃) :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  have hx : 0 ≤ x₁ * x₂ * x₃ := by positivity
  rw [← sub_nonneg]
  have : M + (x₁ * x₂ + x₁ * x₃ + x₂ * x₃) / M - (x₁ + x₂ + x₃)
      = (M ^ 3 - M ^ 2 * (x₁ + x₂ + x₃) + M * (x₁ * x₂ + x₁ * x₃ + x₂ * x₃)) / M ^ 2 := by
    field_simp
    ring
  rw [this]
  apply div_nonneg _ (by positivity)
  nlinarith

/-- Room 012, uniform endpoint: with `s = 1 - t`, `u >= 37/40`, `g <= 6t/5`,
`eps = s^3 - u + 2g <= 3/40 - 3t/5 + 3t^2 - t^3`. -/
theorem endpoint_eps_bound (t u g : ℝ) (hu : 37 / 40 ≤ u) (hg : g ≤ 6 * t / 5) :
    (1 - t) ^ 3 - u + 2 * g ≤ 3 / 40 - 3 * t / 5 + 3 * t ^ 2 - t ^ 3 := by
  nlinarith

/-- Room 012: `M (s^2 - M) / 3 = (2/15)(s^2 - 2/5)` for both choices of `M` in the endpoint case. -/
theorem endpoint_M_value (s : ℝ) :
    (2 / 5) * (s ^ 2 - 2 / 5) / 3 = (2 / 15) * (s ^ 2 - 2 / 5) ∧
      (s ^ 2 - 2 / 5) * (s ^ 2 - (s ^ 2 - 2 / 5)) / 3 = (2 / 15) * (s ^ 2 - 2 / 5) := by
  constructor <;> ring

/-- Room 012: the excess identity
`(2/15)((1-t)^2 - 2/5) - (3/40 - 3t/5 + 3t^2 - t^3) = -(1/200 + t/3 - 43 t^2/15 + t^3)`. -/
theorem endpoint_excess_identity (t : ℝ) :
    (3 / 40 - 3 * t / 5 + 3 * t ^ 2 - t ^ 3) - (2 / 15) * ((1 - t) ^ 2 - 2 / 5)
      = -(1 / 200 + t / 3 - 43 * t ^ 2 / 15 + t ^ 3) := by ring

/-- Room 012: positivity of the excess for `0 <= t <= 1/8`. -/
theorem endpoint_excess_pos (t : ℝ) (h0 : 0 ≤ t) (h1 : t ≤ 1 / 8) :
    1 / 200 - t / 40 ≤ 1 / 200 + t / 3 - 43 * t ^ 2 / 15 + t ^ 3 ∧
      0 < 1 / 200 - t / 40 := by
  constructor
  · nlinarith [pow_nonneg h0 3, mul_nonneg h0 (sub_nonneg.2 h1)]
  · linarith

/-- Door note 001: squared Hilbert-Schmidt norm of the projected triangle kernel,
`c^2/2 - 2c^3/3 + c^4/4 = c^2/4 + c^2 (3 - 8c + 3c^2)/12`. -/
theorem triangle_hs_identity (c : ℝ) :
    c ^ 2 / 2 - 2 * c ^ 3 / 3 + c ^ 4 / 4 = c ^ 2 / 4 + c ^ 2 * (3 - 8 * c + 3 * c ^ 2) / 12 := by
  ring

/-- Door note 001: the norm is below `c^2/4` for `1/2 <= c <= 1` (a fortiori for
`2^(-2/3) <= c <= 1`). -/
theorem triangle_hs_lt (c : ℝ) (h0 : 1 / 2 ≤ c) (h1 : c ≤ 1) :
    c ^ 2 / 2 - 2 * c ^ 3 / 3 + c ^ 4 / 4 < c ^ 2 / 4 := by
  rw [triangle_hs_identity]
  have hc : 0 < c ^ 2 := by positivity
  have : 3 - 8 * c + 3 * c ^ 2 < 0 := by nlinarith
  nlinarith [mul_pos hc (neg_pos.2 this)]

/-! ### Rooms 017, 018 and 015 -/

/-- Room 017 section 1: `m h' - m' h = k (m n - 2 e h)` for `m' = m + 2ek`, `h' = h + kn`. -/
theorem change_vars_det (m h e n k : ℤ) :
    m * (h + k * n) - (m + 2 * e * k) * h = k * (m * n - 2 * e * h) := by ring

/-- Room 017 section 3: exponent of the Duke-Friedlander-Iwaniec bound at `M = N = D`:
`1 + 2 (3/8) + 11/48 = 2 - 1/48`. -/
theorem dfi_exponent : (1 : ℚ) + 2 * (3 / 8) + 11 / 48 = 2 - 1 / 48 := by norm_num

/-- Room 015 section 3: `L <= c/(6+c)` and `c < 1` give `L < 1/7`. -/
theorem window_L_lt (c : ℝ) (h0 : 0 < c) (h1 : c < 1) : c / (6 + c) < 1 / 7 := by
  rw [div_lt_div_iff₀ (by linarith) (by norm_num)]
  linarith

/-- Room 018: boundary case `x = 1 - y` of the low-square inequality reads `y <= 17 y (1-y)/8`
once `y <= 9/17`; here as an identity for the right side. -/
theorem low_square_break (y : ℝ) :
    (1 - y) * (1 - (1 - y)) * ((13 - 9 * y) / 8) + y * (1 - y) * ((13 - 9 * (1 - y)) / 8)
      = 17 * y * (1 - y) / 8 := by ring

/-- Room 018: on the diagonal `x = y` the slack is `x (1 - 3x)^2 / 4`. -/
theorem low_square_diag (x : ℝ) :
    2 * (x * (1 - x) * ((13 - 9 * x) / 8)) - (1 - x - (1 - 2 * x) ^ 2)
      = x * (1 - 3 * x) ^ 2 / 4 := by ring

/-- Room 018, low square, case `x + y >= 1`. -/
theorem low_square_high (x y : ℝ) (hy : 0 ≤ y) (hyx : y ≤ x) (hx : x ≤ 1) (hs : 1 ≤ x + y) :
    1 - x ≤ x * (1 - x) * ((13 - 9 * y) / 8) + y * (1 - y) * ((13 - 9 * x) / 8) := by
  nlinarith [mul_nonneg hy (sub_nonneg.2 hx), mul_nonneg (sub_nonneg.2 hx) (sub_nonneg.2 hyx),
    mul_nonneg (mul_nonneg hy (sub_nonneg.2 hx)) (sub_nonneg.2 hyx),
    mul_nonneg (mul_nonneg hy (sub_nonneg.2 hx)) (sub_nonneg.2 hs),
    mul_nonneg (mul_nonneg (sub_nonneg.2 hx) (sub_nonneg.2 hx)) (sub_nonneg.2 hs),
    mul_nonneg (mul_nonneg (sub_nonneg.2 hx) (sub_nonneg.2 hyx)) (sub_nonneg.2 hs),
    mul_nonneg (mul_nonneg hy hy) (sub_nonneg.2 hx), mul_nonneg hy (sub_nonneg.2 hs)]

/-- Room 018, low square, case `x + y <= 1`. -/
theorem low_square_low (x y : ℝ) (hy : 0 ≤ y) (hyx : y ≤ x) (hs : x + y ≤ 1) :
    1 - x - (1 - x - y) ^ 2 ≤ x * (1 - x) * ((13 - 9 * y) / 8) + y * (1 - y) * ((13 - 9 * x) / 8) := by
  have hx1 : x ≤ 1 := by linarith
  nlinarith [mul_nonneg hy (sub_nonneg.2 hx1), mul_nonneg (sub_nonneg.2 hx1) (sub_nonneg.2 hyx),
    mul_nonneg (mul_nonneg hy (sub_nonneg.2 hx1)) (sub_nonneg.2 hyx),
    mul_nonneg (mul_nonneg hy (sub_nonneg.2 hs)) (sub_nonneg.2 hyx),
    mul_nonneg (mul_nonneg hy hy) (sub_nonneg.2 hs), mul_nonneg hy (sub_nonneg.2 hs),
    mul_nonneg (sub_nonneg.2 hs) (sub_nonneg.2 hyx), mul_nonneg (mul_nonneg hy hy) (sub_nonneg.2 hyx),
    sq_nonneg (1 - 3 * x), sq_nonneg (1 - 3 * y), sq_nonneg (x - y), sq_nonneg (1 - x - 2 * y)]

/-- Room 018: `-H(x,y) <= x(1-x) g(y) + y(1-y) g(x)` for `0 <= y <= x <= 1`,
`H = max(x,y) - 1 + (1-x-y)_+^2`, `g(x) = (13 - 9x)/8`. -/
theorem low_square (x y : ℝ) (hy : 0 ≤ y) (hyx : y ≤ x) (hx : x ≤ 1) :
    -(max x y - 1 + (max (1 - x - y) 0) ^ 2)
      ≤ x * (1 - x) * ((13 - 9 * y) / 8) + y * (1 - y) * ((13 - 9 * x) / 8) := by
  rw [max_eq_left hyx]
  rcases le_total 1 (x + y) with h | h
  · rw [max_eq_right (by linarith)]
    have := low_square_high x y hy hyx hx h
    linarith
  · rw [max_eq_left (by linarith)]
    have := low_square_low x y hy hyx h
    linarith

/-- Room 018: `128 r^3 + 144 r^2 - 127 r - 81 > 0` for `866/1000 <= r <= 1`
(`sqrt 3 / 2 = 0.8660254... > 0.866`). -/
theorem clipped_poly_pos (r : ℝ) (h0 : 866 / 1000 ≤ r) (h1 : r ≤ 1) :
    0 < 128 * r ^ 3 + 144 * r ^ 2 - 127 * r - 81 := by
  nlinarith [mul_nonneg (sub_nonneg.2 h0) (sub_nonneg.2 h0),
    mul_nonneg (mul_nonneg (sub_nonneg.2 h0) (sub_nonneg.2 h0)) (sub_nonneg.2 h0)]

/-- Room 018: `r >= sqrt 3 / 2` in the form `3 <= 4 r^2`, `0 <= r` gives `r >= 866/1000`. -/
theorem r_ge_of_sq (r : ℝ) (h0 : 0 ≤ r) (h : 3 ≤ 4 * r ^ 2) : 866 / 1000 ≤ r := by
  by_contra hc
  push Not at hc
  nlinarith

/-! ### Room 020: the finite-algebra identities of the quantile upgrade -/

/-- `f(y) - y = (1-L) y (1-y)/D(y)` with `D(y) = L + (1-L) y`. -/
theorem f_sub_y (L y : ℝ) (hD : L + (1 - L) * y ≠ 0) :
    y / (L + (1 - L) * y) - y = (1 - L) * y * (1 - y) / (L + (1 - L) * y) := by
  rw [div_sub' hD]
  congr 1
  ring

/-- `f(y) - f(c) = L (y - c)/(D(y) D(c))`. -/
theorem f_sub_fc (L y c : ℝ) (hy : L + (1 - L) * y ≠ 0) (hc : L + (1 - L) * c ≠ 0) :
    y / (L + (1 - L) * y) - c / (L + (1 - L) * c)
      = L * (y - c) / ((L + (1 - L) * y) * (L + (1 - L) * c)) := by
  rw [div_sub_div _ _ hy hc]
  congr 1
  ring

/-- Bracket after `P_- <= k z`: `D(c) - L D(h) - k L (1 - D(h)) = D(c) - k L + (k-1) L D(h)`. -/
theorem quantile_bracket (Dc Dh L k : ℝ) :
    Dc - L * Dh - k * L * (1 - Dh) = Dc - k * L + (k - 1) * L * Dh := by ring

/-- Lower bound of the bracket: with `D(c) = L + (1-L) c`,
bracket `= (1-L)(c - (k-1)L) + (k-1) L (D(h) - L)`. -/
theorem quantile_bracket_split (c Dh L k : ℝ) :
    (L + (1 - L) * c) - k * L + (k - 1) * L * Dh
      = (1 - L) * (c - (k - 1) * L) + (k - 1) * L * (Dh - L) := by ring

/-- The AM-GM square identity of item 2, with `A = a^2`, `B_0 = b^2`, `L = l^2`, `x = w^2`. -/
theorem quantile_amgm (a b l w : ℝ) (hw : w ≠ 0) :
    (w ^ 2 - l ^ 2) / w ^ 2 * (a ^ 2 - b ^ 2 * w ^ 2)
      = (a - b * l) ^ 2 - (a * l / w - b * w) ^ 2 := by
  field_simp
  ring

/-- Item 3: `c_2 = 2r - r^2 = r^2 + 2 r (1-r)`, and `L_3` in terms of `r`. -/
theorem c2_eq (r : ℝ) : 2 * r - r ^ 2 = r ^ 2 + 2 * r * (1 - r) := by ring

/-- Item 3: `c c_2 / (2 c_2 - c + c c_2) = r^2 (2-r)/(4 - 3r + 2r^2 - r^3)` for `c = r^2`. -/
theorem L3_formula (r : ℝ) (hr0 : 0 < r) (hr1 : r < 1) :
    r ^ 2 * (2 * r - r ^ 2) / (2 * (2 * r - r ^ 2) - r ^ 2 + r ^ 2 * (2 * r - r ^ 2))
      = r ^ 2 * (2 - r) / (4 - 3 * r + 2 * r ^ 2 - r ^ 3) := by
  have h1 : 4 - 3 * r + 2 * r ^ 2 - r ^ 3 ≠ 0 := by nlinarith [mul_pos hr0 hr0, mul_pos (mul_pos hr0 hr0) (sub_pos.2 hr1)]
  have h2 : 2 * (2 * r - r ^ 2) - r ^ 2 + r ^ 2 * (2 * r - r ^ 2) ≠ 0 := by
    have : 2 * (2 * r - r ^ 2) - r ^ 2 + r ^ 2 * (2 * r - r ^ 2) = r * (4 - 3 * r + 2 * r ^ 2 - r ^ 3) := by ring
    rw [this]; exact mul_ne_zero hr0.ne' h1
  field_simp
  ring

/-- Item 3: at `L = L_3` the pointwise polynomial factors as `(y - c_2) Q(y)`,
`Q(y) = 2 r^2 (r^3 - 3 r^2 + 5 r y - 6 y)/(r^3 - 2 r^2 + 3 r - 4)`. -/
theorem k3_factor (r y : ℝ) (hr0 : 0 < r) (hr1 : r < 1) :
    r ^ 2 * ((y - r ^ 2) + 3 * (y - (2 * r - r ^ 2)))
          * (r ^ 2 * (2 - r) / (4 - 3 * r + 2 * r ^ 2 - r ^ 3)
              + (1 - r ^ 2 * (2 - r) / (4 - 3 * r + 2 * r ^ 2 - r ^ 3)) * y)
        - 2 * (r ^ 2 * (2 - r) / (4 - 3 * r + 2 * r ^ 2 - r ^ 3)) * y * (y - r ^ 2)
      = (y - (2 * r - r ^ 2)) * (2 * r ^ 2 * (r ^ 3 - 3 * r ^ 2 + 5 * r * y - 6 * y)
          / (r ^ 3 - 2 * r ^ 2 + 3 * r - 4)) := by
  have h1 : 4 - 3 * r + 2 * r ^ 2 - r ^ 3 ≠ 0 := by nlinarith [mul_pos hr0 hr0, mul_pos (mul_pos hr0 hr0) (sub_pos.2 hr1)]
  have hb : r ^ 3 - 2 * r ^ 2 + 3 * r - 4 = -(4 - 3 * r + 2 * r ^ 2 - r ^ 3) := by ring
  rw [hb]
  generalize ha : 4 - 3 * r + 2 * r ^ 2 - r ^ 3 = a at h1 ⊢
  have h1' : a ≠ 0 := h1
  field_simp
  subst ha
  ring

/-- Item 3: `Q(y) > 0` for `0 <= y <= 1`, `0 < r < 1` (so `Q(c_2) > 0` and `Q(1) > 0`). -/
theorem k3_Q_pos (r y : ℝ) (hr0 : 0 < r) (hr1 : r < 1) (hy0 : 0 ≤ y) :
    0 < 2 * r ^ 2 * (r ^ 3 - 3 * r ^ 2 + 5 * r * y - 6 * y) / (r ^ 3 - 2 * r ^ 2 + 3 * r - 4) := by
  have hden : r ^ 3 - 2 * r ^ 2 + 3 * r - 4 < 0 := by
    nlinarith [mul_pos hr0 hr0, mul_pos (mul_pos hr0 hr0) (sub_pos.2 hr1)]
  have hnum : r ^ 3 - 3 * r ^ 2 + 5 * r * y - 6 * y < 0 := by
    nlinarith [mul_pos hr0 hr0, mul_pos (mul_pos hr0 hr0) (sub_pos.2 hr1), mul_nonneg hy0 (sub_pos.2 hr1).le]
  have : 2 * r ^ 2 * (r ^ 3 - 3 * r ^ 2 + 5 * r * y - 6 * y) < 0 := by
    have : 0 < 2 * r ^ 2 := by positivity
    nlinarith
  exact div_pos_of_neg_of_neg this hden

/-! ### Rooms 027 and 029 -/

/-- Room 027, chain witness: `(N - 1)_+ = N - 1 + 1_{N = 0}`, so `E (N-1)_+ = c - 1 + e^{-c}`
for Poisson `N` of mean `c`. -/
theorem pos_part_pred (n : ℕ) :
    max ((n : ℝ) - 1) 0 = (n : ℝ) - 1 + (if n = 0 then 1 else 0) := by
  rcases Nat.eq_zero_or_pos n with h | h
  · subst h; simp
  · have : (1 : ℝ) ≤ n := by exact_mod_cast h
    rw [if_neg (by omega), max_eq_left (by linarith)]; ring

/-- Room 029, item 3: the entropy test `E[Y log Y] <= u (1 - 1/k) log u` is an equality at AND:
`Y = r^(k-1)` with probability `r`, `u = r^k`, `k = m + 1`. -/
theorem entropy_equality_at_and (r : ℝ) (hr : 0 < r) (m : ℕ) :
    r * (r ^ m * Real.log (r ^ m))
      = r ^ (m + 1) * (1 - 1 / ((m : ℝ) + 1)) * Real.log (r ^ (m + 1)) := by
  rw [Real.log_pow, Real.log_pow]
  push_cast
  have : ((m : ℝ) + 1) ≠ 0 := by positivity
  field_simp
  ring

/-- Room 029, item 3 table, `u = 1/2`, `k = 3`: the entropy-cut optimizer `{1/4, 1}`
with masses `2/3, 1/3` has mean `1/2` and variance `1/8`, above Bessel `1/12`. -/
theorem entropy_cut_optimizer_stats :
    (2 / 3 : ℝ) * (1 / 4) + (1 / 3) * 1 = 1 / 2 ∧
      (2 / 3 : ℝ) * (1 / 4) ^ 2 + (1 / 3) * 1 ^ 2 - (1 / 2) ^ 2 = 1 / 8 ∧
      (1 / 12 : ℝ) < 1 / 8 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Room 029: that optimizer is tight for the entropy test. -/
theorem entropy_cut_optimizer_tight :
    (2 / 3 : ℝ) * ((1 / 4) * Real.log (1 / 4)) + (1 / 3) * (1 * Real.log 1)
      = (1 / 2) * (1 - 1 / 3) * Real.log (1 / 2) := by
  have h : Real.log (1 / 4 : ℝ) = 2 * Real.log (1 / 2) := by
    rw [show (1 / 4 : ℝ) = (1 / 2) ^ 2 by norm_num, Real.log_pow]; norm_num
  rw [h, Real.log_one]; ring

/-- Room 029, last paragraph: `theta (1 - theta) <= 1/4`, and `3 (1 - u) < 1/4` iff `u > 11/12`.
So the condition `3(1-u) < theta (1-theta)` can hold only for `u > 11/12`. -/
theorem endpoint_theta_condition (theta u : ℝ) (h : 3 * (1 - u) < theta * (1 - theta)) :
    11 / 12 < u := by
  nlinarith [sq_nonneg (theta - 1 / 2)]

/-! ### Room 037: the two midpoint equations -/

/-- Branch I, `012` out: `(x, g, h) = (C^2, 2BC, 2AC + B^2)` and the midpoint equation
`3y + h - g/2 = 3y + h/2 + 2AC (h-g)/h` reduce to `(h - g)(h - 4AC) = 0`. -/
theorem branchI_midpoint (A B C : ℝ) (hh : 2 * A * C + B ^ 2 ≠ 0) :
    (3 * 0 + (2 * A * C + B ^ 2) - (2 * B * C) / 2
        = 3 * 0 + (2 * A * C + B ^ 2) / 2
          + 2 * A * C * ((2 * A * C + B ^ 2) - 2 * B * C) / (2 * A * C + B ^ 2))
      ↔ ((2 * A * C + B ^ 2) - 2 * B * C) * ((2 * A * C + B ^ 2) - 4 * A * C) = 0 := by
  constructor
  · intro h
    field_simp at h
    nlinarith [h]
  · intro h
    field_simp
    nlinarith [h]

/-- Branch I: `(h - g)(h - 4AC) = 0` means `h = g` or `B^2 = 2AC`. -/
theorem branchI_cases (A B C : ℝ) (h : ((2 * A * C + B ^ 2) - 2 * B * C) * ((2 * A * C + B ^ 2) - 4 * A * C) = 0) :
    2 * A * C + B ^ 2 = 2 * B * C ∨ B ^ 2 = 2 * A * C := by
  rcases mul_eq_zero.1 h with h1 | h1
  · left; linarith
  · right; linarith

/-- Branch II, `012` in: `g = 2AC`, `h = B(2A+B)`. The midpoint equation
`h/2 - 3g/2 + 2ABg/h = 0` gives `C = B (2A+B)^2 / (2A (2A + 3B))`. -/
theorem branchII_C (A B C : ℝ) (hA : 0 < A) (hB : 0 < B) (hA3 : 0 < 2 * A + 3 * B)
    (h : B * (2 * A + B) / 2 - 3 * (2 * A * C) / 2
          + 2 * A * B * (2 * A * C) / (B * (2 * A + B)) = 0) :
    C = B * (2 * A + B) ^ 2 / (2 * A * (2 * A + 3 * B)) := by
  have hh : B * (2 * A + B) ≠ 0 := by positivity
  rw [eq_div_iff (by positivity)]
  field_simp at h
  nlinarith [h]

/-! ### Room 037: gating reduction and second variation -/

/-- Gating reduction at `k = 3`: with `p > 0`, `(p^5 m)^3 <= (p^3 u)^5` iff `m^3 <= u^5`
(so `(u, m_2) -> (p^3 u, p^5 m_2)` preserves the ratio `m_2^3 / u^5`). -/
theorem gating_ratio (p m u : ℝ) (hp : 0 < p) :
    (p ^ 5 * m) ^ 3 ≤ (p ^ 3 * u) ^ 5 ↔ m ^ 3 ≤ u ^ 5 := by
  have h : 0 < p ^ 15 := by positivity
  have e1 : (p ^ 5 * m) ^ 3 = p ^ 15 * m ^ 3 := by ring
  have e2 : (p ^ 3 * u) ^ 5 = p ^ 15 * u ^ 5 := by ring
  rw [e1, e2]
  exact mul_le_mul_iff_right₀ h

/-- Gating: with `p^3 = 1/(2u)` the new mean is `1/2`. -/
theorem gating_mean (p u : ℝ) (hu : 0 < u) (h : p ^ 3 = 1 / (2 * u)) : p ^ 3 * u = 1 / 2 := by
  rw [h]; field_simp

/-- Room 037, no partial ties: the second-variation integrand
`(2z-W)_+ - 2(x+z-W)_+ + (2x-W)_+` is nonnegative (midpoint convexity of `t_+`). -/
theorem second_variation_nonneg (a b : ℝ) :
    2 * max ((a + b) / 2) 0 ≤ max a 0 + max b 0 := by
  rcases le_total ((a + b) / 2) 0 with h | h
  · rw [max_eq_right h]
    have := le_max_right a 0; have := le_max_right b 0; linarith
  · rw [max_eq_left h]
    have := le_max_left a 0; have := le_max_left b 0; linarith

/-- It is strictly positive when `a > 0 > b`, i.e. `2x < W < 2z`. -/
theorem second_variation_pos (a b : ℝ) (ha : 0 < a) (hb : b < 0) :
    2 * max ((a + b) / 2) 0 < max a 0 + max b 0 := by
  rw [max_eq_left ha.le, max_eq_right hb.le]
  rcases le_total ((a + b) / 2) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

end ConferenceNotes.Conf2Round05.Island2
