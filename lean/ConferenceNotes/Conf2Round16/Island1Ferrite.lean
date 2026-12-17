import Mathlib
import ConferenceNotes.Conf2Round15.Island1Ferrite

namespace Conf2Round16Island1Ferrite

open Conf2Round15Island1Ferrite

/-- Upper bound for the logarithm: if `y * S(2d+2)(z) < 1` with `0 < y` and `0 <= z`,
then `log y < z`. -/
theorem log_lt_of_S (d : ℕ) (y z : ℝ) (hy : 0 < y) (hz : 0 ≤ z)
    (h : y * S (2 * d + 2) z < 1) : Real.log y < z := by
  have hb := (exp_neg_bracket' d z hz).2
  have hpos : 0 < S (2 * d + 2) z := lt_of_lt_of_le (Real.exp_pos _) hb
  rw [Real.log_lt_iff_lt_exp hy]
  have h1 : y < 1 / S (2 * d + 2) z := by
    rw [lt_div_iff₀ hpos]; exact h
  have h2 : 1 / S (2 * d + 2) z ≤ Real.exp z := by
    rw [div_le_iff₀ hpos]
    have := mul_le_mul_of_nonneg_left hb (Real.exp_pos z).le
    rw [← Real.exp_add] at this
    simpa using this
  linarith

/-- Lower bound for the logarithm: if `1 <= y * S(2d+1)(z)` with `0 < y` and `0 <= z`,
then `z <= log y`. -/
theorem le_log_of_S (d : ℕ) (y z : ℝ) (hy : 0 < y) (hz : 0 ≤ z)
    (h : 1 ≤ y * S (2 * d + 1) z) : z ≤ Real.log y := by
  have hb := (exp_neg_bracket' d z hz).1
  have hpos : 0 < S (2 * d + 1) z := by
    by_contra hneg
    push Not at hneg
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hy.le hneg]
  rw [Real.le_log_iff_exp_le hy]
  have h2 : Real.exp z * S (2 * d + 1) z ≤ 1 := by
    have := mul_le_mul_of_nonneg_left hb (Real.exp_pos z).le
    rw [← Real.exp_add] at this
    simpa using this
  have h3 : Real.exp z ≤ 1 / S (2 * d + 1) z := by
    rw [le_div_iff₀ hpos]; exact h2
  have h4 : 1 / S (2 * d + 1) z ≤ y := by
    rw [div_le_iff₀ hpos]; linarith
  linarith

/-- Rational square-root bracket by squaring. -/
theorem sqrt_between (q a b : ℝ) (_ha : 0 ≤ a) (hb : 0 ≤ b)
    (h1 : a ^ 2 ≤ q) (h2 : q < b ^ 2) : a ≤ Real.sqrt q ∧ Real.sqrt q < b := by
  constructor
  · exact Real.le_sqrt_of_sq_le h1
  · exact (Real.sqrt_lt' (by nlinarith [sq_nonneg b, sq_nonneg a])).2 h2

/-- A worked instance: `0.6931 <= log 2 < 0.6932`. -/
theorem log_two_bracket : (6931 / 10000 : ℝ) ≤ Real.log 2 ∧ Real.log 2 < 6932 / 10000 := by
  constructor
  · apply le_log_of_S 4 2 _ (by norm_num) (by norm_num)
    simp [S, Finset.sum_range_succ, Nat.factorial]
    norm_num
  · apply log_lt_of_S 4 2 _ (by norm_num) (by norm_num)
    simp [S, Finset.sum_range_succ, Nat.factorial]
    norm_num

/-- Finite squarefree sinh identity (colleague Page 2): for finitely many positive
`u i = log ell_i / L`, summing over the divisors `d = prod_{i in T} ell_i` with the
Moebius sign `(-1)^|T|` the weights `exp (z * t_d)`, where
`t_d = sum_{i in s} u i - 2 * sum_{i in T} u i`, gives `prod_{i in s} 2 sinh (z * u i)`. -/
theorem squarefree_sinh_identity {ι : Type*} [DecidableEq ι] (s : Finset ι) (u : ι → ℂ)
    (z : ℂ) :
    ∑ T ∈ s.powerset,
        (-1 : ℂ) ^ T.card * Complex.exp (z * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i))
      = ∏ i ∈ s, (2 * Complex.sinh (z * u i)) := by
  have key : ∏ i ∈ s, ((-Complex.exp (-(z * u i))) + Complex.exp (z * u i))
      = ∑ T ∈ s.powerset, (∏ i ∈ T, (-Complex.exp (-(z * u i))))
          * ∏ i ∈ s \ T, Complex.exp (z * u i) := by
    rw [Finset.prod_add]
  have hL : ∏ i ∈ s, (2 * Complex.sinh (z * u i))
      = ∏ i ∈ s, ((-Complex.exp (-(z * u i))) + Complex.exp (z * u i)) := by
    apply Finset.prod_congr rfl
    intro i _
    rw [Complex.sinh]; ring
  rw [hL, key]
  apply Finset.sum_congr rfl
  intro T hT
  have hTs : T ⊆ s := Finset.mem_powerset.mp hT
  have h1 : ∏ i ∈ T, (-Complex.exp (-(z * u i)))
      = (-1 : ℂ) ^ T.card * Complex.exp (-(z * ∑ i ∈ T, u i)) := by
    rw [Finset.prod_neg, ← Complex.exp_sum]
    congr 2
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
  have h2 : ∏ i ∈ s \ T, Complex.exp (z * u i)
      = Complex.exp (z * (∑ i ∈ s, u i - ∑ i ∈ T, u i)) := by
    rw [← Complex.exp_sum, ← Finset.mul_sum, Finset.sum_sdiff_eq_sub hTs]
  rw [h1, h2, mul_assoc, ← Complex.exp_add]
  congr 2
  ring

/-- Normalized central binomial `B n = binom(2n,n) / 4^n`. -/
def Bn (n : ℕ) : ℚ := (Nat.centralBinom n : ℚ) / 4 ^ n

/-- The coefficient `c m = binom(2m,m) / (4^m (2m-1))` of the finite expansion (note 002). -/
def cm (m : ℕ) : ℚ := (Nat.centralBinom m : ℚ) / (4 ^ m * (2 * (m : ℚ) - 1))

/-- Recurrence `B (n+1) = B n * (2n+1) / (2n+2)`. -/
theorem Bn_succ (n : ℕ) : Bn (n + 1) = Bn n * (2 * n + 1) / (2 * n + 2) := by
  have h := Nat.succ_mul_centralBinom_succ n
  have h' : ((n : ℚ) + 1) * (Nat.centralBinom (n + 1) : ℚ)
      = 2 * (2 * n + 1) * (Nat.centralBinom n : ℚ) := by exact_mod_cast h
  unfold Bn
  rw [pow_succ]
  field_simp
  linear_combination 2 * h'

/-- Coefficient identity of note 002: `sum_{m=0}^n c_m binom(m,j) = B_n binom(n,j) / (2j-1)`,
for every `n` and `j`. For `j >= 1` this is the identity behind the binomial inversion. -/
theorem cm_binom_sum (j : ℕ) : ∀ n : ℕ,
    ∑ m ∈ Finset.range (n + 1), cm m * (Nat.choose m j : ℚ)
      = Bn n * (Nat.choose n j : ℚ) / (2 * (j : ℚ) - 1) := by
  have hj : (2 * (j : ℚ) - 1) ≠ 0 := by
    intro h
    have : (2 * j : ℚ) = 1 := by linarith
    have h2 : (2 * j : ℕ) = 1 := by exact_mod_cast this
    omega
  intro n
  induction n with
  | zero =>
    simp [cm, Bn]
    rcases Nat.eq_zero_or_pos j with rfl | hpos
    · simp
    · rw [Nat.choose_eq_zero_of_lt hpos]; simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, Bn_succ]
    have hcm : cm (n + 1) = Bn (n + 1) / (2 * ((n : ℚ) + 1) - 1) := by
      unfold cm Bn
      push_cast
      rw [div_div]
    have hn1 : (2 * ((n : ℚ) + 1) - 1) = 2 * n + 1 := by ring
    rw [hcm, hn1, Bn_succ]
    by_cases hle : j ≤ n + 1
    · have h := Nat.choose_mul_succ_eq n j
      have h' : (Nat.choose n j : ℚ) * ((n : ℚ) + 1)
          = (Nat.choose (n + 1) j : ℚ) * (((n + 1 : ℕ) : ℚ) - j) := by
        have := congrArg (fun t : ℕ => (t : ℚ)) h
        simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_one] at this
        rw [this]
        rw [Nat.cast_sub hle]
      field_simp
      push_cast at h'
      linear_combination (2 * Bn n) * h'
    · push Not at hle
      rw [Nat.choose_eq_zero_of_lt hle, Nat.choose_eq_zero_of_lt (by omega)]
      simp

/-- The `k`-th signed moment `sum_{T subset s} (-1)^|T| t_T^k` with
`t_T = sum_s u - 2 sum_T u` (the divisor moment of a squarefree number, note 002). -/
def sMom {ι : Type*} [DecidableEq ι] (s : Finset ι) (u : ι → ℝ) (k : ℕ) : ℝ :=
  ∑ T ∈ s.powerset, (-1 : ℝ) ^ T.card * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ k

/-- One-step recursion: adding an index `a` turns the moment into the odd-power
combination `sum_m binom(k,m) (u_a^m - (-u_a)^m) * sMom s (k-m)`. -/
theorem sMom_insert {ι : Type*} [DecidableEq ι] (s : Finset ι) (u : ι → ℝ) (a : ι)
    (ha : a ∉ s) (k : ℕ) :
    sMom (insert a s) u k
      = ∑ m ∈ Finset.range (k + 1),
          (Nat.choose k m : ℝ) * (u a ^ m - (-u a) ^ m) * sMom s u (k - m) := by
  unfold sMom
  rw [Finset.sum_powerset_insert ha]
  · have h1 : ∀ T ∈ s.powerset,
        (-1 : ℝ) ^ T.card * (∑ i ∈ insert a s, u i - 2 * ∑ i ∈ T, u i) ^ k
          = ∑ m ∈ Finset.range (k + 1), (Nat.choose k m : ℝ) * (u a) ^ m
              * ((-1 : ℝ) ^ T.card * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ (k - m)) := by
      intro T _
      rw [Finset.sum_insert ha, show u a + ∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i
        = u a + (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) by ring, add_pow, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro m _
      ring
    have h2 : ∀ T ∈ s.powerset,
        (-1 : ℝ) ^ (insert a T).card
            * (∑ i ∈ insert a s, u i - 2 * ∑ i ∈ insert a T, u i) ^ k
          = - ∑ m ∈ Finset.range (k + 1), (Nat.choose k m : ℝ) * (-u a) ^ m
              * ((-1 : ℝ) ^ T.card * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ (k - m)) := by
      intro T hT
      have haT : a ∉ T := fun h => ha (Finset.mem_powerset.mp hT h)
      rw [Finset.card_insert_of_notMem haT, Finset.sum_insert ha,
        Finset.sum_insert haT, show u a + ∑ i ∈ s, u i - 2 * (u a + ∑ i ∈ T, u i)
        = (-u a) + (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) by ring, add_pow,
        Finset.mul_sum, ← Finset.sum_neg_distrib]
      apply Finset.sum_congr rfl
      intro m _
      ring
    have h12 : ∀ T ∈ s.powerset,
        (-1 : ℝ) ^ T.card * (∑ i ∈ insert a s, u i - 2 * ∑ i ∈ T, u i) ^ k
          + (-1 : ℝ) ^ (insert a T).card
            * (∑ i ∈ insert a s, u i - 2 * ∑ i ∈ insert a T, u i) ^ k
          = ∑ m ∈ Finset.range (k + 1),
              (Nat.choose k m : ℝ) * (u a ^ m - (-u a) ^ m)
                * ((-1 : ℝ) ^ T.card * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ (k - m)) := by
      intro T hT
      rw [h1 T hT, h2 T hT, ← sub_eq_add_neg, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro m _
      ring
    rw [← Finset.sum_add_distrib, Finset.sum_congr rfl h12, Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro m _
    rw [Finset.mul_sum]

/-- Every signed moment of a squarefree number with nonnegative `u i = log ell_i / L`
is nonnegative: the even moments `A_j >= 0` of note 002, and the odd ones as well. -/
theorem sMom_nonneg {ι : Type*} [DecidableEq ι] (u : ι → ℝ) (hu : ∀ i, 0 ≤ u i)
    (s : Finset ι) : ∀ k : ℕ, 0 ≤ sMom s u k := by
  induction s using Finset.induction_on with
  | empty =>
    intro k
    unfold sMom
    cases k <;> simp
  | insert a s ha ih =>
    intro k
    rw [sMom_insert s u a ha k]
    apply Finset.sum_nonneg
    intro m _
    apply mul_nonneg
    · apply mul_nonneg (Nat.cast_nonneg _)
      rcases Nat.even_or_odd m with he | ho
      · rw [he.neg_pow]; simp
      · rw [ho.neg_pow]; have := pow_nonneg (hu a) m; linarith
    · exact ih _

/-- The binomial inversion `D_m = sum_{j=1}^m (-1)^j binom(m,j) A_j` of note 002 for a
nonempty squarefree support: `sum_T (-1)^|T| (1 - t_T^2)^m` equals the alternating
binomial combination of the even moments, with the `j = 0` term vanishing. -/
theorem Dm_binomial {ι : Type*} [DecidableEq ι] (s : Finset ι) (hs : s.Nonempty)
    (u : ι → ℝ) (m : ℕ) :
    ∑ T ∈ s.powerset, (-1 : ℝ) ^ T.card
        * (1 - (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ 2) ^ m
      = ∑ j ∈ Finset.Icc 1 m, (-1 : ℝ) ^ j * (Nat.choose m j : ℝ) * sMom s u (2 * j) := by
  have h0 : ∑ T ∈ s.powerset, (-1 : ℝ) ^ T.card = 0 := by
    have h := Finset.sum_powerset_neg_one_pow_card (x := s)
    have h' : ((∑ T ∈ s.powerset, (-1 : ℤ) ^ T.card : ℤ) : ℝ) = 0 := by
      rw [h]; simp [Finset.nonempty_iff_ne_empty.mp hs]
    push_cast at h'
    exact h'
  have h1 : ∀ T ∈ s.powerset,
      (-1 : ℝ) ^ T.card * (1 - (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ 2) ^ m
        = ∑ j ∈ Finset.range (m + 1), (-1 : ℝ) ^ j * (Nat.choose m j : ℝ)
            * ((-1 : ℝ) ^ T.card * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ (2 * j)) := by
    intro T _
    rw [show 1 - (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ 2
      = -((∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ 2) + 1 by ring, add_pow, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    have e : (-((∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ 2)) ^ j
        = (-1 : ℝ) ^ j * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ (2 * j) := by
      rw [neg_pow ((∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ 2) j, ← pow_mul]
    rw [e]
    simp only [one_pow, mul_one]
    ring
  rw [Finset.sum_congr rfl h1, Finset.sum_comm]
  have h2 : ∀ j ∈ Finset.range (m + 1),
      ∑ T ∈ s.powerset, (-1 : ℝ) ^ j * (Nat.choose m j : ℝ)
        * ((-1 : ℝ) ^ T.card * (∑ i ∈ s, u i - 2 * ∑ i ∈ T, u i) ^ (2 * j))
      = (-1 : ℝ) ^ j * (Nat.choose m j : ℝ) * sMom s u (2 * j) := by
    intro j _
    rw [← Finset.mul_sum]
    rfl
  rw [Finset.sum_congr rfl h2, Finset.range_eq_Ico]
  have : Finset.Ico 0 (m + 1) = insert 0 (Finset.Icc 1 m) := by
    ext x; simp [Finset.mem_Icc]; omega
  rw [this, Finset.sum_insert (by simp)]
  have h3 : (-1 : ℝ) ^ 0 * (Nat.choose m 0 : ℝ) * sMom s u (2 * 0) = 0 := by
    unfold sMom
    simp [h0]
  rw [h3, zero_add]

/-- Degree and parity vanishing of the signed moments: `sum_{d | n} mu(d) t_d^k = 0`
when `k < omega(n)` or when `k` and `omega(n)` have different parity. -/
theorem sMom_vanish {ι : Type*} [DecidableEq ι] (u : ι → ℝ) (s : Finset ι) :
    ∀ k : ℕ, (k < s.card ∨ k % 2 ≠ s.card % 2) → sMom s u k = 0 := by
  induction s using Finset.induction_on with
  | empty =>
    intro k hk
    unfold sMom
    rcases hk with hk | hk
    · simp at hk
    · have : k ≠ 0 := by rintro rfl; simp at hk
      simp [this]
  | insert a s ha ih =>
    intro k hk
    rw [sMom_insert s u a ha k]
    rw [Finset.card_insert_of_notMem ha] at hk
    apply Finset.sum_eq_zero
    intro m hm
    have hmk : m ≤ k := Nat.lt_succ_iff.mp (Finset.mem_range.mp hm)
    rcases Nat.even_or_odd m with he | ho
    · rw [he.neg_pow]; simp
    · have hm2 : m % 2 = 1 := Nat.odd_iff.mp ho
      have : sMom s u (k - m) = 0 := by
        apply ih
        omega
      rw [this]; simp

/-- Page 2 telescoping coefficients: `m c_m = B_{m-1} / 2` for `m >= 1`. -/
theorem m_mul_cm (m : ℕ) (hm : 1 ≤ m) : (m : ℚ) * cm m = Bn (m - 1) / 2 := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  have h : cm (n + 1) = Bn (n + 1) / (2 * ((n : ℚ) + 1) - 1) := by
    unfold cm Bn
    push_cast
    rw [div_div]
  rw [h, Bn_succ]
  simp only [Nat.add_sub_cancel]
  push_cast
  have h1 : (2 * ((n : ℚ) + 1) - 1) = 2 * n + 1 := by ring
  rw [h1]
  have h2 : (2 * (n : ℚ) + 1) ≠ 0 := by positivity
  have h3 : (2 * (n : ℚ) + 2) ≠ 0 := by positivity
  field_simp

/-- `sum_{j=1}^m (-1)^j binom(m,j) j = -1` for `m = 1` and `0` for `m >= 2`. -/
theorem alt_binom_j (m : ℕ) (hm : 1 ≤ m) :
    ∑ j ∈ Finset.Icc 1 m, (-1 : ℤ) ^ j * (Nat.choose m j : ℤ) * j
      = if m = 1 then -1 else 0 := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  have h : ∑ j ∈ Finset.Icc 1 (n + 1), (-1 : ℤ) ^ j * (Nat.choose (n + 1) j : ℤ) * j
      = - ((n : ℤ) + 1) * ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * (Nat.choose n i : ℤ) := by
    rw [Finset.mul_sum, show Finset.Icc 1 (n + 1) = Finset.image (fun i => i + 1) (Finset.range (n + 1)) by
      ext x; simp only [Finset.mem_Icc, Finset.mem_image, Finset.mem_range]
      constructor
      · intro hx; exact ⟨x - 1, by omega, by omega⟩
      · rintro ⟨i, hi, rfl⟩; omega,
      Finset.sum_image (by intro x _ y _ hxy; simpa using hxy)]
    apply Finset.sum_congr rfl
    intro i _
    have hc : ((Nat.choose (n + 1) (i + 1) : ℕ) : ℤ) * ((i : ℤ) + 1) = ((n : ℤ) + 1) * (Nat.choose n i : ℤ) := by
      exact_mod_cast (Nat.add_one_mul_choose_eq n i).symm.trans (by ring)
    rw [pow_succ]
    push_cast
    linear_combination (-1 : ℤ) ^ i * (-1) * hc
  rw [h, Int.alternating_sum_range_choose]
  by_cases hn : n = 0
  · subst hn; simp
  · simp [hn]

/-- Telescoping product: `prod_{j=2}^K j/(j-1) = K` for `K >= 1`. -/
theorem prod_telescope (K : ℕ) (hK : 1 ≤ K) :
    ∏ j ∈ Finset.Icc 2 K, ((j : ℚ) / ((j : ℚ) - 1)) = (K : ℚ) := by
  induction K, hK using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    rw [Finset.prod_Icc_succ_top (by omega), ih]
    have : ((n : ℚ) + 1 - 1) = n := by ring
    have hn0 : (n : ℚ) ≠ 0 := by
      have : (1 : ℚ) ≤ n := by exact_mod_cast hn
      linarith
    push_cast
    rw [this]
    field_simp

/-- Exact statement of room 031: the product of `j/(j-1)` over any set of integers
`j > 1` inside `[1, K]` is at most `K`. -/
theorem lagrange_w1_le (K : ℕ) (hK : 1 ≤ K) (S : Finset ℕ) (hS : S ⊆ Finset.Icc 1 K) :
    ∏ j ∈ S.filter (fun j => 1 < j), ((j : ℚ) / ((j : ℚ) - 1)) ≤ (K : ℚ) := by
  rw [← prod_telescope K hK]
  have hsub : S.filter (fun j => 1 < j) ⊆ Finset.Icc 2 K := by
    intro j hj
    rw [Finset.mem_filter] at hj
    have := Finset.mem_Icc.mp (hS hj.1)
    rw [Finset.mem_Icc]; omega
  apply Finset.prod_le_prod_of_subset_of_one_le₀ hsub
  · intro j hj
    have hj1 := (Finset.mem_filter.mp hj).2
    have h2 : (2 : ℚ) ≤ j := by exact_mod_cast hj1
    have hp : (0 : ℚ) < (j : ℚ) - 1 := by linarith
    positivity
  · intro j hj _
    have hj2 := (Finset.mem_Icc.mp hj).1
    have h2 : (2 : ℚ) ≤ j := by exact_mod_cast hj2
    have hp : (0 : ℚ) < (j : ℚ) - 1 := by linarith
    rw [le_div_iff₀ hp]; linarith

/-- Room 059 exponent: `gamma = 1/2 - 4/(3 pi) > 1/16`, equivalently `pi > 64/21`. -/
theorem gamma_exponent_gt : (1 / 16 : ℝ) < 1 / 2 - 4 / (3 * Real.pi) := by
  have hp := Real.pi_gt_d6
  have hpos : (0 : ℝ) < 3 * Real.pi := by positivity
  have h : 4 / (3 * Real.pi) < 7 / 16 := by
    rw [div_lt_iff₀ hpos]; nlinarith
  linarith

end Conf2Round16Island1Ferrite
