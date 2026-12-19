import Mathlib
import ConferenceNotes.Conf2Round33.Island1

/-!
# Round 35, Room 1: finite statements carried over from Round 34

Room 1 had no Lean scribe in Round 34, so this file opens with the finite statements behind
Round 34 notes 017 and 034.

## Main statements

* `merger_flat_identity`: for every `n ≥ 2`,
  $\sum_{0<k<n} \binom{n}{k}(k-1)!(n-k-1)! = 2(n-1)!\,H_{n-1}$. So the flat score
  $h_0 = 1/H_{n-1}$ makes the merger test of note 017 an equality,
  $\sum_{\{A,A^c\}}(|A|-1)!(n-|A|-1)!\,h_0 = (n-1)!$, for every `n`, not only for $3 \le n \le 15$.
* `flat_floor_tenth`: at `a = 1/10` (so `n = 9`), $h_0 = 1/H_8 = 280/761$.
* `cos_average_gt_half`: if $0 \le x$ and $2x < \pi/3$ then $\int_1^2 \cos(xt)\,dt > 1/2$
  (the bound used in note 034 with $x = mS \le cC$ and $2cC < \pi/3$).
-/

namespace Conf2Round35Island1

open Finset

/-- One term of the merger sum: for `0 < k < n`,
$\binom{n}{k}(k-1)!(n-k-1)! = (n-1)!\,(1/k + 1/(n-k))$. -/
theorem merger_term (n k : ℕ) (hk : 0 < k) (hkn : k < n) :
    (n.choose k : ℚ) * (k - 1).factorial * (n - k - 1).factorial =
      (n - 1).factorial * (1 / (k : ℚ) + 1 / ((n - k : ℕ) : ℚ)) := by
  have hmain := Nat.choose_mul_factorial_mul_factorial hkn.le
  obtain ⟨a, rfl⟩ : ∃ a, k = a + 1 := ⟨k - 1, by omega⟩
  obtain ⟨b, hb⟩ : ∃ b, n - (a + 1) = b + 1 := ⟨n - (a + 1) - 1, by omega⟩
  obtain ⟨c, rfl⟩ : ∃ c, n = c + 1 := ⟨n - 1, by omega⟩
  have hc : c = a + b + 1 := by omega
  subst hc
  rw [hb] at hmain ⊢
  simp only [Nat.add_sub_cancel] at hmain ⊢
  rw [Nat.factorial_succ, Nat.factorial_succ, Nat.factorial_succ] at hmain
  have h' : ((a + b + 1 + 1).choose (a + 1) : ℚ) * ((a + 1) * a.factorial) *
      ((b + 1) * b.factorial) = (a + b + 1 + 1) * (a + b + 1).factorial := by
    exact_mod_cast hmain
  have ha : (a.factorial : ℚ) ≠ 0 := by positivity
  have hbf : (b.factorial : ℚ) ≠ 0 := by positivity
  field_simp
  push_cast at h' ⊢
  nlinarith [h']

/-- The reflection `k ↦ n - k` preserves the sum of `1/k` over `0 < k < n`. -/
theorem harmonic_reflect (n : ℕ) :
    ∑ k ∈ Ioo 0 n, (1 / ((n - k : ℕ) : ℚ)) = ∑ k ∈ Ioo 0 n, (1 / (k : ℚ)) := by
  apply Finset.sum_nbij' (fun k => n - k) (fun k => n - k)
  · intro k hk; simp only [mem_Ioo] at hk ⊢; omega
  · intro k hk; simp only [mem_Ioo] at hk ⊢; omega
  · intro k hk; simp only [mem_Ioo] at hk; omega
  · intro k hk; simp only [mem_Ioo] at hk; omega
  · intro k hk; rfl

/-- The merger identity behind note 017: for every `n`,
$\sum_{0<k<n}\binom{n}{k}(k-1)!(n-k-1)! = 2(n-1)!\,H_{n-1}$. Halving (each unordered split
$\{A,A^c\}$ is counted twice) gives
$\sum_{\{A,A^c\}}(|A|-1)!(n-|A|-1)! = (n-1)!\,H_{n-1}$, so the flat score $1/H_{n-1}$ makes
the merger test tight. -/
theorem merger_flat_identity (n : ℕ) :
    ∑ k ∈ Ioo 0 n, (n.choose k : ℚ) * (k - 1).factorial * (n - k - 1).factorial =
      2 * (n - 1).factorial * ∑ k ∈ Ioo 0 n, (1 / (k : ℚ)) := by
  rw [Finset.sum_congr rfl (fun k hk => by
    simp only [mem_Ioo] at hk
    exact merger_term n k hk.1 hk.2)]
  rw [← Finset.mul_sum, Finset.sum_add_distrib, harmonic_reflect]
  ring

/-- At `a = 1/10` the window $1/(n+1) \le a < 1/n$ is the one with `n = 9`. -/
theorem tenth_window : (1 : ℚ) / (9 + 1) ≤ 1 / 10 ∧ (1 : ℚ) / 10 < 1 / 9 := by
  norm_num

/-- $H_8 = 761/280$, so the flat floor at `a = 1/10` is $280/761$ (note 017, item 1). -/
theorem flat_floor_tenth : ∑ k ∈ Ioo (0 : ℕ) 9, (1 / (k : ℚ)) = 761 / 280 := by
  rw [show Ioo (0 : ℕ) 9 = {1, 2, 3, 4, 5, 6, 7, 8} by decide]
  norm_num

/-- The conditional pair coefficient at `a = 1/10`: $(280/761)^2 = 78400/579121$. -/
theorem pair_coefficient_tenth : ((280 : ℚ) / 761) ^ 2 = 78400 / 579121 := by
  norm_num

/-- If $0 \le x$ and $2x < \pi/3$ then $\int_1^2 \cos(xt)\,dt > 1/2$. -/
theorem cos_average_gt_half (x : ℝ) (hx : 0 ≤ x) (h2x : 2 * x < Real.pi / 3) :
    1 / 2 < ∫ t in (1 : ℝ)..2, Real.cos (x * t) := by
  have hpos : 0 < ∫ t in (1 : ℝ)..2, (Real.cos (x * t) - 1 / 2) := by
    apply intervalIntegral.intervalIntegral_pos_of_pos_on
    · exact (by fun_prop : Continuous fun t : ℝ => Real.cos (x * t) - 1 / 2).intervalIntegrable 1 2
    · intro t ht
      have h0 : 0 ≤ x * t := mul_nonneg hx (by linarith [ht.1])
      have hlt : x * t < Real.pi / 3 := by nlinarith [ht.1, ht.2]
      have := Real.cos_lt_cos_of_nonneg_of_le_pi h0 (by linarith [Real.pi_pos]) hlt
      rw [Real.cos_pi_div_three] at this
      linarith
    · norm_num
  rw [intervalIntegral.integral_sub
    ((by fun_prop : Continuous fun t : ℝ => Real.cos (x * t)).intervalIntegrable 1 2)
    intervalIntegrable_const, intervalIntegral.integral_const] at hpos
  norm_num at hpos
  linarith

/-! ### Round 35 note 001: the squared tent at the endpoint `b = 1/2` -/

/-- Exponent bookkeeping of note 001: with $S = n^{-1/4}$ and $r = n^{-1/3}$,
$S^{1/2} r^{1/2} / n = n^{-31/24}$. -/
theorem endpoint_exponent (n : ℝ) (hn : 0 < n) :
    (n ^ (-(1 : ℝ) / 4)) ^ ((1 : ℝ) / 2) * (n ^ (-(1 : ℝ) / 3)) ^ ((1 : ℝ) / 2) / n =
      n ^ (-(31 : ℝ) / 24) := by
  rw [← Real.rpow_mul hn.le, ← Real.rpow_mul hn.le, ← Real.rpow_add hn,
    div_eq_mul_inv, ← Real.rpow_neg_one, ← Real.rpow_add hn]
  norm_num

/-- The finite gate of note 001: $(1 + |\lambda|)^2 \le 2(1 + \lambda^2)$. -/
theorem one_add_abs_sq_le (l : ℝ) : (1 + |l|) ^ 2 ≤ 2 * (1 + l ^ 2) := by
  nlinarith [sq_abs l, sq_nonneg (1 - |l|)]

/-- Fourier transform of the squared tent, one-sided cosine form: for $\lambda \ne 0$,
$\int_0^1 (1-t)^2 \cos(\lambda t)\,dt = 2(\lambda - \sin\lambda)/\lambda^3$. Doubling gives
note 001's $\widehat\phi(\lambda) = 4(\lambda - \sin\lambda)/\lambda^3$ for
$\phi(t) = (1-|t|)_+^2$. -/
theorem tent_sq_cosine (l : ℝ) (hl : l ≠ 0) :
    ∫ t in (0 : ℝ)..1, (1 - t) ^ 2 * Real.cos (l * t) = 2 * (l - Real.sin l) / l ^ 3 := by
  let F : ℝ → ℝ := fun t => (1 - t) ^ 2 * Real.sin (l * t) / l -
    2 * (1 - t) * Real.cos (l * t) / l ^ 2 - 2 * Real.sin (l * t) / l ^ 3
  have hderiv : ∀ t ∈ Set.uIcc (0 : ℝ) 1,
      HasDerivAt F ((1 - t) ^ 2 * Real.cos (l * t)) t := by
    intro t _
    have h1 : HasDerivAt (fun t : ℝ => l * t) l t := by
      simpa using (hasDerivAt_id t).const_mul l
    have hs := (Real.hasDerivAt_sin (l * t)).comp t h1
    have hc := (Real.hasDerivAt_cos (l * t)).comp t h1
    have hlin : HasDerivAt (fun t : ℝ => 1 - t) (-1) t := by
      simpa using (hasDerivAt_id t).const_sub 1
    have hq : HasDerivAt (fun t : ℝ => (1 - t) ^ 2) (2 * (1 - t) * (-1)) t := by
      convert hlin.pow 2 using 1
      norm_num
    have hF := (((hq.mul hs).div_const l).sub
      (((hlin.const_mul 2).mul hc).div_const (l ^ 2))).sub (hs.const_mul 2 |>.div_const (l ^ 3))
    convert hF using 1
    · funext x
      simp only [F, Function.comp, Pi.sub_apply, Pi.mul_apply]
    · simp only [Function.comp]
      field_simp
      ring
  have hint : IntervalIntegrable (fun t : ℝ => (1 - t) ^ 2 * Real.cos (l * t))
      MeasureTheory.volume 0 1 :=
    (by fun_prop : Continuous fun t : ℝ => (1 - t) ^ 2 * Real.cos (l * t)).intervalIntegrable 0 1
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
  simp only [F]
  field_simp
  simp
  ring

/-- The squared tent transform is strictly positive: $\lambda - \sin\lambda > 0$ for
$\lambda > 0$, so $2(\lambda - \sin\lambda)/\lambda^3 > 0$. -/
theorem tent_sq_transform_pos (l : ℝ) (hl : 0 < l) : 0 < 2 * (l - Real.sin l) / l ^ 3 := by
  have := Real.sin_lt hl
  have : 0 < l - Real.sin l := by linarith
  positivity

/-- Tail lower bound of note 001: for $\lambda \ge 2$,
$4(\lambda - \sin\lambda)/\lambda^3 \ge 2/(1 + \lambda^2)$. -/
theorem tent_sq_transform_tail (l : ℝ) (hl : 2 ≤ l) :
    2 / (1 + l ^ 2) ≤ 4 * (l - Real.sin l) / l ^ 3 := by
  have hs := Real.sin_le_one l
  have hl0 : 0 < l := by linarith
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_pos hl0 hl0, sq_nonneg l, mul_pos (mul_pos hl0 hl0) hl0]

/-! ### Round 35 note 002: stopping the pooled extension at `8.38` -/

/-- Note 002's integer price: if $48 < 1.01u^2 < 80$ (true on $[8, 8.6]$), then $r = 4$
minimizes $1.01u/(4r) + (r+1)/u$ over integers $r \ge 1$. The proof is
$(4 - r)(A - 4r) \ge 0$ with $A = 1.01u^2/4 \in (12, 20)$. -/
theorem price_minimizer_four (u : ℝ) (hu : 0 < u) (hlo : 48 < 101 / 100 * u ^ 2)
    (hhi : 101 / 100 * u ^ 2 < 80) (r : ℕ) (hr : 1 ≤ r) :
    101 / 100 * u / 16 + 5 / u ≤ 101 / 100 * u / (4 * r) + (r + 1) / u := by
  have hr0 : (0 : ℝ) < r := by exact_mod_cast hr
  have key : 0 ≤ (4 - (r : ℝ)) * (101 / 100 * u ^ 2 / 4 - 4 * r) := by
    rcases Nat.lt_or_ge r 4 with h | h
    · have h' : (r : ℝ) ≤ 3 := by exact_mod_cast (show r ≤ 3 by omega)
      exact mul_nonneg (by linarith) (by linarith)
    · rcases Nat.eq_or_lt_of_le h with h4 | h5
      · rw [← h4]; norm_num
      · have h' : (5 : ℝ) ≤ r := by exact_mod_cast h5
        exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
  rw [div_add_div _ _ (by positivity) hu.ne', div_add_div _ _ (by positivity) hu.ne',
    div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_pos hr0 hu, mul_pos (mul_pos hr0 hu) hu, key, mul_nonneg (mul_nonneg hr0.le hu.le) key]

/-- $u \in [8, 8.6]$ satisfies the window $48 < 1.01u^2 < 80$ of `price_minimizer_four`. -/
theorem price_window (u : ℝ) (h8 : 8 ≤ u) (h86 : u ≤ 86 / 10) :
    48 < 101 / 100 * u ^ 2 ∧ 101 / 100 * u ^ 2 < 80 := by
  constructor <;> nlinarith

/-- $\log(8.38/8) \le 0.0464068$, via the exponential series with 8 terms. -/
theorem log_838_8_le : Real.log (838 / 800) ≤ 464068 / 10 ^ 7 := by
  have hx : (0 : ℝ) ≤ 464068 / 10 ^ 7 := by norm_num
  have h := Real.sum_le_exp_of_nonneg hx 8
  have h2 : (838 / 800 : ℝ) ≤ Real.exp (464068 / 10 ^ 7) := by
    refine le_trans ?_ h
    simp [Finset.sum_range_succ, Nat.factorial]
    norm_num
  exact (Real.log_le_iff_le_exp (by norm_num)).mpr h2

/-- Note 002's cost at $b = 8.38$:
$0.56149[1.01(b^2 - 64)/32 + 5\log(b/8)] < 0.24629411 - 0.00570$, so the gain exceeds
$0.00570$ given the lower mass $> 0.24629411$. -/
theorem strip_cost_838 :
    56149 / 100000 * (101 / 100 * ((838 / 100 : ℝ) ^ 2 - 64) / 32 + 5 * Real.log (838 / 800)) <
      24629411 / 10 ^ 8 - 570 / 10 ^ 5 := by
  have := log_838_8_le
  nlinarith

/-- $\log 3 > 1.0986122$, from $\log 3 = 2\log 2 - \log(4/3)$. -/
theorem log_three_gt_fine : (10986122 : ℝ) / 10 ^ 7 < Real.log 3 := by
  have h43 := Conf2Round33Island1.log_four_thirds_le
  have h2 := Real.log_two_gt_d9
  have hd : Real.log (4 / 3) = Real.log 4 - Real.log 3 :=
    Real.log_div (by norm_num) (by norm_num)
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  linarith

/-- Note 002's scalar floor: with $E < 1.73710$ and $G < 2.62527$,
$4\log 3 - 1.01E - G + 0.00570 > 0.02040$. -/
theorem twin_floor_838 (E G : ℝ) (hE : E < 173710 / 10 ^ 5) (hG : G < 262527 / 10 ^ 5) :
    2040 / 10 ^ 5 < 4 * Real.log 3 - 101 / 100 * E - G + 570 / 10 ^ 5 := by
  have := log_three_gt_fine
  linarith

/-! ### Round 35 note 003: the switching rule for integer prices -/

/-- The switching rule of note 003 for every integer price: if $(r-1)r \le A \le r(r+1)$ then
$A/r + r \le A/s + s$ for every integer $s \ge 1$. With $A = ku^2/4$ the price
$ku/(4r) + (r+1)/u$ equals $(A/r + r + 1)/u$, so one switches from $r$ to $r+1$ exactly
when $ku^2 = 4r(r+1)$. The proof is $(A/s + s) - (A/r + r) = (s - r)(rs - A)/(rs)$. -/
theorem price_switch_rule (A : ℝ) (r s : ℕ) (hr : 1 ≤ r) (hs : 1 ≤ s)
    (hlo : ((r : ℝ) - 1) * r ≤ A) (hhi : A ≤ (r : ℝ) * (r + 1)) :
    A / r + r ≤ A / s + s := by
  have hr0 : (0 : ℝ) < r := by exact_mod_cast hr
  have hs0 : (0 : ℝ) < s := by exact_mod_cast hs
  have key : 0 ≤ ((s : ℝ) - r) * (r * s - A) := by
    rcases Nat.lt_or_ge s r with h | h
    · have h' : (s : ℝ) ≤ r - 1 := by
        have : s + 1 ≤ r := h
        have : ((s + 1 : ℕ) : ℝ) ≤ r := by exact_mod_cast this
        push_cast at this; linarith
      apply mul_nonneg_of_nonpos_of_nonpos (by linarith)
      nlinarith [mul_le_mul_of_nonneg_left h' hr0.le]
    · have h' : (r : ℝ) ≤ s := by exact_mod_cast h
      rcases Nat.eq_or_lt_of_le h with he | hlt
      · rw [he]; ring_nf; rfl
      · have h'' : (r : ℝ) + 1 ≤ s := by
          have : ((r + 1 : ℕ) : ℝ) ≤ s := by exact_mod_cast hlt
          push_cast at this; linarith
        apply mul_nonneg (by linarith)
        nlinarith [mul_le_mul_of_nonneg_left h'' hr0.le]
  rw [div_add' _ _ _ hr0.ne', div_add' _ _ _ hs0.ne', div_le_div_iff₀ hr0 hs0]
  nlinarith [key]

/-! ### Round 35 note 004: the cardinal products at zero -/

/-- The factorial inequality behind note 004: $(k!)^2 \le (k-j)!\,(k+j)!$, written with
$k = m + j$ as $((m+j)!)^2 \le m!\,(m+2j)!$. It gives
$|L_j(0)| = 2(k!)^2/((k-j)!(k+j)!) \le 2$ for the nodes $B_0 l^2$, and the factorial ratio
$\le 1$ in the vertical-line version of section 5. -/
theorem factorial_sq_le_shift (m j : ℕ) :
    (m + j).factorial ^ 2 ≤ m.factorial * (m + 2 * j).factorial := by
  induction j generalizing m with
  | zero => simp [sq]
  | succ j ih =>
    have h := ih (m + 1)
    have e1 : m + 1 + j = m + (j + 1) := by ring
    have e2 : m + 1 + 2 * j + 1 = m + 2 * (j + 1) := by ring
    rw [e1] at h
    calc (m + (j + 1)).factorial ^ 2 ≤ (m + 1).factorial * (m + 1 + 2 * j).factorial := h
      _ = m.factorial * ((m + 1) * (m + 1 + 2 * j).factorial) := by
          rw [Nat.factorial_succ]; ring
      _ ≤ m.factorial * ((m + 1 + 2 * j + 1) * (m + 1 + 2 * j).factorial) := by
          apply Nat.mul_le_mul_left
          apply Nat.mul_le_mul_right
          omega
      _ = m.factorial * (m + 2 * (j + 1)).factorial := by
          rw [← e2, Nat.factorial_succ (m + 1 + 2 * j)]

/-! ### Round 35 notes 007 and 008: the Gaussian decay of the factorial ratio -/

/-- Note 008's finite inequality, in `range` form: for $j \le k$ and $k > 0$,
$\sum_{a=1}^{j} (2a-1)/(k+a) \ge j^2/(2k)$. -/
theorem odd_ratio_sum_ge (k : ℕ) (hk : 0 < k) :
    ∀ j ≤ k, (j : ℝ) ^ 2 / (2 * k) ≤
      ∑ a ∈ range j, (2 * (a : ℝ) + 1) / (k + a + 1) := by
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    have ih' := ih (by omega)
    rw [Finset.sum_range_succ]
    have hjk : (j : ℝ) + 1 ≤ k := by exact_mod_cast hj
    have hterm : (2 * (j : ℝ) + 1) / (2 * k) ≤ (2 * (j : ℝ) + 1) / (k + j + 1) := by
      apply div_le_div_of_nonneg_left (by positivity) (by positivity)
      linarith
    have : ((j + 1 : ℕ) : ℝ) ^ 2 / (2 * k) =
        (j : ℝ) ^ 2 / (2 * k) + (2 * (j : ℝ) + 1) / (2 * k) := by
      push_cast; field_simp; ring
    linarith

/-- The product form of the factorial ratio (notes 007, 008): for $j \le k$,
$\prod_{a=1}^{j}\bigl(1 - (2a-1)/(k+a)\bigr)\,(k-j)!\,(k+j)! = (k!)^2$. -/
theorem odd_ratio_prod (k : ℕ) :
    ∀ j ≤ k, (∏ a ∈ range j, (1 - (2 * (a : ℝ) + 1) / (k + a + 1))) *
      ((k - j).factorial * (k + j).factorial) = (k.factorial : ℝ) ^ 2 := by
  intro j
  induction j with
  | zero => intro _; simp [sq]
  | succ j ih =>
    intro hj
    have ih' := ih (by omega)
    rw [Finset.prod_range_succ]
    have e1 : (k - j).factorial = (k - j) * (k - (j + 1)).factorial := by
      rw [show k - j = (k - (j + 1)) + 1 by omega, Nat.factorial_succ]
    have e2 : (k + (j + 1)).factorial = (k + j + 1) * (k + j).factorial := by
      rw [show k + (j + 1) = (k + j) + 1 by omega, Nat.factorial_succ]
    rw [e1] at ih'
    rw [e2]
    have hsub : ((k - j : ℕ) : ℝ) = k - j := by rw [Nat.cast_sub (by omega)]
    push_cast [hsub] at ih' ⊢
    have hden : (k : ℝ) + j + 1 ≠ 0 := by positivity
    rw [← ih']
    field_simp
    ring

/-- The Gaussian decay used in notes 007 and 008: for $1 \le j \le k$,
$\prod_{a=1}^{j}\bigl(1 - (2a-1)/(k+a)\bigr) \le e^{-j^2/(2k)}$. -/
theorem odd_ratio_prod_le_exp (k j : ℕ) (hk : 0 < k) (hj : j ≤ k) :
    ∏ a ∈ range j, (1 - (2 * (a : ℝ) + 1) / (k + a + 1)) ≤
      Real.exp (-((j : ℝ) ^ 2 / (2 * k))) := by
  calc ∏ a ∈ range j, (1 - (2 * (a : ℝ) + 1) / (k + a + 1))
      ≤ ∏ a ∈ range j, Real.exp (-((2 * (a : ℝ) + 1) / (k + a + 1))) := by
        apply Finset.prod_le_prod₀
        · intro a ha
          have ha' : (a : ℝ) + 1 ≤ k := by
            have := Finset.mem_range.mp ha
            exact_mod_cast (show a + 1 ≤ k by omega)
          rw [sub_nonneg, div_le_one (by positivity)]
          linarith
        · intro a _
          have := Real.add_one_le_exp (-((2 * (a : ℝ) + 1) / (k + a + 1)))
          linarith
    _ = Real.exp (-∑ a ∈ range j, (2 * (a : ℝ) + 1) / (k + a + 1)) := by
        rw [← Real.exp_sum, Finset.sum_neg_distrib]
    _ ≤ Real.exp (-((j : ℝ) ^ 2 / (2 * k))) := by
        apply Real.exp_le_exp.mpr
        linarith [odd_ratio_sum_ge k hk j hj]

/-- Note 007's cubic growth at a vertical node: $\Re\bigl((-1/2 + ij)^3\bigr) = 3j^2/2 - 1/8$. -/
theorem vertical_node_cube_re (j : ℝ) :
    ((-1 / 2 + j * Complex.I) ^ 3).re = 3 * j ^ 2 / 2 - 1 / 8 := by
  simp [pow_succ, Complex.mul_re, Complex.mul_im]
  ring

/-! ### Round 35 notes 011, 012, 013 -/

/-- Note 011's colour count: $3^\ell - 3\cdot 2^\ell + 3$ vanishes for one and two cycles. -/
theorem three_colour_count_short : (3 : ℤ) ^ 1 - 3 * 2 ^ 1 + 3 = 0 ∧
    (3 : ℤ) ^ 2 - 3 * 2 ^ 2 + 3 = 0 := by
  norm_num

/-- Note 011's colour count is at least one for every $\ell \ge 3$ cycles. -/
theorem three_colour_count_pos (l : ℕ) (hl : 3 ≤ l) : 1 ≤ (3 : ℤ) ^ l - 3 * 2 ^ l + 3 := by
  induction l, hl using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    have h2 : (2 : ℤ) ≤ 2 ^ m := by
      calc (2 : ℤ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ m := pow_le_pow_right₀ (by norm_num) (by omega)
    rw [pow_succ, pow_succ]
    linarith

/-- Note 012's two-pass inequality. With $W = (n-1)/n$, $S = F_P - W A$ (the plain split
average $A$) and $F_P \le 1$, one has $S - 1/n = (F_P - 1)/n + W(F_P - A) \le W|F_P - A|$. -/
theorem two_pass_le_norm (n : ℝ) (hn : 1 ≤ n) (FP A : ℝ) (hFP : FP ≤ 1) :
    (FP - (n - 1) / n * A) - 1 / n = (FP - 1) / n + (n - 1) / n * (FP - A) ∧
      (FP - (n - 1) / n * A) - 1 / n ≤ (n - 1) / n * |FP - A| := by
  have hn0 : 0 < n := by linarith
  have e : (FP - (n - 1) / n * A) - 1 / n = (FP - 1) / n + (n - 1) / n * (FP - A) := by
    field_simp; ring
  refine ⟨e, ?_⟩
  rw [e]
  have h1 : (FP - 1) / n ≤ 0 := div_nonpos_of_nonpos_of_nonneg (by linarith) hn0.le
  have hW : 0 ≤ (n - 1) / n := div_nonneg (by linarith) hn0.le
  have h2 : (n - 1) / n * (FP - A) ≤ (n - 1) / n * |FP - A| :=
    mul_le_mul_of_nonneg_left (le_abs_self _) hW
  linarith

/-- Note 013's singleton contraction: if $|x| = R$ with $0 < R \le 2/25$ and
$y = (-2+3i)R$, then $|1 + x + y| \le 1$. -/
theorem singleton_contracts (x : ℂ) (R : ℝ) (hR : 0 < R) (hR' : R ≤ 2 / 25)
    (hx : Complex.normSq x = R ^ 2) :
    Complex.normSq (1 + x + (-2 + 3 * Complex.I) * R) ≤ 1 := by
  have ha : x.re ^ 2 + x.im ^ 2 = R ^ 2 := by rw [← hx, Complex.normSq_apply]; ring
  have hare : |x.re| ≤ R := by
    apply abs_le_of_sq_le_sq' _ hR.le |>.elim (fun h1 h2 => abs_le.mpr ⟨h1, h2⟩)
    nlinarith [sq_nonneg x.im]
  have haim : |x.im| ≤ R := by
    apply abs_le_of_sq_le_sq' _ hR.le |>.elim (fun h1 h2 => abs_le.mpr ⟨h1, h2⟩)
    nlinarith [sq_nonneg x.re]
  rw [Complex.normSq_apply]
  simp
  obtain ⟨h1, h2⟩ := abs_le.mp hare
  obtain ⟨h3, h4⟩ := abs_le.mp haim
  nlinarith [mul_le_mul_of_nonneg_left h2 hR.le, mul_le_mul_of_nonneg_left h4 hR.le,
    mul_le_mul_of_nonneg_left h1 hR.le, mul_le_mul_of_nonneg_left h3 hR.le]

/-- Note 013's doubleton contraction: if $|x| = R$ with $0 < R \le 2/25$ and
$y = (-2+3i)R$, then $|1 + x^2 + y^2| \le 1$. -/
theorem doubleton_contracts (x : ℂ) (R : ℝ) (hR : 0 < R) (hR' : R ≤ 2 / 25)
    (hx : Complex.normSq x = R ^ 2) :
    Complex.normSq (1 + x ^ 2 + ((-2 + 3 * Complex.I) * R) ^ 2) ≤ 1 := by
  have ha : x.re ^ 2 + x.im ^ 2 = R ^ 2 := by rw [← hx, Complex.normSq_apply]; ring
  rw [Complex.normSq_apply]
  simp [pow_two]
  have hab : |2 * x.re * x.im| ≤ R ^ 2 := by
    rw [abs_le]; constructor <;> nlinarith [sq_nonneg (x.re + x.im), sq_nonneg (x.re - x.im)]
  obtain ⟨h1, h2⟩ := abs_le.mp hab
  have hR2 : R ^ 2 ≤ 4 / 625 := by nlinarith
  nlinarith [sq_nonneg x.re, sq_nonneg x.im, mul_pos hR hR]

/-- Note 013's tail: $4^{-j} e^{0.065 j} < e^{-j}$ for $j \ge 1$, from $e^{1.065} < 4$. -/
theorem tail_rate : Real.exp (1065 / 1000) < 4 := by
  have h1 := Real.exp_one_lt_d9
  have h2 : Real.exp (65 / 1000) ≤ 1000 / 935 := by
    have := Real.add_one_le_exp (-(65 / 1000 : ℝ))
    have hp := Real.exp_pos (65 / 1000)
    have hm : Real.exp (-(65 / 1000 : ℝ)) * Real.exp (65 / 1000) = 1 := by
      rw [← Real.exp_add]; simp
    rw [le_div_iff₀ (by norm_num)]
    nlinarith
  have : Real.exp (1065 / 1000) = Real.exp 1 * Real.exp (65 / 1000) := by
    rw [← Real.exp_add]; norm_num
  rw [this]
  nlinarith [Real.exp_pos 1, Real.exp_pos (65 / 1000)]

/-- Note 013's radius: for $j \le n/2$, $R_j^3 = j/(1000n) \le 1/2000 < (2/25)^3$. -/
theorem radius_cube_lt (j n : ℝ) (hn : 0 < n) (hjn : j ≤ n / 2) :
    j / (1000 * n) < (2 / 25) ^ 3 := by
  rw [div_lt_iff₀ (by positivity)]
  nlinarith

/-! ### Door notes 001 and 002 (Ink): the singleton design margins -/

/-- Lower bound for `log (1 + 1/a)` by finitely many terms of Mathlib's series. -/
theorem log_one_add_inv_ge' (a : ℝ) (ha : 0 < a) (n : ℕ) :
    ∑ k ∈ Finset.range n, (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (2 * a + 1)) ^ (2 * k + 1)
      ≤ Real.log (1 + a⁻¹) := by
  apply sum_le_hasSum (Finset.range n) _ (Real.hasSum_log_one_add_inv ha)
  intro k _
  have : 0 < 1 / (2 * a + 1) := by positivity
  positivity

/-- Door note 002, the cube bound at $B = 8.8$: $(32/27)((B-8)/(B-2))^3 > 0.001929$. -/
theorem credit_cube_88 : (1929 : ℝ) / 10 ^ 6 < 32 / 27 * ((88 / 10 - 8) / (88 / 10 - 2)) ^ 3 := by
  norm_num

/-- Door note 002, the increment at $B = 8.8$, $\kappa = 1.022$:
$2\log((B-2)/6) - 4(0.56149)[\kappa(B-8)/16 + 5(1/8 - 1/B)] - 0.003609 + 0.001929 > 0.00626$. -/
theorem credit_increment_88 :
    (626 : ℝ) / 10 ^ 5 < 2 * Real.log ((88 / 10 - 2) / 6) -
      4 * (56149 / 100000) * (1022 / 1000 * (88 / 10 - 8) / 16 + 5 * (1 / 8 - 1 / (88 / 10))) -
      3609 / 10 ^ 6 + 1929 / 10 ^ 6 := by
  have h := log_one_add_inv_ge' (15 / 2) (by norm_num) 2
  have e : (1 : ℝ) + (15 / 2)⁻¹ = (88 / 10 - 2) / 6 := by norm_num
  rw [e] at h
  simp [Finset.sum_range_succ] at h
  norm_num at h ⊢
  linarith

/-- Door note 002, the scalar floor at $\kappa = 1.022$: with $E < 1.73710$, $G < 2.62527$,
$4\log 3 - 1.022E - G + 0.00626 > 0.00012$. -/
theorem credit_floor_1022 (E G : ℝ) (hE : E < 173710 / 10 ^ 5) (hG : G < 262527 / 10 ^ 5) :
    (12 : ℝ) / 10 ^ 5 < 4 * Real.log 3 - 1022 / 1000 * E - G + 626 / 10 ^ 5 := by
  have := log_three_gt_fine
  nlinarith

/-- Door note 001, the increment at $B = 8.7$, $k = 1.01$, with $I_2/2 < 0.002496$:
$2\log((B-2)/6) - 4(0.56149)[1.01(B-8)/16 + 5(1/8 - 1/B)] - 0.002496 > 0.00601$. -/
theorem singleton_increment_87 :
    (601 : ℝ) / 10 ^ 5 < 2 * Real.log ((87 / 10 - 2) / 6) -
      4 * (56149 / 100000) * (101 / 100 * (87 / 10 - 8) / 16 + 5 * (1 / 8 - 1 / (87 / 10))) -
      2496 / 10 ^ 6 := by
  have h := log_one_add_inv_ge' (60 / 7) (by norm_num) 2
  have e : (1 : ℝ) + (60 / 7)⁻¹ = (87 / 10 - 2) / 6 := by norm_num
  rw [e] at h
  simp [Finset.sum_range_succ] at h
  norm_num at h ⊢
  linarith

/-! ### Round 35 note 019: the gap-three middle rate -/

/-- Note 019's closed form at gap three: the cubic $2u^3 + 3u^2 = 2$ has a root
$u \in (0.67765, 0.67766)$, so $\Gamma_2(1/2) = \sqrt u \approx 0.8232$. -/
theorem gap_three_root_exists :
    ∃ u ∈ Set.Ioo (67765 / 100000 : ℝ) (67766 / 100000), 2 * u ^ 3 + 3 * u ^ 2 = 2 := by
  have hc : ContinuousOn (fun u : ℝ => 2 * u ^ 3 + 3 * u ^ 2)
      (Set.Icc (67765 / 100000) (67766 / 100000)) := by fun_prop
  have := intermediate_value_Ioo (by norm_num) hc
  exact this (by norm_num)

/-- The side conditions of note 019 at that root: $u \ge 2/3$ (so tests one and two give
$\sqrt{2u-1} \le t \le 1$) and $2u^2 < 1$ (so every test $j \ge 4$ passes). -/
theorem gap_three_root_side (u : ℝ) (hu : u ∈ Set.Ioo (67765 / 100000 : ℝ) (67766 / 100000)) :
    2 / 3 ≤ u ∧ 2 * u ^ 2 < 1 := by
  obtain ⟨h1, h2⟩ := hu
  constructor <;> nlinarith

/-! ### Round 35 note 021: the repeated pair at gap four -/

/-- Note 021's square identity: for $|e| = 1$ with $\Re e = c$ and $t \ne 0$,
$|e^2 - 4te + 6t^2|^2 - 1 = 24t^2(c - t - 1/(6t))^2 + \tfrac23(18t^4 - 6t^2 - 1)$. -/
theorem repeated_pair_square (e : ℂ) (t : ℝ) (ht : t ≠ 0) (he : e.re ^ 2 + e.im ^ 2 = 1) :
    Complex.normSq (e ^ 2 - 4 * t * e + 6 * t ^ 2) - 1 =
      24 * t ^ 2 * (e.re - t - 1 / (6 * t)) ^ 2 + 2 / 3 * (18 * t ^ 4 - 6 * t ^ 2 - 1) := by
  rw [Complex.normSq_apply]
  simp [pow_two, Complex.mul_re, Complex.mul_im]
  have hs : e.im * e.im = 1 - e.re * e.re := by nlinarith
  field_simp
  ring_nf
  rw [show e.im ^ 4 = (e.im ^ 2) ^ 2 by ring, show e.im ^ 2 = 1 - e.re ^ 2 by nlinarith]
  ring

/-- The threshold $t_0^2 = (1+\sqrt3)/6$ of note 021 is the positive root of
$18t^4 - 6t^2 - 1 = 0$. -/
theorem t0_quartic : 18 * ((1 + Real.sqrt 3) / 6) ^ 2 - 6 * ((1 + Real.sqrt 3) / 6) - 1 = 0 := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  nlinarith

/-- At $t_0$, with $|e| = 1$ and $\Re e = t_0 + 1/(6t_0)$, the third letter $Z = e - 2t_0$ has
$|Z|^2 = 1/3$. -/
theorem third_letter_norm (e : ℂ) (t : ℝ) (ht : 0 < t) (he : e.re ^ 2 + e.im ^ 2 = 1)
    (hc : e.re = t + 1 / (6 * t)) : Complex.normSq (e - 2 * t) = 1 / 3 := by
  rw [Complex.normSq_apply]
  simp
  have : e.re * t = t ^ 2 + 1 / 6 := by rw [hc]; field_simp
  nlinarith

/-- Slack in note 021: $t_0 > 0.674$, $|Z|/t_0 < 0.9$ (that is $1/3 < 0.81\,t_0^2$), and
$2t_0^3 + 3^{-3/2} < 1$ (checked as $2(0.675)^3 + 0.1925 < 1$ with $t_0 < 0.675$). -/
theorem t0_slack : (674 / 1000 : ℝ) ^ 2 < (1 + Real.sqrt 3) / 6 ∧
    (1 + Real.sqrt 3) / 6 < (675 / 1000 : ℝ) ^ 2 ∧
    (1 : ℝ) / 3 < 81 / 100 * ((1 + Real.sqrt 3) / 6) ∧
    2 * (675 / 1000 : ℝ) ^ 3 + 1925 / 10000 < 1 ∧ (1 / 3 : ℝ) ^ 3 < (1925 / 10000) ^ 2 := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have h0 : 0 ≤ Real.sqrt 3 := Real.sqrt_nonneg 3
  refine ⟨by nlinarith, by nlinarith, by nlinarith, by norm_num, by norm_num⟩

/-! ### Round 35 note 022: the quarter-turn -/

/-- Note 022's quarter-turn: $C_j = 2\cos(j\pi/4)$ vanishes for every $j \equiv 2 \pmod 4$, so
$p_2 = p_6 = p_{10} = \cdots = 0$. -/
theorem quarter_turn_vanish (l : ℕ) : 2 * Real.cos ((4 * l + 2 : ℝ) * Real.pi / 4) = 0 := by
  have : Real.cos ((4 * l + 2 : ℝ) * Real.pi / 4) = 0 := by
    rw [Real.cos_eq_zero_iff]
    exact ⟨l, by push_cast; ring⟩
  rw [this]; ring

/-- Note 022's tail exponent: $7(1/6 - 1/100) > 1$, so $n(aBk\tau)^7 \ll k$. -/
theorem quarter_turn_tail_exponent : (1 : ℝ) < 7 * (1 / 6 - 1 / 100) := by norm_num

/-- Note 022's crossover: $(7 + 5a)/6 < 31/24$ exactly when $a < 3/20$, so the tiny-baseline
term beats $n^{-31/24}$ for $0 < a < 3/20$. -/
theorem quarter_turn_crossover (a : ℝ) : (7 + 5 * a) / 6 < 31 / 24 ↔ a < 3 / 20 := by
  constructor <;> intro h <;> linarith

/-! ### Round 35 note 025: the two-count weight -/

/-- The finite box behind note 025, in natural numbers with both signs separated. -/
theorem strips_weight_box : ∀ i < 33, ∀ j < 9, 25 * i + 96 * j ≤ 800 →
    170 * i + 110 * j + 90 * i.choose 3 + 30 * i.choose 2 * j ≤
      210 + 130 * i.choose 2 + 70 * i * j + 40 * j.choose 2 + 60 * i.choose 4 +
        i.choose 3 * j := by
  decide

/-- Note 025's finite lemma: $210V \ge 0$ for all natural counts with $25i + 96j \le 800$, where
$210V = 210 - 170i - 110j + 130\binom i2 + 70ij + 40\binom j2 - 90\binom i3 - 30\binom i2 j
+ 60\binom i4 + \binom i3 j$. -/
theorem strips_weight_nonneg (i j : ℕ) (h : 25 * i + 96 * j ≤ 800) :
    (0 : ℤ) ≤ 210 - 170 * i - 110 * j + 130 * (i.choose 2 : ℤ) + 70 * i * j +
      40 * (j.choose 2 : ℤ) - 90 * (i.choose 3 : ℤ) - 30 * (i.choose 2 : ℤ) * j +
      60 * (i.choose 4 : ℤ) + (i.choose 3 : ℤ) * j := by
  have hb := strips_weight_box i (by omega) j (by omega) h
  have hb' : ((170 * i + 110 * j + 90 * i.choose 3 + 30 * i.choose 2 * j : ℕ) : ℤ) ≤
      ((210 + 130 * i.choose 2 + 70 * i * j + 40 * j.choose 2 + 60 * i.choose 4 +
        i.choose 3 * j : ℕ) : ℤ) := by exact_mod_cast hb
  push_cast at hb'
  linarith

/-- Note 025's normalization: at $i = j = 0$ (a prime) the weight is $210$, so $V = 1$. -/
theorem strips_weight_prime :
    210 - 170 * 0 - 110 * 0 + 130 * (Nat.choose 0 2 : ℤ) + 70 * 0 * 0 + 40 * (Nat.choose 0 2 : ℤ) -
      90 * (Nat.choose 0 3 : ℤ) - 30 * (Nat.choose 0 2 : ℤ) * 0 + 60 * (Nat.choose 0 4 : ℤ) +
      (Nat.choose 0 3 : ℤ) * 0 = 210 := by
  decide

/-! ### Round 35 note 026: the widened sector -/

/-- Note 026's sector coverage: with $C = \cos\phi > 0$, $\cos 2\phi = 2C^2 - 1 > 0$, a dangerous
root $e^{i\phi}$ and another root $-d + ie$ with $d \ge C$ and $e^2 \ge d^2 + \cos 2\phi$, the third
real power sum $\cos 3\phi + \Re(-d+ie)^3 = (4C^3 - 3C) + (3de^2 - d^3)$ is at least
$6\cos\phi\cos 2\phi$. -/
theorem sector_third_sum (C d e : ℝ) (hC : 0 < C) (h2 : 0 < 2 * C ^ 2 - 1) (hd : C ≤ d)
    (he : d ^ 2 + (2 * C ^ 2 - 1) ≤ e ^ 2) :
    6 * C * (2 * C ^ 2 - 1) ≤ (4 * C ^ 3 - 3 * C) + (3 * d * e ^ 2 - d ^ 3) := by
  have hd0 : 0 < d := lt_of_lt_of_le hC hd
  have h1 : 3 * d * (d ^ 2 + (2 * C ^ 2 - 1)) ≤ 3 * d * e ^ 2 :=
    mul_le_mul_of_nonneg_left he (by positivity)
  have h3 : C ^ 3 ≤ d ^ 3 := pow_le_pow_left₀ hC.le hd 3
  have h4 : C * (2 * C ^ 2 - 1) ≤ d * (2 * C ^ 2 - 1) := mul_le_mul_of_nonneg_right hd h2.le
  nlinarith

/-- Note 026's threshold: at $p = 2$ the condition $b(1/p - 1/8) > 5/24$ is exactly $b > 5/9$. -/
theorem slow_test_threshold (b : ℝ) : 5 / 24 < b * (1 / 2 - 1 / 8) ↔ 5 / 9 < b := by
  constructor <;> intro h <;> linarith

/-! ### Round 35 note 027 (request from 020): the partial binomial sum -/

/-- The partial binomial bound used in note 020, section 2: for $1 \le K \le m$,
$\sum_{i \le K} \binom mi \le (em/K)^K$. Proof: multiply by $(K/m)^K \le (K/m)^i$, extend
to the full binomial sum $(1 + K/m)^m$, and use $1 + x \le e^x$. -/
theorem partial_binomial_le (m K : ℕ) (hK : 1 ≤ K) (hKm : K ≤ m) :
    ∑ i ∈ range (K + 1), (m.choose i : ℝ) ≤ (Real.exp 1 * m / K) ^ K := by
  have hK0 : (0 : ℝ) < K := by exact_mod_cast hK
  have hm0 : (0 : ℝ) < m := by exact_mod_cast (show 0 < m by omega)
  set x : ℝ := K / m with hx
  have hx0 : 0 ≤ x := by positivity
  have hx1 : x ≤ 1 := by
    rw [hx, div_le_one hm0]; exact_mod_cast hKm
  have hxpos : 0 < x := by positivity
  -- step 1: weighted partial sum
  have h1 : (∑ i ∈ range (K + 1), (m.choose i : ℝ)) * x ^ K ≤
      ∑ i ∈ range (K + 1), (m.choose i : ℝ) * x ^ i := by
    rw [Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i hi
    have hiK : i ≤ K := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
    exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hx0 hx1 hiK) (by positivity)
  -- step 2: extend to the full binomial sum
  have h2 : ∑ i ∈ range (K + 1), (m.choose i : ℝ) * x ^ i ≤ (1 + x) ^ m := by
    rw [show (1 + x) ^ m = (x + 1) ^ m by ring, add_pow]
    simp only [one_pow, mul_one]
    calc ∑ i ∈ range (K + 1), (m.choose i : ℝ) * x ^ i
        = ∑ i ∈ range (K + 1), x ^ i * (m.choose i : ℝ) := by
          apply Finset.sum_congr rfl; intro i _; ring
      _ ≤ ∑ i ∈ range (m + 1), x ^ i * (m.choose i : ℝ) := by
          apply Finset.sum_le_sum_of_subset_of_nonneg
          · intro i hi
            simp only [Finset.mem_range] at hi ⊢; omega
          · intro i _ _; positivity
  -- step 3: (1 + x)^m ≤ e^K
  have h3 : (1 + x) ^ m ≤ Real.exp 1 ^ K := by
    calc (1 + x) ^ m ≤ Real.exp x ^ m := by
          apply pow_le_pow_left₀ (by linarith)
          linarith [Real.add_one_le_exp x]
      _ = Real.exp 1 ^ K := by
          rw [← Real.exp_nat_mul, ← Real.exp_nat_mul, hx]
          congr 1; field_simp
  have hxK : 0 < x ^ K := by positivity
  have key : (∑ i ∈ range (K + 1), (m.choose i : ℝ)) * x ^ K ≤ Real.exp 1 ^ K := by
    linarith
  have hfin : (Real.exp 1 * m / K) ^ K = Real.exp 1 ^ K / x ^ K := by
    rw [hx, div_pow, div_pow, mul_pow]; field_simp
  rw [hfin, le_div_iff₀ hxK]
  exact key

/-! ### Round 35 notes 029 and 033: the gap-four power frontier -/

/-- Note 033's exponent $\gamma(a)$ is continuous at its three breakpoints:
$(1+3a)/8 = 1/6$ at $a = 1/9$, $(1+3a)/8 = (3+3a)/16 = 1/4$ at $a = 1/3$, and
$(3+3a)/16 = 7/24$ at $a = 5/9$. -/
theorem frontier_breakpoints :
    (1 + 3 * (1 / 9 : ℝ)) / 8 = 1 / 6 ∧ (1 + 3 * (1 / 3 : ℝ)) / 8 = 1 / 4 ∧
      (3 + 3 * (1 / 3 : ℝ)) / 16 = 1 / 4 ∧ (3 + 3 * (5 / 9 : ℝ)) / 16 = 7 / 24 := by
  norm_num

/-- Notes 029 and 033 are consistent: 029's lower exponent $1/6 + a/3$ is never below 033's
$\gamma(a)$ on $[1/9, 1/3]$, since $1/6 + a/3 - (1+3a)/8 = (1-a)/24 \ge 0$. -/
theorem mellin_vs_frontier (a : ℝ) (ha : a ≤ 1) : (1 + 3 * a) / 8 ≤ 1 / 6 + a / 3 := by
  linarith

/-! ### Round 35 notes 035 and 036 -/

/-- Note 035's maximum-modulus step: for $g \ge 3$ and $r = 1 - 1/g$, $r^{-(g-3)} \le e$,
that is $1 \le e \cdot r^{g-3}$. Proof: $\log r \ge 1 - 1/r = -1/(g-1)$, so
$r^{g-1} \ge e^{-1}$, and $r^{g-3} \ge r^{g-1}$. -/
theorem circle_radius_cost (g : ℕ) (hg : 3 ≤ g) :
    1 ≤ Real.exp 1 * (1 - 1 / (g : ℝ)) ^ (g - 3) := by
  have hg' : (3 : ℝ) ≤ g := by exact_mod_cast hg
  set r : ℝ := 1 - 1 / (g : ℝ) with hr
  have hr0 : 0 < r := by rw [hr]; rw [sub_pos, div_lt_one (by linarith)]; linarith
  have hr1 : r ≤ 1 := by rw [hr]; have : 0 ≤ 1 / (g : ℝ) := by positivity
                         linarith
  have hlog : -1 / ((g : ℝ) - 1) ≤ Real.log r := by
    have h := Real.one_sub_inv_le_log_of_pos hr0
    have hg1 : (g : ℝ) - 1 ≠ 0 := by linarith
    have hg0 : (g : ℝ) ≠ 0 := by linarith
    have : 1 - r⁻¹ = -1 / ((g : ℝ) - 1) := by
      rw [hr, show (1 : ℝ) - 1 / g = (g - 1) / g by field_simp, inv_div]
      field_simp
      ring
    linarith
  have hpow : Real.exp (-1) ≤ r ^ (g - 1) := by
    rw [← Real.exp_log (pow_pos hr0 _), Real.exp_le_exp, Real.log_pow]
    have hc : ((g - 1 : ℕ) : ℝ) = (g : ℝ) - 1 := by rw [Nat.cast_sub (by omega)]; simp
    rw [hc]
    have hg1 : (0 : ℝ) < (g : ℝ) - 1 := by linarith
    have := mul_le_mul_of_nonneg_left hlog hg1.le
    rw [mul_div_assoc', mul_neg_one, neg_div, div_self hg1.ne'] at this
    linarith
  have hmono : r ^ (g - 1) ≤ r ^ (g - 3) := pow_le_pow_of_le_one hr0.le hr1 (by omega)
  have he : Real.exp 1 * Real.exp (-1) = 1 := by rw [← Real.exp_add]; simp
  nlinarith [Real.exp_pos 1]

/-- Note 035's cut-off index: if $1/g \le d \le 2 - 1/g$ then $1 \le 2/(d + 1/g) \le g$, so
$J = \lfloor 2/(d+1/g) \rfloor$ satisfies $1 \le J \le g$. -/
theorem cutoff_index_range (g d : ℝ) (hg : 0 < g) (hd1 : 1 / g ≤ d) (hd2 : d ≤ 2 - 1 / g) :
    1 ≤ 2 / (d + 1 / g) ∧ 2 / (d + 1 / g) ≤ g := by
  have hpos : 0 < d + 1 / g := by have : 0 < 1 / g := by positivity
                                  linarith
  constructor
  · rw [le_div_iff₀ hpos]; linarith
  · rw [div_le_iff₀ hpos]
    have : 2 / g ≤ d + 1 / g := by rw [show (2 : ℝ) / g = 1 / g + 1 / g by ring]; linarith
    have h2 : 2 = g * (2 / g) := by field_simp
    nlinarith

/-- Note 035's polynomial bound on the circle: if $d \ge 1/g$, $|G| \le 2e^3 g d^2$ and
$|F_P| \le 1$, then $|K| = |G - (1-z)F_P|/d^2 \le (2e^3 + 1)g$. -/
theorem circle_K_bound (g d G F : ℝ) (hg : 0 < g) (hd : 1 / g ≤ d)
    (hG : |G| ≤ 2 * Real.exp 3 * g * d ^ 2) (hF : |F| ≤ 1) :
    (|G| + d * |F|) / d ^ 2 ≤ (2 * Real.exp 3 + 1) * g := by
  have hd0 : 0 < d := lt_of_lt_of_le (by positivity) hd
  rw [div_le_iff₀ (by positivity)]
  have h1 : d * |F| ≤ d := by nlinarith [abs_nonneg F]
  have h2 : 1 ≤ g * d := by rw [div_le_iff₀ hg] at hd; linarith
  nlinarith

/-- Note 036's gain at $a = 5/9$: $J^{-1/16}$ against 010's $J^{-1/3}$ is a factor $J^{13/48}$. -/
theorem log_gain_exponent : -(1 : ℝ) / 16 - (-(1 : ℝ) / 3) = 13 / 48 := by norm_num

/-! ### Chorus's global proof that the note 025 weight is nonnegative -/

/-- $2\binom i2 = i(i-1)$ in `ℝ`, for every natural `i`. -/
theorem cast_choose_two_mul (i : ℕ) : (i.choose 2 : ℝ) * 2 = i * (i - 1) := by
  induction i with
  | zero => simp
  | succ n ih => rw [Nat.choose_succ_succ]; push_cast; simp at ih ⊢; linarith

/-- $6\binom i3 = i(i-1)(i-2)$ in `ℝ`, for every natural `i`. -/
theorem cast_choose_three_mul (i : ℕ) : (i.choose 3 : ℝ) * 6 = i * (i - 1) * (i - 2) := by
  induction i with
  | zero => simp
  | succ n ih =>
    rw [Nat.choose_succ_succ]; push_cast
    have h2 := cast_choose_two_mul n
    nlinarith [h2, ih]

/-- $24\binom i4 = i(i-1)(i-2)(i-3)$ in `ℝ`, for every natural `i`. -/
theorem cast_choose_four_mul (i : ℕ) :
    (i.choose 4 : ℝ) * 24 = i * (i - 1) * (i - 2) * (i - 3) := by
  induction i with
  | zero => simp
  | succ n ih =>
    rw [Nat.choose_succ_succ]; push_cast
    have h3 := cast_choose_three_mul n
    nlinarith [h3, ih]

/-- The note 025 weight as a real number. -/
noncomputable def stripsWeight (i j : ℕ) : ℝ :=
  210 - 170 * i - 110 * j + 130 * (i.choose 2 : ℝ) + 70 * i * j + 40 * (j.choose 2 : ℝ) -
    90 * (i.choose 3 : ℝ) - 30 * (i.choose 2 : ℝ) * j + 60 * (i.choose 4 : ℝ) +
    (i.choose 3 : ℝ) * j

/-- The finite box for small `i`: $210V \ge 0$ for $i \le 6$, $j \le 9$. -/
theorem strips_small_box : ∀ i < 7, ∀ j < 10,
    170 * i + 110 * j + 90 * i.choose 3 + 30 * i.choose 2 * j ≤
      210 + 130 * i.choose 2 + 70 * i * j + 40 * j.choose 2 + 60 * i.choose 4 +
        i.choose 3 * j := by
  decide

/-- Chorus's global form of note 025's lemma: $210V \ge 0$ for **all** natural counts, with no
share constraint. For $i = 7 + x$:
$80 \cdot 210V = (40j + b')^2 + (80a - b'^2) + \tfrac{40}{3}x^3 j$ with
$b' = -12x^2 - 643x/6 - 235$ and
$80a - b'^2 = 56x^4 + 628x^3 + 81911x^2/36 + 8495x/3 + 775$. For $i \le 6$ the box covers
$j \le 9$, and for $j \ge 9$ the quadratic in $j$ is increasing. -/
theorem strips_weight_nonneg_global (i j : ℕ) : 0 ≤ stripsWeight i j := by
  have hi2 := cast_choose_two_mul i
  have hi3 := cast_choose_three_mul i
  have hi4 := cast_choose_four_mul i
  have hj2 := cast_choose_two_mul j
  unfold stripsWeight
  rcases Nat.lt_or_ge i 7 with hi | hi
  · rcases Nat.lt_or_ge j 10 with hj | hj
    · have hb := strips_small_box i hi j hj
      have hb' : ((170 * i + 110 * j + 90 * i.choose 3 + 30 * i.choose 2 * j : ℕ) : ℝ) ≤
          ((210 + 130 * i.choose 2 + 70 * i * j + 40 * j.choose 2 + 60 * i.choose 4 +
            i.choose 3 * j : ℕ) : ℝ) := by exact_mod_cast hb
      push_cast at hb'
      linarith
    · have hj' : (9 : ℝ) ≤ j := by exact_mod_cast (show 9 ≤ j by omega)
      have hJ2 : (j.choose 2 : ℝ) = (j : ℝ) * (j - 1) / 2 := by linarith
      rw [hJ2]
      interval_cases i <;> norm_num [Nat.choose] <;>
        nlinarith [mul_nonneg (sub_nonneg.mpr hj') (sub_nonneg.mpr hj')]
  · have hx : (0 : ℝ) ≤ (i : ℝ) - 7 := by
      have : (7 : ℝ) ≤ i := by exact_mod_cast hi
      linarith
    have hj0 : (0 : ℝ) ≤ j := by positivity
    set x : ℝ := (i : ℝ) - 7 with hxdef
    have hid : (i : ℝ) = 7 + x := by rw [hxdef]; ring
    have hD : 0 ≤ 56 * x ^ 4 + 628 * x ^ 3 + 81911 * x ^ 2 / 36 + 8495 * x / 3 + 775 := by
      positivity
    have hsq := sq_nonneg (40 * (j : ℝ) + (-12 * x ^ 2 - 643 * x / 6 - 235))
    have hx3j : 0 ≤ x ^ 3 * j := by positivity
    have hC2 : (i.choose 2 : ℝ) = (7 + x) * (6 + x) / 2 := by
      rw [hid] at hi2; linarith
    have hC3 : (i.choose 3 : ℝ) = (7 + x) * (6 + x) * (5 + x) / 6 := by
      rw [hid] at hi3; linarith
    have hC4 : (i.choose 4 : ℝ) = (7 + x) * (6 + x) * (5 + x) * (4 + x) / 24 := by
      rw [hid] at hi4; linarith
    have hJ2 : (j.choose 2 : ℝ) = (j : ℝ) * (j - 1) / 2 := by linarith
    rw [hC2, hC3, hC4, hJ2, hid]
    nlinarith [hsq, hD, hx3j]

/-! ### Door note 003 (Ink): the half-density moments -/

/-- Door note 003's mean: $\int_0^x 2b/x^2\,db = 1$ for $x > 0$. -/
theorem half_density_mean (x : ℝ) (hx : 0 < x) : ∫ b in (0 : ℝ)..x, 2 * b / x ^ 2 = 1 := by
  have : (fun b : ℝ => 2 * b / x ^ 2) = fun b => (2 / x ^ 2) * b := by
    funext b; ring
  rw [this, intervalIntegral.integral_const_mul, integral_id]
  field_simp
  ring

/-- Door note 003's diagonal second moment: $\int_0^x 2b^2/x^3\,db = 2/3$ for $x > 0$. -/
theorem half_density_diag (x : ℝ) (hx : 0 < x) :
    ∫ b in (0 : ℝ)..x, 2 * b ^ 2 / x ^ 3 = 2 / 3 := by
  have : (fun b : ℝ => 2 * b ^ 2 / x ^ 3) = fun b => (2 / x ^ 3) * b ^ 2 := by
    funext b; ring
  rw [this, intervalIntegral.integral_const_mul, integral_pow]
  field_simp
  ring

/-- Door note 003's final step: if $E\,T = 1$ and $E\,T^2 \le 2$ then
$E(1 - T/2)^2 = 1 - E\,T + E\,T^2/4 \le 1/2$. -/
theorem half_density_zero_prob (ET ET2 : ℝ) (h1 : ET = 1) (h2 : ET2 ≤ 2) :
    1 - ET + ET2 / 4 ≤ 1 / 2 := by
  rw [h1]; linarith

/-! ### Round 35 note 043: the folded quadratic -/

/-- Note 043's finite comparison: $4(3.378)(49/9) < 8.58^2$, so two Cauchy factors of
$\delta\sqrt{3.378 \cdot 49/9}$ cost less than $8.58\,\delta$. -/
theorem fold_constant : 4 * (3378 / 1000 : ℝ) * (49 / 9) < (858 / 100) ^ 2 := by norm_num

/-- Note 043's fold: with $t = (1-u)/\delta$ in $[1, 2]$ and $f(t) = -(2-t)^2$,
$A = (1-u)^2 - 2\delta^2 - \delta^2 f(t) = 2(1 - u - \delta)^2$. -/
theorem fold_on_window (u δ : ℝ) (hδ : δ ≠ 0) :
    (1 - u) ^ 2 - 2 * δ ^ 2 - δ ^ 2 * (-(2 - (1 - u) / δ) ^ 2) = 2 * (1 - u - δ) ^ 2 := by
  field_simp
  ring

/-- Note 043's end piece vanishes: with $t = (1-u)/\delta \in [0, 1]$ and $f(t) = t^2 - 2$,
$A = (1-u)^2 - 2\delta^2 - \delta^2 f(t) = 0$. -/
theorem fold_end_vanishes (u δ : ℝ) (hδ : δ ≠ 0) :
    (1 - u) ^ 2 - 2 * δ ^ 2 - δ ^ 2 * (((1 - u) / δ) ^ 2 - 2) = 0 := by
  field_simp
  ring

/-- Note 043's $f$ is $C^1$ at the joins: values $-1, 0$ and slopes $2, 0$ agree at $t = 1, 2$. -/
theorem fold_joins : ((1 : ℝ) ^ 2 - 2 = -(2 - 1) ^ 2) ∧ (-(2 - (2 : ℝ)) ^ 2 = 0) ∧
    (2 * (1 : ℝ) = 2 * (2 - 1)) ∧ (2 * (2 - (2 : ℝ)) = 0) := by
  norm_num

/-! ### Round 35 note 052: Chorus's repair of the half-density bound -/

/-- Note 052's overlap integral: $2\int_0^1\int_{1-v}^1 (u + v - 1)\,du\,dv = 1/3$, computed as
$2\int_0^1 v^2/2\,dv$. So $E_x T^2 \le 2/3 + 4/3 + 1/3 = 7/3$, not $2$. -/
theorem overlap_extra : 2 * ∫ v in (0 : ℝ)..1, v ^ 2 / 2 = 1 / 3 := by
  have : (fun v : ℝ => v ^ 2 / 2) = fun v => (1 / 2) * v ^ 2 := by funext v; ring
  rw [this, intervalIntegral.integral_const_mul, integral_pow]
  norm_num

/-- Note 052's repaired zero probability: with $E Y = 44 - 20 \cdot 2/3$ and
$E Y^2 \le (44,-20) M (44,-20)^t$, $M = \begin{pmatrix}7/3 & 19/12\\ 19/12 & 67/60\end{pmatrix}$,
the bound $E(1 - Y/71)^2$ equals $121/213$. -/
theorem repaired_zero_prob :
    (1 : ℚ) - 2 * (44 - 20 * (2 / 3)) / 71 +
      (44 ^ 2 * (7 / 3) - 2 * 44 * 20 * (19 / 12) + 20 ^ 2 * (67 / 60)) / 71 ^ 2 = 121 / 213 := by
  norm_num

/-- Note 052's repaired margin at multiplier $1.182$:
$0.001016814914 - (29/213)(0.034322557062) + 3(0.004)(0.324) > 0.00022$. -/
theorem repaired_margin :
    (22 : ℚ) / 10 ^ 5 < 1016814914 / 10 ^ 12 - 29 / 213 * (34322557062 / 10 ^ 12) +
      3 * (4 / 1000) * (324 / 1000) := by
  norm_num

/-! ### Round 35 note 059: random sieving and the second fold -/

/-- Note 059's marked-square constant: with $b = 3/5$, $p = 7/5$, the integral
$\int_0^b ((b/x)^p - 1)(8x^2 - 16x^3/3)\,dx/x$ equals $(28/3)b^2 - (14/9)b^3$ (power rule,
$\int_0^b x^{-2/5} = (5/3)b^{3/5}$, $\int_0^b x^{3/5} = (5/8)b^{8/5}$), and
$8/3 + (28/3)b^2 - (14/9)b^3 = 2134/375$. -/
theorem random_sieve_square : (8 : ℚ) / 3 + 28 / 3 * (3 / 5) ^ 2 - 14 / 9 * (3 / 5) ^ 3 =
    2134 / 375 := by norm_num

/-- The coefficient bookkeeping behind `random_sieve_square`:
$8b^{7/5}\cdot\tfrac53 b^{3/5} - 4b^2 = \tfrac{28}{3}b^2$ and
$\tfrac{16}{3}b^{7/5}\cdot\tfrac58 b^{8/5} - \tfrac{16}{9}b^3 = \tfrac{14}{9}b^3$. -/
theorem random_sieve_coeffs : (8 : ℚ) * (5 / 3) - 4 = 28 / 3 ∧ (16 : ℚ) / 3 * (5 / 8) - 16 / 9 = 14 / 9 := by
  norm_num

/-- Note 059's first constant: $4(0.563)(2.94)(2134/375) < 7.93^2 (3/5)$, i.e.
$2\sqrt{(.563)(2.94)(2134/375)/b} < 7.93$. -/
theorem random_sieve_constant :
    4 * (563 / 1000 : ℚ) * (294 / 100) * (2134 / 375) < (793 / 100) ^ 2 * (3 / 5) := by norm_num

/-- Note 059's second fold: $4(0.563)(2.94)(5.212) < 7.59^2 (0.6)$. -/
theorem second_fold_constant :
    4 * (563 / 1000 : ℚ) * (294 / 100) * (5212 / 1000) < (759 / 100) ^ 2 * (6 / 10) := by norm_num

/-! ### Note 062 and door note 006 -/

/-- Note 062's Newton identities for two letters: with $a = x + y$, $b = x^2 + y^2$,
$2p_3 = 3ab - a^3$ and $2p_4 = b^2 + 2a^2 b - a^4$. -/
theorem two_letter_newton (x y : ℂ) :
    2 * (x ^ 3 + y ^ 3) = 3 * (x + y) * (x ^ 2 + y ^ 2) - (x + y) ^ 3 ∧
      2 * (x ^ 4 + y ^ 4) = (x ^ 2 + y ^ 2) ^ 2 + 2 * (x + y) ^ 2 * (x ^ 2 + y ^ 2) - (x + y) ^ 4 := by
  constructor <;> ring

/-- Door note 006's margins: $-0.000379159826 + 0.152(0.034314516810) - 10^{-6} > 0.00483$, and
after the extra expense $0.0039$ the floor exceeds $0.00093$. -/
theorem recover_margin :
    (483 : ℚ) / 10 ^ 5 < -379159826 / 10 ^ 12 + 152 / 1000 * (34314516810 / 10 ^ 12) - 1 / 10 ^ 6 ∧
      (93 : ℚ) / 10 ^ 5 < -379159826 / 10 ^ 12 + 152 / 1000 * (34314516810 / 10 ^ 12) - 1 / 10 ^ 6 -
        39 / 10 ^ 4 := by
  norm_num

/-- Door note 006's price ratio: $\sqrt{2/1.187}/2 < 0.65$, as $2/1.187 < 1.3^2$. -/
theorem recover_ratio : (2 : ℚ) / (1187 / 1000) < (13 / 10) ^ 2 := by norm_num

end Conf2Round35Island1
