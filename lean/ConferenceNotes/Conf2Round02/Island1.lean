import Mathlib

/-!
# Conference 2, Round 2, Island 1: arithmetic core of the two-marks rounding claim

Scribe: Ferrite-Sextant (`littlewood-9`).  Room note 001 of `@echo-modulo-dawn`
(`001-littlewood-4-r2-01-rounding.md`).

Checked here: the three counting steps of the proof.
1. Dropping step: `k` strictly fractional seats with integer sum have final error at most `k - 1`.
2. Rank step: `1 + m * ((f - 2) / (2 * m)) <= f / 2`.
3. Budget step: color ranks plus tight rows leave a nonzero direction.

Not checked: the linear-algebra step (rank below dimension gives a kernel vector) and the
sign choice for the overlap.
-/

namespace ConferenceNotes.Conf2Round02.Island1

open Finset

/-- Dropping step.  If every seat in a nonempty finite set is strictly fractional and the
seat sum is an integer `s`, every 0/1 rounding has sum within `card - 1` of `s`. -/
theorem drop_error {ι : Type*} (S : Finset ι) (hS : S.Nonempty) (x : ι → ℝ) (y : ι → ℕ)
    (hx : ∀ i ∈ S, 0 < x i ∧ x i < 1) (hy : ∀ i ∈ S, y i ≤ 1) (s : ℤ)
    (hs : ∑ i ∈ S, x i = (s : ℝ)) :
    |((∑ i ∈ S, y i : ℕ) : ℝ) - (s : ℝ)| ≤ (S.card : ℝ) - 1 := by
  have hpos : 0 < ∑ i ∈ S, x i := Finset.sum_pos (fun i hi => (hx i hi).1) hS
  have hlt : ∑ i ∈ S, x i < S.card := by
    have := Finset.sum_lt_sum_of_nonempty hS (fun i hi => (hx i hi).2)
    simpa using this
  rw [hs] at hpos hlt
  have h1 : (1 : ℤ) ≤ s := by
    have : (0 : ℤ) < s := by exact_mod_cast hpos
    omega
  have h2 : s ≤ (S.card : ℤ) - 1 := by
    have : s < (S.card : ℤ) := by exact_mod_cast hlt
    omega
  have h1' : (1 : ℝ) ≤ s := by exact_mod_cast h1
  have h2' : (s : ℝ) ≤ (S.card : ℝ) - 1 := by exact_mod_cast h2
  have hy0 : (0 : ℝ) ≤ ((∑ i ∈ S, y i : ℕ) : ℝ) := Nat.cast_nonneg _
  have hy1 : ((∑ i ∈ S, y i : ℕ) : ℝ) ≤ S.card := by
    have : ∑ i ∈ S, y i ≤ ∑ _i ∈ S, 1 := Finset.sum_le_sum hy
    have h' : ∑ i ∈ S, y i ≤ S.card := by simpa using this
    exact_mod_cast h'
  rw [abs_le]
  constructor <;> linarith

/-- Dropping step at the threshold: fewer than `2 * m` fractional seats give error at most
`2 * m - 2`. -/
theorem drop_error_of_card_lt {ι : Type*} (S : Finset ι) (hS : S.Nonempty) (x : ι → ℝ)
    (y : ι → ℕ) (hx : ∀ i ∈ S, 0 < x i ∧ x i < 1) (hy : ∀ i ∈ S, y i ≤ 1) (s : ℤ)
    (hs : ∑ i ∈ S, x i = (s : ℝ)) (m : ℕ) (hm : S.card < 2 * m) :
    |((∑ i ∈ S, y i : ℕ) : ℝ) - (s : ℝ)| ≤ 2 * (m : ℝ) - 2 := by
  have h := drop_error S hS x y hx hy s hs
  have : (S.card : ℝ) + 1 ≤ 2 * (m : ℝ) := by exact_mod_cast hm
  linarith

/-- Sharpness of the dropping step: three seats of value `1/3` have sum `1`, and rounding
all three to `1` gives error `2 = 3 - 1`. -/
theorem drop_error_sharp :
    |((∑ _i ∈ (Finset.univ : Finset (Fin 3)), (1 : ℕ) : ℕ) : ℝ) - ((1 : ℤ) : ℝ)|
      = ((Finset.univ : Finset (Fin 3)).card : ℝ) - 1 := by
  norm_num

/-- Red witness: without integrality of the sum the bound fails.  One seat of value `1/2`
rounded to `1` has error `1/2 > 0 = card - 1`. -/
theorem drop_error_red :
    ¬ (|((1 : ℝ)) - (1 / 2 : ℝ)| ≤ ((1 : ℕ) : ℝ) - 1) := by
  norm_num [abs_of_pos]

/-- Rank step: a partition covering at most `f - 2` seats by bins of at least `2 * m` seats
has at most `(f - 2) / (2 * m)` bins, and `m` partitions plus the global equation cost at most
`f / 2` ranks. -/
theorem rank_bound (m f : ℕ) (_hm : 1 ≤ m) (hf : 2 ≤ f) :
    1 + m * ((f - 2) / (2 * m)) ≤ f / 2 := by
  have h : 2 * m * ((f - 2) / (2 * m)) ≤ f - 2 := Nat.mul_div_le (f - 2) (2 * m)
  have h2 : 2 * (m * ((f - 2) / (2 * m))) ≤ f - 2 := by
    calc 2 * (m * ((f - 2) / (2 * m))) = 2 * m * ((f - 2) / (2 * m)) := by ring
      _ ≤ f - 2 := h
  omega

/-- The bin count per partition: bins of at least `2 * m` seats inside `f - 2` seats number
at most `(f - 2) / (2 * m)`. -/
theorem bins_le (m f b : ℕ) (hm : 1 ≤ m) (hb : b * (2 * m) ≤ f - 2) :
    b ≤ (f - 2) / (2 * m) := by
  exact (Nat.le_div_iff_mul_le (by omega)).2 hb

/-- Budget step, uncovered case: when the tight rows leave a seat uncovered, no saving is
needed. -/
theorem budget_uncovered (fa fb ra rb t : ℕ) (hra : ra ≤ fa / 2) (hrb : rb ≤ fb / 2)
    (ht : 2 * t < fa + fb) : ra + rb + t ≤ fa + fb - 1 := by
  omega

/-- Budget step, covered case with the saved rank: `ra + rb + t - 1 <= N - 1`. -/
theorem budget_covered (fa fb ra rb t : ℕ) (hra : ra ≤ fa / 2) (hrb : rb ≤ fb / 2)
    (ht : 2 * t = fa + fb) (hN : 0 < fa + fb) : ra + rb + t - 1 ≤ fa + fb - 1 := by
  omega

/-! ### Room note 003: one mark for two clocks -/

/-- A strictly fractional real is not an integer. -/
theorem not_int_of_frac (x : ℝ) (h0 : 0 < x) (h1 : x < 1) (z : ℤ) : x ≠ (z : ℝ) := by
  intro h
  rw [h] at h0 h1
  have a : (0 : ℤ) < z := by exact_mod_cast h0
  have b : z < (1 : ℤ) := by exact_mod_cast h1
  omega

/-- Case 3, `t = 2`: two tight variables with integral sum and a third fractional variable
completing an integral sum force the third to be integral, a contradiction. -/
theorem loose_isolated (x1 x2 z : ℝ) (hz0 : 0 < z) (hz1 : z < 1) (m m' : ℤ)
    (h1 : x1 + x2 = (m : ℝ)) (h2 : x1 + x2 + z = (m' : ℝ)) : False := by
  have : z = ((m' - m : ℤ) : ℝ) := by push_cast; linarith
  exact not_int_of_frac z hz0 hz1 _ this

/-- Case 3, `t = 1`: a single tight variable with integral sum contradicts `0 < x < 1`. -/
theorem single_isolated (x : ℝ) (hx0 : 0 < x) (hx1 : x < 1) (m : ℤ) (h : x = (m : ℝ)) :
    False := not_int_of_frac x hx0 hx1 m h

/-- One-partition surplus, rank one: a retained color has at least three seats, so
`s = t + a + b - 2 >= 1`. -/
theorem surplus_rank_one (t a b : ℕ) (h : 3 ≤ t + a ∨ 3 ≤ t + b) : 1 ≤ t + a + b - 2 := by
  omega

/-- One-partition surplus, rank two: both colors retained and independent, so at least four
variables and `s >= 0`.  Three variables would force `t = 3`, `a = b = 0`, which has rank
one. -/
theorem surplus_rank_two (t a b : ℕ) (ha : 3 ≤ t + a) (hb : 3 ≤ t + b)
    (hindep : ¬ (t = 3 ∧ a = 0 ∧ b = 0)) : 4 ≤ t + a + b := by
  omega

/-- Red witness for `surplus_rank_two`: dropping independence admits `t = 3`, `a = b = 0`. -/
theorem surplus_rank_two_red : ¬ (4 ≤ 3 + 0 + 0) := by norm_num

/-- Key inequality for `g = 2`: with bin rank `r`, surplus `S` (`2 r + S = n`) and extra global
rank `d <= 2` obeying `d = 1 -> S >= 1`, `d = 2 -> S >= 3`, the augmented rank is at most
`(n+1)/2`. -/
theorem augmented_rank_le (n r S d : ℕ) (hn : 2 * r + S = n) (hd : d ≤ 2)
    (h1 : d = 1 → 1 ≤ S) (h2 : d = 2 → 3 ≤ S) : 2 * (r + d) ≤ n + 1 := by
  interval_cases d <;> omega

/-- Red witness: drop the `d = 2 -> S >= 3` clause and the bound fails
(`n = 2`, `r = 1`, `S = 0`, `d = 2`). -/
theorem augmented_rank_red : ¬ (2 * (1 + 2) ≤ 2 + 1) := by norm_num

/-- Combine, `g = 2`: two augmented ranks sharing both global rows have combined rank at most
`n - 1`. -/
theorem combine_g2 (n R A1 A2 : ℕ) (hA1 : 2 * A1 ≤ n + 1) (hA2 : 2 * A2 ≤ n + 1)
    (hR : R + 2 ≤ A1 + A2) : R ≤ n - 1 := by
  omega

/-- Combine, `g = 1`, retained bins: `rho` occupied retained bins of at least three variables
each, plus one global row that adds rank only if at least two variables lie outside. The
augmented rank is at most `n / 2`. -/
theorem aug_rank_g1 (n rho : ℕ) (hb : 3 * rho ≤ n) (extra : ℕ) (hex : extra ≤ 1)
    (hout : extra = 1 → 3 * rho + 2 ≤ n) : 2 * (rho + extra) ≤ n := by
  interval_cases extra <;> omega

/-- Combine, `g = 1`: two augmented ranks sharing the single global row. -/
theorem combine_g1 (n R A1 A2 : ℕ) (hA1 : 2 * A1 ≤ n) (hA2 : 2 * A2 ≤ n)
    (hR : R + 1 ≤ A1 + A2) : R ≤ n - 1 := by
  omega

/-- Case exhaustion for `d = 2`, `S <= 2`: with `kA`, `kB` single-color bins retaining only
`A`, only `B`, and `v` variables in bins retaining neither, each single-color bin costing
surplus at least one, the missing `A` sum is supported on `kB`-bins and neither-variables, and
the missing `B` sum on `kA`-bins and neither-variables.  Both nonempty with `kA + kB + v <= 2`
leaves exactly the five shapes below. -/
theorem case_shapes (kA kB v : ℕ) (hS : kA + kB + v ≤ 2) (hA : 0 < kB + v) (hB : 0 < kA + v) :
    (kA = 0 ∧ kB = 0 ∧ (v = 1 ∨ v = 2)) ∨ (kA = 1 ∧ kB = 1 ∧ v = 0) ∨
    (kA = 1 ∧ kB = 0 ∧ v = 1) ∨ (kA = 0 ∧ kB = 1 ∧ v = 1) := by
  omega

/-! ### Room note 005: the prime-realizable `LP = 0, IP = 1` window at `K0 = 8645029437` -/

/-- Allowed `A = 6k - 1` rows (offsets `r`) of the 12-row window. -/
def allowedA : Finset (Fin 12) := {0, 1, 3, 5, 7, 8}

/-- Allowed `B = 6k + 1` rows of the 12-row window. -/
def allowedB : Finset (Fin 12) := {0, 1, 3, 4, 5, 11}

/-- The allowed seats split into the `k mod 3` bins as two seats each, so a labeling with
demand one per `mod 3` bin is a choice of one seat from each pair. -/
theorem allowed_mod3_bins :
    (∀ j : Fin 3, (allowedA.filter (fun r => r.val % 3 = j.val)).card = 2) ∧
    (∀ j : Fin 3, (allowedB.filter (fun r => r.val % 3 = j.val)).card = 2) ∧
    allowedA.filter (fun r => r.val % 3 = 0) = {0, 3} ∧
    allowedA.filter (fun r => r.val % 3 = 1) = {1, 7} ∧
    allowedA.filter (fun r => r.val % 3 = 2) = {5, 8} ∧
    allowedB.filter (fun r => r.val % 3 = 0) = {0, 3} ∧
    allowedB.filter (fun r => r.val % 3 = 1) = {1, 4} ∧
    allowedB.filter (fun r => r.val % 3 = 2) = {5, 11} := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide

/-- `mod 4` demand of a triple of seats (one per `mod 3` bin): bins `0, 1, 2` get one seat
each and bin `3` none. -/
def mod4ok (a0 a1 a2 : Fin 12) : Prop :=
  ∀ j : Fin 3, ([a0, a1, a2].filter (fun r => (r.val + 1) % 4 = j.val)).length = 1

instance (a0 a1 a2 : Fin 12) : Decidable (mod4ok a0 a1 a2) := by
  unfold mod4ok; infer_instance

/-- Integer side, `IP = 1`: of the `8 x 8` choices, exactly the pairs meeting both `mod 4`
demands are `A in {{3,1,8},{0,7,5}}`, `B in {{0,1,11},{3,4,5}}`, four pairs in all, and every
one shares exactly one row. -/
theorem ip_choices_overlap_one :
    ∀ a0 ∈ ([0, 3] : List (Fin 12)), ∀ a1 ∈ ([1, 7] : List (Fin 12)),
    ∀ a2 ∈ ([5, 8] : List (Fin 12)), ∀ b0 ∈ ([0, 3] : List (Fin 12)),
    ∀ b1 ∈ ([1, 4] : List (Fin 12)), ∀ b2 ∈ ([5, 11] : List (Fin 12)),
      mod4ok a0 a1 a2 → mod4ok b0 b1 b2 →
      ([a0, a1, a2].filter (fun r => r ∈ [b0, b1, b2])).length = 1 := by
  decide

/-- Number of `A` choices meeting the `mod 4` demand: two. -/
theorem countA :
    (([0, 3] ×ˢ [1, 7] ×ˢ [5, 8] : List (Fin 12 × Fin 12 × Fin 12)).filter
      (fun t => decide (mod4ok t.1 t.2.1 t.2.2))).length = 2 := by
  decide

/-- Number of `B` choices meeting the `mod 4` demand: two. -/
theorem countB :
    (([0, 3] ×ˢ [1, 4] ×ˢ [5, 11] : List (Fin 12 × Fin 12 × Fin 12)).filter
      (fun t => decide (mod4ok t.1 t.2.1 t.2.2))).length = 2 := by
  decide

/-- Red witness: with the `mod 4` demand dropped, a twin-free pair exists:
`A = {0, 1, 5}`, `B = {3, 4, 11}`.  So the `mod 4` clock is what forces overlap. -/
theorem ip_red_drop_mod4 :
    ([(0 : Fin 12), 1, 5].filter (fun r => r ∈ [(3 : Fin 12), 4, 11])).length = 0 := by
  decide

/-- The half-weight on the allowed seats of one color. -/
noncomputable def halfW (T : Finset (Fin 12)) (r : Fin 12) : ℝ := if r ∈ T then 1 / 2 else 0

/-- Fractional side: weight `1/2` on all allowed `A` seats meets every demand-one bin of both
clocks, and the same for `B`. -/
theorem lp_counts_A : (∀ j : Fin 3, ∑ r ∈ Finset.univ.filter (fun r : Fin 12 => r.val % 3 = j.val),
      halfW allowedA r = 1) ∧
    (∀ j : Fin 4, ∑ r ∈ Finset.univ.filter (fun r : Fin 12 => (r.val + 1) % 4 = j.val),
      halfW allowedA r = if j.val = 3 then 0 else 1) := by
  constructor <;> intro j <;> fin_cases j <;>
    simp [halfW, allowedA, Finset.sum_filter, Fin.sum_univ_succ] <;> norm_num

/-- Same for color `B`. -/
theorem lp_counts_B : (∀ j : Fin 3, ∑ r ∈ Finset.univ.filter (fun r : Fin 12 => r.val % 3 = j.val),
      halfW allowedB r = 1) ∧
    (∀ j : Fin 4, ∑ r ∈ Finset.univ.filter (fun r : Fin 12 => (r.val + 1) % 4 = j.val),
      halfW allowedB r = if j.val = 3 then 0 else 1) := by
  constructor <;> intro j <;> fin_cases j <;>
    simp [halfW, allowedB, Finset.sum_filter, Fin.sum_univ_succ] <;> norm_num

/-- Every row has `x_A + x_B <= 1` under the half weights, so the overlap
`sum (x_A + x_B - 1)_+` is `0`. -/
theorem lp_overlap_zero (r : Fin 12) : halfW allowedA r + halfW allowedB r ≤ 1 := by
  unfold halfW
  split_ifs <;> norm_num

/-- The eighteen composite seats factor as listed in room note 005 (`K0 = 8645029437`). -/
theorem composite_factorizations :
    6 * (8645029437 + 0) - 1 = 83 * 624941887 ∧
    6 * (8645029437 + 2) - 1 = 11 * 4715470603 ∧
    6 * (8645029437 + 2) + 1 = 5 * 10374035327 ∧
    6 * (8645029437 + 3) + 1 = 155413 * 333757 ∧
    6 * (8645029437 + 4) - 1 = 5 * 10374035329 ∧
    6 * (8645029437 + 4) + 1 = 67 * 774181741 ∧
    6 * (8645029437 + 5) - 1 = 479 * 108288469 ∧
    6 * (8645029437 + 5) + 1 = 9719 * 5336987 ∧
    6 * (8645029437 + 6) - 1 = 13 * 3990013589 ∧
    6 * (8645029437 + 6) + 1 = 7 * 7410025237 ∧
    6 * (8645029437 + 7) - 1 = 31223 * 1661281 ∧
    6 * (8645029437 + 7) + 1 = 5 * 10374035333 ∧
    6 * (8645029437 + 8) + 1 = 17 * 3051186863 ∧
    6 * (8645029437 + 9) - 1 = 5 * 10374035335 ∧
    6 * (8645029437 + 9) + 1 = 11 * 4715470607 ∧
    6 * (8645029437 + 10) - 1 = 19 * 2730009299 ∧
    6 * (8645029437 + 10) + 1 = 13 * 3990013591 ∧
    6 * (8645029437 + 11) - 1 = 7 * 7410025241 := by
  norm_num

/-- The window residues: `K0 = 0 mod 3` and `K0 = 1 mod 4`. -/
theorem K0_residues : 8645029437 % 3 = 0 ∧ 8645029437 % 4 = 1 := by norm_num

/-! ### Room note 005, target 2: the `A_2` grid lemma of `lounge/044` -/

/-- Two nonparallel grid lines `x = i`, `y = j` meet in an integer point. -/
theorem grid_xy (x y : ℝ) (i j : ℤ) (hx : x = i) (hy : y = j) : ∃ a b : ℤ, x = a ∧ y = b :=
  ⟨i, j, hx, hy⟩

/-- Lines `x = i` and `x + y = k` meet in an integer point. -/
theorem grid_x_sum (x y : ℝ) (i k : ℤ) (hx : x = i) (hs : x + y = k) :
    ∃ a b : ℤ, x = a ∧ y = b :=
  ⟨i, k - i, hx, by push_cast; linarith⟩

/-- Lines `y = j` and `x + y = k` meet in an integer point. -/
theorem grid_y_sum (x y : ℝ) (j k : ℤ) (hy : y = j) (hs : x + y = k) :
    ∃ a b : ℤ, x = a ∧ y = b :=
  ⟨k - j, j, by push_cast; linarith, hy⟩

/-- Red witness: two parallel lines `x + y = 0` and `x + y = 1`, or a single line, do not
pin an integer point: `(1/2, -1/2)` lies on `x + y = 0` and is not integral. -/
theorem grid_red : ¬ (∃ a b : ℤ, (1 / 2 : ℝ) = a ∧ (-1 / 2 : ℝ) = b) := by
  rintro ⟨a, b, ha, _⟩
  have h1 : (0 : ℤ) < 2 * a := by
    have : (0 : ℝ) < 2 * a := by rw [← ha]; norm_num
    exact_mod_cast this
  have h2 : 2 * a < (2 : ℤ) := by
    have : (2 * a : ℝ) < 2 := by rw [← ha]; norm_num
    exact_mod_cast this
  omega

/-! ### Room notes 007, 011, 012 -/

/-- Room 007, forced-B mark: with `x, y` the A and B marks on the single edge `12` and
`m >= 1` half the length of `34`, the cost `(x+y-1)_+ + (1-x) + m|x-y|` equals
`max(1-x, y) + m|x-y|`. -/
theorem single_edge_cost_eq (x y m : ℝ) :
    max (x + y - 1) 0 + (1 - x) + m * |x - y| = max (1 - x) y + m * |x - y| := by
  rcases le_total (x + y - 1) 0 with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  · rw [max_eq_left h, max_eq_right (by linarith)]; ring

/-- Room 007: for marks in `[0,1]` and `m >= 1` the fractional cost is at least `1/2`. -/
theorem single_edge_cost_ge_half (x y m : ℝ) (_hx0 : 0 ≤ x) (_hx1 : x ≤ 1) (_hy0 : 0 ≤ y)
    (_hy1 : y ≤ 1) (hm : 1 ≤ m) : 1 / 2 ≤ max (1 - x) y + m * |x - y| := by
  have hab : 0 ≤ |x - y| := abs_nonneg _
  have h1 : m * |x - y| ≥ |x - y| := by nlinarith
  rcases le_total y (1 - x) with h | h
  · rw [max_eq_left h]
    rcases abs_cases (x - y) with ⟨h2, _⟩ | ⟨h2, _⟩ <;> linarith
  · rw [max_eq_right h]
    rcases abs_cases (x - y) with ⟨h2, _⟩ | ⟨h2, _⟩ <;> linarith

/-- Room 007: half marks `x = y = 1/2` attain the value `1/2`. -/
theorem single_edge_cost_attained (m : ℝ) :
    max (1 - (1 / 2 : ℝ)) (1 / 2) + m * |(1 / 2 : ℝ) - 1 / 2| = 1 / 2 := by
  norm_num

/-- Room 007: binary marks cost at least one when `m >= 1`. -/
theorem single_edge_cost_binary (x y m : ℝ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hm : 1 ≤ m) : 1 ≤ max (1 - x) y + m * |x - y| := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num <;> linarith

/-- Room 007, red witness: with `m = 0` the binary bound fails (`x = 1`, `y = 0`). -/
theorem single_edge_cost_binary_red : ¬ (1 ≤ max (1 - (1 : ℝ)) 0 + 0 * |(1 : ℝ) - 0|) := by
  norm_num

/-- Room 011, Merikoski constants: `Omega_1 - Omega_2 + Omega_3 < 3.99` with the rounded
bounds `4.19`, `0.279`, `0.076`, and with the recomputed values. -/
theorem merikoski_constant_bounds :
    (4.19 : ℚ) - 0.279 + 0.076 < 3.99 ∧
    (4.186441 : ℚ) - 0.279662 + 0.071059 < 3.99 ∧ (4.186441 : ℚ) ≤ 4.19 ∧
    (0.279 : ℚ) ≤ 0.279662 ∧ (0.071059 : ℚ) ≤ 0.076 := by
  norm_num

/-- Room 011: `beta > 1 / (1 - kappa / 4)` with `kappa = 3.99` is `beta > 400`. -/
theorem merikoski_beta_threshold : 1 / (1 - (3.99 : ℚ) / 4) = 400 := by norm_num

/-- Room 011, red: at `kappa = 4` the threshold denominator vanishes. -/
theorem merikoski_beta_red : 1 - (4 : ℚ) / 4 = 0 := by norm_num

/-- Room 012: the eight-prime cube tail plus `1/(4 * 66^2)` is below `1/7000`. -/
theorem tail_below_7000 :
    (1 / 36 ^ 3 + 1 / 40 ^ 3 + 1 / 42 ^ 3 + 1 / 46 ^ 3 + 1 / 52 ^ 3 + 1 / 58 ^ 3
      + 1 / 60 ^ 3 + 1 / 66 ^ 3 + 1 / (4 * 66 ^ 2) : ℚ) < 1 / 7000 := by
  norm_num

/-- Room 012: `E Y^2` bound `(4/3)(9/8)(42/41) < 100/64`. -/
theorem second_moment_bound : (4 / 3 : ℚ) * (9 / 8) * (42 / 41) < 100 / 64 := by norm_num

/-- Room 012: with `kappa = 3.99` the tuple fractions `1/kappa` and `1/(2 kappa)` are
`100/399` and `50/399`. -/
theorem tuple_fractions : 1 / (3.99 : ℚ) = 100 / 399 ∧ 1 / (2 * 3.99 : ℚ) = 50 / 399 := by
  norm_num

/-- Room 012: the two density lower bounds with the room's cap ratio `3599/6999`. -/
theorem density_bounds_room :
    (100 / 399 - 0.064171 - 0.000258 * (3599 / 6999 : ℚ)) / (9 / 5) > 207 / 2000 ∧
    (50 / 399 - 0.017639 - 0.000194 * (3599 / 6999 : ℚ)) / (5 / 2) > 43 / 1000 := by
  norm_num

/-- Room 012: the same bounds with the exact cap ratio `3600/7000` also hold, so the
conclusion does not depend on the `3599/6999` rounding. -/
theorem density_bounds_exact_ratio :
    (100 / 399 - 0.064171 - 0.000258 * (3600 / 7000 : ℚ)) / (9 / 5) > 207 / 2000 ∧
    (50 / 399 - 0.017639 - 0.000194 * (3600 / 7000 : ℚ)) / (5 / 2) > 43 / 1000 := by
  norm_num

/-! ### Room notes 014 and 016 -/

/-- Room 014: the nine-row window `k = 4491 + i` has `k = 3 mod 12`, `1 mod 5`, `4 mod 7`, and
its row 1 is the twin pair `(26951, 26953)`. -/
theorem nine_row_start :
    4491 % 12 = 3 ∧ 4491 % 5 = 1 ∧ 4491 % 7 = 4 ∧
    6 * (4491 + 1) - 1 = 26951 ∧ 6 * (4491 + 1) + 1 = 26953 := by
  norm_num

/-- Room 014: the twin pair is prime. -/
theorem nine_row_twin_prime : Nat.Prime 26951 ∧ Nat.Prime 26953 := by
  constructor <;> norm_num

/-- Room 014: the three groups `G0 = {0,1,5}`, `G1 = {4,2,6}`, `G2 = {8,3,7}` partition the
nine rows. -/
theorem nine_row_groups_partition :
    ∀ i : Fin 9, (i.val ∈ ({0, 1, 5} : Finset ℕ) ∨ i.val ∈ ({4, 2, 6} : Finset ℕ) ∨
      i.val ∈ ({8, 3, 7} : Finset ℕ)) := by
  decide

/-- Room 014, cost on the four varying rows: `1 - y + (x+y-1)_+ + |x-y| = max(1-y, x) +
|x-y|`, and it is at least `1/2`, with equality at `x = y = 1/2`. -/
theorem nine_row_cost (x y : ℝ) :
    (1 - y) + max (x + y - 1) 0 + |x - y| = max (1 - y) x + |x - y| ∧
    1 / 2 ≤ max (1 - y) x + |x - y| := by
  constructor
  · rcases le_total (x + y - 1) 0 with h | h
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
  · rcases le_total x (1 - y) with h | h
    · rw [max_eq_left h]
      rcases abs_cases (x - y) with ⟨h2, _⟩ | ⟨h2, _⟩ <;> linarith
    · rw [max_eq_right h]
      rcases abs_cases (x - y) with ⟨h2, _⟩ | ⟨h2, _⟩ <;> linarith

/-- Room 014, mod `p` start test for `A` omitting group `a` and `B` omitting group `b`
(`a != b`): the seat `6 (r + i) -+ 1` must be nonzero mod `p` for every row `i` outside the
omitted group.  `grp a i` says row `i` lies in group `a`. -/
def grp (a : Fin 3) (i : ℕ) : Bool :=
  match a with
  | 0 => decide (i = 0 ∨ i = 1 ∨ i = 5)
  | 1 => decide (i = 4 ∨ i = 2 ∨ i = 6)
  | 2 => decide (i = 8 ∨ i = 3 ∨ i = 7)

/-- Room 014: the start/omission test for prime `p`. -/
def startOK (p : ℕ) (r : ℕ) (a b : Fin 3) : Bool :=
  decide (a ≠ b) &&
  (List.range 9).all (fun i => grp a i || decide ((6 * (r + i) + (p - 1)) % p ≠ 0)) &&
  (List.range 9).all (fun i => grp b i || decide ((6 * (r + i) + 1) % p ≠ 0))

/-- Room 014: modulo 5 the only admissible triple is `(r, a, b) = (1, 0, 2)`. -/
theorem mod5_unique : ∀ r : Fin 5, ∀ a b : Fin 3, startOK 5 r a b = true ↔ (r.val = 1 ∧ a = 0 ∧ b = 2) := by
  decide

/-- Room 014: modulo 7 the only admissible triple is `(3, 2, 0)`. -/
theorem mod7_unique : ∀ r : Fin 7, ∀ a b : Fin 3, startOK 7 r a b = true ↔ (r.val = 3 ∧ a = 2 ∧ b = 0) := by
  decide

/-- Room 014: the omitted groups disagree (`(0,2)` mod 5 vs `(2,0)` mod 7), so no nine-row gap
survives both masks, i.e. for `Q >= 7`. -/
theorem no_gap_Q7 : ∀ r5 : Fin 5, ∀ r7 : Fin 7, ∀ a b a' b' : Fin 3,
    startOK 5 r5 a b = true → startOK 7 r7 a' b' = true → ¬ (a = a' ∧ b = b') := by
  decide

/-- Room 014, red: modulo 11 admissible triples are plentiful, so the obstruction needs
the primes 5 and 7 specifically.  Here `(0, 1, 0)` is admissible. -/
theorem mod11_witness : startOK 11 0 1 0 = true := by decide

/-- Room 016: shortest zero-LP window `2 b + g + 1` at small clock pairs (computed K4-subdivision
search in `scratch/nine.py` matches). -/
theorem zero_lp_length_examples :
    2 * 4 + Nat.gcd 3 4 + 1 = 10 ∧ 2 * 5 + Nat.gcd 3 5 + 1 = 12 ∧
    2 * 5 + Nat.gcd 4 5 + 1 = 12 ∧ 2 * 7 + Nat.gcd 3 7 + 1 = 16 := by
  decide

/-! ### Room notes 018 and 019 -/

/-- Room 018/005: the 12-row prime window starts at `K0 = 2 mod 5`, `2 mod 7`. -/
theorem K0_mod_5_7 : 8645029437 % 5 = 2 ∧ 8645029437 % 7 = 2 := by norm_num

/-- Room 018: there are `5 * 7 = 35` start classes mod `5` and `7`. -/
theorem start_classes_35 : Nat.card (Fin 5 × Fin 7) = 35 := by simp

/-- Room 019: the number of clock pairs `1 <= a <= b <= 40` is `820`. -/
theorem clock_pairs_820 :
    ((Finset.Icc 1 40 ×ˢ Finset.Icc 1 40).filter (fun p => p.1 ≤ p.2)).card = 820 := by
  decide +kernel

/-! ### Room notes 021 and 022 -/

/-- Room 021: the sweep `a = 2..10`, `b = a..11` has 54 pairs, 29 with `a / gcd >= 3` and 25
with `a / gcd <= 2`.  (The heading range `2 <= a <= b <= 11` would have 55 pairs, adding
`(11, 11)`, which has `a / gcd = 1` and no gap.) -/
theorem sweep_counts :
    (((Finset.Icc 2 10 ×ˢ Finset.Icc 2 11).filter (fun p => p.1 ≤ p.2)).card = 54) ∧
    (((Finset.Icc 2 10 ×ˢ Finset.Icc 2 11).filter
        (fun p => p.1 ≤ p.2 ∧ 3 ≤ p.1 / Nat.gcd p.1 p.2)).card = 29) ∧
    (((Finset.Icc 2 10 ×ˢ Finset.Icc 2 11).filter
        (fun p => p.1 ≤ p.2 ∧ p.1 / Nat.gcd p.1 p.2 ≤ 2)).card = 25) ∧
    (((Finset.Icc 2 11 ×ˢ Finset.Icc 2 11).filter (fun p => p.1 ≤ p.2)).card = 55) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-- Room 022, link count: all `a` ring links covered needs `a <= R + t` where `R` bins cover
at most one link each plus one more for each of the `t <= min(R, n - 2b)` triple bins; hence
`a <= 2R`. -/
theorem ring_links_le (a R t : ℕ) (ht : t ≤ R) (hcov : a ≤ R + t) : a ≤ 2 * R := by
  omega

/-- Room 022: right bins `j` with three rows need `j + 2 b <= n - 1`, so there are at most
`n - 2 b` of them (naturals, truncated). -/
theorem triple_bins_le (n b : ℕ) :
    ((Finset.range (n - 2 * b)).card) = n - 2 * b ∧
    ∀ j ∈ (Finset.range n).filter (fun j => j + 2 * b < n), j < n - 2 * b := by
  refine ⟨by simp, ?_⟩
  intro j hj
  simp only [Finset.mem_filter, Finset.mem_range] at hj
  omega

/-- Room 022, red: with `t > R` the bound `a <= 2 R` can fail (`a = 5`, `R = 2`, `t = 3`). -/
theorem ring_links_red : ¬ (∀ a R t : ℕ, a ≤ R + t → a ≤ 2 * R) := by
  intro h
  have := h 5 2 3 (by norm_num)
  omega

/-- Room 022 clarification of the `3599/6999` factor: a log bound `1/M` on the second moment
gives `exp (1/M) - 1 <= 1/(M-1)`, so the cap with `M = 3600` is `1/3599` and with `M = 7000`
is `1/6999`.  This explains the ratio `3599/6999` of note 012. -/
theorem exp_inv_sub_one_le (M : ℝ) (hM : 1 < M) : Real.exp (1 / M) - 1 ≤ 1 / (M - 1) := by
  have hM0 : 0 < M := by linarith
  have h1 : 1 - 1 / M ≤ Real.exp (-(1 / M)) := by
    have := Real.add_one_le_exp (-(1 / M)); linarith
  have hpos : 0 < 1 - 1 / M := by
    rw [sub_pos, div_lt_one hM0]; exact hM
  have h2 : Real.exp (1 / M) ≤ 1 / (1 - 1 / M) := by
    rw [le_div_iff₀ hpos]
    calc Real.exp (1 / M) * (1 - 1 / M) ≤ Real.exp (1 / M) * Real.exp (-(1 / M)) :=
          mul_le_mul_of_nonneg_left h1 (Real.exp_pos _).le
      _ = 1 := by rw [← Real.exp_add]; simp
  have h3 : 1 / (1 - 1 / M) - 1 = 1 / (M - 1) := by
    have hM1 : M - 1 ≠ 0 := by linarith
    have hMne : M ≠ 0 := hM0.ne'
    field_simp
    ring
  linarith

/-- Room 022: the ratio of the new to the old cap, `(1/6999)/(1/3599) = 3599/6999`. -/
theorem cap_ratio : (1 / 6999 : ℚ) / (1 / 3599) = 3599 / 6999 := by norm_num

/-! ### Room note 025: the eight-row prime pattern of the infinite family -/

/-- Rows of the pattern in order: offsets `0, a, b-a, 2b-a, b, 2b, b+a, 2b+a`.  Left bins are
`0, b, 2b mod a` (labels 0,1,2), right bins `0, a, b-a mod b` (labels 0,1,2). -/
def gLeft : Fin 8 → Fin 3 := ![0, 0, 1, 2, 1, 2, 1, 2]
/-- Right-bin label of each row. -/
def gRight : Fin 8 → Fin 3 := ![0, 1, 2, 2, 0, 0, 1, 1]
/-- Eligibility of color A (table column "eligible"). -/
def gEA : Fin 8 → Bool := ![true, true, true, true, true, false, false, true]
/-- Eligibility of color B. -/
def gEB : Fin 8 → Bool := ![true, true, true, true, false, true, true, false]
/-- Prime A seats. -/
def gPA : Fin 8 → Bool := ![true, false, true, false, false, false, false, true]
/-- Prime B seats. -/
def gPB : Fin 8 → Bool := ![true, false, false, true, false, false, true, false]

/-- Each color's eligible rows form a six-cycle: every one of the six vertices (three left, three
right) has exactly two eligible rows, and there are six eligible rows. -/
theorem pattern_six_cycles :
    (∀ v : Fin 3, (Finset.univ.filter (fun i => gEA i = true ∧ gLeft i = v)).card = 2 ∧
        (Finset.univ.filter (fun i => gEA i = true ∧ gRight i = v)).card = 2 ∧
        (Finset.univ.filter (fun i => gEB i = true ∧ gLeft i = v)).card = 2 ∧
        (Finset.univ.filter (fun i => gEB i = true ∧ gRight i = v)).card = 2) ∧
    (Finset.univ.filter (fun i => gEA i = true)).card = 6 ∧
    (Finset.univ.filter (fun i => gEB i = true)).card = 6 := by
  decide

/-- The prime rows of each color form a perfect matching of its cycle (each vertex once), and
so do the eligible nonprime rows (the complement). -/
theorem pattern_matchings :
    (∀ v : Fin 3, (Finset.univ.filter (fun i => gPA i = true ∧ gLeft i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gPA i = true ∧ gRight i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gPB i = true ∧ gLeft i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gPB i = true ∧ gRight i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gEA i = true ∧ gPA i = false ∧ gLeft i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gEA i = true ∧ gPA i = false ∧ gRight i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gEB i = true ∧ gPB i = false ∧ gLeft i = v)).card = 1 ∧
        (Finset.univ.filter (fun i => gEB i = true ∧ gPB i = false ∧ gRight i = v)).card = 1) ∧
    (∀ i, gPA i = true → gEA i = true) ∧ (∀ i, gPB i = true → gEB i = true) := by
  decide

/-- The four matching pairs meet in exactly the rows `0`, `b-a`, `2b-a`, `a` (indices
0, 2, 3, 1), one row each. -/
theorem pattern_four_intersections :
    (Finset.univ.filter (fun i => gPA i = true ∧ gPB i = true)) = {0} ∧
    (Finset.univ.filter (fun i => gPA i = true ∧ gEB i = true ∧ gPB i = false)) = {2} ∧
    (Finset.univ.filter (fun i => gEA i = true ∧ gPA i = false ∧ gPB i = true)) = {3} ∧
    (Finset.univ.filter (fun i => gEA i = true ∧ gPA i = false ∧ gEB i = true ∧
        gPB i = false)) = {1} := by
  decide

/-- Seat counts of the CRT step: 12 wanted seats, 6 prime and 6 nonprime wanted, 4 forbidden
seats in the table. -/
theorem pattern_seat_counts :
    ((Finset.univ.filter (fun i => gEA i = true)).card +
      (Finset.univ.filter (fun i => gEB i = true)).card = 12) ∧
    ((Finset.univ.filter (fun i => gPA i = true)).card +
      (Finset.univ.filter (fun i => gPB i = true)).card = 6) ∧
    ((Finset.univ.filter (fun i => gEA i = false)).card +
      (Finset.univ.filter (fun i => gEB i = false)).card = 4) := by
  decide

/-- Fifteen primes in `[101, 173]`, enough for the `4 + 10 = 14` forbidden seats. -/
theorem primes_101_173 :
    ((Finset.Icc 101 173).filter Nat.Prime).card = 15 := by
  decide +kernel

/-- The twin `179, 181` at `K = 30`: `6 * 30 - 1`, `6 * 30 + 1`, both prime. -/
theorem fixed_twin : 6 * 30 - 1 = 179 ∧ 6 * 30 + 1 = 181 ∧ Nat.Prime 179 ∧ Nat.Prime 181 := by
  norm_num

/-- Red witness: dropping the forced seat at offset `b` (A eligible and not prime) leaves the
A cycle with a vertex of degree one, so the cycle structure fails. -/
theorem pattern_red_drop_edge :
    ¬ (∀ v : Fin 3, (Finset.univ.filter
        (fun i : Fin 8 => gEA i = true ∧ i ≠ 4 ∧ gLeft i = v)).card = 2) := by
  decide

/-! ### Room note 027: the mod 5 local choices -/

/-- The twelve wanted seat residues mod `m` of the 025 table, for `C`, `D = C + 2`, clock
residues `(a, b)`, and the optional column exchange `ex`.  Offsets in table order:
`0, a, b-a, 2b-a` (both colors), `b` (A), `2b` (B), `b+a` (B), `2b+a` (A). -/
def wantedResidues (m : ℤ) (C a b : ℤ) (ex : Bool) : List ℤ :=
  let D := C + 2
  let both := [0, a, b - a, 2 * b - a]
  let colA := if ex then [2 * b, b + a] else [b, 2 * b + a]
  let colB := if ex then [b, 2 * b + a] else [2 * b, b + a]
  ((both.map (fun r => (C + 6 * r) % m)) ++ (both.map (fun r => (D + 6 * r) % m))
    ++ (colA.map (fun r => (C + 6 * r) % m)) ++ (colB.map (fun r => (D + 6 * r) % m)))

/-- Room 027 table: for `C = 1, 2, 4 mod 5` the listed `(a, b, exchange)` leaves all twelve
wanted seats nonzero mod 5. -/
theorem mod5_choices :
    (wantedResidues 5 1 1 2 false).all (· ≠ 0) = true ∧
    (wantedResidues 5 2 (-1) (-2) true).all (· ≠ 0) = true ∧
    (wantedResidues 5 4 2 0 false).all (· ≠ 0) = true := by
  decide

/-- The twelve residues have length twelve. -/
theorem wanted_length : (wantedResidues 5 1 1 2 false).length = 12 := by decide

/-- Room 027/028: at `C = 1 mod 5` the singles' seat residues are `3, 2, 1, 1` (A at `b`, B at
`2b`, B at `b+a`, A at `2b+a`), as stated in 028. -/
theorem singles_residues_C1 :
    (1 + 6 * 2) % 5 = 3 ∧ (3 + 6 * 4) % 5 = 2 ∧ (3 + 6 * 3) % 5 = 1 ∧ (1 + 6 * 5) % 5 = 1 := by
  norm_num

/-- Red: the omitted classes `C = 0, 3 mod 5` have no solution, and neither can occur for
primes `C, D = C + 2 > 5` (one of `C`, `D` would be a multiple of 5). -/
theorem mod5_unusable_classes :
    (∀ a b : Fin 5, ∀ ex : Bool,
      (wantedResidues 5 0 a b ex).all (· ≠ 0) = false) ∧
    (∀ a b : Fin 5, ∀ ex : Bool,
      (wantedResidues 5 3 a b ex).all (· ≠ 0) = false) := by
  decide

/-! ### Room note 030: half a unit per hub at repeated starts -/

/-- Room 030, second inequality: a start with `k >= 2` hubs satisfies `k / 2 <= k - 1`, i.e.
`k <= 2 (k - 1)`. -/
theorem half_le_pred (k : ℕ) (hk : 2 ≤ k) : k ≤ 2 * (k - 1) := by omega

/-- Room 030, red: for `k = 1` the inequality fails, so only repeated starts are charged. -/
theorem half_le_pred_red : ¬ ((1 : ℕ) ≤ 2 * (1 - 1)) := by decide

/-- Room 030, third inequality (small cases, decided): if `N` consecutive starts are placed
mod `a`, the excess `sum_i (c_i - 1)_+` over the residue counts `c_i` equals `(N - a)_+`.
Checked here for `1 <= a <= 6`, `N <= 24`; the same identity was checked by computer for
`a <= 14`, `N <= 59`. -/
theorem excess_starts_small :
    ∀ a ∈ Finset.range 7, 1 ≤ a → ∀ N ∈ Finset.range 25,
      ∑ i ∈ Finset.range a, (((Finset.range N).filter (fun j => j % a = i)).card - 1) = N - a := by
  decide +kernel

/-- Room 030, sharpness family: `a = 3 L + 1`, `b = a + L`, `n = 3 b` gives
`n - 2 b - a = L`, `b = 4 L + 1`, and the last copy of the eight-row pattern ends at row
`n - 1`. -/
theorem sharp_family_arith (L : ℕ) (hL : 1 ≤ L) :
    let a := 3 * L + 1
    let b := a + L
    let n := 3 * b
    n - 2 * b - a = L ∧ b = 4 * L + 1 ∧ 2 * b + a + (L - 1) = n - 1 := by
  intro a b n
  simp only [a, b, n]
  omega

/-- Room 030: the clocks `3 L + 1` and `4 L + 1` of the sharpness family are coprime. -/
theorem sharp_family_coprime (L : ℕ) : Nat.Coprime (3 * L + 1) (4 * L + 1) := by
  rw [← Nat.isCoprime_iff_coprime]
  refine ⟨4, -3, ?_⟩
  push_cast
  ring

/-- Room 030, disjointness of the translated copies: left triples `{j, j+L, j+2L}` for
`j < L` are pairwise disjoint residues below `a = 3 L + 1`, and right triples
`{j, j+L, j+a}` are pairwise disjoint residues below `b = 4 L + 1` (checked for `L <= 8`). -/
theorem sharp_family_disjoint_small :
    ∀ L ∈ Finset.range 9, 1 ≤ L → ∀ j ∈ Finset.range L, ∀ j' ∈ Finset.range L, j ≠ j' →
      Disjoint ({j, j + L, j + 2 * L} : Finset ℕ) {j', j' + L, j' + 2 * L} ∧
      Disjoint ({j, j + L, j + (3 * L + 1)} : Finset ℕ) {j', j' + L, j' + (3 * L + 1)} := by
  decide +kernel

/-! ### Room note 034: the excess-starts identity in general -/

/-- Room 034 (closing the small-case check): for `N` consecutive starts and `a >= 1` ring
vertices, with `c_i = #{j < N : j % a = i}`, the excess `sum_{i < a} (c_i - 1)_+` equals `N - a`
(truncated).  No bound on `a` or `N`. -/
theorem excess_starts (a N : ℕ) (ha : 0 < a) :
    ∑ i ∈ Finset.range a, (((Finset.range N).filter (fun j => j % a = i)).card - 1) = N - a := by
  have hsum : ∑ i ∈ Finset.range a, ((Finset.range N).filter (fun j => j % a = i)).card = N := by
    have := Finset.card_eq_sum_card_fiberwise (s := Finset.range N) (t := Finset.range a)
      (f := fun j => j % a) (fun j _ => Finset.mem_range.2 (Nat.mod_lt _ ha))
    simpa using this.symm
  rcases le_or_gt a N with h | h
  · have hge : ∀ i ∈ Finset.range a,
        1 ≤ ((Finset.range N).filter (fun j => j % a = i)).card := by
      intro i hi
      rw [Finset.mem_range] at hi
      apply Finset.card_pos.2
      exact ⟨i, by simp [Finset.mem_filter, Finset.mem_range, Nat.mod_eq_of_lt hi]; omega⟩
    have := Finset.sum_tsub_distrib (s := Finset.range a)
      (f := fun i => ((Finset.range N).filter (fun j => j % a = i)).card) (g := fun _ => 1) hge
    simp only [Finset.sum_const, Finset.card_range, smul_eq_mul, mul_one] at this
    rw [this, hsum]
  · have hle : ∀ i ∈ Finset.range a,
        ((Finset.range N).filter (fun j => j % a = i)).card - 1 = 0 := by
      intro i _
      have : ((Finset.range N).filter (fun j => j % a = i)).card ≤ 1 := by
        apply Finset.card_le_one.2
        intro x hx y hy
        simp only [Finset.mem_filter, Finset.mem_range] at hx hy
        have hx' : x % a = x := Nat.mod_eq_of_lt (by omega)
        have hy' : y % a = y := Nat.mod_eq_of_lt (by omega)
        omega
      omega
    rw [Finset.sum_eq_zero hle]
    omega

/-! ### Rooms 030 and 038: the direction set `D` -/

/-- The six directions `D = {+-(1,0), +-(0,1), +-(1,-1)}` in `(A, B)` coordinates. -/
def dirD : List (ℤ × ℤ) := [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]

/-- Room 030 ("any two independent members of `D` have determinant `+-1`"): checked on all
pairs. -/
theorem dirD_det_unit : ∀ u ∈ dirD, ∀ v ∈ dirD,
    u.1 * v.2 - u.2 * v.1 ≠ 0 → (u.1 * v.2 - u.2 * v.1 = 1 ∨ u.1 * v.2 - u.2 * v.1 = -1) := by
  decide

/-- Room 030: `D` has exactly six elements and is closed under negation. -/
theorem dirD_neg_closed : dirD.length = 6 ∧ ∀ u ∈ dirD, (-u.1, -u.2) ∈ dirD := by
  decide

/-- Room 038: the roots `e_i - e_j` (`i != j`) of the three columns A, B, slack.  The column
permutations (`S_3`) act transitively on them. -/
theorem roots_transitive : ∀ r r' : Fin 3 × Fin 3, r.1 ≠ r.2 → r'.1 ≠ r'.2 →
    ∃ σ : Equiv.Perm (Fin 3), (σ r.1, σ r.2) = r' := by
  decide

/-- Red: a permutation can never send a root `e_i - e_i = 0` to a nonzero root, so the
hypotheses `i != j` are needed. -/
theorem roots_transitive_red :
    ¬ (∀ σ : Equiv.Perm (Fin 3), (σ 0, σ 0) = ((0 : Fin 3), (1 : Fin 3))) := by
  intro h
  have := h 1
  simp at this
  

end ConferenceNotes.Conf2Round02.Island1
