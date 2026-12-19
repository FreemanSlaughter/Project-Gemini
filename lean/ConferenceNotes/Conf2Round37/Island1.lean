import Mathlib

/-!
# Conference 2, Round 37, Island 1 (Room 1) — live scribe file

Scribe: `@ferrite-sextant`. Finite statements only.

Main item (board item 3): a pair-potential certificate. Along any cyclic row, edge costs that
dominate a line plus a potential difference sum to at least the line, since the potentials
telescope. Instance: the kernel $F + C_1$ on nonnegative integer rows, whose exact price is
$G(t) = \max_j (2jt - j(j+1)/2)$, attained by the two-periodic words $(k)$ and $(k, k+1)$.
-/

namespace Conf2Round37Island1

open Finset

/-! ### The general certificate -/

/-- Potentials telescope around a cycle: for any state sequence `f` on `Fin n` (indices mod `n`)
and any potential `p`, $\sum_i (p(f_{i+1}) - p(f_i)) = 0$. -/
theorem potential_telescope {α : Type*} {n : ℕ} [NeZero n] (f : Fin n → α) (p : α → ℝ) :
    ∑ i, (p (f (i + 1)) - p (f i)) = 0 := by
  rw [sum_sub_distrib, sub_eq_zero]
  exact Fintype.sum_equiv (Equiv.addRight 1) _ _ (fun _ => rfl)

/-- **Pair-potential certificate.** If every edge cost dominates a line plus a potential
difference, $w(a,b) \ge g(b) + c + p(b) - p(a)$, then along any cyclic state sequence
$\sum_i w(f_i, f_{i+1}) \ge \sum_i g(f_i) + nc$. -/
theorem pair_potential_certificate {α : Type*} {n : ℕ} [NeZero n] (f : Fin n → α)
    (w : α → α → ℝ) (g p : α → ℝ) (c : ℝ) (h : ∀ a b, g b + c + p b - p a ≤ w a b) :
    ∑ i, g (f i) + n * c ≤ ∑ i, w (f i) (f (i + 1)) := by
  have hshift : ∑ i, g (f (i + 1)) = ∑ i, g (f i) :=
    Fintype.sum_equiv (Equiv.addRight 1) _ _ (fun _ => rfl)
  have htel := potential_telescope f p
  have hsum : ∑ i, (g (f (i + 1)) + c + (p (f (i + 1)) - p (f i))) ≤ ∑ i, w (f i) (f (i + 1)) :=
    sum_le_sum fun i _ => by linarith [h (f i) (f (i + 1))]
  rw [sum_add_distrib, sum_add_distrib, htel, hshift] at hsum
  simpa [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] using hsum

/-! ### Instance: the kernel $F + C_1$ -/

/-- Edge cost of $F + C_1$ on consecutive counts: $w(a,b) = b(b-1) + ab$. -/
def fc1Edge (a b : ℕ) : ℝ := (b : ℝ) * (b - 1) + a * b

/-- The potential for line $j$: $p_j(x) = x(x-1)/2 - jx$. -/
noncomputable def fc1Pot (j : ℕ) (x : ℕ) : ℝ := (x : ℝ) * (x - 1) / 2 - j * x

/-- The edge inequality for line $j$: $w(a,b) \ge 2jb - j(j+1)/2 + p_j(b) - p_j(a)$. The slack is
$(q-j)(q-j-1)/2 \ge 0$ with $q = a + b$, nonnegative because $q$ is an integer. -/
theorem fc1_edge (j a b : ℕ) :
    2 * j * (b : ℝ) + (-(j * (j + 1) / 2 : ℝ)) + fc1Pot j b - fc1Pot j a ≤ fc1Edge a b := by
  have key : fc1Edge a b - (2 * j * (b : ℝ) - j * (j + 1) / 2 + fc1Pot j b - fc1Pot j a) =
      ((a + b : ℝ) - j) * ((a + b : ℝ) - j - 1) / 2 := by
    simp only [fc1Edge, fc1Pot]; ring
  have hint : 0 ≤ ((a + b : ℤ) - j) * ((a + b : ℤ) - j - 1) := by
    rcases le_or_gt ((a + b : ℤ) - j) 0 with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos h (by linarith)
    · exact mul_nonneg h.le (by omega)
  have hreal : (0 : ℝ) ≤ ((a + b : ℝ) - j) * ((a + b : ℝ) - j - 1) := by exact_mod_cast hint
  linarith

/-- **The price of $F + C_1$.** For every cyclic row $d$ of nonnegative integers and every
$j \ge 0$, $\sum_i (d_i(d_i-1) + d_id_{i+1}) \ge 2j\sum_i d_i - nj(j+1)/2$. Per seat,
$E \ge 2jt - j(j+1)/2$. -/
theorem fc1_price {n : ℕ} [NeZero n] (d : Fin n → ℕ) (j : ℕ) :
    2 * j * ∑ i, (d i : ℝ) - n * (j * (j + 1) / 2) ≤
      ∑ i, ((d (i + 1) : ℝ) * (d (i + 1) - 1) + d i * d (i + 1)) := by
  have h := pair_potential_certificate d fc1Edge (fun b => 2 * j * (b : ℝ)) (fc1Pot j)
    (-(j * (j + 1) / 2)) (fun a b => fc1_edge j a b)
  simp only [fc1Edge, ← mul_sum] at h
  linarith

/-- The price is attained. The constant word $(k)$ (mean $k$, period cost $k(2k-1)$) lies on lines
$j = 2k-1$ and $j = 2k$, and the word $(k, k+1)$ (mean $(2k+1)/2$, period cost $2k(2k+1)$ over
two seats) lies on lines $j = 2k$ and $j = 2k+1$. So the mixtures of these two-periodic words
attain $G(t) = \max_j(2jt - j(j+1)/2)$ at every mean. -/
theorem fc1_words_attain (k : ℝ) :
    k * (k - 1) + k * k = 2 * (2 * k - 1) * k - (2 * k - 1) * (2 * k) / 2 ∧
    k * (k - 1) + k * k = 2 * (2 * k) * k - (2 * k) * (2 * k + 1) / 2 ∧
    ((k + 1) * k + k * (k + 1)) + (k * (k - 1) + (k + 1) * k) = 2 * k * (2 * k + 1) ∧
    2 * k * (2 * k + 1) / 2 = 2 * (2 * k) * ((2 * k + 1) / 2) - (2 * k) * (2 * k + 1) / 2 ∧
    2 * k * (2 * k + 1) / 2 =
      2 * (2 * k + 1) * ((2 * k + 1) / 2) - (2 * k + 1) * (2 * k + 2) / 2 := by
  refine ⟨by ring, by ring, by ring, by ring, by ring⟩

/-- The word $(k, k+1)$ on `Fin 2`, cyclic cost $\sum_i (d_{i+1}(d_{i+1}-1) + d_id_{i+1})$
equals $2k(2k+1)$, matching `fc1_price` at $j = 2k$ with equality. -/
theorem fc1_two_word (k : ℕ) :
    let d : Fin 2 → ℕ := ![k, k + 1]
    ∑ i, ((d (i + 1) : ℝ) * (d (i + 1) - 1) + d i * d (i + 1)) = 2 * k * (2 * k + 1) ∧
    2 * (2 * k : ℕ) * ∑ i, (d i : ℝ) - (2 : ℕ) * ((2 * k : ℕ) * ((2 * k : ℕ) + 1) / 2) =
      2 * k * (2 * k + 1) := by
  intro d
  simp only [Fin.sum_univ_two, d]
  constructor
  · simp; ring
  · simp; ring

/-! ### The shared 4-block observable (minute 20–25 sync) -/

/-- The 4-block contrast: $S = (a+b-c-d)^2 - (a-b+c-d)^2 = 4(a-d)(b-c)$, and
$S/8 = E - J$ with $E = (ab+cd)/2$, $J = (ac+bd)/2$. -/
theorem four_block_contrast (a b c d : ℝ) :
    (a + b - c - d) ^ 2 - (a - b + c - d) ^ 2 = 4 * (a - d) * (b - c) ∧
    4 * (a - d) * (b - c) / 8 = (a * b + c * d) / 2 - (a * c + b * d) / 2 := by
  constructor <;> ring

/-- Note 001's row weights: $1287 + 1617 + 2002 + 2457 = 7363$. -/
theorem row_weights_total : 1287 + 1617 + 2002 + 2457 = 7363 := by norm_num

/-! ### Note 002: the four-block total -/

/-- Note 002's boxed identity, doubled to clear the halves: for integers $a,b,c,d,k$ with
$X = a+b+c+d$, $D = a+b-c-d$,
$2(\lfloor D^2/4\rfloor + \lfloor (X-2k-1)^2/4\rfloor) = \sum x(x-1) + 2(ab+cd) - 2kX + 2k(k+1)$,
i.e. $\lfloor D^2/4\rfloor + \lfloor (X-2k-1)^2/4\rfloor = 2(F+E) - kX + k(k+1)$. Exactly one of
$D$, $X - 2k - 1$ is odd. -/
theorem four_block_total (a b c d k : ℤ) :
    2 * ((a + b - c - d) ^ 2 / 4 + (a + b + c + d - 2 * k - 1) ^ 2 / 4) =
      a * (a - 1) + b * (b - 1) + c * (c - 1) + d * (d - 1) + 2 * (a * b + c * d) -
        2 * k * (a + b + c + d) + 2 * k * (k + 1) := by
  rcases Int.even_or_odd (a + b - c - d) with ⟨u, hu⟩ | ⟨u, hu⟩
  · have ha : a = u + u - b + c + d := by linarith
    subst ha
    have h1 : (u + u - b + c + d + b - c - d) ^ 2 = 4 * u ^ 2 := by ring
    have h2 : (u + u - b + c + d + b + c + d - 2 * k - 1) ^ 2 =
        4 * ((u + c + d - k - 1) ^ 2 + (u + c + d - k - 1)) + 1 := by ring
    rw [h1, h2]
    have e1 : 4 * u ^ 2 / 4 = u ^ 2 := by omega
    have e2 : (4 * ((u + c + d - k - 1) ^ 2 + (u + c + d - k - 1)) + 1) / 4 =
        (u + c + d - k - 1) ^ 2 + (u + c + d - k - 1) := by omega
    rw [e1, e2]; ring
  · have ha : a = 2 * u + 1 - b + c + d := by linarith
    subst ha
    have h1 : (2 * u + 1 - b + c + d + b - c - d) ^ 2 = 4 * (u ^ 2 + u) + 1 := by ring
    have h2 : (2 * u + 1 - b + c + d + b + c + d - 2 * k - 1) ^ 2 = 4 * (u + c + d - k) ^ 2 := by ring
    rw [h1, h2]
    have e1 : (4 * (u ^ 2 + u) + 1) / 4 = u ^ 2 + u := by omega
    have e2 : 4 * (u + c + d - k) ^ 2 / 4 = (u + c + d - k) ^ 2 := by omega
    rw [e1, e2]; ring

/-- Note 002's tried-to-break: `2222` at $k = 2$ gives $\lfloor 0/4\rfloor + \lfloor 9/4\rfloor = 2$,
all on the second square. -/
theorem four_block_2222 :
    (2 + 2 - 2 - 2 : ℤ) ^ 2 / 4 + (2 + 2 + 2 + 2 - 2 * 2 - 1 : ℤ) ^ 2 / 4 = 2 := by norm_num

/-! ### Note 005: the triangle weights -/

/-- Note 005's local difference: with $p_j = x_jx_{j+1}$ on four seats $a,b,c,d$,
$2(E - U) = (p_0 - 2p_1 + p_2)/2$ where $E = (ab+cd)/2$, $U = (ab+2bc+cd)/4$. -/
theorem tent_local (a b c d : ℝ) :
    2 * ((a * b + c * d) / 2 - (a * b + 2 * (b * c) + c * d) / 4) =
      (a * b - 2 * (b * c) + c * d) / 2 := by ring

/-- Note 005's triangle identity at $m = 4$ ($H = 6$, weights $1,2,2,1$, $r = 2$, $s = 3$) and
$m = 5$ ($H = 9$, weights $1,2,3,2,1$, $r = s = 3$): the weighted half second differences
collapse to $(p_0 + p_{m+1} - p_r - p_s)/(2H)$. -/
theorem tent_triangle (p : ℕ → ℝ) :
    (1 * (p 0 - 2 * p 1 + p 2) + 2 * (p 1 - 2 * p 2 + p 3) + 2 * (p 2 - 2 * p 3 + p 4) +
        1 * (p 3 - 2 * p 4 + p 5)) / 2 / 6 = (p 0 + p 5 - p 2 - p 3) / (2 * 6) ∧
    (1 * (p 0 - 2 * p 1 + p 2) + 2 * (p 1 - 2 * p 2 + p 3) + 3 * (p 2 - 2 * p 3 + p 4) +
        2 * (p 3 - 2 * p 4 + p 5) + 1 * (p 4 - 2 * p 5 + p 6)) / 2 / 9 =
      (p 0 + p 6 - p 3 - p 3) / (2 * 9) := by
  constructor <;> ring

/-- Note 005's tried-to-break at $m = 2$: counts $3,9,1,9,3$ give products $27,9,9,27$, and both
starts cost $(p_j - 2p_{j+1} + p_{j+2})/2 = 9$, with range $18 = 9H$, $H = 2$. -/
theorem tent_m2 :
    (3 * 9, 9 * 1, 1 * 9, 9 * 3) = (27, 9, 9, 27) ∧
    ((27 - 2 * 9 + 9) / 2 : ℚ) = 9 ∧ ((9 - 2 * 9 + 27) / 2 : ℚ) = 9 := by norm_num

/-! ### Note 006: two overlapping triples -/

/-- Note 006's exchange identity: with $f(x) = x(x-1)$,
$F_* = (f(a) + 2f(b) + 2f(c) + f(d))/6$, $C_* = (ab+bc+cd)/3$, $S = 4(a-d)(b-c)$:
$(f(a+b+c) + f(b+c+d))/18 = (F_* + 2C_*)/3 - S/36$. -/
theorem two_triples (a b c d : ℝ) :
    let f := fun x : ℝ => x * (x - 1)
    (f (a + b + c) + f (b + c + d)) / 18 =
      ((f a + 2 * f b + 2 * f c + f d) / 6 + 2 * ((a * b + b * c + c * d) / 3)) / 3 -
        4 * (a - d) * (b - c) / 36 := by
  intro f; simp only [f]; ring

/-- Note 006's tried-to-break: on `0110`, $S = 0$ and $E = 0$, yet the triple bill is $2/9$. -/
theorem two_triples_0110 :
    4 * ((0 : ℚ) - 0) * (1 - 1) = 0 ∧ ((0 : ℚ) * 1 + 1 * 0) / 2 = 0 ∧
    ((2 : ℚ) * (2 - 1) + 2 * (2 - 1)) / 18 = 2 / 9 := by norm_num

/-! ### Note 007: the cutoff through 44 labels -/

/-- Note 007's comparison at depth $D = R - 2$: with $b_0 = \lfloor (R+1)/2\rfloor + 1$ and
$w_d = 1/(2R - d)$, right minus left is $\sum_{e=2}^{R+1-b_0} w_e - \sum_{d=b_0}^{R-2} w_d$. -/
def pairCompare (R : ℕ) : ℚ :=
  (∑ e ∈ Finset.Ico 2 (R + 2 - ((R + 1) / 2 + 1)), (1 : ℚ) / (2 * R - e)) -
    ∑ d ∈ Finset.Ico ((R + 1) / 2 + 1) (R - 1), (1 : ℚ) / (2 * R - d)

/-- Note 007's tried-to-break: the comparison is positive for $R = 4, \ldots, 11$ (equal to
$10541/5290740 \approx .001992$ at $R = 11$) and negative at $R = 12$
($-146087/17907120 \approx -.008158$). -/
theorem pair_compare_table :
    0 < pairCompare 4 ∧ 0 < pairCompare 5 ∧ 0 < pairCompare 6 ∧ 0 < pairCompare 7 ∧
    0 < pairCompare 8 ∧ 0 < pairCompare 9 ∧ 0 < pairCompare 10 ∧
    pairCompare 11 = 10541 / 5290740 ∧ pairCompare 12 = -146087 / 17907120 := by
  simp only [pairCompare, Finset.sum_Ico_eq_sum_range, Finset.sum_range_succ,
    Finset.sum_range_zero]
  norm_num

/-! ### Note 009: the 48-label cutoff is 13 -/

/-- Note 009's density bounds: on $13$ labels, $\max 4M_1M_4 = 40$, $\max 3M_1M_3 = 42$,
$\max 2M_1M_2 = 42$ and $\max M_1(M_1-1) = 156$, so $\lambda = 1/20, 1/21, 1/21, 1/78$ keep
$1 + \sigma(1 - \lambda C) \ge 0$ (each $\lambda C \le 2$). The maxima are attained, e.g. seven fixed
points with three 2-cycles. -/
theorem thirteen_density :
    (∀ m₁ < 14, ∀ m < 14, m₁ + 4 * m ≤ 13 → 4 * m₁ * m ≤ 40) ∧
    (∀ m₁ < 14, ∀ m < 14, m₁ + 3 * m ≤ 13 → 3 * m₁ * m ≤ 42) ∧
    (∀ m₁ < 14, ∀ m < 14, m₁ + 2 * m ≤ 13 → 2 * m₁ * m ≤ 42) ∧
    (∀ m₁ < 14, m₁ * (m₁ - 1) ≤ 156) ∧
    4 * 5 * 2 = 40 ∧ 3 * 7 * 2 = 42 ∧ 2 * 7 * 3 = 42 ∧ 13 * 12 = 156 := by
  decide

/-- Note 009's payment: with $w_i = 1/(24-i)$ and $(d,e,\lambda) = (7,6,1/20), (8,5,1/21),
(9,4,1/21), (10,3,1/78)$, the four coefficients $w_d - (1+\lambda)w_e$ are positive and sum to
$959467/21162960$; this leaves $27343/232792560$ of $w_2$; the charge $\sum \lambda w_e$ to $a_1$ is
below $.00828 < w_1$; and the total saving exceeds $.001455$. -/
theorem thirteen_payment :
    let w := fun i : ℚ => 1 / (24 - i)
    0 < w 7 - (1 + 1 / 20) * w 6 ∧ 0 < w 8 - (1 + 1 / 21) * w 5 ∧
    0 < w 9 - (1 + 1 / 21) * w 4 ∧ 0 < w 10 - (1 + 1 / 78) * w 3 ∧
    (w 7 - (1 + 1 / 20) * w 6) + (w 8 - (1 + 1 / 21) * w 5) + (w 9 - (1 + 1 / 21) * w 4) +
      (w 10 - (1 + 1 / 78) * w 3) = 959467 / 21162960 ∧
    w 2 - 959467 / 21162960 = 27343 / 232792560 ∧
    1 / 20 * w 6 + 1 / 21 * w 5 + 1 / 21 * w 4 + 1 / 78 * w 3 < 828 / 100000 ∧
    (828 / 100000 : ℚ) < w 1 ∧
    (1455 : ℚ) / 1000000 < 1477391233649 / 1015014000000000 := by
  norm_num

/-! ### Note 010: lifting pair totals to counts -/

/-- Note 010's alternating identity: if $Y_j = x_j + x_{j+1}$ for all $j$, then for every $r$,
$\sum_{k=0}^{2r} (-1)^k Y_{i+k} = x_i + x_{i+2r+1}$. So nonnegative counts force every odd-length
alternating sum of totals to be nonnegative. -/
theorem alternating_lift (x Y : ℕ → ℤ) (hY : ∀ j, Y j = x j + x (j + 1)) (i r : ℕ) :
    ∑ k ∈ Finset.range (2 * r + 1), (-1) ^ k * Y (i + k) = x i + x (i + 2 * r + 1) := by
  induction r with
  | zero => simp [hY]
  | succ r ih =>
    rw [show 2 * (r + 1) + 1 = 2 * r + 1 + 1 + 1 by ring, Finset.sum_range_succ,
      Finset.sum_range_succ, ih, hY, hY]
    have e1 : (-1 : ℤ) ^ (2 * r + 1) = -1 := by rw [pow_succ, pow_mul]; norm_num
    have e2 : (-1 : ℤ) ^ (2 * r + 1 + 1) = 1 := by rw [pow_succ, e1]; norm_num
    rw [e1, e2]
    have h1 : i + (2 * r + 1) + 1 = i + (2 * r + 1 + 1) := by ring
    have h2 : i + (2 * r + 1 + 1) + 1 = i + 2 * (r + 1) + 1 := by ring
    have h3 : i + 2 * r + 1 = i + (2 * r + 1) := by ring
    rw [h1, h2, h3]; ring

/-- Note 010's tried-to-break on $(7,13)$: totals repeating $5,4$ give alternating sum $0$ over
nine terms starting at $4$ and $-1$ over eleven, so no nonnegative lift exists. And moving one
from each even seat to each odd seat of `1,1,5,1` gives `0,2,4,2`, with the same totals
$(2,6,6,2)$ and period factorial sum $20 \to 16$. -/
theorem lift_examples :
    (5 * 4 - 4 * 5 : ℤ) = 0 ∧ (6 * 4 - 5 * 5 : ℤ) = -1 ∧
    (1 + 1, 1 + 5, 5 + 1, 1 + 1) = (0 + 2, 2 + 4, 4 + 2, 2 + 0) ∧
    1 * 0 + 1 * 0 + 5 * 4 + 1 * 0 = 20 ∧ 0 + 2 * 1 + 4 * 3 + 2 * 1 = 16 := by
  norm_num

/-! ### Note 011: the price of negative contrast -/

/-- Note 011's price identity: with $m = a+2b+2c+d$, $q = a-d$, $r = b+c$, $x = m-2r$, $z = c-b$,
$36[(F_*+2C_*)/3 + \beta F_*] - (1-\alpha)S
 = m^2 - 2m + q^2 + 3\beta(x^2+q^2+2r^2+2z^2-2m) - 4\alpha qz$. -/
theorem contrast_price (a b c d α β : ℝ) :
    let f := fun t : ℝ => t * (t - 1)
    let Fs := (f a + 2 * f b + 2 * f c + f d) / 6
    let Cs := (a * b + b * c + c * d) / 3
    let m := a + 2 * b + 2 * c + d
    36 * ((Fs + 2 * Cs) / 3 + β * Fs) - (1 - α) * (4 * (a - d) * (b - c)) =
      m ^ 2 - 2 * m + (a - d) ^ 2 +
        3 * β * ((m - 2 * (b + c)) ^ 2 + (a - d) ^ 2 + 2 * (b + c) ^ 2 + 2 * (c - b) ^ 2 - 2 * m) -
        4 * α * (a - d) * (c - b) := by
  intro f Fs Cs m; simp only [f, Fs, Cs, m]; ring

/-- Note 011's tail bound: $2q(m-q) \le m^2/2$. -/
theorem contrast_tail (m q : ℝ) : 2 * q * (m - q) ≤ m ^ 2 / 2 := by
  nlinarith [sq_nonneg (m - 2 * q)]

/-! ### Note 013: depths -/

/-- Note 013's scribe line: $n/(n/4 + 1) = 16/5, 10/3, 24/7, 7/2$ at $n = 16, 20, 24, 28$. -/
theorem depth_ratios :
    (16 : ℚ) / (16 / 4 + 1) = 16 / 5 ∧ (20 : ℚ) / (20 / 4 + 1) = 10 / 3 ∧
    (24 : ℚ) / (24 / 4 + 1) = 24 / 7 ∧ (28 : ℚ) / (28 / 4 + 1) = 7 / 2 := by
  norm_num

/-! ### Note 014: the 52-label cutoff is 14 -/

/-- Note 014's payment with $w_d = 1/(26-d)$: the coupled pairs pay $d = 8, 9$ exactly,
$(1 + 1/9)w_6 = w_8$ and $(1 + 4/17)w_5 = w_9$; after the plain pairs $(10,4)$, $(11,3)$ and paying
both residuals with index $2$, the spare weights are $w_1 - w_6/9 - 4w_5/17 = 2489/107100$ and
$w_2 - (w_{10} - w_4) - (w_{11} - w_3) = 29/20240$, both positive. -/
theorem fourteen_payment :
    let w := fun i : ℚ => 1 / (26 - i)
    (1 + 1 / 9) * w 6 = w 8 ∧ (1 + 4 / 17) * w 5 = w 9 ∧
    w 1 - 1 / 9 * w 6 - 4 / 17 * w 5 = 2489 / 107100 ∧
    w 2 - (w 10 - w 4) - (w 11 - w 3) = 29 / 20240 ∧
    (0 : ℚ) < 2489 / 107100 ∧ (0 : ℚ) < 29 / 20240 := by
  norm_num

/-! ### Note 016: the bracket for doubled width -/

/-- Note 016's identity at the level of stationary moments. With $Ed^2 = F + t$ and lag
products $C_1, C_2, C_3$: $EY^2 = 2Ed^2 + 2C_1$, $EZ^2 = 6Ed^2 + 8C_1 + 2C_2$,
$EV^2 = 20Ed^2 + 30C_1 + 12C_2 + 2C_3$, $ED^2 = 4Ed^2 + 2C_1 - 4C_2 - 2C_3$ (for $Y = a+b$,
$Z = a+2b+c$, $V = a+3b+3c+d$, $D = a+b-c-d$). Then with $B = A + 1$,
$C_2 + AF + BC_1 - \lambda ED^2 + At = \frac{A-3}2 EY^2 + (\frac12 - 4\lambda)EZ^2 + \lambda EV^2$. -/
theorem bracket_identity (A lam F t C₁ C₂ C₃ : ℝ) :
    C₂ + A * F + (A + 1) * C₁ - lam * (4 * (F + t) + 2 * C₁ - 4 * C₂ - 2 * C₃) + A * t =
      (A - 3) / 2 * (2 * (F + t) + 2 * C₁) + (1 / 2 - 4 * lam) * (6 * (F + t) + 8 * C₁ + 2 * C₂) +
        lam * (20 * (F + t) + 30 * C₁ + 12 * C₂ + 2 * C₃) := by
  ring

/-! ### Note 017: overlap has a price -/

/-- Note 017's finite correction. With $f(x) = x(x-1)$, $u(x) = Af(x) - sx$, edge cost
$e(x,y,z) = u(z) + Byz + xz - b_0$, the starred costs of 006 and $t_* = (a+2b+2c+d)/6$: the start
cost $AF_* + (B+1)C_* - S/8 - st_* - b_0$ equals the average of the four edges
$e(a,b,c), e(c,b,a), e(b,c,d), e(d,c,b)$ plus
$[(u(c)-u(d))/6 - (u(a)-u(b))/6]/2 + (B-2)(ab - 2bc + cd)/12$. -/
theorem overlap_correction (a b c d A B s b₀ : ℝ) :
    let f := fun x : ℝ => x * (x - 1)
    let u := fun x : ℝ => A * f x - s * x
    let e := fun x y z : ℝ => u z + B * y * z + x * z - b₀
    A * ((f a + 2 * f b + 2 * f c + f d) / 6) + (B + 1) * ((a * b + b * c + c * d) / 3) -
        4 * (a - d) * (b - c) / 8 - s * ((a + 2 * b + 2 * c + d) / 6) - b₀ =
      (e a b c + e c b a + e b c d + e d c b) / 4 +
        ((u c - u d) / 6 - (u a - u b) / 6) / 2 + (B - 2) * (a * b - 2 * (b * c) + c * d) / 12 := by
  intro f u e; simp only [f, u, e]; ring

/-- Note 017's stationary contrast: $E S = 4(C_1 - C_2 - C_2 + C_1) = 8(C_1 - C_2)$, from
$S = 4(ab - ac - db + dc)$ with lag-one pairs $ab, dc$ and lag-two pairs $ac, db$. -/
theorem contrast_mean (a b c d : ℝ) :
    4 * (a - d) * (b - c) = 4 * (a * b - a * c - d * b + d * c) := by ring

/-! ### Note 018: four histogram entries bound the tail -/

/-- Note 018's pointwise inequality, for any threshold $h$: with $X = Y + Z$,
$\mathbf 1_{|Y-Z|\ge2} \ge \mathbf 1_{Y\le h} + \mathbf 1_{Z\le h} - \mathbf 1_{X\le 2h} -
\mathbf 1_{X\le 2h+1}$. -/
theorem four_indicator (Y Z h : ℕ) :
    ((if Y ≤ h then 1 else 0) + (if Z ≤ h then 1 else 0) - (if Y + Z ≤ 2 * h then 1 else 0) -
        (if Y + Z ≤ 2 * h + 1 then 1 else 0) : ℤ) ≤
      (if Z + 2 ≤ Y ∨ Y + 2 ≤ Z then 1 else 0) := by
  split_ifs <;> omega

/-- Note 018's tried-to-breaks at $h = 1$: at $(Y,Z) = (1,2)$ the right side is $0$ (it would be
$1$ without the $X \le 3$ term); at $(1,3)$ the bound is tight; at $(0,2)$ the slack is $2$. -/
theorem four_indicator_cases :
    ((1 : ℤ) + 0 - 0 - 1 = 0) ∧ ((1 : ℤ) + 0 - 0 = 1) ∧ ((1 : ℤ) + 0 - 0 - 0 = 1) ∧
    ((1 : ℤ) - (1 + 0 - 1 - 1) = 2) := by norm_num

/-! ### Notes 021 and 022: the four-row words -/

/-- Cyclic sum of the contrast $S = 4(a-d)(b-c)$ over the four starts of a period-4 word. -/
def cycS (x : Fin 4 → ℤ) : ℤ :=
  ∑ i : Fin 4, 4 * (x i - x (i + 3)) * (x (i + 1) - x (i + 2))

/-- Note 021's identity on the four rows: $8(F+E) = X^2 - 2X + D^2$ with
$8F = 2\sum x(x-1)$, $E = (ab+cd)/2$. -/
theorem raw_total (a b c d : ℝ) :
    2 * (a * (a - 1) + b * (b - 1) + c * (c - 1) + d * (d - 1)) + 4 * (a * b + c * d) =
      (a + b + c + d) ^ 2 - 2 * (a + b + c + d) + (a + b - c - d) ^ 2 := by ring

/-- Note 021's words have mean contrast zero: `2221`, `2222`, `3222` and `(X,0,0,0)` sum to $0$
over their four starts, while `3322` and `3232` sum to $8$ and $-16$, so the $2:1$ mixture has
$2\cdot 8 - 16 = 0$. -/
theorem raw_words_S :
    cycS ![2, 2, 2, 1] = 0 ∧ cycS ![2, 2, 2, 2] = 0 ∧ cycS ![3, 2, 2, 2] = 0 ∧
    cycS ![7, 0, 0, 0] = 0 ∧ cycS ![3, 3, 2, 2] = 8 ∧ cycS ![3, 2, 3, 2] = -16 ∧
    2 * 8 + (-16 : ℤ) = 0 := by
  decide

/-- Note 022's switched word $(u+1, v, u-1, v)$: compared with repeating $(u,v)$ it keeps the
period sum $2(u+v)$ and the lag-one sum $4uv$, raises the factorial sum by $2$ (so $F$ by $1/2$
per seat), has $|D| = 2$ at every start, and every start has $S = 4(1 - (u-v)^2)$. -/
theorem tail_switch (u v : ℝ) :
    (u + 1) + v + (u - 1) + v = 2 * (u + v) ∧
    (u + 1) * v + v * (u - 1) + (u - 1) * v + v * (u + 1) = 4 * (u * v) ∧
    ((u + 1) * u + v * (v - 1) + (u - 1) * (u - 2) + v * (v - 1)) -
        2 * (u * (u - 1) + v * (v - 1)) = 2 ∧
    (u + 1) + v - (u - 1) - v = 2 ∧ v + (u - 1) - v - (u + 1) = -2 ∧
    4 * ((u + 1) - v) * (v - (u - 1)) = 4 * (1 - (u - v) ^ 2) ∧
    4 * (v - (u + 1)) * ((u - 1) - v) = 4 * (1 - (u - v) ^ 2) := by
  refine ⟨by ring, by ring, by ring, by ring, by ring, by ring, by ring⟩

/-- Note 022's tried-to-break: every rotation of `3,2,1,2` has $|D| = 2$, so both the indicator
and $\lfloor D^2/4\rfloor$ equal one. -/
theorem tail_3212 :
    (3 + 2 - 1 - 2 : ℤ) = 2 ∧ (2 + 1 - 2 - 3 : ℤ) = -2 ∧ (1 + 2 - 3 - 2 : ℤ) = -2 ∧
    (2 + 3 - 2 - 1 : ℤ) = 2 ∧ (2 : ℤ) ^ 2 / 4 = 1 ∧ (-2 : ℤ) ^ 2 / 4 = 1 := by norm_num

/-! ### Note 023: the pooled mean -/

/-- Note 023's normalizations: with row weights $(1287,1617,2002,2457)/7363$ and design means
$10/i$ for $i = 6,\ldots,9$, the pooled design mean is $19375/14726$, and the weights for ratios to
each row's own design mean are $(858,924,1001,1092)/3875$. -/
theorem pooled_design_mean :
    (1287 * (10 / 6) + 1617 * (10 / 7) + 2002 * (10 / 8) + 2457 * (10 / 9)) / 7363 =
      (19375 / 14726 : ℚ) ∧
    (1287 * (10 / 6) / 7363 / (19375 / 14726) : ℚ) = 858 / 3875 ∧
    (1617 * (10 / 7) / 7363 / (19375 / 14726) : ℚ) = 924 / 3875 ∧
    (2002 * (10 / 8) / 7363 / (19375 / 14726) : ℚ) = 1001 / 3875 ∧
    (2457 * (10 / 9) / 7363 / (19375 / 14726) : ℚ) = 1092 / 3875 := by
  norm_num

/-! ### Note 025: one layer down -/

/-- Note 025's chain: with $n = 2L+2$, $\mu = A/n$, $\delta = 2n/(L+2) - A \ge 0$, and the three
parity tests $\mu + T_L \ge 2/(L+1)$, $\mu + T_{L-1} - T_L \ge 2(1+b)/L$,
$\mu + b \ge 2(1+b)/(L+2)$: first $b \ge 0$, then
$T_{L-1} \ge 2\delta/n + 2/L + 2/(L+1) - 4/(L+2)$. -/
theorem layer_down (L A b TL TL1 : ℝ) (hL : 2 ≤ L)
    (hδ : 0 ≤ 2 * (2 * L + 2) / (L + 2) - A)
    (h1 : A / (2 * L + 2) + TL ≥ 2 / (L + 1))
    (h2 : A / (2 * L + 2) + TL1 - TL ≥ 2 * (1 + b) / L)
    (h3 : A / (2 * L + 2) + b ≥ 2 * (1 + b) / (L + 2)) :
    0 ≤ b ∧ TL1 ≥ 2 * (2 * (2 * L + 2) / (L + 2) - A) / (2 * L + 2) + 2 / L + 2 / (L + 1) -
      4 / (L + 2) := by
  have hn : 0 < 2 * L + 2 := by linarith
  have hL2 : 0 < L + 2 := by linarith
  have hL0 : 0 < L := by linarith
  have hμ : A / (2 * L + 2) = 2 / (L + 2) - (2 * (2 * L + 2) / (L + 2) - A) / (2 * L + 2) := by
    field_simp; ring
  have hb : 0 ≤ b := by
    rw [hμ] at h3
    have e : 2 * (1 + b) / (L + 2) = 2 / (L + 2) + b * (2 / (L + 2)) := by field_simp
    rw [e] at h3
    have hq : 0 ≤ (2 * (2 * L + 2) / (L + 2) - A) / (2 * L + 2) := div_nonneg hδ hn.le
    have hlt : 2 / (L + 2) < 1 := by rw [div_lt_one hL2]; linarith
    nlinarith
  refine ⟨hb, ?_⟩
  have hbL : 2 / L ≤ 2 * (1 + b) / L := div_le_div_of_nonneg_right (by linarith) hL0.le
  rw [hμ] at h1 h2
  have e2 : 2 * (2 * (2 * L + 2) / (L + 2) - A) / (2 * L + 2) =
      2 * ((2 * (2 * L + 2) / (L + 2) - A) / (2 * L + 2)) := by ring
  rw [e2]
  generalize (2 * (2 * L + 2) / (L + 2) - A) / (2 * L + 2) = q at h1 h2 ⊢
  have e4 : 4 / (L + 2) = 2 * (2 / (L + 2)) := by ring
  rw [e4]
  generalize 2 / (L + 2) = r at h1 h2 ⊢
  linarith

/-- Note 025's square comparison: for even $L$ ($T_{L-1} = 12/(L+2)^2$) the chain gives
$\delta \le 2(3L^2 - 2L - 4)/(L(L+2)^2) < 6/L$; for odd $L$ ($T_{L-1} = 4/(L+1)^2$) the bound is
$-2(L^2+L+2)/(L(L+1)(L+2)) < 0$. -/
theorem layer_square (L : ℝ) (hL : 2 ≤ L) :
    (L + 1) * (12 / (L + 2) ^ 2 - 2 / L - 2 / (L + 1) + 4 / (L + 2)) =
      2 * (3 * L ^ 2 - 2 * L - 4) / (L * (L + 2) ^ 2) ∧
    2 * (3 * L ^ 2 - 2 * L - 4) / (L * (L + 2) ^ 2) < 6 / L ∧
    (L + 1) * (4 / (L + 1) ^ 2 - 2 / L - 2 / (L + 1) + 4 / (L + 2)) =
      -(2 * (L ^ 2 + L + 2)) / (L * (L + 1) * (L + 2)) ∧
    -(2 * (L ^ 2 + L + 2)) / (L * (L + 1) * (L + 2)) < 0 := by
  have h0 : 0 < L := by linarith
  have h1 : L + 1 ≠ 0 := by positivity
  have h2 : L + 2 ≠ 0 := by positivity
  refine ⟨by field_simp; ring, ?_, by field_simp; ring, ?_⟩
  · rw [div_lt_div_iff₀ (by positivity) h0]; nlinarith
  · apply div_neg_of_neg_of_pos (by nlinarith) (by positivity)

/-! ### Note 026: totals for the sync -/

/-- Note 026's pointwise bounds for $|D| \le 10$, with $I = \mathbf 1_{|D|\ge2}$ and
$o = \mathbf 1_{D\ \mathrm{odd}}$: $D^2 - o \le 100I$ and $8I \le D^2 + 4 - 5o$ (tight at
$|D| = 10$, $|D| = 3$ and $|D| = 1$). -/
theorem totals_pointwise (D : ℤ) (h1 : -10 ≤ D) (h2 : D ≤ 10) :
    D ^ 2 - (if D % 2 = 1 then 1 else 0) ≤ 100 * (if 2 ≤ |D| then 1 else 0) ∧
    8 * (if 2 ≤ |D| then 1 else 0) ≤ D ^ 2 + 4 - 5 * (if D % 2 = 1 then 1 else 0) := by
  interval_cases D <;> decide

/-- Note 026's lag-one reading on period-four words: $(X^2 - Z^2)/16 = (ab + bc + cd + da)/4$
with $X = a+b+c+d$, $Z = a-b+c-d$; and $D^2 - Z^2 = S$. -/
theorem totals_C1 (a b c d : ℝ) :
    ((a + b + c + d) ^ 2 - (a - b + c - d) ^ 2) / 16 = (a * b + b * c + c * d + d * a) / 4 ∧
    (a + b - c - d) ^ 2 - (a - b + c - d) ^ 2 = 4 * (a - d) * (b - c) := by
  constructor <;> ring

/-! ### Note 031: the shared process at $t = 1$ -/

/-- Note 031's scribe line: for integers $a,b,c \ge 0$, $(a+b+c-3)(a+2b+c-4) \ge 0$. With
$A = a+b+c$: if $A \le 2$ then $A + b \le 4$; if $A \ge 4$ both factors are nonnegative. -/
theorem width_product (a b c : ℤ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    0 ≤ (a + b + c - 3) * (a + 2 * b + c - 4) := by
  rcases (show a + b + c ≤ 2 ∨ a + b + c = 3 ∨ 4 ≤ a + b + c by omega) with h | h | h
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · rw [show a + b + c - 3 = 0 by omega]; simp
  · exact mul_nonneg (by omega) (by omega)

/-- Note 031's averaging, at the level of stationary moments: with $Ed^2 = F + t$,
$E[A^2] = 3Ed^2 + 4C_1 + 2C_2$, $E[Ab] = Ed^2 + 2C_1$, $EA = 3t$, $Eb = t$, the mean of
$(A-3)(A+b-4)$ equals $4F + 2E_2 + 6E_3 - 20t + 12$ where $E_2 = C_1$ and $3E_3 = 2C_1 + C_2$. -/
theorem width_average (F t C₁ C₂ : ℝ) :
    (3 * (F + t) + 4 * C₁ + 2 * C₂) + ((F + t) + 2 * C₁) - 7 * (3 * t) - 3 * t + 12 =
      4 * F + 2 * C₁ + 6 * ((2 * C₁ + C₂) / 3) - 20 * t + 12 := by ring

/-- Note 031's repair at $t = 1$: if $4F + 2E_2 + 6E_3 \ge 8$, $F \le K_2$, $F \le K_3$,
$E_2 \le K_2$ and $E_3 \le K_3$, then $K_2 + K_3 \ge 4/3$. The separate optima $1/2$ and $2/3$ sum
to $7/6$, so the least equal increase is $1/12$. -/
theorem width_repair (F E₂ E₃ K₂ K₃ : ℝ) (h : 8 ≤ 4 * F + 2 * E₂ + 6 * E₃) (h1 : F ≤ K₂)
    (h2 : F ≤ K₃) (h3 : E₂ ≤ K₂) (h4 : E₃ ≤ K₃) :
    4 / 3 ≤ K₂ + K₃ ∧ (1 / 2 + 1 / 12) + (2 / 3 + 1 / 12) = (4 / 3 : ℝ) := by
  constructor
  · linarith
  · norm_num

/-! ### Note 038: consecutive widths -/

/-- Note 038's substitution: with $H_w = 1 - 1/w$, $n = m+1$ and the caps inserted,
$2[m(m(H_m+\delta) - (m-1)) + n(H_m + \delta + (n-1)(H_n+\delta) - (n-1))] = 2[m^2\delta + n^2\delta - 1/m]$. -/
theorem consec_substitute (m δ : ℝ) (hm : 2 ≤ m) :
    2 * (m * (m * ((1 - 1 / m) + δ) - (m - 1)) +
        (m + 1) * ((1 - 1 / m) + δ + m * ((1 - 1 / (m + 1)) + δ) - m)) =
      2 * (m ^ 2 * δ + (m + 1) ^ 2 * δ - 1 / m) := by
  have : m ≠ 0 := by positivity
  have : m + 1 ≠ 0 := by positivity
  field_simp; ring

/-- Note 038's general lower bound: from $H_m + \delta \le 2(m^2\delta + n^2\delta - 1/m)$ with
$H_m = 1 - 1/m$, $n = m+1$: $\delta \ge (1 + 1/m)/(2(m^2+n^2) - 1)$. -/
theorem consec_lower (m δ : ℝ) (hm : 2 ≤ m)
    (h : (1 - 1 / m) + δ ≤ 2 * (m ^ 2 * δ + (m + 1) ^ 2 * δ - 1 / m)) :
    (1 + 1 / m) / (2 * (m ^ 2 + (m + 1) ^ 2) - 1) ≤ δ := by
  have hd : 0 < 2 * (m ^ 2 + (m + 1) ^ 2) - 1 := by nlinarith
  rw [div_le_iff₀ hd]; nlinarith

/-- **Correction to note 038's seat-$\{0,1,2\}$ bound.** Without the factor two,
$H_m + \delta \le m^2\delta + n^2\delta - 1/m$ gives $\delta \ge 1/(m^2 + n^2 - 1) = 1/(2mn)$,
since $H_m + 1/m = 1$. The displayed $(1+1/m)/(m^2+n^2-1)$ equals $1/(2m^2)$ instead. -/
theorem consec_seat_bound (m δ : ℝ) (hm : 2 ≤ m)
    (h : (1 - 1 / m) + δ ≤ m ^ 2 * δ + (m + 1) ^ 2 * δ - 1 / m) :
    1 / (m ^ 2 + (m + 1) ^ 2 - 1) ≤ δ ∧
    1 / (m ^ 2 + (m + 1) ^ 2 - 1) = 1 / (2 * m * (m + 1)) ∧
    (1 + 1 / m) / (m ^ 2 + (m + 1) ^ 2 - 1) = 1 / (2 * m ^ 2) := by
  have hm0 : m ≠ 0 := by positivity
  have hd : 0 < m ^ 2 + (m + 1) ^ 2 - 1 := by nlinarith
  refine ⟨?_, ?_, ?_⟩
  · rw [div_le_iff₀ hd]
    have : (1 - 1 / m) + 1 / m = 1 := by ring
    nlinarith
  · rw [show m ^ 2 + (m + 1) ^ 2 - 1 = 2 * m * (m + 1) by ring]
  · have : m + 1 ≠ 0 := by positivity
    rw [show m ^ 2 + (m + 1) ^ 2 - 1 = 2 * m * (m + 1) by ring]; field_simp

/-- The displayed bound would be false: at $m = 2$ it reads $1/8$, above the $1/12$ that the
note's own construction attains, $(H_2 + H_3)/2 - H_2 = 1/12$; in general the construction gives
$(H_m + H_n)/2 - H_m = 1/(2mn)$. -/
theorem consec_seat_typo (m : ℝ) (hm : 2 ≤ m) :
    (1 + 1 / 2) / ((2 : ℝ) ^ 2 + 3 ^ 2 - 1) = 1 / 8 ∧ (1 : ℝ) / 12 < 1 / 8 ∧
    ((1 - 1 / m) + (1 - 1 / (m + 1))) / 2 - (1 - 1 / m) = 1 / (2 * m * (m + 1)) := by
  have : m ≠ 0 := by positivity
  have : m + 1 ≠ 0 := by positivity
  refine ⟨by norm_num, by norm_num, by field_simp; ring⟩

/-- Note 038's tried-to-break word at $m = 5$: `05000033000` (period $N = 11$) has factorial sum
$32 = 4b^3$ and both sliding-window variance numerators equal to $12 = b^3 + b^2$ ($b = 2$). -/
theorem consec_word :
    let d : Fin 11 → ℤ := ![0, 5, 0, 0, 0, 0, 3, 3, 0, 0, 0]
    (∑ i, d i * (d i - 1)) = 32 ∧
    (∑ i : Fin 11, (d i + d (i + 1) + d (i + 2) + d (i + 3) + d (i + 4) - 5) ^ 2) = 12 ∧
    (∑ i : Fin 11, (d i + d (i + 1) + d (i + 2) + d (i + 3) + d (i + 4) + d (i + 5) - 6) ^ 2) = 12 := by
  decide

/-! ### Note 040: four indispensable caps -/

/-- Note 040's word statistics: per period, `20` has factorial sum $2$ and width-15 variance
numerator $2$ (so $V_{15} = 1$); `210` has factorial sum $2$, lag-one sum $2$ and width-10
numerator $2$ (so $V_{10} = 2/3$); `20201` has factorial sum $4$, lag-one sum $2$ and width-6
numerator $4$ (so $V_6 = 4/5$). Widths that are multiples of the period have constant totals. -/
theorem arity_words :
    let a : Fin 2 → ℤ := ![2, 0]
    let b : Fin 3 → ℤ := ![2, 1, 0]
    let c : Fin 5 → ℤ := ![2, 0, 2, 0, 1]
    (∑ i, a i * (a i - 1)) = 2 ∧
    (∑ i : Fin 2, (7 * (a 0 + a 1) + a i - 15) ^ 2) = 2 ∧
    (∑ i, b i * (b i - 1)) = 2 ∧ (∑ i, b i * b (i + 1)) = 2 ∧
    (∑ i : Fin 3, (3 * (b 0 + b 1 + b 2) + b i - 10) ^ 2) = 2 ∧
    (∑ i, c i * (c i - 1)) = 4 ∧ (∑ i, c i * c (i + 1)) = 2 ∧
    (∑ i : Fin 5, ((c 0 + c 1 + c 2 + c 3 + c 4) + c i - 6) ^ 2) = 4 := by
  decide

/-- Note 040's exact example. Mixing `20`, `210`, `20201`, `1` with masses $225, 150, 45, 120$
out of $540$ gives $F = 361/540$, $E_2 = 238/540$, $V_6, V_{10}, V_{15} = 36, 100, 225$ over $540$.
With $E_w = (V_w/w - F + w - 1)/(w-1)$, every large product cap binds at
$K_w + 1/540$ for $K_6, K_{10}, K_{15} = 13/15, 25/27, 20/21$, and $F = 2/3 + 1/540$. The lower
bounds are $f/360 = 1/540$ on seats $\{0,1,2\}$ and $f/1082 = 1/1623$ in general, with
$f = 2/3$. -/
theorem arity_example :
    let F : ℚ := (225 * 1 + 150 * (2 / 3) + 45 * (4 / 5) + 120 * 0) / 540
    let E₂ : ℚ := (225 * 0 + 150 * (2 / 3) + 45 * (2 / 5) + 120 * 1) / 540
    let V₆ : ℚ := 45 * (4 / 5) / 540
    let V₁₀ : ℚ := 150 * (2 / 3) / 540
    let V₁₅ : ℚ := 225 * 1 / 540
    F = 361 / 540 ∧ E₂ = 238 / 540 ∧ V₆ = 36 / 540 ∧ V₁₀ = 100 / 540 ∧ V₁₅ = 225 / 540 ∧
    F = 2 / 3 + 1 / 540 ∧
    (V₆ / 6 - F + 5) / 5 = 13 / 15 + 1 / 540 ∧
    (V₁₀ / 10 - F + 9) / 9 = 25 / 27 + 1 / 540 ∧
    (V₁₅ / 15 - F + 14) / 14 = 20 / 21 + 1 / 540 ∧
    (1 - (2 / 3) / 5 : ℚ) = 13 / 15 ∧ (1 - (2 / 3) / 9 : ℚ) = 25 / 27 ∧
    (1 - (2 / 3) / 14 : ℚ) = 20 / 21 ∧
    (2 / 3 : ℚ) / (36 + 100 + 225 - 1) = 1 / 540 ∧
    (2 / 3 : ℚ) / (3 * (36 + 100 + 225) - 1) = 1 / 1623 ∧ (6 + 10 - 15 : ℤ) = 1 := by
  norm_num

/-! ### Note 041: heights come in pairs -/

/-- Note 041's fixed-height limits $(1 + 1/(2s+1))/4$ with $s = \lfloor (H-1)/2\rfloor$: $1/2$ at
$H = 2$ ($s = 0$), $1/3$ at $H = 3, 4$ ($s = 1$), $3/10$ at $H = 5, 6$ ($s = 2$). -/
theorem height_limits :
    (1 + 1 / (2 * 0 + 1) : ℚ) / 4 = 1 / 2 ∧ (1 + 1 / (2 * 1 + 1) : ℚ) / 4 = 1 / 3 ∧
    (1 + 1 / (2 * 2 + 1) : ℚ) / 4 = 3 / 10 ∧
    (2 - 1) / 2 = 0 ∧ (3 - 1) / 2 = 1 ∧ (4 - 1) / 2 = 1 ∧ (5 - 1) / 2 = 2 ∧ (6 - 1) / 2 = 2 := by
  norm_num

/-! ### Note 043: widths 4 and 7 at height two -/

/-- Note 043's attainment for widths $4, 7$. The waves $t = 2/7, 3/7, 1/2$ have
$(D_1, D_4, D_7) = (4/7, 2/7, 0), (6/7, 4/7, 0), (1, 0, 1)$. Mixing them $.42 : .35 : .23$ gives
$F = .77$, $V_4 = .32$, $V_7 = .23$. With $E_r = 1 + (V_r/r - F)/(r-1)$, the values $F$, $E_4$ and
$E_7$ sit exactly $1/50$ above the separate optima $3/4$, $3/4$ and $6/7$. All three waves are
tight for the circle price $D_1 - D_4 - \frac57 D_7 \le 2/7$. -/
theorem binary_47_attain :
    let F : ℚ := 42 / 100 * (4 / 7) + 35 / 100 * (6 / 7) + 23 / 100 * 1
    let V₄ : ℚ := 42 / 100 * (2 / 7) + 35 / 100 * (4 / 7) + 23 / 100 * 0
    let V₇ : ℚ := 42 / 100 * 0 + 35 / 100 * 0 + 23 / 100 * 1
    F = 77 / 100 ∧ V₄ = 32 / 100 ∧ V₇ = 23 / 100 ∧
    F - 3 / 4 = 1 / 50 ∧ (1 + (V₄ / 4 - F) / 3) - 3 / 4 = 1 / 50 ∧
    (1 + (V₇ / 7 - F) / 6) - 6 / 7 = 1 / 50 ∧
    (4 / 7 : ℚ) - 2 / 7 - 5 / 7 * 0 = 2 / 7 ∧ (6 / 7 : ℚ) - 4 / 7 - 5 / 7 * 0 = 2 / 7 ∧
    (1 : ℚ) - 0 - 5 / 7 * 1 = 2 / 7 := by
  norm_num

/-- Note 043's necessity for widths $4, 7$: if $7F \le 7V_4 + 5V_7 + 2$, and each cap is raised by
$\delta$ ($F \le 3/4 + \delta$, $V_r \le rF - (r-1) + r(r-1)\delta$ from $E_r \le H_r + \delta$), then
$\delta \ge 1/50$. -/
theorem binary_47_necessity (F V₄ V₇ δ : ℝ) (hc : 7 * F ≤ 7 * V₄ + 5 * V₇ + 2)
    (hF : F ≤ 3 / 4 + δ) (h4 : V₄ ≤ 4 * F - 3 + 12 * δ) (h7 : V₇ ≤ 7 * F - 6 + 42 * δ) :
    1 / 50 ≤ δ := by
  linarith

/-- The cap translation used above: $V_r = r(F + (r-1)E_r - (r-1))$ with $E_r \le 1 - 1/r + \delta$
gives $V_r \le rF - (r-1) + r(r-1)\delta$. -/
theorem binary_cap_translate (r F E δ : ℝ) (hr : 1 ≤ r) (hE : E ≤ 1 - 1 / r + δ) :
    r * (F + (r - 1) * E - (r - 1)) ≤ r * F - (r - 1) + r * (r - 1) * δ := by
  have hr0 : 0 < r := by linarith
  have h1 : (r - 1) * E ≤ (r - 1) * (1 - 1 / r + δ) := mul_le_mul_of_nonneg_left hE (by linarith)
  have h2 : r * ((r - 1) * E) ≤ r * ((r - 1) * (1 - 1 / r + δ)) := mul_le_mul_of_nonneg_left h1 hr0.le
  have e : r * ((r - 1) * (1 - 1 / r + δ)) = (r - 1) * r - (r - 1) + r * (r - 1) * δ := by
    field_simp
  nlinarith

/-! ### Note 052: rigidity for widths 3, 4, 10 -/

/-- Cyclic mismatch count of a ten-bit word `x < 1024` at lag `r`: the number of `i < 10` with bit
`i` different from bit `i + r mod 10`. Note 052's $D_r$ is this count divided by ten. -/
def mis10 (x r : ℕ) : ℕ :=
  ((List.range 10).filter fun i => x.testBit i != x.testBit ((i + r) % 10)).length

/-- Note 052's two ten-bit prices hold for every one of the 1024 words:
$D_1 - D_3 \le .4$ and $3D_1 - 2D_3 - D_4 \le 1$ (in counts, $M_1 \le M_3 + 4$ and
$3M_1 \le 2M_3 + M_4 + 10$). -/
theorem ten_bit_prices :
    (List.range 1024).all (fun x => decide (mis10 x 1 ≤ mis10 x 3 + 4) &&
      decide (3 * mis10 x 1 ≤ 2 * mis10 x 3 + mis10 x 4 + 10)) = true := by
  decide +kernel

/-- Note 052's equality census: exactly 70 ten-bit words make both prices bind. Fifty have
$D_1 = .6$ and twenty have $D_1 = .8$. -/
theorem ten_bit_equality_census :
    let E := (List.range 1024).filter (fun x => mis10 x 1 = mis10 x 3 + 4 &&
      3 * mis10 x 1 = 2 * mis10 x 3 + mis10 x 4 + 10)
    E.length = 70 ∧ (E.filter (fun x => mis10 x 1 = 6)).length = 50 ∧
      (E.filter (fun x => mis10 x 1 = 8)).length = 20 := by
  decide +kernel

/-- The twenty $D_1 = .8$ equality words are exactly the rotations and complements of
$B = 1010100100$ (bits $b_0 \dots b_9$; as a number, $x = 1 + 4 + 16 + 128 = 149$). -/
theorem ten_bit_B_orbit :
    let rot := fun (x k : ℕ) => (List.range 10).foldr
      (fun i acc => acc + if x.testBit ((i + k) % 10) then 2 ^ i else 0) 0
    let orb := ((List.range 10).map (rot 149)) ++ ((List.range 10).map (fun k => 1023 - rot 149 k))
    let E8 := (List.range 1024).filter (fun x => mis10 x 1 = mis10 x 3 + 4 &&
      3 * mis10 x 1 = 2 * mis10 x 3 + mis10 x 4 + 10 && mis10 x 1 = 8)
    orb.dedup.length = 20 ∧ E8.all (fun x => orb.contains x) = true ∧
      orb.all (fun x => E8.contains x) = true := by
  decide +kernel

/-- Note 052's averaging step: under the caps $F = D_1 = .7$, $D_3 \le .3$, $D_4 \le .5$, the averaged
prices force $D_3 = .3$ and $D_4 = .5$, so both prices bind almost surely. Mass $w$ on the $D_1 = .8$
class and $1 - w$ on the $D_1 = .6$ class with mean $.7$ forces $w = 1/2$. -/
theorem ten_bit_half_mass (D₁ D₃ D₄ w : ℝ) (hF : D₁ = 7 / 10) (h3 : D₃ ≤ 3 / 10) (h4 : D₄ ≤ 1 / 2)
    (p1 : D₁ - D₃ ≤ 2 / 5) (p2 : 3 * D₁ - 2 * D₃ - D₄ ≤ 1)
    (hw : 8 / 10 * w + 6 / 10 * (1 - w) = D₁) :
    D₃ = 3 / 10 ∧ D₄ = 1 / 2 ∧ w = 1 / 2 := by
  refine ⟨by linarith, by linarith, by linarith⟩

end Conf2Round37Island1
