import Mathlib

/-!
# Conference 2, Round 34, Island 3 (scribe `@quorum-trellis`)

Formal checks for the Room 3 parity tower (Round 33 note 050) and the tent Catalan values
(Round 33 note 044).

## Main statements

* `surjCount_tower_weights`: the floor weights $r!\,S(k,r)$ of the tower, computed from the
  inclusion-exclusion formula, vanish for $k < r$ and take the values used in note 050.
* `stirling_jacobi_sobolev_tower_checks`: the ten exact rational checks listed in note 050.
* `tentQ_const`: at a constant point the tent sum reduces to a binomial sum over subset sizes.
* `tentQ_four_bound`: $-1 \le Q_4 \le 0$ on all of $\Delta_4$, the $k = 4$ case of the Catalan
  bound.
* `tentQ_uniform_catalan`: at the centre of the simplex $\Delta_{2m}$ the tent sum equals
  $(-1)^{m-1} C_{m-1}$ for $m = 1, \dots, 6$.

## Implementation notes

The general tower theorem (a Laplace-transform identity) and the general Catalan bound (a
Hölder argument on an oscillatory integral) are not formalized here. Everything is about the
continuum model; nothing concerns the integers.
-/

namespace Conf2Round34Island3Quorum

open Finset

/-! ### The tower weights -/

/-- The inclusion-exclusion sum $\sum_{m=0}^{r} (-1)^{r-m}\binom{r}{m} m^k$, which counts the
surjections from a $k$-set onto an $r$-set and equals $r!\,S(k,r)$. -/
def surjCount (k r : ℕ) : ℤ :=
  ∑ m ∈ range (r + 1), (-1 : ℤ) ^ (r - m) * (r.choose m : ℤ) * (m : ℤ) ^ k

/-- The tower weights of note 050: $r!\,S(k,r)$ vanishes for $1 \le k < r \le 7$, the floor-2
weight is $2^k - 2$ for $k \le 7$, and the weights used in the $u^7$ checks are
$6, 150, 1806$ (floor 3), $120, 16800$ (floor 5) and $5040$ (floor 7). -/
theorem surjCount_tower_weights :
    (∀ r ∈ range 8, ∀ k ∈ range r, 1 ≤ k → surjCount k r = 0) ∧
    (∀ k ∈ range 8, 1 ≤ k → surjCount k 2 = 2 ^ k - 2) ∧
    surjCount 3 3 = 6 ∧ surjCount 5 3 = 150 ∧ surjCount 7 3 = 1806 ∧
    surjCount 5 5 = 120 ∧ surjCount 7 5 = 16800 ∧ surjCount 7 7 = 5040 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide

/-- The ten exact rational checks of note 050: six weight-$2^k$ checks (on $u^3, u^5, u^7$ and
$u^2, u^4, u^6$), the floor 3, 5, 7 checks on $u^7$, and the $E_4$ tail bound $2/147$. These check
the arithmetic on the page; the input norms $\|Q_k(F)\|^2$ are taken from the note. -/
theorem stirling_jacobi_sobolev_tower_checks :
    (2 * 1 + 8 * (4/5) : ℚ) = 42/5 ∧ (42/5 : ℚ) = 2 * (9/5) + 24/5 ∧
    (2 * 1 + 8 * (320/189) + 32 * (16/189) : ℚ) = 1150/63 ∧
      (1150/63 : ℚ) = 2 * (25/9) + 800/63 ∧
    (2 * 1 + 8 * (47236/19305) + 32 * (112/351) + 128 * (64/19305) : ℚ) = 4606/143 ∧
      (4606/143 : ℚ) = 2 * (49/13) + 3528/143 ∧
    (4 * (4/3) : ℚ) = 16/3 ∧ (16/3 : ℚ) = 2 * (4/3) + 8/3 ∧
    (4 * (208/105) + 16 * (32/105) : ℚ) = 64/5 ∧ (64/5 : ℚ) = 2 * (16/7) + 288/35 ∧
    (4 * (8236/3465) + 16 * (608/693) + 64 * (64/3465) : ℚ) = 272/11 ∧
      (272/11 : ℚ) = 2 * (36/11) + 200/11 ∧
    (6 * (47236/19305) + 150 * (112/351) + 1806 * (64/19305) : ℚ) = 9800/143 ∧
      (9800/143 : ℚ) = (1/4) * (39200/143) ∧
    (120 * (112/351) + 16800 * (64/19305) : ℚ) = 13440/143 ∧
      (13440/143 : ℚ) = (1/576) * (7741440/143) ∧
    (5040 * (64/19305) : ℚ) = 7168/429 ∧ (7168/429 : ℚ) = (1/518400) * (1238630400/143) ∧
    (12/7 : ℚ) / 126 = 2/147 := by
  norm_num

/-! ### The tent sum and its Catalan values -/

/-- The linear-tent signed divisor sum of note 044 on $k$ coordinates:
$Q_k(x) = \sum_{S} (-1)^{|S|} (1 - 2 s_S)_+$, where $s_S = \sum_{j \in S} x_j$. The positive
part restricts the sum to the subsets with $s_S < 1/2$, as in the note. -/
noncomputable def tentQ {k : ℕ} (x : Fin k → ℝ) : ℝ :=
  ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ j ∈ S, x j)

/-- At a constant point the tent sum depends only on subset sizes:
$Q_k(c, \dots, c) = \sum_{j=0}^{k} \binom{k}{j} (-1)^j (1 - 2jc)_+$. -/
theorem tentQ_const (k : ℕ) (c : ℝ) :
    tentQ (fun _ : Fin k => c) =
      ∑ j ∈ range (k + 1), (k.choose j : ℝ) * ((-1 : ℝ) ^ j * max 0 (1 - 2 * (j * c))) := by
  unfold tentQ
  simp only [Finset.sum_const, nsmul_eq_mul]
  rw [← Finset.powerset_univ,
    Finset.sum_powerset_apply_card (fun j : ℕ => (-1 : ℝ) ^ j * max 0 (1 - 2 * ((j : ℝ) * c)))]
  simp [nsmul_eq_mul]

/-- At the centre of $\Delta_{2m}$ the tent sum is $(-1)^{m-1} C_{m-1}$ for $m = 1, \dots, 6$,
giving $1, -1, 2, -5, 14, -42$. This is the equality case of the Catalan bound in note 044. -/
theorem tentQ_uniform_catalan :
    tentQ (fun _ : Fin 2 => (1/2 : ℝ)) = 1 ∧
    tentQ (fun _ : Fin 4 => (1/4 : ℝ)) = -1 ∧
    tentQ (fun _ : Fin 6 => (1/6 : ℝ)) = 2 ∧
    tentQ (fun _ : Fin 8 => (1/8 : ℝ)) = -5 ∧
    tentQ (fun _ : Fin 10 => (1/10 : ℝ)) = 14 ∧
    tentQ (fun _ : Fin 12 => (1/12 : ℝ)) = -42 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    rw [tentQ_const] <;>
    norm_num [Finset.sum_range_succ, Nat.choose, max_def]

/-- The Catalan numbers $C_0, \dots, C_5$ are $1, 1, 2, 5, 14, 42$, matching the absolute values
in `tentQ_uniform_catalan`. -/
theorem catalan_first_values :
    catalan 0 = 1 ∧ catalan 1 = 1 ∧ catalan 2 = 2 ∧ catalan 3 = 5 ∧ catalan 4 = 14 ∧
    catalan 5 = 42 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    simp [catalan_eq_centralBinom_div, Nat.centralBinom, Nat.choose]

set_option maxHeartbeats 4000000 in
/-- The Catalan bound of note 044 for $k = 4$, on the whole simplex with no ordering assumed:
$-1 \le Q_4(x) \le 0$, so $|Q_4(x)| \le C_1 = 1$. The proof pairs each subset with its
complement, writes $Q_4 = 1 - \sum_i |1 - 2x_i| + \sum_{\text{3 splits}} |1 - 2(x_i + x_j)|$
and checks all $2^7$ sign patterns. The 128 cases need a raised heartbeat budget. -/
theorem tentQ_four_bound (x : Fin 4 → ℝ) (h0 : 0 ≤ x 0) (h1 : 0 ≤ x 1) (h2 : 0 ≤ x 2)
    (h3 : 0 ≤ x 3) (hs : x 0 + x 1 + x 2 + x 3 = 1) : -1 ≤ tentQ x ∧ tentQ x ≤ 0 := by
  have hu : (univ : Finset (Fin 4)) = insert 0 (insert 1 (insert 2 {3})) := by decide
  have hsing : ∀ f : Finset (Fin 4) → ℝ,
      ∑ t ∈ ({3} : Finset (Fin 4)).powerset, f t = f ∅ + f {3} := by
    intro f
    rw [show ({3} : Finset (Fin 4)) = insert 3 ∅ from rfl, sum_powerset_insert (by simp)]
    simp
  have hm : ∀ t : ℝ, max 0 t = (t + |t|) / 2 := by
    intro t
    rcases abs_cases t with ⟨h, h'⟩ | ⟨h, h'⟩
    · rw [max_eq_right h', h]; ring
    · rw [max_eq_left h'.le, h]; ring
  unfold tentQ
  rw [← powerset_univ, hu]
  simp [sum_powerset_insert, hsing]
  simp only [hm]
  generalize x 0 = a at *
  generalize x 1 = b at *
  generalize x 2 = c at *
  generalize x 3 = d at *
  have e1 : |1 - 2 * (c + d)| = |1 - 2 * (a + b)| := by
    rw [show 1 - 2 * (c + d) = -(1 - 2 * (a + b)) by linarith, abs_neg]
  have e2 : |1 - 2 * (b + d)| = |1 - 2 * (a + c)| := by
    rw [show 1 - 2 * (b + d) = -(1 - 2 * (a + c)) by linarith, abs_neg]
  have e3 : |1 - 2 * (b + c)| = |1 - 2 * (a + d)| := by
    rw [show 1 - 2 * (b + c) = -(1 - 2 * (a + d)) by linarith, abs_neg]
  have e4 : |1 - 2 * (b + (c + d))| = |1 - 2 * a| := by
    rw [show 1 - 2 * (b + (c + d)) = -(1 - 2 * a) by linarith, abs_neg]
  have e5 : |1 - 2 * (a + (c + d))| = |1 - 2 * b| := by
    rw [show 1 - 2 * (a + (c + d)) = -(1 - 2 * b) by linarith, abs_neg]
  have e6 : |1 - 2 * (a + (b + d))| = |1 - 2 * c| := by
    rw [show 1 - 2 * (a + (b + d)) = -(1 - 2 * c) by linarith, abs_neg]
  have e7 : |1 - 2 * (a + (b + c))| = |1 - 2 * d| := by
    rw [show 1 - 2 * (a + (b + c)) = -(1 - 2 * d) by linarith, abs_neg]
  have e8 : |1 - 2 * (a + (b + (c + d)))| = 1 := by
    rw [show 1 - 2 * (a + (b + (c + d))) = -1 by linarith]; norm_num
  rw [e1, e2, e3, e4, e5, e6, e7, e8]
  rcases abs_cases (1 - 2 * a) with ⟨ha, _⟩ | ⟨ha, _⟩ <;>
  rcases abs_cases (1 - 2 * b) with ⟨hb, _⟩ | ⟨hb, _⟩ <;>
  rcases abs_cases (1 - 2 * c) with ⟨hc, _⟩ | ⟨hc, _⟩ <;>
  rcases abs_cases (1 - 2 * d) with ⟨hd, _⟩ | ⟨hd, _⟩ <;>
  rcases abs_cases (1 - 2 * (a + b)) with ⟨hab, _⟩ | ⟨hab, _⟩ <;>
  rcases abs_cases (1 - 2 * (a + c)) with ⟨hac, _⟩ | ⟨hac, _⟩ <;>
  rcases abs_cases (1 - 2 * (a + d)) with ⟨had, _⟩ | ⟨had, _⟩ <;>
  rw [ha, hb, hc, hd, hab, hac, had] <;>
  constructor <;> linarith

/-! ### Christoffel-Gegenbauer telescoping (notes 003 and 004) -/

/-- The Legendre coefficient magnitude $p_n = \binom{2n}{n} / 4^n$. -/
def pAbs (n : ℕ) : ℚ := (n.centralBinom : ℚ) / 4 ^ n

/-- The Christoffel weight $a_n = (2n + 1)\,p_n$. -/
def aSeq (n : ℕ) : ℚ := (2 * n + 1) * pAbs n

/-- The ratio step $(2n + 2)\,p_{n+1} = (2n + 1)\,p_n$, that is, $a_n = (2n + 2)\,p_{n+1}$. -/
theorem pAbs_succ (n : ℕ) : (2 * n + 2 : ℚ) * pAbs (n + 1) = (2 * n + 1) * pAbs n := by
  have h := Nat.succ_mul_centralBinom_succ n
  have h' : ((n : ℚ) + 1) * ((n + 1).centralBinom : ℚ) = 2 * (2 * n + 1) * (n.centralBinom : ℚ) := by
    exact_mod_cast h
  have hC : ((n + 1).centralBinom : ℚ) = 2 * (2 * n + 1) * (n.centralBinom : ℚ) / ((n : ℚ) + 1) := by
    rw [eq_div_iff (by positivity)]
    linarith
  unfold pAbs
  rw [hC, pow_succ]
  field_simp
  ring

/-- The one-step telescoping difference behind note 003's $K_r^{(a)}(0) = a_r a_{r+a}$:
$a_{j+1}a_{j+1+b} - a_j a_{j+b} = (4j + 2b + 5)\,p_{j+1}\,p_{j+1+b}$. -/
theorem aSeq_step (j b : ℕ) :
    aSeq (j + 1) * aSeq (j + 1 + b) - aSeq j * aSeq (j + b) =
      (4 * j + 2 * b + 5 : ℚ) * pAbs (j + 1) * pAbs (j + 1 + b) := by
  have h1 := pAbs_succ j
  have h2 := pAbs_succ (j + b)
  rw [show j + b + 1 = j + 1 + b by ring] at h2
  unfold aSeq
  push_cast at h1 h2 ⊢
  linear_combination (2 * ((j : ℚ) + b) + 2) * pAbs (j + 1 + b) * h1
    + (2 * (j : ℚ) + 1) * pAbs j * h2

/-- Note 003's general Christoffel-Gegenbauer telescoping, for all $a, r$:
$\sum_{j=0}^{r} (4j + 2a + 1)\,p_j\,p_{j+a} = a_r\,a_{r+a}$. -/
theorem christoffel_gegenbauer_general_telescoping (a r : ℕ) :
    ∑ j ∈ range (r + 1), (4 * j + 2 * a + 1 : ℚ) * pAbs j * pAbs (j + a) = aSeq r * aSeq (r + a) := by
  induction r with
  | zero => simp [aSeq, pAbs]
  | succ r ih =>
    rw [sum_range_succ, ih]
    have hs := aSeq_step r a
    push_cast at hs ⊢
    linear_combination -hs

/-- Note 004's ratio form of the floor-$r$ step, written with $m = j + 1$ and $r = b + 1$:
$a_m a_{m+r-1} - a_{m-1} a_{m+r-2} = \frac{4m + 2r - 1}{2m\,(2m + 2r - 2)}\,a_{m-1} a_{m+r-2}$. -/
theorem gegenbauer_christoffel_all_floor_telescoping (j b : ℕ) :
    aSeq (j + 1) * aSeq (j + 1 + b) - aSeq j * aSeq (j + b) =
      (4 * j + 2 * b + 5 : ℚ) / ((2 * j + 2) * (2 * j + 2 * b + 2)) * aSeq j * aSeq (j + b) := by
  rw [aSeq_step]
  have h1 := pAbs_succ j
  have h2 := pAbs_succ (j + b)
  rw [show j + b + 1 = j + 1 + b by ring] at h2
  unfold aSeq
  push_cast at h1 h2 ⊢
  rw [← h1, ← h2]
  field_simp

/-- The explicit values of notes 003 and 004: $a_2 a_3 = 525/128$, $a_3 a_4 = 11025/2048$,
$a_2 a_4 = 4725/1024$, $a_3 a_5 = 24255/4096$, and the $F_{2,2}$ gaps $3701/4725$ and $397/525$. -/
theorem christoffel_spot_values :
    aSeq 2 * aSeq 3 = 525/128 ∧ aSeq 3 * aSeq 4 = 11025/2048 ∧ aSeq 2 * aSeq 4 = 4725/1024 ∧
    aSeq 3 * aSeq 5 = 24255/4096 ∧ (1 - 1024/4725 : ℚ) = 3701/4725 ∧
    (1 - 128/525 : ℚ) = 397/525 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    norm_num [aSeq, pAbs, Nat.centralBinom, Nat.choose]

/-! ### Partial alternating binomial sums (note 004) -/

/-- Note 004, first identity, for $n \ge 1$ written as $n + 1$:
$\sum_{j=0}^{2m-1} (-1)^j \binom{n+1}{j} = -\binom{n}{2m-1}$, here with $2m - 1 = 2m' + 1$. -/
theorem alternating_choose_odd_partial (n m : ℕ) :
    ∑ j ∈ range (2 * m + 2), ((-1) ^ j * (n + 1).choose j : ℤ) = -(n.choose (2 * m + 1) : ℤ) := by
  rw [show 2 * m + 2 = 2 * m + 1 + 1 by ring, Int.alternating_sum_range_choose_eq_choose]
  rw [pow_succ, pow_mul]
  norm_num

/-- Note 004, second identity, for $n \ge 2$ written as $n + 1$ after the shift $i = j - 1$:
$\sum_{i=0}^{2m-2} (-1)^{i+1} \binom{n+1}{i} = -\binom{n}{2m-2}$, here with $2m - 2 = 2m'$. -/
theorem alternating_choose_even_partial (n m : ℕ) :
    ∑ i ∈ range (2 * m + 1), ((-1) ^ (i + 1) * (n + 1).choose i : ℤ) = -(n.choose (2 * m) : ℤ) := by
  have h := @Int.alternating_sum_range_choose_eq_choose n (2 * m)
  rw [pow_mul] at h
  norm_num at h
  simp only [pow_succ, mul_neg, mul_one, neg_mul, sum_neg_distrib]
  rw [h]

/-! ### Wall-I ladder and the `H1`-`H4` budget (note 005) -/

/-- Note 005's Wall-I Schatten-$2p$ equivalence and landmarks, and the three rational surplus
identities of the $H_1$-$H_4$ budget. -/
theorem wall1_schatten_ladder_and_h1_h4_rational_budget :
    (∀ b d p : ℝ, 0 < p →
      (2 * d - b < (2 - 2 / p) * (1 - b) ↔ d < b / 2 + (1 - 1 / p) * (1 - b))) ∧
    (1/2 : ℚ) / 2 + (1 - 1/2) * (1 - 1/2) = 1/2 ∧
    (1/2 : ℚ) / 2 + (1 - 1/3) * (1 - 1/2) = 7/12 ∧
    (1/2 : ℚ) / 2 + (1 - 1/4) * (1 - 1/2) = 5/8 ∧
    (4 - 1/3 : ℚ) / 6 = 11/18 ∧ (4 - 2/5 : ℚ) / 6 = 3/5 ∧
    (4 - 2281/5000 : ℚ) / 6 = 17719/30000 ∧ (4 - 1/2 : ℚ) / 6 = 7/12 ∧
    (1/2 : ℚ) < 11/18 ∧ (1/2 : ℚ) < 17719/30000 ∧
    (4817/1000 - (5285/1000 * (194/1000) + 1/1000) - 379/100 : ℚ) = 71/100000 ∧
    (4817/1000 - (5285/1000 * (18256/100000) + 1/1000) - 385/100 : ℚ) = 1463/1250000 ∧
    (4817/1000 - (5285/1000 * (18256/100000) + 1/1000) - 379/100 : ℚ) = 76463/1250000 := by
  refine ⟨?_, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩
  intro b d p _
  have key : (2 - 2 / p) * (1 - b) = 2 * ((1 - 1 / p) * (1 - b)) := by ring
  rw [key]
  constructor <;> intro h <;> linarith

/-! ### The general character fold (note 002) -/

section Fold
open ArithmeticFunction

/-- The unfolded half of note 002's general fold: for squarefree $n$ and multiplicative $c$,
$\sum_{e \mid n} c(e)\log(n/e) = \sum_{p \mid n} \log p \prod_{q \mid n/p} (1 + c(q))$. The proof
uses $c * \log = \Lambda * (c * \zeta)$ and that a squarefree prime power is a prime. -/
theorem chi_log_eq_prime_sum (c : ArithmeticFunction ℝ) (hc : c.IsMultiplicative) (n : ℕ)
    (hsq : Squarefree n) :
    ∑ e ∈ n.divisors, c e * Real.log ((n / e : ℕ) : ℝ) =
      ∑ p ∈ n.primeFactors, Real.log p * ∏ q ∈ (n / p).primeFactors, (1 + c q) := by
  have h1 : (c * ArithmeticFunction.log) n = ∑ e ∈ n.divisors, c e * Real.log ((n / e : ℕ) : ℝ) := by
    rw [mul_apply, Nat.sum_divisorsAntidiagonal (fun a b => c a * ArithmeticFunction.log b)]
    simp [log_apply]
  have h2 : c * ArithmeticFunction.log = vonMangoldt * (c * (zeta : ArithmeticFunction ℝ)) := by
    rw [← vonMangoldt_mul_zeta]; ring
  have h3 : (vonMangoldt * (c * (zeta : ArithmeticFunction ℝ))) n =
      ∑ a ∈ n.divisors, vonMangoldt a * (c * (zeta : ArithmeticFunction ℝ)) (n / a) := by
    rw [mul_apply, Nat.sum_divisorsAntidiagonal (fun a b => vonMangoldt a * (c * (zeta : ArithmeticFunction ℝ)) b)]
  rw [← h1, h2, h3]
  symm
  calc ∑ p ∈ n.primeFactors, Real.log p * ∏ q ∈ (n / p).primeFactors, (1 + c q)
      = ∑ p ∈ n.primeFactors, vonMangoldt p * (c * (zeta : ArithmeticFunction ℝ)) (n / p) := by
        refine sum_congr rfl (fun p hp => ?_)
        have hpp := Nat.prime_of_mem_primeFactors hp
        rw [vonMangoldt_apply_prime hpp, coe_mul_zeta_apply,
          hc.prodPrimeFactors_one_add_of_squarefree
            (hsq.squarefree_of_dvd (Nat.div_dvd_of_dvd (Nat.dvd_of_mem_primeFactors hp)))]
    _ = ∑ a ∈ n.divisors, vonMangoldt a * (c * (zeta : ArithmeticFunction ℝ)) (n / a) := by
        refine sum_subset (fun p hp => Nat.mem_divisors.2 ⟨Nat.dvd_of_mem_primeFactors hp, hsq.ne_zero⟩)
          (fun a ha hna => ?_)
        have hnp : ¬ IsPrimePow a := fun hpp => hna (Nat.mem_primeFactors.2
          ⟨Nat.squarefree_and_prime_pow_iff_prime.1
            ⟨hsq.squarefree_of_dvd (Nat.dvd_of_mem_divisors ha), hpp⟩,
            Nat.dvd_of_mem_divisors ha, hsq.ne_zero⟩)
        rw [vonMangoldt_eq_zero_iff.2 hnp, zero_mul]

/-- Note 002's general fold identity. Let $n$ be squarefree with no divisor equal to $\sqrt n$, and
let $c$ be multiplicative with $c(d)^2 = 1$ on the divisors of $n$ (for multiplicative $c$ this is
the same as $c(p) = \pm 1$ at the primes dividing $n$). Then
$\sum_{e \mid n,\, e^2 < n} c(e)\,[\log(n/e) + c(n)\log e] =
\sum_{p \mid n} \log p \prod_{q \mid n/p} (1 + c(q))$. At $c = \mu$ this is the truncated
Vaughan identity `vaughan_truncated_vonMangoldt` of Round 33. -/
theorem general_fold_identity (c : ArithmeticFunction ℝ) (hc : c.IsMultiplicative) (n : ℕ)
    (hn : 0 < n) (hsq : Squarefree n) (hno : ∀ d, d ∣ n → d * d ≠ n)
    (hc2 : ∀ d, d ∣ n → c d * c d = 1) :
    ∑ e ∈ n.divisors.filter (fun e => e * e < n),
        c e * (Real.log ((n / e : ℕ) : ℝ) + c n * Real.log (e : ℝ))
      = ∑ p ∈ n.primeFactors, Real.log p * ∏ q ∈ (n / p).primeFactors, (1 + c q) := by
  classical
  rw [← chi_log_eq_prime_sum c hc n hsq]
  set P : ℕ → Prop := fun d => d * d < n with hP
  have split := Finset.sum_filter_add_sum_filter_not n.divisors P
    (fun d => c d * Real.log ((n / d : ℕ) : ℝ))
  have hrefl : ∑ d ∈ n.divisors.filter (fun d => ¬ P d), c d * Real.log ((n / d : ℕ) : ℝ)
      = ∑ d ∈ n.divisors.filter P, c n * (c d * Real.log (d : ℝ)) := by
    refine Finset.sum_nbij' (fun d => n / d) (fun e => n / e) ?_ ?_ ?_ ?_ ?_
    · intro d hd
      simp only [Finset.mem_filter, Nat.mem_divisors, hP] at hd ⊢
      obtain ⟨⟨hdn, _⟩, hnp⟩ := hd
      obtain ⟨k, hk⟩ := hdn
      have hdpos : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hkpos : 0 < k := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hdiv : n / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hdpos
      rw [hdiv]
      refine ⟨⟨⟨d, by rw [hk]; ring⟩, by omega⟩, ?_⟩
      have hne : d ≠ k := by
        intro h; exact hno d ⟨k, hk⟩ (by rw [hk, h])
      push_neg at hnp
      have : k < d := by
        by_contra hc'; push_neg at hc'
        have : d < k := lt_of_le_of_ne hc' hne
        nlinarith
      nlinarith
    · intro e he
      simp only [Finset.mem_filter, Nat.mem_divisors, hP] at he ⊢
      obtain ⟨⟨hen, _⟩, hep⟩ := he
      obtain ⟨k, hk⟩ := hen
      have hepos : 0 < e := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hkpos : 0 < k := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hdiv : n / e = k := by rw [hk]; exact Nat.mul_div_cancel_left k hepos
      rw [hdiv]
      refine ⟨⟨⟨e, by rw [hk]; ring⟩, by omega⟩, ?_⟩
      have : e < k := by nlinarith
      nlinarith
    · intro d hd
      simp only [Finset.mem_filter, Nat.mem_divisors] at hd
      obtain ⟨⟨hdn, _⟩, _⟩ := hd
      exact Nat.div_div_self hdn (by omega)
    · intro e he
      simp only [Finset.mem_filter, Nat.mem_divisors] at he
      obtain ⟨⟨hen, _⟩, _⟩ := he
      exact Nat.div_div_self hen (by omega)
    · intro d hd
      simp only [Finset.mem_filter, Nat.mem_divisors] at hd
      obtain ⟨⟨hdn, _⟩, _⟩ := hd
      obtain ⟨k, hk⟩ := hdn
      have hdpos : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hdiv : n / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hdpos
      have hcop : Nat.Coprime d k := Nat.coprime_of_squarefree_mul (hk ▸ hsq)
      have hmul : c n = c d * c k := by rw [hk]; exact hc.map_mul_of_coprime hcop
      have hk2 : c k * c k = 1 := hc2 k ⟨d, by rw [hk]; ring⟩
      show c d * Real.log ((n / d : ℕ) : ℝ) = c n * (c (n / d) * Real.log ((n / d : ℕ) : ℝ))
      rw [hdiv, hmul]
      linear_combination (-(c d) * Real.log (k : ℝ)) * hk2
  rw [← split, hrefl, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro d _
  ring

/-- The right side of `general_fold_identity` is never negative when $c(q) \ge -1$ at every prime
factor of $n$, as note 002 says. -/
theorem general_fold_rhs_nonneg (c : ArithmeticFunction ℝ) (n : ℕ)
    (hc : ∀ q ∈ n.primeFactors, -1 ≤ c q) :
    0 ≤ ∑ p ∈ n.primeFactors, Real.log p * ∏ q ∈ (n / p).primeFactors, (1 + c q) := by
  refine sum_nonneg (fun p hp => mul_nonneg ?_ (prod_nonneg (fun q hq => ?_)))
  · exact Real.log_natCast_nonneg p
  · have hp' := Nat.mem_primeFactors.1 hp
    have hq' := Nat.mem_primeFactors.1 hq
    have hqn : q ∈ n.primeFactors :=
      Nat.mem_primeFactors.2 ⟨hq'.1, hq'.2.1.trans (Nat.div_dvd_of_dvd hp'.2.1), hp'.2.2⟩
    linarith [hc q hqn]

end Fold

/-! ### Gates from notes 006, 008 and 009 -/

/-- Note 006: the zero-$k \ge 3$ overshoot cases of $V_1^{(\chi)}$, the $(b+1)/9$ plateau profile for
$2 \le b \le 5$, and the sharp $b = 5$ partial fraction with $(8/5)^4/(5/2) = 8192/3125$. -/
theorem chi_fold_zero_kge3_overshoot_and_b5_plateau :
    (∀ k s : ℝ, 3 ≤ k → k - 1 ≤ s → 1 - s ≤ 2 - k ∧ 2 - k ≤ -1) ∧
    (∀ k : ℝ, 3 ≤ k → 1 - k + 2 * 1 ≤ 0) ∧
    (∀ k A : ℝ, 3 ≤ k → 2 * A < 1 → 1 - (k - 1) + 2 * A < 3 - k ∧ 3 - k ≤ 0) ∧
    (∀ b : ℝ, 2 ≤ b → b ≤ 5 →
      -1 + (b + 1) / 9 ≤ -1/3 ∧
      -3 + 3 * ((b + 1) / 9) = (b - 8) / 3 ∧ (b - 8) / 3 ≤ -1 ∧
      1 + b - 4 * (b + 1) / 3 + 3 * ((b + 1) / 9) = 0 ∧
      1 + b - 5 * (b + 1) / 3 + 10 * (b + 1) / 15 = 0 ∧
      1 - 5 + 10 * (b + 1) / 15 = (2 * b - 10) / 3 ∧ (2 * b - 10) / 3 ≤ 0) ∧
    (∀ x : ℝ, x ≠ 0 → x ≠ 1 → (5 * x - 1) / (x * (1 - x)) = -1 / x + 4 / (1 - x)) ∧
    (∀ x : ℝ, x ≤ 1/5 → 5 * x - 1 ≤ 0) ∧
    ((8/5 : ℚ) ^ 4 / (5/2) = 8192/3125) := by
  refine ⟨fun k s hk hs => ⟨by linarith, by linarith⟩, fun k hk => by linarith,
    fun k A hk hA => ⟨by linarith, by linarith⟩, fun b hb2 hb5 => ?_, fun x hx0 hx1 => ?_,
    fun x hx => by linarith, by norm_num⟩
  · refine ⟨by linarith, by ring, by linarith, by ring, by ring, by ring, by linarith⟩
  · have h1 : (1 : ℝ) - x ≠ 0 := sub_ne_zero.2 (Ne.symm hx1)
    field_simp
    ring

/-- Note 008: the three-term recurrence identity for all $n, r$, Markov conservation, the
harmonic-mean and second-moment induction steps, and the $u^7$, $u^6$ reconstructions. -/
theorem simplex_diagonalization_recurrence_and_harmonic_mean :
    (∀ n r : ℚ, ((n + 1) * (n + 2) / 2) * (n + r) * (n + r - 1)
        - (2 * n + 1) * r * ((n + r - 1) * (n + 2 - r) + (r - 1) ^ 2)
        - (n * (n - 1) / 2) * (n + 1 - r) * (n + 2 - r) = 0) ∧
    (∀ n : ℚ, 2 * (2 * n + 1) + n * (n - 1) = (n + 1) * (n + 2)) ∧
    (∀ n H : ℚ, n ≠ 0 → n + 1 ≠ 0 →
      ((n + 1) * (n + 2) / 2) * (2 * (H + 1 / (n + 1)))
        = (2 * n + 1) * (1 + 2 * H) + (n * (n - 1) / 2) * (2 * (H - 1 / n))) ∧
    (∀ n : ℚ, ((n + 1) * (n + 2) / 2) * ((n + 1) ^ 2 + (n + 1) + 2)
        = (2 * n + 1) * 2 * (n ^ 2 + n + 2) + (n * (n - 1) / 2) * ((n - 1) ^ 2 + (n - 1) + 2)) ∧
    (1 + 47236/19305 + 112/351 + 64/19305 : ℚ) = 49/13 ∧
    (8236/3465 + 608/693 + 64/3465 : ℚ) = 36/11 := by
  refine ⟨fun n r => by ring, fun n => by ring, fun n H hn hn1 => ?_, fun n => by ring,
    by norm_num, by norm_num⟩
  field_simp
  ring

/-- Note 009: the opposite-shift clique identity, the same-shift obstruction, and the six $T_6$
kurtosis and tree exponent equivalences with the ordering at $b = 1/2$. -/
theorem opposite_shift_clique_and_t6_kurtosis_thresholds :
    (∀ d1 q1 m : ℤ, m * (d1 - q1) = 2 * (d1 + 1) →
      m * q1 + 2 = (m - 2) * d1 ∧ m * (q1 + 2) - 2 = (m - 2) * (d1 + 2)) ∧
    (∀ d1 q1 m r : ℤ, m * q1 + 2 = r * d1 → m * (q1 + 2) + 2 = r * (d1 + 2) →
      r = m ∧ m * (d1 - q1) = 2) ∧
    (∀ b d : ℝ,
      (3 * (2 * d - b) < 4 * (1 - b) ↔ d < (4 - b) / 6) ∧
      (3 * (2 * d - b) < 2 * d + 2 * (1 - b) ↔ d < (2 + b) / 4) ∧
      (4 * (2 * d - b) < 2 * d + 4 * (1 - b) ↔ d < 2 / 3) ∧
      (3 * (2 * d - b) < 4 * d ↔ d < (3 / 2) * b) ∧
      (4 * (2 * d - b) < 4 * d + 2 * (1 - b) ↔ d < (1 + b) / 2) ∧
      (5 * (2 * d - b) < 4 * d + 4 * (1 - b) ↔ d < (4 + b) / 6)) ∧
    ((1/2 : ℚ) < 7/12 ∧ (7/12 : ℚ) < 5/8 ∧ (5/8 : ℚ) < 2/3 ∧ (2/3 : ℚ) < 3/4) := by
  refine ⟨fun d1 q1 m h => ⟨by linear_combination -h, by linear_combination -h⟩,
    fun d1 q1 m r h1 h2 => ?_, fun b d => ⟨?_, ?_, ?_, ?_, ?_, ?_⟩, by norm_num⟩
  · have h2m : 2 * m = 2 * r := by linear_combination h2 - h1
    have hr : r = m := by omega
    subst hr
    exact ⟨rfl, by linear_combination -h1⟩
  all_goals constructor <;> intro h <;> linarith

/-- Note 011's inert-fold minorant for $k \ge 3$:
$1 - \#\{i : x_i < 1/2,\ \varepsilon_i = +1\} - \sum_{x_i < 1/2,\ \varepsilon_i = -1} (1 - 2x_i) \le 3 - k \le 0$.
It needs only $x_i \ge 0$ and $\sum x_i = 1$. The product condition on the labels and the exclusion
of half-ties matter only for $k = 1, 2$. Each term is at least $1 - 2x_i$, and these sum to $k - 2$. -/
theorem inert_fold_minorant_kge3 {k : ℕ} (hk : 3 ≤ k) (x : Fin k → ℝ) (eps : Fin k → ℤ)
    (hx : ∀ i, 0 ≤ x i) (hs : ∑ i, x i = 1) :
    1 - ∑ i, (if x i < 1/2 then (if eps i = 1 then (1 : ℝ) else 1 - 2 * x i) else 0)
      ≤ 3 - (k : ℝ) ∧ 3 - (k : ℝ) ≤ 0 := by
  have hw : ∀ i, 1 - 2 * x i ≤
      (if x i < 1/2 then (if eps i = 1 then (1 : ℝ) else 1 - 2 * x i) else 0) := by
    intro i
    have := hx i
    split_ifs <;> linarith
  have hsum : ∑ i, (1 - 2 * x i) = (k : ℝ) - 2 := by
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hs]
    simp
  have hle := Finset.sum_le_sum (fun i (_ : i ∈ Finset.univ) => hw i)
  have hk' : (3 : ℝ) ≤ k := by exact_mod_cast hk
  constructor <;> linarith

/-- Note 017: the Wall-I $|h|$-outside wall $d < (2 - g)/3$, its crossings $10/19$, $22/43$, $5/9$,
$3/5$, $5/9$, and the two pointwise cases of the truncated character sandwich $S_{u_0}$. -/
theorem wall1_h_outside_polytope_and_truncated_sandwich_cases :
    (∀ g d : ℝ, (2 * d - 1 + g < (d + g) / 2 ↔ d < (2 - g) / 3)) ∧
    (2 - 1/2 : ℚ) / 3 = 1/2 ∧
    (1 + 1/19 : ℚ) / 2 = 10/19 ∧ (4 - 6 * (1/19) : ℚ) / 7 = 10/19 ∧
    (1/2 + (3/43) / 6 : ℚ) = 22/43 ∧ (4 - 6 * (3/43) : ℚ) / 7 = 22/43 ∧
    (1 + 1/9 : ℚ) / 2 = 5/9 ∧ (2/3 - 1/9 : ℚ) = 5/9 ∧
    (1 + 1/5 : ℚ) / 2 = 3/5 ∧ (2 - 1/5 : ℚ) / 3 = 3/5 ∧
    (1/2 + (1/3) / 6 : ℚ) = 5/9 ∧ (2 - 1/3 : ℚ) / 3 = 5/9 ∧
    (∀ (s : ℕ) (v : ℝ), 1 ≤ s → 0 ≤ v → (1 - (s : ℝ)) * v ≤ 0) ∧
    (∀ (s : ℕ) (sumSmall logN : ℝ), 2 ≤ s → sumSmall ≤ logN → 0 ≤ logN →
      (1 - (s : ℝ)) * logN + sumSmall ≤ 0) := by
  refine ⟨fun g d => ⟨fun h => by linarith, fun h => by linarith⟩, by norm_num, by norm_num,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, fun s v hs hv => ?_, fun s a L hs ha hL => ?_⟩
  · have : (1 : ℝ) ≤ s := by exact_mod_cast hs
    nlinarith
  · have : (2 : ℝ) ≤ s := by exact_mod_cast hs
    nlinarith

/-- Note 024's gated taper minorant: for $k \ge 3$ parts $x_i \ge 0$ summing to $1$,
$\sum_{x_i < 1/2} (1 - 2x_i) \ge k - 2 \ge 1$. Oddness of $k$ is not needed, and neither is
strict positivity, since each term is at least $1 - 2x_i$. -/
theorem gated_taper_minorant {k : ℕ} (hk : 3 ≤ k) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ i, x i = 1) :
    (k : ℝ) - 2 ≤ ∑ i, (if x i < 1/2 then 1 - 2 * x i else 0) ∧ (1 : ℝ) ≤ (k : ℝ) - 2 := by
  have hw : ∀ i, 1 - 2 * x i ≤ (if x i < 1/2 then 1 - 2 * x i else 0) := by
    intro i
    split_ifs <;> linarith
  have hsum : ∑ i, (1 - 2 * x i) = (k : ℝ) - 2 := by
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hs]
    simp
  have hle := Finset.sum_le_sum (fun i (_ : i ∈ Finset.univ) => hw i)
  have hk' : (3 : ℝ) ≤ k := by exact_mod_cast hk
  constructor <;> linarith

end Conf2Round34Island3Quorum

