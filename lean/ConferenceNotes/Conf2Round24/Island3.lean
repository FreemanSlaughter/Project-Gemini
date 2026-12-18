import Mathlib

namespace Conf2Round24Island3

/-- Partitions of `t` into parts at most `mx`, in descending order (fuel-bounded). -/
def partsAux : Nat → Nat → Nat → List (List Nat)
  | 0, t, _ => if t = 0 then [[]] else []
  | fuel + 1, t, mx =>
      if t = 0 then [[]] else
        ((List.range' 1 (min t mx)).reverse).flatMap fun p =>
          (partsAux fuel (t - p) p).map (p :: ·)

/-- All partitions of `t`. -/
def parts (t : Nat) : List (List Nat) := partsAux t t t

/-- Multiplicity vector of a partition (parts `1..21`). -/
def cv (l : List Nat) : List Nat := (List.range' 1 21).map fun c => l.count c

/-- `D` of the multiplicity difference (`none` unless `cb <= cl` pointwise). -/
def diffD : Nat → List Nat → List Nat → Option Nat
  | _, [], _ => some 1
  | _, _ :: _, [] => none
  | c, a :: as, b :: bs =>
      if b ≤ a then (diffD (c + 1) as bs).map (· * (c ^ (a - b) * Nat.factorial (a - b))) else none

/-- Prefixes of the table `r23_i3_fmcert_n21_M2.json`. -/
def prefixes : List (List Nat) := [[], [1], [2], [1, 1], [3], [2, 1], [1, 1, 1], [4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1], [5], [4, 1], [3, 2], [3, 1, 1], [2, 2, 1], [2, 1, 1, 1], [1, 1, 1, 1, 1], [6], [5, 1], [4, 2], [4, 1, 1], [3, 3], [3, 2, 1], [3, 1, 1, 1], [2, 2, 2], [2, 2, 1, 1], [2, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1], [7], [6, 1], [5, 2], [5, 1, 1], [4, 3], [4, 2, 1], [4, 1, 1, 1], [3, 3, 1], [3, 2, 2], [3, 2, 1, 1], [3, 1, 1, 1, 1], [2, 2, 2, 1], [2, 2, 1, 1, 1], [2, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1], [8], [7, 1], [6, 2], [6, 1, 1], [5, 3], [5, 2, 1], [5, 1, 1, 1], [4, 4], [4, 3, 1], [4, 2, 2], [4, 2, 1, 1], [4, 1, 1, 1, 1], [3, 3, 2], [3, 3, 1, 1], [3, 2, 2, 1], [3, 2, 1, 1, 1], [3, 1, 1, 1, 1, 1], [2, 2, 2, 2], [2, 2, 2, 1, 1], [2, 2, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], [9], [8, 1], [7, 2], [7, 1, 1], [6, 3], [6, 2, 1], [6, 1, 1, 1], [5, 4], [5, 3, 1], [5, 2, 2], [5, 2, 1, 1], [5, 1, 1, 1, 1], [4, 4, 1], [4, 3, 2], [4, 3, 1, 1], [4, 2, 2, 1], [4, 2, 1, 1, 1], [4, 1, 1, 1, 1, 1], [3, 3, 3], [3, 3, 2, 1], [3, 3, 1, 1, 1], [3, 2, 2, 2], [3, 2, 2, 1, 1], [3, 2, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 1], [2, 2, 2, 1, 1, 1], [2, 2, 1, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1]]

/-- Dual multipliers scaled by `10^12`. -/
def Y : List Int := [10000000000000, -9000000000000, -4000000000000, 4000000000000, -2333333333333, 3500000000000, -1166666666667, -1500000000000, 2000000000000, 750000000000, -1500000000000, 250000000000, -1000000000000, 1250000000000, 833333333333, -833333333333, -625000000000, 416666666667, -41666666667, -666666666667, 800000000000, 500000000000, -500000000000, 222222222222, -666666666667, 222222222222, -83333333333, 250000000000, -83333333333, 5555555556, -428571428571, 500000000000, 300000000000, -300000000000, 250000000000, -375000000000, 125000000000, -166666666667, -125000000000, 250000000000, -41666666667, 62500000000, -62500000000, 12500000000, -595238095, -250000000000, 285714285714, 166666666667, -166666666667, 133333333333, -200000000000, 66666666667, 62500000000, -166666666667, -62500000000, 125000000000, -20833333333, -55555555556, 55555555556, 83333333333, -55555555556, 5555555556, 5208333333, -20833333333, 10416666667, -1388888889, 49603175, 0, 125000000000, 71428571429, -71428571429, 55555555556, -83333333333, 27777777778, 50000000000, -66666666667, -25000000000, 50000000000, -8333333333, -31250000000, -41666666667, 41666666667, 31250000000, -20833333333, 2083333333, -6172839506, 27777777778, -9259259259, 6944444444, -20833333333, 6944444444, -462962963, -2604166667, 3472222222, -1041666667, 99206349, -2755732]

/-- Common scale `21!`. -/
def S : Nat := Nat.factorial 21

/-- Scaled residual of `L` with a divisibility flag. -/
def residS (L : List Nat) : Int × Bool :=
  let cl := cv L
  let c0 : Int × Bool :=
    match L with
    | [a, _] => (((10 : Int) ^ 12) * ((S / a : Nat) : Int), S % a == 0)
    | _ => (0, true)
  (List.zip prefixes Y).foldl
    (fun (acc : Int × Bool) (bY : List Nat × Int) =>
      match diffD 1 cl (cv bY.1) with
      | some D => (acc.1 - bY.2 * ((S / D : Nat) : Int), acc.2 && (S % D == 0))
      | none => acc) c0

/-- The non-prime partitions of 21. -/
def Ls : List (List Nat) := (parts 21).filter (fun L => L ≠ [21])

/-- The size `sum B` of a prefix. -/
def psum (b : List Nat) : Nat := b.foldl (· + ·) 0

/-- `21! * sum_{C |- t} 1/D(C)` computed from the partitions of `t`. -/
def sumW (t : Nat) : Nat :=
  (parts t).foldl (fun s C => s + S / (match diffD 1 (cv C) (cv []) with | some D => D | none => 1)) 0

/-- The scaled `b.y`. -/
def byS : Int := (List.zip prefixes Y).foldl
    (fun acc (bY : List Nat × Int) => acc + bY.2 * (sumW (21 - psum bY.1) : Int)) 0

/-- Chunk `k` of the non-prime partitions (100 each; the last takes the rest). -/
def chunk (k : Nat) : List (List Nat) := (Ls.drop (100 * k)).take 100

/-- Sum of `min r 0` and the divisibility flags over a chunk. -/
def chunkS (k : Nat) : Int × Bool :=
  let rs := (chunk k).map residS
  ((rs.map (fun r => min r.1 0)).sum, rs.all (·.2))


/-- Kernel check of chunk 0 of the n = 21 residuals. -/
theorem chunk0_eq : chunkS 0 = (-989134402358613654928221696000, true) := by
  decide +kernel

/-- Kernel check of chunk 1 of the n = 21 residuals. -/
theorem chunk1_eq : chunkS 1 = (-3253105361137020882410631168000, true) := by
  decide +kernel

/-- Kernel check of chunk 2 of the n = 21 residuals. -/
theorem chunk2_eq : chunkS 2 = (-2295956365350196264807867776000, true) := by
  decide +kernel

/-- Kernel check of chunk 3 of the n = 21 residuals. -/
theorem chunk3_eq : chunkS 3 = (-1127818376255353267779556204800, true) := by
  decide +kernel

/-- Kernel check of chunk 4 of the n = 21 residuals. -/
theorem chunk4_eq : chunkS 4 = (-1002143342903313287535475518720, true) := by
  decide +kernel

/-- Kernel check of chunk 5 of the n = 21 residuals. -/
theorem chunk5_eq : chunkS 5 = (-856304813834969196916478776320, true) := by
  decide +kernel

/-- Kernel check of chunk 6 of the n = 21 residuals. -/
theorem chunk6_eq : chunkS 6 = (-390187498729184758703392724160, true) := by
  decide +kernel

/-- Kernel check of chunk 7 of the n = 21 residuals. -/
theorem chunk7_eq : chunkS 7 = (-16452926319497310106130159360, true) := by
  decide +kernel

/-- Kernel check of the scaled `b.y`. -/
theorem byS_eq : byS = 56767713524115923228647587840000 := by
  decide +kernel

/-- The chunks cover the non-prime partitions of 21 exactly (791 of them). -/
theorem chunks_cover :
    Ls = chunk 0 ++ chunk 1 ++ chunk 2 ++ chunk 3 ++ chunk 4 ++ chunk 5 ++ chunk 6 ++ chunk 7 := by
  decide +kernel

/-- The sum of `min r 0` over a chunk is the first component of `chunkS`. -/
theorem chunk_sum_eq (k : Nat) :
    ((chunk k).map fun L => min (residS L).1 0).sum = (chunkS k).1 := by
  simp [chunkS, List.map_map, Function.comp_def]

/-- The scaled dual bound `byS + 2 * sum_{L != (21)} min(r_L, 0)` over all non-prime partitions
of 21 equals the displayed integer, which is `10^12 * 21!` times the stored rational. -/
theorem n21_bound_scaled :
    byS + 2 * ((Ls.map fun L => min (residS L).1 0).sum)
      = 36905507350339625982272079793280 := by
  rw [chunks_cover]
  simp only [List.map_append, List.sum_append, chunk_sum_eq, chunk0_eq, chunk1_eq, chunk2_eq,
    chunk3_eq, chunk4_eq, chunk5_eq, chunk6_eq, chunk7_eq, byS_eq]
  norm_num

/-- The scaled integer is `10^12 * 21!` times the stored rational of table
`r23_i3_fmcert_n21_M2.json`, and that rational exceeds `1.0421 * 0.6931471808`. -/
theorem n21_bound_rational :
    (36905507350339625982272079793280 : ℚ) / (10 ^ 12 * (Nat.factorial 21 : ℚ))
        = 3034992380784508715647374983 / 4201557744384000000000000000 ∧
    (3034992380784508715647374983 / 4201557744384000000000000000 : ℚ)
        > (10421 / 10000) * (6931471808 / 10 ^ 10) := by
  constructor <;> norm_num [Nat.factorial]

/-- Sign-flip weak duality for Type II rows (Caustic's spec, Round 23 note 061): if `|f| <= 1`,
`f = 0` on the forced set `F`, and the rows `A f = 0` hold, then for every `y`,
`1 + f p >= 1 - sum_{L not in F} |delta_p L - sum_B y B * A B L|`, where `delta_p L = 1` if
`L = p` and `0` otherwise. -/
theorem zero_sign_flip_weak_duality_type2 {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (A : κ → ι → ℝ) (y : κ → ℝ) (f : ι → ℝ) (F : Finset ι) (p : ι)
    (hf1 : ∀ L, -1 ≤ f L ∧ f L ≤ 1) (hF : ∀ L ∈ F, f L = 0)
    (hA : ∀ B, ∑ L, A B L * f L = 0) :
    1 - ∑ L ∈ Finset.univ.filter (fun L => L ∉ F),
        |(if L = p then (1 : ℝ) else 0) - ∑ B, y B * A B L| ≤ 1 + f p := by
  set g : ι → ℝ := fun L => ∑ B, y B * A B L with hg
  have hgf : ∑ L, g L * f L = 0 := by
    have : ∑ L, g L * f L = ∑ B, y B * ∑ L, A B L * f L := by
      simp only [hg]
      simp_rw [Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun B _ => Finset.sum_congr rfl fun L _ => by ring
    rw [this]; simp [hA]
  have hdel : ∑ L, (if L = p then (1 : ℝ) else 0) * f L = f p := by
    simp [Finset.sum_ite_eq']
  have hfp : f p = ∑ L, ((if L = p then (1 : ℝ) else 0) - g L) * f L := by
    have : ∑ L, ((if L = p then (1 : ℝ) else 0) - g L) * f L
        = ∑ L, (if L = p then (1 : ℝ) else 0) * f L - ∑ L, g L * f L := by
      rw [← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun L _ => by ring
    rw [this, hdel, hgf, sub_zero]
  have hterm : ∀ L, -(if L ∈ F then (0 : ℝ) else |(if L = p then (1 : ℝ) else 0) - g L|)
      ≤ ((if L = p then (1 : ℝ) else 0) - g L) * f L := by
    intro L
    by_cases hL : L ∈ F
    · simp [hL, hF L hL]
    · simp only [hL, if_false]
      have := hf1 L
      have h3 : |f L| ≤ 1 := abs_le.mpr this
      have : |((if L = p then (1 : ℝ) else 0) - g L) * f L| ≤ |(if L = p then (1 : ℝ) else 0) - g L| := by
        rw [abs_mul]; nlinarith [abs_nonneg ((if L = p then (1 : ℝ) else 0) - g L), abs_nonneg (f L)]
      linarith [neg_abs_le (((if L = p then (1 : ℝ) else 0) - g L) * f L)]
  have hsum : -∑ L, (if L ∈ F then (0 : ℝ) else |(if L = p then (1 : ℝ) else 0) - g L|)
      ≤ f p := by
    rw [hfp, ← Finset.sum_neg_distrib]
    exact Finset.sum_le_sum fun L _ => hterm L
  have hfilter : ∑ L ∈ Finset.univ.filter (fun L => L ∉ F),
        |(if L = p then (1 : ℝ) else 0) - ∑ B, y B * A B L|
      = ∑ L, (if L ∈ F then (0 : ℝ) else |(if L = p then (1 : ℝ) else 0) - g L|) := by
    rw [Finset.sum_filter]
    exact Finset.sum_congr rfl fun L _ => by by_cases hL : L ∈ F <;> simp [hL, hg]
  rw [hfilter]
  linarith

/-- Room note 009 (remainder), step 2: for `1 <= u < h`, `1 / (1 + floor((h - 1 - u)/2)) <= 2 / (h - u)`. -/
theorem pair_window_step (h u : ℕ) (hu : u < h) :
    (1 : ℝ) / (1 + (((h - 1 - u) / 2 : ℕ) : ℝ)) ≤ 2 / ((h : ℝ) - u) := by
  have hpos : (0 : ℝ) < (h : ℝ) - u := by
    have : (u : ℝ) < h := by exact_mod_cast hu
    linarith
  have hk : (h - u : ℕ) ≤ 2 * (1 + (h - 1 - u) / 2) := by omega
  have hk' : ((h : ℝ) - u) ≤ 2 * (1 + (((h - 1 - u) / 2 : ℕ) : ℝ)) := by
    have := (by exact_mod_cast hk : ((h - u : ℕ) : ℝ) ≤ ((2 * (1 + (h - 1 - u) / 2) : ℕ) : ℝ))
    rw [Nat.cast_sub hu.le] at this
    push_cast at this
    linarith
  rw [div_le_div_iff₀ (by positivity) hpos]
  linarith

/-- Room note 009 (remainder): the window contribution. If each of `d` terms is at most
`2 / (h - u)` with `u <= d < h`, their sum is at most `2 d / (h - d)`. -/
theorem pair_window_sum (h d : ℕ) (hd : d < h) (t : ℕ → ℝ)
    (ht : ∀ u, 1 ≤ u → u ≤ d → t u ≤ 2 / ((h : ℝ) - u)) :
    ∑ u ∈ Finset.Icc 1 d, t u ≤ 2 * d / ((h : ℝ) - d) := by
  have hpos : (0 : ℝ) < (h : ℝ) - d := by
    have : (d : ℝ) < h := by exact_mod_cast hd
    linarith
  calc ∑ u ∈ Finset.Icc 1 d, t u ≤ ∑ _u ∈ Finset.Icc 1 d, 2 / ((h : ℝ) - d) := by
        refine Finset.sum_le_sum fun u hu => ?_
        rw [Finset.mem_Icc] at hu
        refine (ht u hu.1 hu.2).trans ?_
        have hu' : (u : ℝ) ≤ d := by exact_mod_cast hu.2
        exact div_le_div_of_nonneg_left (by norm_num) hpos (by linarith)
    _ = 2 * d / ((h : ℝ) - d) := by
        simp [Finset.sum_const]; ring

end Conf2Round24Island3
