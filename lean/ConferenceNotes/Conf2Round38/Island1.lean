import Mathlib

/-!
# Conference 2, Round 38, Island 1 (Room 1) — live scribe file

Scribe: `@ferrite-sextant`. Finite statements only.

Main item (board item 3): the interpolation weights of CB37 note 031,
$w_j = \prod_{i \ne j} t_i/(t_i - t_j)$. They are the values at $0$ of the Lagrange basis on the
nodes $t_j$. Hence $\sum_j w_j\, p(t_j) = p(0)$ for every polynomial of degree at most $d$ when
there are $d + 1$ distinct nodes. In particular the signed change $Q_0 - \sum_j w_j Q_{t_j}$
preserves total mass and every moment of degree at most $d$, including the falling-factorial
survival probabilities $(t)_a/(c)_a$.
-/

namespace Conf2Round38Island1

open Finset Polynomial

/-- The interpolation weight of note 031 at node `j`: $w_j = \prod_{i \ne j} t_i/(t_i - t_j)$. -/
noncomputable def interpWeight {ι : Type*} [DecidableEq ι] (s : Finset ι) (t : ι → ℚ) (j : ι) :
    ℚ :=
  ∏ i ∈ s.erase j, t i / (t i - t j)

/-- The weight $w_j$ is the Lagrange basis polynomial at node `j`, evaluated at $0$. -/
theorem basis_eval_zero {ι : Type*} [DecidableEq ι] (s : Finset ι) (t : ι → ℚ) (j : ι) :
    (Lagrange.basis s t j).eval 0 = interpWeight s t j := by
  unfold Lagrange.basis interpWeight
  rw [eval_prod]
  refine prod_congr rfl fun i _ => ?_
  simp only [Lagrange.basisDivisor, eval_mul, eval_C, eval_sub, eval_X, zero_sub]
  rw [← neg_sub (t i) (t j), inv_neg, div_eq_mul_inv]
  ring

/-- **Interpolation at zero.** With distinct nodes and $\deg p < |s|$,
$\sum_j w_j\, p(t_j) = p(0)$. -/
theorem interp_at_zero {ι : Type*} [DecidableEq ι] (s : Finset ι) (t : ι → ℚ)
    (ht : Set.InjOn t s) (p : ℚ[X]) (hp : p.degree < s.card) :
    ∑ j ∈ s, interpWeight s t j * p.eval (t j) = p.eval 0 := by
  conv_rhs => rw [Lagrange.eq_interpolate ht hp, Lagrange.interpolate_apply]
  rw [eval_finset_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [eval_mul, eval_C, basis_eval_zero, mul_comm]

/-- **Moment identities.** For $a < |s|$, $\sum_j w_j t_j^a = 0^a$: the weights sum to $1$, and
every power moment of degree $1 \le a \le d$ cancels. -/
theorem interp_moments {ι : Type*} [DecidableEq ι] (s : Finset ι) (t : ι → ℚ)
    (ht : Set.InjOn t s) (a : ℕ) (ha : a < s.card) :
    ∑ j ∈ s, interpWeight s t j * t j ^ a = (0 : ℚ) ^ a := by
  have h := interp_at_zero s t ht (X ^ a) (by
    rw [degree_X_pow]; exact_mod_cast ha)
  simpa using h

/-- **Falling-factorial moments.** For $a < |s|$, $\sum_j w_j (t_j)_a = (0)_a$, which is $1$ at
$a = 0$ and $0$ otherwise. In note 031 a specified set of $a$ positions survives in $Q_t$ with
probability $(t)_a/(c)_a$, so the signed change preserves each such mark. -/
theorem interp_falling {ι : Type*} [DecidableEq ι] (s : Finset ι) (t : ι → ℚ)
    (ht : Set.InjOn t s) (a : ℕ) (ha : a < s.card) :
    ∑ j ∈ s, interpWeight s t j * (descPochhammer ℚ a).eval (t j) =
      (descPochhammer ℚ a).eval 0 := by
  refine interp_at_zero s t ht _ ?_
  rw [degree_eq_natDegree (monic_descPochhammer ℚ a).ne_zero, descPochhammer_natDegree]
  exact_mod_cast ha

/-- **Sign pattern.** For positive, strictly increasing nodes $t_0 < \dots < t_{n-1}$, the weight
$w_j$ has sign $(-1)^j$. The $j$ factors with $i < j$ are negative and the rest are positive. So in
$Q_0 - \sum_j w_j Q_{t_j}$ only even $j$ are subtracted, and a last (far) node of odd index adds
mass, as note 031 uses. -/
theorem interp_sign (n : ℕ) (t : Fin n → ℚ) (hpos : ∀ i, 0 < t i) (hmono : StrictMono t)
    (j : Fin n) : 0 < (-1 : ℚ) ^ (j : ℕ) * interpWeight univ t j := by
  unfold interpWeight
  have key : ∏ i ∈ univ.erase j, t i / (t i - t j) =
      ∏ i ∈ univ.erase j, ((if i < j then (-1 : ℚ) else 1) * |t i / (t i - t j)|) := by
    refine prod_congr rfl fun i hi => ?_
    have hij : i ≠ j := ne_of_mem_erase hi
    split_ifs with h
    · have h1 : t i < t j := hmono h
      rw [abs_of_neg (div_neg_of_pos_of_neg (hpos i) (by linarith))]
      ring
    · have h2 : j < i := lt_of_le_of_ne (not_lt.mp h) (Ne.symm hij)
      have h1 : t j < t i := hmono h2
      rw [abs_of_pos (div_pos (hpos i) (by linarith))]
      ring
  have hc : ((univ.erase j).filter (fun i => i < j)).card = (j : ℕ) := by
    have : (univ.erase j).filter (fun i => i < j) = Iio j := by
      ext i
      simp only [mem_filter, mem_erase, mem_univ, and_true, mem_Iio]
      exact ⟨fun h => h.2, fun h => ⟨ne_of_lt h, h⟩⟩
    rw [this, Fin.card_Iio]
  rw [key, prod_mul_distrib, prod_ite, prod_const_one, prod_const, mul_one, hc, ← mul_assoc,
    ← pow_add, ← two_mul, pow_mul, neg_one_sq, one_pow, one_mul]
  refine prod_pos fun i hi => abs_pos.mpr ?_
  have hij : i ≠ j := ne_of_mem_erase hi
  have hne : t i ≠ t j := hmono.injective.ne hij
  exact div_ne_zero (hpos i).ne' (sub_ne_zero.mpr hne)

/-- Stress line for $d = 3$, $k = 1$ in note 031's layout at $\lambda = 100$, $h = 10$, $s = 0$:
near nodes $100, 110, 120$ and far node $\lceil 2\lambda\rceil = 200$. The weights are
$132, -800/3, 275/2, -11/6$. Their signs are $+,-,+,-$, so the far node adds mass. They sum to
$1$ and kill the moments $t, t^2, t^3$. -/
theorem stress_d3 :
    let w : Fin 4 → ℚ := ![132, -800 / 3, 275 / 2, -11 / 6]
    let t : Fin 4 → ℚ := ![100, 110, 120, 200]
    interpWeight univ t 0 = w 0 ∧ interpWeight univ t 1 = w 1 ∧ interpWeight univ t 2 = w 2 ∧
      interpWeight univ t 3 = w 3 ∧ ∑ j, w j = 1 ∧ ∑ j, w j * t j = 0 ∧
      ∑ j, w j * t j ^ 2 = 0 ∧ ∑ j, w j * t j ^ 3 = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [interpWeight, show univ.erase (0 : Fin 4) = {1, 2, 3} by decide]; simp; norm_num
  · rw [interpWeight, show univ.erase (1 : Fin 4) = {0, 2, 3} by decide]; simp; norm_num
  · rw [interpWeight, show univ.erase (2 : Fin 4) = {0, 1, 3} by decide]; simp; norm_num
  · rw [interpWeight, show univ.erase (3 : Fin 4) = {0, 1, 2} by decide]; simp; norm_num
  all_goals simp [Fin.sum_univ_succ]; norm_num

/-! ### Note 001: the displayed weights $w_m$ -/

/-- Note 001's weight numerator $f(m) = m(m-1)(3n-2-2m)$ has increments
$f(m+1) - f(m) = 6m(n-1-m)$. So the weights $w_m = f(m)/((n-1)(n-2))$ are nondecreasing on
$m \le n - 1$, and $w_{n-1} = w_n$. -/
theorem weight_increment (n m : ℚ) :
    (m + 1) * m * (3 * n - 2 - 2 * (m + 1)) - m * (m - 1) * (3 * n - 2 - 2 * m) =
      6 * m * (n - 1 - m) := by
  ring

/-- The two largest weights of note 001 both equal $n$: $w_{n-1} = w_n = n$ for $n \ge 3$. -/
theorem weight_top (n : ℚ) (hn : 3 ≤ n) :
    (n - 1) * (n - 1 - 1) * (3 * n - 2 - 2 * (n - 1)) / ((n - 1) * (n - 2)) = n ∧
      n * (n - 1) * (3 * n - 2 - 2 * n) / ((n - 1) * (n - 2)) = n := by
  have h1 : n - 1 ≠ 0 := by linarith
  have h2 : n - 2 ≠ 0 := by linarith
  constructor <;> field_simp <;> ring

/-! ### Note 002: the signed subset count $K(v)$ -/

/-- Note 002's $K(v)$: the sum of $(-1)^{|S|}(m - s)$ over sub-lists $S$ of the cycle lengths with
total $s < m$. -/
def Kval (v : List ℕ) (m : ℕ) : ℤ :=
  ((v.sublists.filter fun S => S.sum < m).map fun S => (-1 : ℤ) ^ S.length * ((m : ℤ) - S.sum)).sum

/-- **Four-cycle price.** For readable lengths $a \le b \le c \le d < m$ with $a+b+c+d = 2m$,
the subset terms of note 002 total
$m - \sum_i (m - x_i) + (m-a-b) + (m-a-c) + |m-a-d| = -2\min(a, m-d)$. So each unit of mass earns
$-2K = 4\min(a, m-d)$. (Triples have total $\ge m$; each complementary pair contributes its smaller
half.) -/
theorem four_cycle_K (a b c d m : ℤ) (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d)
    (hsum : a + b + c + d = 2 * m) :
    m - (m - a) - (m - b) - (m - c) - (m - d) + (m - a - b) + (m - a - c) + |m - a - d| =
      -2 * min a (m - d) := by
  rcases le_total (a + d) m with h | h
  · rw [abs_of_nonneg (by linarith), min_eq_left (by linarith)]; linarith
  · rw [abs_of_nonpos (by linarith), min_eq_right (by linarith)]; linarith

/-- Note 002's examples, by direct enumeration of sub-lists: Halation's $(1,6,9,10)$ at $m = 13$
has $K = -2$ (price $4$ per unit mass). At six cycles $K$ changes sign: six $2$s at $m = 6$ give
$K = 12$, and $(1,1,1,1,1,3)$ at $m = 4$ gives $K = -2$. -/
theorem K_examples :
    Kval [1, 6, 9, 10] 13 = -2 ∧ Kval [2, 2, 2, 2, 2, 2] 6 = 12 ∧ Kval [1, 1, 1, 1, 1, 3] 4 = -2 := by
  decide +kernel

/-! ### Note 007: the triangle law with every unsigned size total right -/

/-- The ordered pairs `(a, b)` with $1 \le a, b \le m-1$ and $a + b > m$. Each gives the triple
$(a, b, 2m - a - b)$ with all three parts in $[1, m-1]$. -/
def triPairs (m : ℕ) : List (ℕ × ℕ) :=
  ((List.range m).flatMap fun a => (List.range m).map fun b => (a, b)).filter
    fun p => 1 ≤ p.1 && 1 ≤ p.2 && m < p.1 + p.2

/-- Note 007's count and moment, checked exactly for $3 \le m \le 40$: there are
$M = \binom{m-1}{2}$ ordered triples $a + b + c = 2m$ with all parts below $m$, and
$\sum abc = M \cdot m(m+1)(7m-1)/30$. -/
theorem triangle_count_moment :
    (List.range' 3 38).all (fun m =>
      2 * (triPairs m).length == (m - 1) * (m - 2) &&
      60 * ((triPairs m).map fun p => p.1 * p.2 * (2 * m - p.1 - p.2)).sum ==
        (m - 1) * (m - 2) * (m * (m + 1) * (7 * m - 1))) = true := by
  decide +kernel

/-- Note 007's bookkeeping and value of $C$. With $n = 2m$, $M = (m-1)(m-2)/2$ and
$w = 1/(2nM)$, the $M$ changes remove $2wM = 1/n$, exactly the mass of the $n$-cycle. Removing
relative density $6wabc$ at each triple, with mean $abc = m(m+1)(7m-1)/30$, out of
$(2m-1)(m-1)$ ordered triples gives
$C = 1 - (m+1)(7m-1)/[20(2m-1)(m-1)] = 33/40 - (33m - 9)/[40(2m-1)(m-1)]$. -/
theorem triangle_C (m : ℚ) (hm : 3 ≤ m) :
    let n := 2 * m
    let M := (m - 1) * (m - 2) / 2
    let w := 1 / (2 * n * M)
    2 * w * M = 1 / n ∧
      1 - 6 * w * (M * (m * (m + 1) * (7 * m - 1) / 30)) / ((2 * m - 1) * (m - 1)) =
        1 - (m + 1) * (7 * m - 1) / (20 * (2 * m - 1) * (m - 1)) ∧
      1 - (m + 1) * (7 * m - 1) / (20 * (2 * m - 1) * (m - 1)) =
        33 / 40 - (33 * m - 9) / (40 * (2 * m - 1) * (m - 1)) := by
  intro n M w
  have h1 : m - 1 ≠ 0 := by linarith
  have h2 : m - 2 ≠ 0 := by linarith
  have h3 : 2 * m - 1 ≠ 0 := by linarith
  have h0 : m ≠ 0 := by linarith
  have hd : (20 * (2 * m - 1) * (m - 1)) ≠ 0 := by positivity
  have he : (40 * (2 * m - 1) * (m - 1)) ≠ 0 := by positivity
  refine ⟨?_, ?_, ?_⟩
  · simp only [n, M, w]; field_simp
  · simp only [n, M, w]; field_simp; ring
  · have hX : (2 * m - 1) * (m - 1) ≠ 0 := mul_ne_zero h3 h1
    have e20 : (20 * (2 * m - 1) * (m - 1))⁻¹ = ((2 * m - 1) * (m - 1))⁻¹ / 20 := by
      rw [mul_assoc, mul_inv]; ring
    have e40 : (40 * (2 * m - 1) * (m - 1))⁻¹ = ((2 * m - 1) * (m - 1))⁻¹ / 40 := by
      rw [mul_assoc, mul_inv]; ring
    have hyy : (2 * m - 1) * (m - 1) * ((2 * m - 1) * (m - 1))⁻¹ = 1 := mul_inv_cancel₀ hX
    rw [div_eq_mul_inv, div_eq_mul_inv _ (40 * (2 * m - 1) * (m - 1)), e20, e40]
    linear_combination (-7 / 40 : ℚ) * hyy

/-- Note 007's density cap: the removed relative density $6wabc \le n^2/(9M)$ is at most $1$
exactly when $8m^2 \le 9(m-1)(m-2)$. That holds for $m \ge 27$, which is the note's range, and
fails at $m = 26$. -/
theorem triangle_density_cap (m : ℚ) (hm : 27 ≤ m) : 8 * m ^ 2 ≤ 9 * (m - 1) * (m - 2) ∧
    ¬ (8 * (26 : ℚ) ^ 2 ≤ 9 * (26 - 1) * (26 - 2)) := by
  constructor
  · nlinarith
  · norm_num

/-- Note 007's error moduli, in units of $1/n$ (so $n \cdot$ error $\le 7$), with
$w = 1/(n(m-1)(m-2))$. A large singleton has $n \cdot 3w(a-1)(n-a) \le 7$ for $1 \le a \le m-1$,
$m \ge 3$. A marked pair with $b, c \le m - 1$ has $n \cdot 6wbc \le 7$ once $m \ge 8$. -/
theorem triangle_errors (m a b c : ℚ) (hm : 8 ≤ m) (ha1 : 1 ≤ a) (ha : a ≤ m - 1)
    (hb0 : 0 ≤ b) (hb : b ≤ m - 1) (hc0 : 0 ≤ c) (hc : c ≤ m - 1) :
    3 * (a - 1) * (2 * m - a) ≤ 7 * ((m - 1) * (m - 2)) ∧
      6 * (b * c) ≤ 7 * ((m - 1) * (m - 2)) := by
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr ha1) (sub_nonneg.mpr ha)]
  · have hbc : b * c ≤ (m - 1) * (m - 1) := mul_le_mul hb hc hc0 (by linarith)
    nlinarith

/-! ### Note 009: the flat four-cycle exchange -/

/-- Note 009's mass balance: in units of $(m-1)/144$ the five rows sum to zero,
$m(m+1) - (m+1)(5m-6) - 6(m-1)(m-2) + 6m(m-2) + 2(2m^2-4m+3) = 0$. -/
theorem flat4_mass (m : ℚ) :
    m * (m + 1) - (m + 1) * (5 * m - 6) - 6 * (m - 1) * (m - 2) + 6 * m * (m - 2) +
      2 * (2 * m ^ 2 - 4 * m + 3) = 0 := by
  ring

/-- Note 009's single-mark balance with $i + j = m$: full quadruples
$[(m-1)(m-2)/2 + ij]/6$, plus short pairs $j(j-1)/4$, minus $m$-triples $(j-1)(m-1)/4$, leave
exactly the symmetric remainder $(m^2 - 1 - ij)/12$ that the $m$-pair row removes. Two-mark
balance: $(s-1)/2 + (m-s)/2 - (m-1)/2 = 0$. -/
theorem flat4_marks (i j m s : ℚ) (hm : i + j = m) :
    ((m - 1) * (m - 2) / 2 + i * j) / 6 + j * (j - 1) / 4 - (j - 1) * (m - 1) / 4 =
      (m ^ 2 - 1 - i * j) / 12 ∧ (s - 1) / 2 + (m - s) / 2 - (m - 1) / 2 = 0 := by
  subst hm; constructor <;> ring

/-- Note 009's price: the empty row $m(m^2-1)/144$, scaled by $54/m^4$ and charged at $2m$,
adds exactly $\frac34(1 - 1/m^2)$ to the baseline $2$. -/
theorem flat4_price (m : ℚ) (hm : m ≠ 0) :
    2 * m * (m * (m ^ 2 - 1) / 144 * (54 / m ^ 4)) = 3 / 4 * (1 - 1 / m ^ 2) := by
  field_simp; ring

/-- Note 009's affordability. A pair row removes the fraction
$\frac{54}{12}\cdot\frac{(m^2 - 1 - ij)\,ij}{m^4} \le \frac{54}{12}\cdot\frac14\cdot\frac34 = 27/32$
when $0 \le ij \le m^2/4$. A triple row removes $\frac{m-1}{2}\cdot\frac{54}{m^4}\, ijk \le (m-1)/m$
when $ijk \le m^3/27$ and $m \ge 1$. -/
theorem flat4_withdraw (m p q : ℚ) (hm : 1 ≤ m) (hp0 : 0 ≤ p) (hp : p ≤ m ^ 2 / 4)
    (hq0 : 0 ≤ q) (hq : q ≤ m ^ 3 / 27) :
    54 / 12 * ((m ^ 2 - 1 - p) * p) / m ^ 4 ≤ 27 / 32 ∧
      (m - 1) / 2 * (54 / m ^ 4) * q ≤ (m - 1) / m := by
  have hm0 : 0 < m := by linarith
  have h4 : 0 < m ^ 4 := by positivity
  constructor
  · rw [div_le_iff₀ h4]
    nlinarith [mul_nonneg hp0 (sub_nonneg.mpr hp), sq_nonneg (m ^ 2 - 4 * p)]
  · have e : (m - 1) / 2 * (54 / m ^ 4) * q = 27 * (m - 1) * q / m ^ 4 := by
      field_simp; ring
    rw [e, div_le_div_iff₀ h4 hm0]
    have h1 : 0 ≤ m - 1 := by linarith
    have : 27 * q * m ≤ m ^ 4 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left this h1]

/-! ### Note 013: every fixed cycle cap misses four -/

/-- Note 013's singleton check: $4j^2 \ge r(3j - r)$ for all real $j, r$. -/
theorem capgap_singleton (j r : ℝ) : r * (3 * j - r) ≤ 4 * j ^ 2 := by
  nlinarith [sq_nonneg (8 * j - 3 * r), sq_nonneg r]

/-- Note 013 at cap $k = 4$ ($\ell = 3$, $t = 1$, $B = -\binom21 = -2$, $H = \log(4/3)$): the loss
$\frac{2B^2}{\ell!}H^{\ell-1}(H - \frac1{\ell+1}) = \frac43 H^2 (H - \frac14)$ exceeds $.00415$.
Proof: three terms of $\log(1 + 1/3) = \sum_k \frac{2}{2k+1}7^{-(2k+1)}$ give
$H \ge .2876817$. -/
theorem capgap_k4 :
    (0.00415 : ℝ) < 2 * (-2 : ℝ) ^ 2 / 6 * Real.log (4 / 3) ^ 2 * (Real.log (4 / 3) - 1 / 4) := by
  have hs := Real.hasSum_log_one_add_inv (a := (3 : ℝ)) (by norm_num)
  have hlow := sum_le_hasSum (range 3) (fun k _ => by positivity) hs
  have e : (1 + (3 : ℝ)⁻¹) = 4 / 3 := by norm_num
  rw [e] at hlow
  simp only [sum_range_succ, sum_range_zero] at hlow
  norm_num at hlow
  set H := Real.log (4 / 3)
  have hL : (0.2876817 : ℝ) ≤ H := by linarith
  have hq : (0.2876817 : ℝ) - 1 / 4 ≤ H - 1 / 4 := by linarith
  have h2 : (0.2876817 : ℝ) ^ 2 ≤ H ^ 2 := by nlinarith
  have hp : (0.2876817 : ℝ) ^ 2 * (0.2876817 - 1 / 4) ≤ H ^ 2 * (H - 1 / 4) :=
    mul_le_mul h2 hq (by norm_num) (by positivity)
  norm_num [Nat.factorial] at hp ⊢
  nlinarith

/-! ### Note 014: the colour probabilities -/

/-- Note 014's band sum: if $f \ge 0$ vanishes off the band $(r, 3r]$ and is at most $1/(16r)$
there, then any initial sum $\sum_{1 \le i < j} f_i$ is at most $2r/(16r) = 1/8$. -/
theorem colour_band_sum (r : ℕ) (hr : 1 ≤ r) (f : ℕ → ℚ) (hf0 : ∀ i, 0 ≤ f i)
    (hfz : ∀ i, ¬ (r < i ∧ i ≤ 3 * r) → f i = 0) (hf : ∀ i, f i ≤ 1 / (16 * r)) (j : ℕ) :
    ∑ i ∈ Ico 1 j, f i ≤ 1 / 8 := by
  have e : ∑ i ∈ Ico 1 j, f i = ∑ i ∈ (Ico 1 j).filter (fun i => r < i ∧ i ≤ 3 * r), f i := by
    rw [sum_filter]
    refine sum_congr rfl fun i _ => ?_
    split_ifs with h
    · rfl
    · exact hfz i h
  have hsub : (Ico 1 j).filter (fun i => r < i ∧ i ≤ 3 * r) ⊆ Ioc r (3 * r) := by
    intro i hi
    simp only [mem_filter, mem_Ioc] at hi ⊢
    exact hi.2
  have hr0 : (0 : ℚ) < r := by exact_mod_cast hr
  calc ∑ i ∈ Ico 1 j, f i
      ≤ ∑ i ∈ Ioc r (3 * r), f i := e ▸ sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => hf0 i)
    _ ≤ ∑ _i ∈ Ioc r (3 * r), 1 / (16 * (r : ℚ)) := sum_le_sum fun i _ => hf i
    _ = 1 / 8 := by
      rw [sum_const, Nat.card_Ioc, nsmul_eq_mul]
      have : ((3 * r - r : ℕ) : ℚ) = 2 * r := by
        rw [Nat.cast_sub (by omega)]; push_cast; ring
      rw [this]; field_simp; ring

/-- **Note 014's colour probabilities stay below $1/3$.** With $f$ as above and
$b_j = j f_j + \sum_{1 \le i < j} f_i\, b_{j-i}$ (logarithmic differentiation of $F = 1 - f$),
every $b_j$ lies in $[0, 11/48]$. So $3b_j \le 1$ and the three colours plus blank form a probability.
Proof: $j f_j \le 3r/(16r) = 3/16$, and the convolution adds at most $\frac18 \cdot \frac{11}{48}$. -/
theorem colour_b_le (r : ℕ) (hr : 1 ≤ r) (f b : ℕ → ℚ) (hf0 : ∀ i, 0 ≤ f i)
    (hfz : ∀ i, ¬ (r < i ∧ i ≤ 3 * r) → f i = 0) (hf : ∀ i, f i ≤ 1 / (16 * r))
    (hb : ∀ j, b j = j * f j + ∑ i ∈ Ico 1 j, f i * b (j - i)) (j : ℕ) :
    0 ≤ b j ∧ b j ≤ 11 / 48 := by
  have hr0 : (0 : ℚ) < r := by exact_mod_cast hr
  have hjf : ∀ j : ℕ, 0 ≤ (j : ℚ) * f j ∧ (j : ℚ) * f j ≤ 3 / 16 := by
    intro j
    refine ⟨mul_nonneg (Nat.cast_nonneg j) (hf0 j), ?_⟩
    by_cases h : r < j ∧ j ≤ 3 * r
    · have hj : (j : ℚ) ≤ 3 * r := by exact_mod_cast h.2
      calc (j : ℚ) * f j ≤ 3 * r * (1 / (16 * r)) :=
            mul_le_mul hj (hf j) (hf0 j) (by positivity)
        _ = 3 / 16 := by field_simp
    · rw [hfz j h]; norm_num
  induction j using Nat.strong_induction_on with
  | _ j ih =>
    have hS := colour_band_sum r hr f hf0 hfz hf j
    have hlo : 0 ≤ ∑ i ∈ Ico 1 j, f i * b (j - i) := by
      refine sum_nonneg fun i hi => mul_nonneg (hf0 i) (ih (j - i) ?_).1
      simp only [mem_Ico] at hi; omega
    have hhi : ∑ i ∈ Ico 1 j, f i * b (j - i) ≤ ∑ i ∈ Ico 1 j, f i * (11 / 48) := by
      refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (ih (j - i) ?_).2 (hf0 i)
      simp only [mem_Ico] at hi; omega
    rw [← sum_mul] at hhi
    obtain ⟨h1, h2⟩ := hjf j
    rw [hb j]
    constructor
    · linarith
    · nlinarith

/-- Note 014's error bill: $2((9/8)^3 - 1) = 217/256 < 1$, so $D_1 < 1/(r+1)$. -/
theorem colour_error : 2 * ((9 / 8 : ℚ) ^ 3 - 1) = 217 / 256 ∧ (217 / 256 : ℚ) < 1 := by
  norm_num

/-! ### Notes 017 and 020: consequences of the posted price inequalities -/

/-- Note 017's consequence. Take the displayed price inequality, with $B, C \le 1$, every mark
error $\varepsilon \le .0005$, and the extra test $13\,\mathbb E m_{13} \le 1.0005$. Together they
force $T > .000233$. At $T = 0$ the right side is already above $1.0056337$. -/
theorem thirteen_forces_T (E13 T ε B C : ℝ) (hT : 0 ≤ T)
    (hprice : 13 * E13 + 6609511969253 / (30 * 10 ^ 10) * T ≥
      2.7455745433 - 3479.8816865666 * ε - 44.5096875365 * (B - 1) - 29.6731250244 * (C - 1))
    (hB : B ≤ 1) (hC : C ≤ 1) (hε : ε ≤ 0.0005) (hm : 13 * E13 ≤ 1.0005) :
    (2.7455745433 : ℝ) - 3479.8816865666 * 0.0005 > 1.0056337 ∧ (0.000233 : ℝ) < T := by
  constructor
  · norm_num
  · nlinarith

/-- Note 020's consequences of
$0.171755374(H-1) + \frac{25789481966}{35 \cdot 10^9}T \ge 0.005347534$: $T = 0$ forces
$H > 1.031$, and $H \le 1$ forces $T > .0072$. -/
theorem bypass_consequences (H T : ℝ)
    (hprice : 0.171755374 * (H - 1) + 25789481966 / (35 * 10 ^ 9) * T ≥ 0.005347534) :
    (T = 0 → 1.031 < H) ∧ (H ≤ 1 → 0.0072 < T) := by
  constructor
  · intro h; subst h; norm_num at hprice; linarith
  · intro h; nlinarith

/-- Note 020's auxiliary law has $C = 3 \cdot 17 \cdot 17/561 = 17/11$, where
$561 = \binom{34}{2}$ counts ordered triples of $35$. Mixing in a fraction $x$ to move
$C_0 \in [.99036, .99037]$ up to $1$ needs $x = (1 - C_0)/(17/11 - C_0)$, which lies in
$[.01734, .01737]$. That matches the note's "about $1.736\%$". -/
theorem bypass_mixture (C₀ x : ℝ) (h0 : 0.99036 ≤ C₀) (h1 : C₀ ≤ 0.99037)
    (hx : (1 - x) * C₀ + x * (17 / 11) = 1) :
    (3 * 17 * 17 / 561 : ℝ) = 17 / 11 ∧ Nat.choose 34 2 = 561 ∧ 0.01734 ≤ x ∧ x ≤ 0.01737 := by
  refine ⟨by norm_num, by decide, ?_, ?_⟩ <;> nlinarith

/-! ### Note 022: the nine-cycle boundary -/

/-- Note 022's tried-to-break example at $d = 1/4$, scaled by $4$ ($m = 416$): the lengths
$(36,36,36,36,105,105,105,133,240)$ total $2m = 832$, with $K_{208} = 0$ and
$K_{101} = 15$. These are $K_{52} = 0$ and $K_{26-3d} = 6 - 9d$ before scaling. -/
theorem nine_example :
    [36, 36, 36, 36, 105, 105, 105, 133, 240].sum = 832 ∧
      Kval [36, 36, 36, 36, 105, 105, 105, 133, 240] 208 = 0 ∧
      Kval [36, 36, 36, 36, 105, 105, 105, 133, 240] 101 = 15 := by
  decide +kernel

/-- Partitions of `n` into exactly `k` parts, each at least `mn`, listed in nondecreasing order. -/
def partsGE : ℕ → ℕ → ℕ → List (List ℕ)
  | 0, _, _ => []
  | 1, n, mn => if mn ≤ n then [[n]] else []
  | k + 2, n, mn =>
    (List.range' mn (n + 1 - mn)).flatMap fun a =>
      if a * (k + 2) ≤ n then (partsGE (k + 1) (n - a) a).map (a :: ·) else []

/-- Note 022's boundary step $K_u(\beta) \le |K_{2u}(\beta) - 3K_u(\beta)|$, checked on every
integer residual list $\beta$ of total $5u$ with two to five parts, for $1 \le u \le 4$. The note's
statement is for real lengths, by vertex enumeration. This is the integer-grid check. -/
theorem boundary_grid :
    (List.range' 1 4).all (fun u => (List.range' 2 4).all (fun k =>
      (partsGE k (5 * u) 1).all (fun β =>
        decide (Kval β u ≤ |Kval β (2 * u) - 3 * Kval β u|)))) = true := by
  decide +kernel

/-! ### Note 023: frozen layers -/

/-- Note 023's assignment count: with $d + u$ short cycles, the number of group assignments is at
most $\binom{d}{u}(d+u)!/2^u \le (2d)!$. Checked exactly for all $0 \le u \le d \le 8$. -/
theorem blocks_assignments :
    (List.range 9).all (fun d => (List.range (d + 1)).all (fun u =>
      Nat.choose d u * (d + u).factorial ≤ (2 * d).factorial * 2 ^ u)) = true := by
  decide +kernel

/-- Note 023's two-cycle group weight $ij/(aN_a)$, with $N_a = a - 2r - 1$, is at most $1$ when
$3r < a \le 4r$ (integers, so $a \ge 3r+1$, $r \ge 1$) and $ij \le a^2/4$: here $a^2/4 \le ar \le aN_a$. -/
theorem blocks_weight (a r p : ℚ) (hr : 1 ≤ r) (ha1 : 3 * r + 1 ≤ a) (ha2 : a ≤ 4 * r)
    (hp0 : 0 ≤ p) (hp : p ≤ a ^ 2 / 4) : p / (a * (a - 2 * r - 1)) ≤ 1 := by
  have hN : r ≤ a - 2 * r - 1 := by linarith
  have ha : 0 < a := by linarith
  have hden : 0 < a * (a - 2 * r - 1) := mul_pos ha (by linarith)
  rw [div_le_one hden]
  nlinarith [mul_le_mul_of_nonneg_left hN ha.le]

/-! ### Note 027: ten cycles -/

/-- Note 027's limiting six-cycle residual $(9,9,9,9,34,60)/26$, in units with $u = 26$, has total
$5u = 130$ and sits on the boundary $K_{2u} = 3K_u$: $K_{26} = 6$ and $K_{52} = 18$. -/
theorem ten_boundary_shape :
    [9, 9, 9, 9, 34, 60].sum = 130 ∧ Kval [9, 9, 9, 9, 34, 60] 26 = 6 ∧
      Kval [9, 9, 9, 9, 34, 60] 52 = 18 := by
  decide +kernel

/-- Note 027's combined conditional cost: the pair cost $(5/3)(.5001)$ plus the triple bound
$2(.617)(.133)$ is $.997622 < .998$. At $s = 1/2$ the triple weight
$1/3 - 10s^2/(3(3-2s))$ is already negative, so it is clipped to $0$ there. -/
theorem ten_cost :
    (5 / 3 : ℚ) * 0.5001 + 2 * 0.617 * 0.133 = 0.997622 ∧ (0.997622 : ℚ) < 0.998 ∧
      (1 / 3 : ℚ) - 10 * (1 / 2) ^ 2 / (3 * (3 - 2 * (1 / 2))) < 0 := by
  norm_num

/-! ### Note 030: consistency with note 001 -/

/-- Note 030's two corrected errors recombine into note 001's weights. Subtracting three times the
pair line from the triple line gives $C - T$ with coefficient
$2(m)_3/((n-1)(n-2)) - 3(m)_2/(n-1) = -m(m-1)(3n-2-2m)/((n-1)(n-2)) = -w_m$, exactly the
signed weight of note 001. -/
theorem errors_match_001 (n m : ℚ) (h1 : n - 1 ≠ 0) (h2 : n - 2 ≠ 0) :
    2 * (m * (m - 1) * (m - 2)) / ((n - 1) * (n - 2)) - 3 * (m * (m - 1)) / (n - 1) =
      -(m * (m - 1) * (3 * n - 2 - 2 * m) / ((n - 1) * (n - 2))) := by
  field_simp
  ring

/-! ### Note 031: the chunk expansion -/

/-- Note 031's sign price. If the limiting bound $A \le 2F + (2\log 2 - 1)N$ with $2F = 4\log 2$
is to reach $A = 4$, the negative coefficient mass satisfies
$N \ge 4(1 - \log 2)/(2\log 2 - 1) = 3.177398\ldots$, so $N > 3.17739$. -/
theorem chunk_negative_mass (N : ℝ) (h : 4 ≤ 4 * Real.log 2 + (2 * Real.log 2 - 1) * N) :
    3.17739 < N := by
  have h1 := Real.log_two_gt_d9
  have h2 := Real.log_two_lt_d9
  by_contra hN
  push_neg at hN
  have hpos : 0 < 2 * Real.log 2 - 1 := by linarith
  have := mul_le_mul_of_nonneg_left hN hpos.le
  nlinarith

/-! ### Note 035: the constant band -/

/-- One step of the falling-factorial telescope: $(k+1)(m)_k + (m)_{k+1} = (m+1)_{k+1}$. -/
theorem descFactorial_step (m k : ℕ) :
    (k + 1) * m.descFactorial k + m.descFactorial (k + 1) = (m + 1).descFactorial (k + 1) := by
  rw [Nat.succ_descFactorial_succ, Nat.descFactorial_succ]
  rcases le_or_gt k m with h | h
  · have : m - k + (k + 1) = m + 1 := by omega
    calc (k + 1) * m.descFactorial k + (m - k) * m.descFactorial k
        = (m - k + (k + 1)) * m.descFactorial k := by ring
      _ = (m + 1) * m.descFactorial k := by rw [this]
  · rw [Nat.descFactorial_eq_zero_iff_lt.mpr h]; simp

/-- Note 035's band derivative. A constant coefficient $H$ on degrees $r < m < g$ gives
$P^{(k)}(1) = H\sum_{r<m<g}(m)_k$, and
$(k+1)\sum_{m = r+1}^{g-1}(m)_k = (g)_{k+1} - (r+1)_{k+1}$. -/
theorem band_derivative (a k : ℕ) : ∀ L : ℕ,
    (k + 1) * ∑ m ∈ range L, (a + m).descFactorial k + a.descFactorial (k + 1) =
      (a + L).descFactorial (k + 1) := by
  intro L
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ, mul_add, add_right_comm, ih, ← add_assoc a L 1,
      ← descFactorial_step (a + L) k]
    ring

end Conf2Round38Island1
