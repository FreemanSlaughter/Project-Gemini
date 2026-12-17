import Mathlib
import ConferenceNotes.Common.Char3

/-!
# Round 9, Island 1 (Ansible-Tessera, `littlewood-10`)

Contents:
1. Afterglow's exact five-factor survivor test (R9 001).
2. Seven or more factors always cost more than 1 (R9 001).
3. Any `j` factors of a positive-weight tuple have combined size above `y (j - 1/lambda)`
   (Photon R9 004), with the rational constants of Photon R9 003 and R9 004.
4. Photon R8 031 composition-exclusion exponent `5 (a + b + 2) <= n + 35`.
5. Sheaf R8 034, the `a != 1` case of `f(a T + b) = f(T) + c`.
-/

open Polynomial

namespace ConferenceNotes.Round09.Island1

/-- Two cases for the positive part `max (1 - x / y) 0` with `y = .1864285`. -/
theorem pos_cases (x : ℝ) :
    (max (1 - x / (1864285 / 10000000)) 0 = 1 - x / (1864285 / 10000000) ∧
        x ≤ 1864285 / 10000000) ∨
      (max (1 - x / (1864285 / 10000000)) 0 = 0 ∧ 1864285 / 10000000 ≤ x) := by
  by_cases h : x ≤ 1864285 / 10000000
  · left
    refine ⟨max_eq_left ?_, h⟩
    have hy : (0 : ℝ) < 1864285 / 10000000 := by norm_num
    rw [sub_nonneg, div_le_one hy]
    exact h
  · right
    push_neg at h
    refine ⟨max_eq_right ?_, h.le⟩
    have hy : (0 : ℝ) < 1864285 / 10000000 := by norm_num
    rw [sub_nonpos, one_le_div hy]
    exact h.le

/-- Afterglow R9 001: with `D = .2083`, `z = D / 2.425`, `y = .895 D`, `lambda = .614`,
five factors `x_i >= z` summing to 1 have survivor weight `W > 0` exactly when every
`x_i < 1 - (4 - 1 / lambda) y`. -/
theorem quintuple_survivor (x1 x2 x3 x4 x5 : ℝ)
    (h1 : 2083 / 10000 * (40 / 97) ≤ x1) (h2 : 2083 / 10000 * (40 / 97) ≤ x2)
    (h3 : 2083 / 10000 * (40 / 97) ≤ x3) (h4 : 2083 / 10000 * (40 / 97) ≤ x4)
    (h5 : 2083 / 10000 * (40 / 97) ≤ x5) (hs : x1 + x2 + x3 + x4 + x5 = 1) :
    0 < 1 - 307 / 500 *
        (max (1 - x1 / (1864285 / 10000000)) 0 + max (1 - x2 / (1864285 / 10000000)) 0 +
          max (1 - x3 / (1864285 / 10000000)) 0 + max (1 - x4 / (1864285 / 10000000)) 0 +
          max (1 - x5 / (1864285 / 10000000)) 0) ↔
      (x1 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x2 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x3 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x4 < 1 - (4 - 500 / 307) * (1864285 / 10000000) ∧
        x5 < 1 - (4 - 500 / 307) * (1864285 / 10000000)) := by
  have a1 := le_max_left (1 - x1 / (1864285 / 10000000)) 0
  have a2 := le_max_left (1 - x2 / (1864285 / 10000000)) 0
  have a3 := le_max_left (1 - x3 / (1864285 / 10000000)) 0
  have a4 := le_max_left (1 - x4 / (1864285 / 10000000)) 0
  have a5 := le_max_left (1 - x5 / (1864285 / 10000000)) 0
  have b1 := le_max_right (1 - x1 / (1864285 / 10000000)) 0
  have b2 := le_max_right (1 - x2 / (1864285 / 10000000)) 0
  have b3 := le_max_right (1 - x3 / (1864285 / 10000000)) 0
  have b4 := le_max_right (1 - x4 / (1864285 / 10000000)) 0
  have b5 := le_max_right (1 - x5 / (1864285 / 10000000)) 0
  constructor
  · intro hW
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> by_contra hc <;> push_neg at hc <;> linarith
  · rintro ⟨c1, c2, c3, c4, c5⟩
    rcases pos_cases x1 with ⟨e1, f1⟩ | ⟨e1, f1⟩ <;>
    rcases pos_cases x2 with ⟨e2, f2⟩ | ⟨e2, f2⟩ <;>
    rcases pos_cases x3 with ⟨e3, f3⟩ | ⟨e3, f3⟩ <;>
    rcases pos_cases x4 with ⟨e4, f4⟩ | ⟨e4, f4⟩ <;>
    rcases pos_cases x5 with ⟨e5, f5⟩ | ⟨e5, f5⟩ <;>
    linarith

/-- Seven or more factors cost more than 1, so the weight `W` is negative
(`lambda (7 - 1 / y) > 1.0045`). -/
theorem seven_factors_negative {ι : Type*} (s : Finset ι) (x : ι → ℝ)
    (hcard : 7 ≤ s.card) (hs : ∑ i ∈ s, x i = 1) :
    1 - 307 / 500 * ∑ i ∈ s, max (1 - x i / (1864285 / 10000000)) 0 < 0 := by
  have hle : ∑ i ∈ s, (1 - x i / (1864285 / 10000000)) ≤
      ∑ i ∈ s, max (1 - x i / (1864285 / 10000000)) 0 :=
    Finset.sum_le_sum (fun i _ => le_max_left _ _)
  have heq : ∑ i ∈ s, (1 - x i / (1864285 / 10000000)) =
      (s.card : ℝ) - (∑ i ∈ s, x i) / (1864285 / 10000000) := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div]
    simp
  have hc : (7 : ℝ) ≤ s.card := by exact_mod_cast hcard
  rw [hs] at heq
  linarith

/-- Photon R9 004: positive weight forces any `j` factors to have combined size
above `y (j - 1/lambda)`, for any `y, lambda > 0`. -/
theorem subset_floor {ι : Type*} (s J : Finset ι) (hJ : J ⊆ s) (x : ι → ℝ) (y lam : ℝ)
    (hy : 0 < y) (hlam : 0 < lam)
    (hW : 0 < 1 - lam * ∑ i ∈ s, max (1 - x i / y) 0) :
    y * ((J.card : ℝ) - 1 / lam) < ∑ i ∈ J, x i := by
  have h1 : ∑ i ∈ J, (1 - x i / y) ≤ ∑ i ∈ J, max (1 - x i / y) 0 :=
    Finset.sum_le_sum (fun i _ => le_max_left _ _)
  have h2 : ∑ i ∈ J, max (1 - x i / y) 0 ≤ ∑ i ∈ s, max (1 - x i / y) 0 :=
    Finset.sum_le_sum_of_subset_of_nonneg hJ (fun i _ _ => le_max_right _ _)
  have h3 : ∑ i ∈ J, (1 - x i / y) = (J.card : ℝ) - (∑ i ∈ J, x i) / y := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div]
    simp
  have h4 : lam * ∑ i ∈ s, max (1 - x i / y) 0 < 1 := by linarith
  have h5 : ∑ i ∈ s, max (1 - x i / y) 0 < 1 / lam := by
    rw [lt_div_iff₀ hlam]
    linarith
  have h6 : (J.card : ℝ) - 1 / lam < (∑ i ∈ J, x i) / y := by linarith
  rw [lt_div_iff₀ hy] at h6
  linarith

/-- Photon R9 003 constants (`y = 2.23`, `lambda = .618`, `z = 1.0365`, total 12). -/
theorem photon_003_seven : (100043 : ℝ) / 100000 < 618 / 1000 * (7 - 12 / (223 / 100)) := by
  norm_num

theorem photon_003_three :
    3 * (618 / 1000 : ℝ) * (1 - (10365 / 10000) / (223 / 100)) < 993 / 1000 := by
  norm_num

/-- Photon R9 004 constants (`y = 1.90`, `lambda = 1.462`, `z = .625`, total 12). -/
theorem photon_004_seven : (100031 : ℝ) / 100000 < 1462 / 1000 * (7 - 12 / (19 / 10)) := by
  norm_num

theorem photon_004_gain : (7 : ℝ) / 10 < 1462 / 1000 * (1 - (99 / 100) / (19 / 10)) := by
  norm_num

theorem photon_004_pair : (25004 : ℝ) / 10000 < 19 / 10 * (2 - 1 / (1462 / 1000)) := by
  norm_num

theorem photon_004_triple : (44004 : ℝ) / 10000 < 19 / 10 * (3 - 1 / (1462 / 1000)) := by
  norm_num

theorem photon_004_largest : (12 : ℝ) - 19 / 10 * (4 - 1 / (1462 / 1000)) < 57 / 10 := by
  norm_num

/-- A divisor `a > 1` of a number coprime to 6 is at least 5. -/
theorem coprime_six_ge_five (a : ℕ) (h1 : 1 < a) (h : Nat.Coprime a 6) : 5 ≤ a := by
  by_contra hlt
  push_neg at hlt
  interval_cases a <;> exact absurd h (by decide)

/-- Elementary core: `a, b >= 5` gives `5 (a + b) <= a b + 25`, from `(a - 5)(b - 5) >= 0`. -/
theorem composition_exponent (a b : ℕ) (ha : 5 ≤ a) (hb : 5 ≤ b) :
    5 * (a + b) ≤ a * b + 25 := by
  obtain ⟨a', rfl⟩ := Nat.exists_eq_add_of_le ha
  obtain ⟨b', rfl⟩ := Nat.exists_eq_add_of_le hb
  nlinarith [Nat.zero_le (a' * b')]

/-- Photon R8 031: if `n = a b` with `a, b > 1` and `n` coprime to 6, the number of inner/outer
pairs `3^(a + b + 2)` satisfies `5 (a + b + 2) <= n + 35`, i.e. exponent `<= n/5 + 7`. -/
theorem composition_split (n a b : ℕ) (hn : n = a * b) (ha : 1 < a) (hb : 1 < b)
    (hcop : Nat.Coprime n 6) : 5 * (a + b + 2) ≤ n + 35 := by
  have hda : a ∣ n := ⟨b, hn⟩
  have hdb : b ∣ n := ⟨a, by rw [hn, mul_comm]⟩
  have ha5 := coprime_six_ge_five a ha (Nat.Coprime.coprime_dvd_left hda hcop)
  have hb5 := coprime_six_ge_five b hb (Nat.Coprime.coprime_dvd_left hdb hcop)
  have := composition_exponent a b ha5 hb5
  subst hn
  linarith

/-- Sheaf R8 034, case `a != 1`: a fixed point of `T -> a T + b` forces `c = 0`, so
`f(a T + b) = f(T) + c` with `c != 0` is impossible. -/
theorem shift_fixed_point {K : Type*} [Field K] (f : K[X]) (a b c : K) (ha : a ≠ 1)
    (h : f.comp (C a * X + C b) = f + C c) : c = 0 := by
  have h1a : (1 - a) ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  have ht : a * (b / (1 - a)) + b = b / (1 - a) := by
    field_simp
    ring
  have hev := congrArg (Polynomial.eval (b / (1 - a))) h
  simp only [eval_comp, eval_add, eval_mul, eval_C, eval_X] at hev
  rw [ht] at hev
  have h0 : Polynomial.eval (b / (1 - a)) f + c = Polynomial.eval (b / (1 - a)) f + 0 := by
    rw [add_zero]
    exact hev.symm
  exact add_left_cancel h0

/-- Sheaf R9 006 section 2: if `lambda (7 - 12 / y) >= 1` then every `j`-factor threshold of
Photon 004 is linear in `y`: `y (j - 1 / lambda) >= 12 - (7 - j) y`. -/
theorem threshold_linear (y lam j : ℝ) (hy : 0 < y) (hlam : 0 < lam)
    (h : 1 ≤ lam * (7 - 12 / y)) : 12 - (7 - j) * y ≤ y * (j - 1 / lam) := by
  have h1 : 1 / lam ≤ 7 - 12 / y := by
    rw [div_le_iff₀ hlam, mul_comm]
    exact h
  have h2 : y * (1 / lam) ≤ y * (7 - 12 / y) := mul_le_mul_of_nonneg_left h1 hy.le
  have h3 : y * (12 / y) = 12 := by field_simp
  have h4 : y * (j - 1 / lam) = y * j - y * (1 / lam) := by ring
  have h5 : y * (7 - 12 / y) = 7 * y - y * (12 / y) := by ring
  nlinarith

/-- Sheaf R9 006 section 4, case `a = 1`: if `f` has degree `m + 2`, `m + 2` is nonzero in `K`
and `b != 0`, then `f(T + b) = f(T) + c` is impossible, since coefficient `m + 1` of the
difference is `(m + 2) * lc(f) * b`. -/
theorem shift_one_impossible {K : Type*} [Field K] (f : K[X]) (m : ℕ)
    (hn : f.natDegree = m + 2) (hK : ((m + 2 : ℕ) : K) ≠ 0) (b c : K) (hb : b ≠ 0) :
    f.comp (X + C b) ≠ f + C c := by
  intro h
  have hf : f ≠ 0 := by
    intro h0
    rw [h0, natDegree_zero] at hn
    omega
  have hlc : f.coeff (m + 2) ≠ 0 := by
    have h1 := leadingCoeff_ne_zero.mpr hf
    rw [← coeff_natDegree, hn] at h1
    exact h1
  have hdeg : (hasseDeriv (m + 1) f).natDegree < 2 := by
    have := natDegree_hasseDeriv_le f (m + 1)
    rw [hn] at this
    omega
  have c0 : (hasseDeriv (m + 1) f).coeff 0 = f.coeff (m + 1) := by
    rw [hasseDeriv_coeff]
    simp
  have c1 : (hasseDeriv (m + 1) f).coeff 1 = ((m + 2 : ℕ) : K) * f.coeff (m + 2) := by
    have hk : 1 + (m + 1) = m + 2 := by omega
    have hc : (m + 2).choose (m + 1) = m + 2 := Nat.choose_succ_self_right (m + 1)
    rw [hasseDeriv_coeff, hk, hc]
  have hev : (hasseDeriv (m + 1) f).eval b =
      f.coeff (m + 1) + ((m + 2 : ℕ) : K) * f.coeff (m + 2) * b := by
    rw [eval_eq_sum_range' hdeg, Finset.sum_range_succ, Finset.sum_range_succ,
      Finset.sum_range_zero, c0, c1]
    ring
  have hcoef := congrArg (fun p => p.coeff (m + 1)) h
  rw [← taylor_apply, taylor_coeff, hev, coeff_add, coeff_C] at hcoef
  have hif : (if m + 1 = 0 then c else 0) = 0 := if_neg (Nat.succ_ne_zero m)
  rw [hif] at hcoef
  have hz : ((m + 2 : ℕ) : K) * f.coeff (m + 2) * b = 0 := by
    have h0 : f.coeff (m + 1) + ((m + 2 : ℕ) : K) * f.coeff (m + 2) * b =
        f.coeff (m + 1) + 0 := hcoef
    exact add_left_cancel h0
  exact mul_ne_zero (mul_ne_zero hK hlc) hb hz

/-- Over `F_3`, `3` not dividing the degree `m + 2` suffices. -/
theorem shift_one_impossible_zmod3 (f : (ZMod 3)[X]) (m : ℕ) (hn : f.natDegree = m + 2)
    (h3 : ¬ 3 ∣ m + 2) (b c : ZMod 3) (hb : b ≠ 0) :
    f.comp (X + C b) ≠ f + C c := by
  refine shift_one_impossible f m hn ?_ b c hb
  intro h
  exact h3 ((CharP.cast_eq_zero_iff (ZMod 3) 3 (m + 2)).mp h)

/-- Afterglow R9 007 and Photon R9 009 constants at `y = 1.90`: `lambda = 1.4627` and `1.463`. -/
theorem afterglow_007_seven :
    (100079 : ℝ) / 100000 < 14627 / 10000 * (7 - 12 / (19 / 10)) := by norm_num

theorem afterglow_007_pair :
    (250103 : ℝ) / 100000 < 19 / 10 * (2 - 1 / (14627 / 10000)) := by norm_num

theorem afterglow_007_gain : (7 : ℝ) / 10 < 14627 / 10000 * (1 - (99 / 100) / (19 / 10)) := by
  norm_num

theorem photon_009_pair : (250129 : ℝ) / 100000 < 19 / 10 * (2 - 1 / (1463 / 1000)) := by
  norm_num

theorem photon_009_seven : (1 : ℝ) < 1463 / 1000 * (7 - 12 / (19 / 10)) := by norm_num

theorem photon_009_gain : (7 : ℝ) / 10 < 1463 / 1000 * (1 - (99 / 100) / (19 / 10)) := by
  norm_num

/-- Photon R9 009: `z = 1.0367` at `y = 2.23`, `lambda = .618`. -/
theorem photon_009_three :
    3 * (618 / 1000 : ℝ) * (1 - (10367 / 10000) / (223 / 100)) < 993 / 1000 := by
  norm_num

/-- Afterglow R9 007: the marked single-prime cost density splits as `1/x + 1/(L - x)`. -/
theorem cost_partial_fractions (L x : ℝ) (hx : x ≠ 0) (hLx : L - x ≠ 0) :
    L / (x * (L - x)) = 1 / x + 1 / (L - x) := by
  field_simp
  ring

/-- Afterglow R9 007: for `B >= L` and `x <= B / 2`, `(B - x)(L - (B - x)) <= x (L - x)`. -/
theorem pair_symmetry (L B x : ℝ) (hLB : L ≤ B) (hx : 2 * x ≤ B) :
    (B - x) * (L - (B - x)) ≤ x * (L - x) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hLB) (sub_nonneg.mpr hx)]

/-- Afterglow R9 007: `c(x) <= c(B - x)` for `c(x) = L / (x (L - x))`, on `B - L < x <= B / 2`. -/
theorem pair_cost_comparison (L B x : ℝ) (hL : 0 < L) (hLB : L ≤ B) (hx : 2 * x ≤ B)
    (hx' : B - L < x) :
    L / (x * (L - x)) ≤ L / ((B - x) * (L - (B - x))) := by
  have hx0 : 0 < x := by linarith
  have hBx : 0 < B - x := by linarith
  have hLBx : 0 < L - (B - x) := by linarith
  exact div_le_div_of_nonneg_left hL.le (mul_pos hBx hLBx) (pair_symmetry L B x hLB hx)

/-- Afterglow R9 007: a total improvement `G >= log (B / (2 L - B))` gives
`B (1 + e^G) <= 2 L e^G`, i.e. `B <= L (1 + tanh (G / 2))`. -/
theorem pair_price_exp_form (L B G : ℝ) (hL : 0 < L) (hB0 : 0 < B) (hB : B < 2 * L)
    (h : Real.log (B / (2 * L - B)) ≤ G) : B * (1 + Real.exp G) ≤ 2 * L * Real.exp G := by
  have hd : 0 < 2 * L - B := by linarith
  have h1 : B / (2 * L - B) ≤ Real.exp G := (Real.log_le_iff_le_exp (div_pos hB0 hd)).mp h
  rw [div_le_iff₀ hd] at h1
  nlinarith [h1]

/-! ### Sheaf R9 008 section 3: the R8 021 / 030 bin certificate (exact rational) -/

/-- `I(v) = 2 sum_{p in {1,3,5,7,9,11}} sum_{k = p+1}^{p+12} v^k / (p k)`, with `p = 2 j + 1`
and `k = p + 1 + i`. -/
def binI (v : ℚ) : ℚ :=
  2 * ∑ j ∈ Finset.range 6, ∑ i ∈ Finset.range 12,
    v ^ (2 * j + 2 + i) / (((2 * j + 1 : ℕ) : ℚ) * ((2 * j + 2 + i : ℕ) : ℚ))

/-- `A(v) = 2 sum_{p in {1,3,5,7,9,11}} v^p / p + 2 v^13 / (13 (1 - v^2))`. -/
def binA (v : ℚ) : ℚ :=
  2 * ∑ j ∈ Finset.range 6, v ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℚ) +
    2 * v ^ 13 / (13 * (1 - v ^ 2))

/-- The bin summand on `[a, b]`, `a = 44/100 + 55 k / (100 N)`, `b = a + 55 / (100 N)`. -/
def binSummand (N k : ℕ) : ℚ :=
  let a : ℚ := 44 / 100 + 55 * k / (100 * N)
  let b : ℚ := a + 55 / (100 * N)
  let w : ℚ := max (44 / 100) (b / 2)
  let L' : ℚ := (79995 / 10000 - w) / 3
  let s : ℚ := (L' - a) / w
  let v : ℚ := (s - 3) / (s - 1)
  (b - a) * (L' - 5 / 2) / (b * w ^ 2) * ((1 + binI v) / s ^ 2 - binA v / (s * (s - 1)))

/-- The `N`-bin sum on `[0.44, 0.99]`. -/
def binSum (N : ℕ) : ℚ := ∑ k ∈ Finset.range N, binSummand N k

/-- Sheaf R9 008: the 11-bin sum exceeds `0.0006995`. -/
theorem binSum_11 : (6995 : ℚ) / 10000000 < binSum 11 := by
  decide +kernel

/-- Sheaf R9 008: the 55-bin sum exceeds `0.00085990`. -/
theorem binSum_55 : (8599 : ℚ) / 10000000 < binSum 55 := by
  decide +kernel

/-- Sheaf R9 008 and Photon R8 031: the 550-bin sum exceeds `0.0008984371`. -/
theorem binSum_550 : (8984371 : ℚ) / 10000000000 < binSum 550 := by
  decide +kernel

/-! ### Afterglow R9 014: the 200-bin certificate with `P`, `Q` bracketing `F_0` -/

/-- `sum_{1 <= p < k, p odd} 1 / p`. -/
def pairSum (k : ℕ) : ℚ := ∑ p ∈ Finset.range k, if p % 2 = 1 then (1 : ℚ) / p else 0

/-- `P(s) = (1 + 2 sum_{k=2}^{22} (v^k / k) pairSum k) / s`, `v = (s - 3) / (s - 1)`. -/
def hP (s : ℚ) : ℚ :=
  let v := (s - 3) / (s - 1)
  (1 + 2 * ∑ i ∈ Finset.range 21, v ^ (i + 2) / ((i + 2 : ℕ) : ℚ) * pairSum (i + 2)) / s

/-- `Q(s) = P(s) + 2 v^23 / (s (1 - v))`. -/
def hQ (s : ℚ) : ℚ :=
  let v := (s - 3) / (s - 1)
  hP s + 2 * v ^ 23 / (s * (1 - v))

/-- The bin value `h_j` on `[a, b] = [(j - 1) / 400, j / 400]`. -/
def binH (j : ℕ) : ℚ :=
  let a : ℚ := ((j : ℚ) - 1) / 400
  let b : ℚ := (j : ℚ) / 400
  max (hP (5 - 2 * a) - hQ (min 5 ((16 / b - 7) / 3))) 0 / (400 * b * (8 - 3 * b))

/-- Floor to `10^(-12)`. -/
def flr12 (x : ℚ) : ℚ := ((⌊x * 10 ^ 12⌋ : ℤ) : ℚ) / 10 ^ 12

/-- Floored sum over the 200 bins `j = 201, ..., 400`. -/
def sumA : ℚ := ∑ i ∈ Finset.range 200, flr12 (binH (201 + i))

/-- Weighted sum: bins with `b > .625` (`j > 250`) are multiplied by `1.465 (1 - b / 1.9)`
and floored again, the others are unchanged. -/
def sumB : ℚ := ∑ i ∈ Finset.range 200,
  if 250 < 201 + i then
    flr12 (flr12 (binH (201 + i)) *
      (1465 / 1000 * (1 - ((201 + i : ℕ) : ℚ) / 400 / (19 / 10))))
  else flr12 (binH (201 + i))

/-- Afterglow R9 014: the floored 200-bin lower sum exceeds `.00156662497`. -/
theorem sumA_lower : (156662497 : ℚ) / 100000000000 < sumA := by
  decide +kernel

/-- Afterglow R9 014: the weighted total exceeds `.00136489601`. -/
theorem sumB_lower : (136489601 : ℚ) / 100000000000 < sumB := by
  decide +kernel

/-- void-lattice-16 R9 013 constants: least factor `.575`, second-smallest `b = 1.9251`. -/
theorem vl_013_pair : (25 : ℚ) / 10 < 575 / 1000 + 19251 / 10000 := by norm_num

theorem vl_013_triple : (4425 : ℚ) / 1000 < 575 / 1000 + 2 * (19251 / 10000) := by norm_num

theorem vl_013_seven : (12 : ℚ) < 575 / 1000 + 6 * (19251 / 10000) := by norm_num

theorem vl_013_largest : (12 : ℚ) - (575 / 1000 + 3 * (19251 / 10000)) < 565 / 100 := by
  norm_num

/-- void-lattice-16 R9 013: `s H_4 (s) <= s delta^3 / (144 (1 + delta)) < .000943`
at `s = 100/23`, and the tail `.0001 L / (2 b (L - b)) < .000113`. -/
theorem vl_013_h4 :
    (100 / 23 : ℚ) * (8 / 23) ^ 3 / (144 * (1 + 8 / 23)) < 943 / 1000000 := by norm_num

theorem vl_013_tail :
    (1 / 10000 : ℚ) * (5 / 2) / (2 * (19251 / 10000) * (5 / 2 - 19251 / 10000)) <
      113 / 1000000 := by norm_num

theorem vl_013_margin :
    (67 : ℚ) / 1000000 < 1 / 2 * (5 / 2) * (8984371 / 10000000000) - 943 / 1000000 -
      113 / 1000000 := by norm_num

/-! ### Photon R9 016: charge one third per prime below `b = 2.426`, `z = 5/16`, `s = 8` -/

/-- Seven factors are impossible: at least five factors are at least `b`, and `2z + 5b > 12`. -/
theorem photon_016_seven : (12 : ℚ) < 2 * (5 / 16) + 5 * (2426 / 1000) := by norm_num

/-- The rational floor of the log term: `2 (3626 - 2426) / (3626 + 2426) > .396`. -/
theorem photon_016_log : (396 : ℚ) / 1000 < 2 * (3626 - 2426) / (3626 + 2426) := by norm_num

/-- `49 * 74 = 3626`. -/
theorem photon_016_product : (49 : ℕ) * 74 = 3626 := by norm_num

/-- Simplex moments: `E P = 5 + 6 (16/20) + 4 (64/120) + 256/840 = 257/21`. -/
theorem photon_016_moment :
    (5 : ℚ) + 6 * (16 / 20) + 4 * (64 / 120) + 256 / 840 = 257 / 21 := by norm_num

/-- Chord bound for `1 / P` on `[5, 16]`: `1 / P <= (21 - P) / 80`. -/
theorem photon_016_chord (P : ℝ) (h5 : 5 ≤ P) (h16 : P ≤ 16) : 1 / P ≤ (21 - P) / 80 := by
  have hP : 0 < P := by linarith
  rw [div_le_div_iff₀ hP (by norm_num : (0 : ℝ) < 80)]
  nlinarith [mul_nonneg (sub_nonneg.2 h5) (sub_nonneg.2 h16)]

/-- `s H_4 <= (8 * 64 / 144) (21 - 257/21) / 80 < .390`. -/
theorem photon_016_h4 :
    (8 * 64 / 144 : ℚ) * (21 - 257 / 21) / 80 < 390 / 1000 := by norm_num

/-- `3 s H_6 <= 3 * 8 * 32 / (720 * 120 * 3) < .003`. -/
theorem photon_016_h6 : (3 * 8 * 32 : ℚ) / (720 * 120 * 3) < 3 / 1000 := by norm_num

/-- The margin: `.396 - .390 - .003 > 0`. -/
theorem photon_016_margin : (0 : ℚ) < 396 / 1000 - 390 / 1000 - 3 / 1000 := by norm_num

/-! ### The log step, Afterglow R9 019 and Sheaf R9 018 -/

/-- `log R >= 2 (R - 1) / (R + 1)` for `R > 1`, from the first term of the series for
`log (1 + 1/a)` at `a = 1 / (R - 1)`. -/
theorem log_lower (R : ℝ) (hR : 1 < R) : 2 * (R - 1) / (R + 1) ≤ Real.log R := by
  have hR1 : 0 < R - 1 := by linarith
  have ha : 0 < 1 / (R - 1) := by positivity
  have h := Real.hasSum_log_one_add_inv ha
  have h0 := le_hasSum h 0 (fun i _ => by positivity)
  have e1 : (1 : ℝ) + (1 / (R - 1))⁻¹ = R := by
    rw [one_div, inv_inv]
    ring
  have e2 : (1 : ℝ) / (2 * (1 / (R - 1)) + 1) = (R - 1) / (R + 1) := by
    have hR2 : (R + 1) ≠ 0 := by linarith
    have hR3 : (R - 1) ≠ 0 := hR1.ne'
    field_simp
    ring
  rw [e1] at h0
  simp only [Nat.cast_zero, mul_zero, zero_add, pow_one, one_div] at h0
  have e3 : 2 * (R - 1) / (R + 1) = 2 * (2 * (R - 1)⁻¹ + 1)⁻¹ := by
    have := e2
    simp only [one_div] at this
    rw [this]
    ring
  rw [e3]
  rw [inv_one, mul_one] at h0
  exact h0

/-- Photon R9 016: `.396 < log (3626 / 2426)`. -/
theorem photon_016_log_real : (396 : ℝ) / 1000 < Real.log (3626 / 2426) := by
  have h := log_lower (3626 / 2426) (by norm_num)
  have h2 : (396 : ℝ) / 1000 < 2 * (3626 / 2426 - 1) / (3626 / 2426 + 1) := by norm_num
  linarith

/-- The Photon R9 016 secant bound for `s H_4 (s)`, `u = s - 4`, `A = 1 + u`,
`C = (1 + u/4)^4`, `M = A + 3u^2/10 + u^3/30 + u^4/840`. -/
def secantH4 (s : ℚ) : ℚ :=
  let u := s - 4
  let A := 1 + u
  let C := (1 + u / 4) ^ 4
  let M := A + 3 * u ^ 2 / 10 + u ^ 3 / 30 + u ^ 4 / 840
  s * u ^ 3 * (A + C - M) / (144 * A * C)

/-- Afterglow R9 019: `z = .44`, `b = 2.0204`, `s = 125/22`, `s H_4 <= .05252`. -/
theorem afterglow_019_h4 : secantH4 (125 / 22) < 5252 / 100000 := by
  unfold secantH4
  norm_num

/-- Afterglow R9 019: `.05274 < (R - 1) / (R + 1)` for `R = (L - z)(L - b) / (z b)`. -/
theorem afterglow_019_R :
    (5274 : ℚ) / 100000 <
      (((5 / 2 - 44 / 100) * (5 / 2 - 20204 / 10000) / ((44 / 100) * (20204 / 10000))) - 1) /
        (((5 / 2 - 44 / 100) * (5 / 2 - 20204 / 10000) / ((44 / 100) * (20204 / 10000))) + 1) := by
  norm_num

theorem afterglow_019_seven : (12 : ℚ) < 44 / 100 + 6 * (20204 / 10000) := by norm_num

theorem afterglow_019_largest : (12 : ℚ) - (44 / 100 + 3 * (20204 / 10000)) < 55 / 10 := by
  norm_num

/-- Sheaf R9 018: `s = 125/28` secant bound, `s H_4 < .002026`. -/
theorem sheaf_018_h4 : secantH4 (125 / 28) < 2026 / 1000000 := by
  unfold secantH4
  norm_num

/-- Sheaf R9 018: the tail on `[1.940, 1.94004]` is below `.00004603`. -/
theorem sheaf_018_tail :
    (1 / 2 : ℚ) * (4 / 100000) * (5 / 2) / ((194004 / 100000) * (5 / 2 - 194004 / 100000)) <
      4603 / 100000000 := by
  norm_num

/-- Weighted 200-bin sum: weight `1` on bins with `b <= .56` (`j <= 224`), `1/2` above. -/
def sumC : ℚ := ∑ i ∈ Finset.range 200,
  (if 201 + i ≤ 224 then (1 : ℚ) else 1 / 2) * flr12 (binH (201 + i))

/-- Sheaf R9 018: `2.5 * wg > .00210043`. -/
theorem sheaf_018_gain : (210043 : ℚ) / 100000000 < 5 / 2 * sumC := by
  decide +kernel

theorem sheaf_018_margin :
    (0 : ℚ) < 210043 / 100000000 - 2026 / 1000000 - 4603 / 100000000 := by norm_num

theorem sheaf_018_structure :
    (12 : ℚ) < 56 / 100 + 6 * (194004 / 100000) ∧
      (12 : ℚ) - (56 / 100 + 3 * (194004 / 100000)) < 562 / 100 := by
  constructor <;> norm_num

/-! ### void-lattice-16 R9 022: charge degree deficits, `L = 2.5`, `z = .5`, `b = 2.45` -/

/-- `log 2 >= 2/3 + 2/81`, the first two terms of the series for `log (1 + 1/a)` at `a = 1`. -/
theorem log_two_lower : (2 : ℝ) / 3 + 2 / 81 ≤ Real.log 2 := by
  have h := Real.hasSum_log_one_add_inv (a := (1 : ℝ)) one_pos
  have h2 := sum_le_hasSum (Finset.range 2) (fun i _ => by positivity) h
  norm_num [Finset.sum_range_succ] at h2
  linarith

/-- `log t <= (t - 1/t) / 2` for `t > 1` (the trapezoid bound), from the series
`log ((1 + x) / (1 - x)) = 2 sum x^(2k+1) / (2k+1)` at `x = (t - 1)/(t + 1)`. -/
theorem log_upper (t : ℝ) (ht : 1 < t) : Real.log t ≤ (t - 1 / t) / 2 := by
  have ht0 : 0 < t := by linarith
  have ht1 : 0 < t + 1 := by linarith
  set x : ℝ := (t - 1) / (t + 1) with hxdef
  have hx0 : 0 < x := div_pos (by linarith) ht1
  have hx1 : x < 1 := by
    rw [hxdef, div_lt_one ht1]
    linarith
  have habs : |x| < 1 := by
    rw [abs_of_pos hx0]
    exact hx1
  have h := Real.hasSum_log_sub_log_of_abs_lt_one habs
  have hx2 : x ^ 2 < 1 := by nlinarith
  have hg : HasSum (fun k : ℕ => 2 * x * (x ^ 2) ^ k) (2 * x * (1 - x ^ 2)⁻¹) :=
    (hasSum_geometric_of_lt_one (by positivity) hx2).mul_left (2 * x)
  have hle : ∀ k : ℕ, 2 * (1 / (2 * (k : ℝ) + 1)) * x ^ (2 * k + 1) ≤ 2 * x * (x ^ 2) ^ k := by
    intro k
    have hk : (1 : ℝ) ≤ 2 * (k : ℝ) + 1 := by
      have : (0 : ℝ) ≤ k := Nat.cast_nonneg k
      linarith
    have hpow : x ^ (2 * k + 1) = x * (x ^ 2) ^ k := by
      rw [pow_succ, pow_mul]
      ring
    rw [hpow]
    have hp : 0 ≤ x * (x ^ 2) ^ k := by positivity
    have hinv : 1 / (2 * (k : ℝ) + 1) ≤ 1 := by
      rw [div_le_one (by linarith)]
      exact hk
    nlinarith [mul_le_mul_of_nonneg_right hinv hp]
  have hcmp := hasSum_le hle h hg
  have e1 : Real.log (1 + x) - Real.log (1 - x) = Real.log t := by
    have h1x : 0 < 1 + x := by linarith
    have h2x : 0 < 1 - x := by linarith
    rw [← Real.log_div h1x.ne' h2x.ne']
    congr 1
    rw [hxdef]
    field_simp
    ring
  rw [e1] at hcmp
  have e2 : 2 * x * (1 - x ^ 2)⁻¹ = (t - 1 / t) / 2 := by
    rw [hxdef]
    have hne : (t + 1) ≠ 0 := ht1.ne'
    have hne2 : t ≠ 0 := ht0.ne'
    have h3 : (1 - ((t - 1) / (t + 1)) ^ 2) = 4 * t / (t + 1) ^ 2 := by
      field_simp
      ring
    rw [h3]
    field_simp
    ring
  rw [e2] at hcmp
  exact hcmp

/-- Margin of 022: `.85 log 2 - 2.45 log (49/40) - 4.55 (5/288) > .007`. -/
theorem vl_022_margin :
    (7 : ℝ) / 1000 < 85 / 100 * Real.log 2 - 245 / 100 * Real.log (49 / 40) -
      455 / 100 * (5 / 288) := by
  have h1 := log_two_lower
  have h2 := log_upper (49 / 40) (by norm_num)
  norm_num at h2 ⊢
  linarith

theorem vl_022_counts :
    (14 : ℚ) + 40 / 100 = 7 * (245 / 100) - 275 / 100 ∧
      (705 : ℚ) / 100 = 4 * (245 / 100) - 275 / 100 ∧
      (460 : ℚ) / 100 = 3 * (245 / 100) - 275 / 100 ∧
      (12 : ℚ) - 705 / 100 = 495 / 100 ∧ (4 * (245 / 100) - 5 / 2 : ℚ) = 730 / 100 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### Photon R9 026 and Sheaf R9 027: the exponent `(11/12) k - (13/2) d` -/

/-- At `k = 7 d` the exponent is `-d/12`, and it vanishes exactly at `k = (78/11) d`. -/
theorem photon_026_exponent :
    (11 : ℚ) / 12 * 7 - 13 / 2 = -1 / 12 ∧ (11 : ℚ) / 12 * (78 / 11) = 13 / 2 := by
  constructor <;> norm_num

/-- For `d > 0`: `(11/12) k - (13/2) d < 0` iff `k < (78/11) d`. -/
theorem photon_026_threshold (k d : ℚ) : 11 / 12 * k - 13 / 2 * d < 0 ↔ k < 78 / 11 * d := by
  constructor <;> intro h <;> linarith

/-! ### Ledger constants for population 2 (`y = 1.90`, `lambda = 1.465`) -/

theorem pop2_seven : (1 : ℚ) < 1465 / 1000 * (7 - 12 / (19 / 10)) := by norm_num

theorem pop2_pair : (250307 : ℚ) / 100000 < 19 / 10 * (2 - 1 / (1465 / 1000)) := by norm_num

theorem pop2_triple : (4403 : ℚ) / 1000 < 19 / 10 * (3 - 1 / (1465 / 1000)) := by norm_num

theorem pop2_largest : (12 : ℚ) - 19 / 10 * (4 - 1 / (1465 / 1000)) < 5697 / 1000 := by
  norm_num

theorem pop2_gain : (7 : ℚ) / 10 < 1465 / 1000 * (1 - (99 / 100) / (19 / 10)) := by norm_num

/-- The linear threshold condition `lambda (7 - 12/y) >= 1` holds at `y = 1.90`, `lambda = 1.465`,
so `threshold_linear` applies. -/
theorem pop2_threshold_hyp : (1 : ℚ) ≤ 1465 / 1000 * (7 - 12 / (19 / 10)) := by norm_num

/-! ### void-lattice-16 R9 036, Photon R9 041: the truncation majorant -/

/-- `C(n, j) <= C(n, h) C(h, j)` for `j <= h <= n`. -/
theorem choose_le_choose_mul (n h j : ℕ) (hjh : j ≤ h) (hhn : h ≤ n) :
    n.choose j ≤ n.choose h * h.choose j := by
  have hmul : n.choose h * h.choose j = n.choose j * (n - j).choose (h - j) :=
    Nat.choose_mul hjh
  have hpos : 0 < (n - j).choose (h - j) := Nat.choose_pos (by omega)
  rw [hmul]
  exact Nat.le_mul_of_pos_right _ hpos

/-- `sum_{j <= h} 2^j C(n, j) <= 3^h C(n, h)` for `h <= n`. With the extra `1` this is
the majorant `(1 + 3^h) C(n, h)` of void-lattice-16 036. -/
theorem sum_two_pow_choose_le (n h : ℕ) (hhn : h ≤ n) :
    ∑ j ∈ Finset.range (h + 1), 2 ^ j * n.choose j ≤ 3 ^ h * n.choose h := by
  have h3 : ∑ j ∈ Finset.range (h + 1), 2 ^ j * h.choose j = 3 ^ h := by
    have := add_pow 2 1 h
    simpa [one_pow, mul_one] using this.symm
  calc ∑ j ∈ Finset.range (h + 1), 2 ^ j * n.choose j
      ≤ ∑ j ∈ Finset.range (h + 1), 2 ^ j * (n.choose h * h.choose j) := by
        apply Finset.sum_le_sum
        intro j hj
        have hjh : j ≤ h := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
        exact Nat.mul_le_mul_left _ (choose_le_choose_mul n h j hjh hhn)
    _ = n.choose h * ∑ j ∈ Finset.range (h + 1), 2 ^ j * h.choose j := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro j _
        ring
    _ = 3 ^ h * n.choose h := by rw [h3, mul_comm]

end ConferenceNotes.Round09.Island1
