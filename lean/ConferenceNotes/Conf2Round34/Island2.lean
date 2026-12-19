import Mathlib
import ConferenceNotes.Conf2Round33.Island2

/-!
# Conference 2, Round 34, Island 2

Scalar gates for the Room 2 question of Round 34: which cheap marked observable excludes
overly regular (sub-Poisson) rows under the pair target.

## Main statements

* `rigid_gap_identity`: the most rigid integer row of mean `v = n + t` falls short of the
  Poisson pair value `v ^ 2` by exactly `t ^ 2 + n`.
* `variance_eq_factorial_moment`: `Var N = F₂ + v - v ^ 2`, so a row is sub-Poisson exactly
  when its factorial second moment is below `v ^ 2`.
* `two_point_variance`: the two-point law on `n, n + 1` has variance `t (1 - t) ≤ 1 / 4`.
-/

namespace Conf2Round34.Island2

/-- The rigid-row gap: with `v = n + t`, the Poisson pair value `v ^ 2` exceeds the rigid
factorial second moment `g(v) = n (2 v - n - 1)` (Round 33, `rigid_two_point`) by exactly
`t ^ 2 + n`. -/
theorem rigid_gap_identity (n t : ℝ) :
    (n + t) ^ 2 - n * (2 * (n + t) - n - 1) = t ^ 2 + n := by
  ring

/-- For a row with mean `v`, second moment `m₂` and factorial second moment `F₂ = m₂ - v`,
the variance `m₂ - v ^ 2` equals `F₂ + v - v ^ 2`. Hence the row is sub-Poisson
(`Var < v`) exactly when `F₂ < v ^ 2`. -/
theorem variance_eq_factorial_moment (v m₂ : ℝ) :
    m₂ - v ^ 2 = (m₂ - v) + v - v ^ 2 := by
  ring

/-- Sub-Poisson is the same as a factorial second moment below the pair value `v ^ 2`. -/
theorem sub_poisson_iff (v m₂ : ℝ) : m₂ - v ^ 2 < v ↔ m₂ - v < v ^ 2 := by
  constructor <;> intro h <;> linarith

/-- The two-point law on `n` and `n + 1` with weights `1 - t` and `t` has variance `t (1 - t)`,
which is at most `1 / 4` whatever the mean. -/
theorem two_point_variance (n t : ℝ) :
    (t * (n + 1) ^ 2 + (1 - t) * n ^ 2) - (n + t) ^ 2 = t * (1 - t) ∧ t * (1 - t) ≤ 1 / 4 := by
  refine ⟨by ring, ?_⟩
  nlinarith [sq_nonneg (t - 1 / 2)]

/-! ### The rigid pair cost is an upper envelope of lines -/

/-- For every integer `m` and real `v`, the line `m (2 v - m - 1)` lies below the rigid cost
`g(v) = n (2 v - n - 1)` with `n = ⌊v⌋`. So `g` is the upper envelope of these lines, hence
convex, as `r34_tentpair` uses. -/
theorem rigid_envelope (v : ℝ) (m : ℤ) :
    (m : ℝ) * (2 * v - m - 1) ≤ (⌊v⌋ : ℝ) * (2 * v - ⌊v⌋ - 1) := by
  have h1 : (⌊v⌋ : ℝ) ≤ v := Int.floor_le v
  have h2 : v < (⌊v⌋ : ℝ) + 1 := Int.lt_floor_add_one v
  have key : (⌊v⌋ : ℝ) * (2 * v - ⌊v⌋ - 1) - m * (2 * v - m - 1)
      = ((⌊v⌋ : ℝ) - m) * (2 * v - ⌊v⌋ - m - 1) := by ring
  rcases le_or_gt m ⌊v⌋ with h | h
  · rcases h.eq_or_lt with h' | h'
    · rw [h']
    · have hm : (m : ℝ) + 1 ≤ ⌊v⌋ := by exact_mod_cast h'
      have : 0 ≤ ((⌊v⌋ : ℝ) - m) * (2 * v - ⌊v⌋ - m - 1) :=
        mul_nonneg (by linarith) (by linarith)
      linarith
  · have hm : (⌊v⌋ : ℝ) + 1 ≤ m := by exact_mod_cast h
    have : 0 ≤ ((⌊v⌋ : ℝ) - m) * (2 * v - ⌊v⌋ - m - 1) :=
      mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    linarith

/-- The rigid step of `r34_tentpair` for any dependence between draws: if integer counts
`d i` occur with weights `p i ≥ 0` summing to one and mean `v`, then the factorial second
moment `∑ p i d i (d i - 1)` is at least `g(v) = ⌊v⌋ (2 v - ⌊v⌋ - 1)`. -/
theorem rigid_mean_bound {ι : Type*} (s : Finset ι) (p : ι → ℝ) (d : ι → ℤ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hsum : ∑ i ∈ s, p i = 1) :
    (⌊∑ i ∈ s, p i * d i⌋ : ℝ) * (2 * (∑ i ∈ s, p i * d i) - ⌊∑ i ∈ s, p i * d i⌋ - 1)
      ≤ ∑ i ∈ s, p i * ((d i : ℝ) * (d i - 1)) := by
  set v := ∑ i ∈ s, p i * (d i : ℝ)
  set n : ℝ := (⌊v⌋ : ℝ)
  have pt : ∀ i ∈ s, p i * (n * (2 * d i - n - 1)) ≤ p i * ((d i : ℝ) * (d i - 1)) := by
    intro i hi
    apply mul_le_mul_of_nonneg_left _ (hp i hi)
    have := Conf2Round34.Island2.rigid_envelope (d i : ℝ) ⌊v⌋
    rw [Int.floor_intCast] at this
    have e2 : (d i : ℝ) * (2 * d i - d i - 1) = d i * (d i - 1) := by ring
    rw [e2] at this
    simpa [n] using this
  have lhs : n * (2 * v - n - 1) = ∑ i ∈ s, p i * (n * (2 * d i - n - 1)) := by
    have e : ∀ i ∈ s, p i * (n * (2 * d i - n - 1)) = 2 * n * (p i * d i) - (n * (n + 1)) * p i := by
      intro i _; ring
    rw [Finset.sum_congr rfl e, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hsum]
    ring
  rw [lhs]
  exact Finset.sum_le_sum pt

/-! ### The tent vanishes on every list of odd length -/

/-- An alternating sum over subsets of an affine function of the subset sum vanishes once the
index set has at least two elements: `∑_{T ⊆ s} (-1)^|T| (c - 2 s_T) = 0`. -/
theorem alt_affine_vanish (a : ℕ) (s' : Finset ℕ) (ha : a ∉ s') (hs' : s'.Nonempty)
    (x : ℕ → ℝ) (c : ℝ) :
    ∑ T ∈ (insert a s').powerset, (-1 : ℝ) ^ T.card * (c - 2 * ∑ i ∈ T, x i) = 0 := by
  rw [Finset.sum_powerset_insert ha]
  have e : ∀ T ∈ s'.powerset, (-1 : ℝ) ^ (insert a T).card * (c - 2 * ∑ i ∈ insert a T, x i)
      = -((-1 : ℝ) ^ T.card * (c - 2 * ∑ i ∈ T, x i)) + 2 * x a * (-1 : ℝ) ^ T.card := by
    intro T hT
    have haT : a ∉ T := fun h => ha (Finset.mem_powerset.mp hT h)
    rw [Finset.card_insert_of_notMem haT, Finset.sum_insert haT, pow_succ]
    ring
  rw [Finset.sum_congr rfl e, Finset.sum_add_distrib, Finset.sum_neg_distrib, ← Finset.mul_sum]
  have h0 : ∑ T ∈ s'.powerset, (-1 : ℝ) ^ T.card = 0 := by
    have := Finset.sum_powerset_neg_one_pow_card_of_nonempty hs'
    exact_mod_cast this
  rw [h0]
  ring

/-- Remainder's tent of round 33 (room 037) vanishes identically on every list of odd length
`k ≥ 3`: if the shares `x i` over `s` sum to one and `|s|` is odd and at least three, then
`∑_{T ⊆ s} (-1)^|T| (1 - 2 s_T)_+ = 0`, and the correction term carries the factor
`1 + (-1)^k = 0`. This is the exact form of the `10^-15` column of `r34_tentpair`. -/
theorem tent_odd_vanish (s : Finset ℕ) (x : ℕ → ℝ) (hx : ∑ i ∈ s, x i = 1)
    (hodd : Odd s.card) (h3 : 3 ≤ s.card) :
    ∑ T ∈ s.powerset, (-1 : ℝ) ^ T.card * max (1 - 2 * ∑ i ∈ T, x i) 0 = 0 := by
  set S := ∑ T ∈ s.powerset, (-1 : ℝ) ^ T.card * max (1 - 2 * ∑ i ∈ T, x i) 0
  -- reindex by complements
  have hc : S = ∑ T ∈ s.powerset, -((-1 : ℝ) ^ T.card * max (2 * ∑ i ∈ T, x i - 1) 0) := by
    refine Finset.sum_nbij' (fun T => s \ T) (fun T => s \ T) ?_ ?_ ?_ ?_ ?_
    · intro T _; simp
    · intro T _; simp
    · intro T hT
      exact Finset.sdiff_sdiff_eq_self (Finset.mem_powerset.mp (by simpa using hT))
    · intro T hT
      exact Finset.sdiff_sdiff_eq_self (Finset.mem_powerset.mp (by simpa using hT))
    · intro T hT
      have hTs : T ⊆ s := Finset.mem_powerset.mp (by simpa using hT)
      have hsum : ∑ i ∈ s \ T, x i = 1 - ∑ i ∈ T, x i := by
        rw [← hx, ← Finset.sum_sdiff hTs]; ring
      have hcard : (s \ T).card + T.card = s.card := by
        rw [Finset.card_sdiff_of_subset hTs]
        exact Nat.sub_add_cancel (Finset.card_le_card hTs)
      have hsign : (-1 : ℝ) ^ (s \ T).card = -((-1 : ℝ) ^ T.card) := by
        have h := congrArg (fun n => (-1 : ℝ) ^ n) hcard
        simp only [pow_add, hodd.neg_one_pow] at h
        have hT2 : (-1 : ℝ) ^ T.card * (-1) ^ T.card = 1 := by
          rw [← pow_add, ← two_mul, pow_mul]; norm_num
        calc (-1 : ℝ) ^ (s \ T).card
            = (-1) ^ (s \ T).card * ((-1) ^ T.card * (-1) ^ T.card) := by rw [hT2, mul_one]
          _ = -((-1 : ℝ) ^ T.card) := by rw [← mul_assoc, h]; ring
      rw [hsum, hsign]
      have : 2 * (1 - ∑ i ∈ T, x i) - 1 = 1 - 2 * ∑ i ∈ T, x i := by ring
      rw [this]; ring
  -- add the two forms
  obtain ⟨a, ha⟩ : s.Nonempty := Finset.card_pos.mp (by omega)
  have hs' : (s.erase a).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem ha]; omega
  have hins : insert a (s.erase a) = s := Finset.insert_erase ha
  have hlin := alt_affine_vanish a (s.erase a) (Finset.notMem_erase a s) hs' x 1
  rw [hins] at hlin
  have h2 : S + S = ∑ T ∈ s.powerset, (-1 : ℝ) ^ T.card * (1 - 2 * ∑ i ∈ T, x i) := by
    conv_lhs => arg 2; rw [hc]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun T _ => ?_
    have : max (1 - 2 * ∑ i ∈ T, x i) 0 - max (2 * ∑ i ∈ T, x i - 1) 0
        = 1 - 2 * ∑ i ∈ T, x i := by
      rcases le_total (1 - 2 * ∑ i ∈ T, x i) 0 with h | h
      · rw [max_eq_right h, max_eq_left (by linarith)]; ring
      · rw [max_eq_left h, max_eq_right (by linarith)]; ring
    linear_combination (-1 : ℝ) ^ T.card * this
  linarith

/-! ### Occupied blocks (room note 002) -/

/-- The occupied-block tangent of room note 002: for integers `d ≥ 0` and `r ≥ 1`,
`d ≤ d (d - 1) / (2 r) + (r + 1) / 2 [d ≥ 1]`. At `d = 0` both sides vanish, and for `d ≥ 1`
the gap times `2 r` is `(d - r) (d - r - 1) ≥ 0`. -/
theorem occupied_tangent (d r : ℕ) (hr : 1 ≤ r) :
    (d : ℝ) ≤ (d : ℝ) * ((d : ℝ) - 1) / (2 * r) + (r + 1) / 2 * (if 1 ≤ d then 1 else 0) := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast hr
  split_ifs with hd
  · have key : (0 : ℝ) ≤ ((d : ℝ) - r) * ((d : ℝ) - r - 1) := by
      rcases le_or_gt d r with h | h
      · have : (d : ℝ) ≤ r := by exact_mod_cast h
        exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
      · have : (r : ℝ) + 1 ≤ d := by exact_mod_cast h
        exact mul_nonneg (by linarith) (by linarith)
    rw [mul_one, div_add_div _ _ (by positivity) (by norm_num), le_div_iff₀ (by positivity)]
    nlinarith
  · have : d = 0 := by omega
    subst this
    simp

/-- The floor gate of room note 002 at `η = 1/20`, restated after note 009: with `E ≤ 1.739` and
the certified integer upper sum `G' ≤ 2.2691`, `4 log 3 - 1.01 E - 1.05 G' > 0.2555 > 1/4`. (The
earlier hypothesis `G' ≤ 2.267` was the float value and is false: note 009 certifies only
`G' < 2.26907`.) -/
theorem occupied_floor_gate (E G : ℝ) (hE : E ≤ 1.739) (hG : G ≤ 2.2691) :
    (0.2555 : ℝ) < 4 * Real.log 3 - 1.01 * E - 1.05 * G ∧
      (1 : ℝ) / 4 < 4 * Real.log 3 - 1.01 * E - 1.05 * G := by
  have h := Conf2Round33.Island2.log_three_partial_le 12
  norm_num [Finset.sum_range_succ] at h
  constructor <;> linarith

/-! ### The random crystal (room note 003) -/

/-- With `θ = v - n`, the rigid cost is `n (2 v - n - 1) = v ^ 2 - v + θ (1 - θ)`, and since
`θ (1 - θ) ≤ 1/4` it is at most `(v - 1/2) ^ 2`. -/
theorem crystal_rigid_le (v n : ℝ) :
    n * (2 * v - n - 1) = v ^ 2 - v + (v - n) * (1 - (v - n)) ∧
      n * (2 * v - n - 1) ≤ (v - 1 / 2) ^ 2 := by
  refine ⟨by ring, ?_⟩
  nlinarith [sq_nonneg (v - n - 1 / 2)]

/-- Half a hit: a count whose factorial second moment `μ ^ 2` equals the rigid cost at its mean
`v`, with `μ > 0`, has mean at least `μ + 1/2`. The hypothesis `μ > 0` is needed: a block of mean
`0.3` on `{0, 1}` has `μ = 0`. So is `n ≥ 0`: `n = -1`, `v = -1/2` gives `μ = 1`. -/
theorem crystal_half_hit (v n μ : ℝ) (hμ : 0 < μ) (hn0 : 0 ≤ n)
    (hg : n * (2 * v - n - 1) = μ ^ 2) : μ + 1 / 2 ≤ v := by
  have h := (crystal_rigid_le v n).2
  rw [hg] at h
  by_contra hc
  push Not at hc
  have hv : 0 < v - 1 / 2 ∨ v - 1 / 2 ≤ 0 := lt_or_ge 0 (v - 1 / 2)
  rcases hv with hv | hv
  · nlinarith
  · -- then `n ≤ v ≤ 1/2`, and the rigid cost is at most `v ^ 2 - v + 1/4` with `v ≤ 1/2`
    have : n * (2 * v - n - 1) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hn0 (by linarith)
    nlinarith

/-- The crystal's mean exceeds its pair-matched Poisson mean by more than half a hit:
`n - √(n (n - 1)) > 1/2` for `n ≥ 1`. -/
theorem crystal_mean_gap (n : ℝ) (hn : 1 ≤ n) : 1 / 2 < n - Real.sqrt (n * (n - 1)) := by
  have : Real.sqrt (n * (n - 1)) < n - 1 / 2 := by
    rw [Real.sqrt_lt' (by linarith)]
    nlinarith
  linarith

/-- An upper bound `log 3 < 1.099`, from `e > 2.7182818283` and
`exp 0.099 ≥ 1 + 0.099 + 0.099 ^ 2 / 2`. -/
theorem log_three_lt : Real.log 3 < 1.099 := by
  rw [Real.log_lt_iff_lt_exp (by norm_num)]
  have h1 := Real.exp_one_gt_d9
  have h2 := Real.quadratic_le_exp_of_nonneg (x := 0.099) (by norm_num)
  have e : Real.exp 1.099 = Real.exp 1 * Real.exp 0.099 := by
    rw [← Real.exp_add]; norm_num
  rw [e]
  nlinarith [Real.exp_pos 0.099]

/-- The price list of note 003 crosses zero between `b = 0.462` and `b = 0.463`:
`4 log 3 - 3.4917 - 0.4178 / b` is negative at `0.462` and positive at `0.463`. -/
theorem crystal_price_root :
    4 * Real.log 3 - 3.4917 - 0.4178 / 0.462 < 0 ∧
      0 < 4 * Real.log 3 - 3.4917 - 0.4178 / 0.463 := by
  have hu := log_three_lt
  have hl := Conf2Round33.Island2.log_three_partial_le 8
  norm_num [Finset.sum_range_succ] at hl
  constructor
  · norm_num; linarith
  · norm_num; linarith

/-! ### Least-factor strips and singles (room notes 005 to 008, door note 001) -/

/-- The adjacent tangent of room note 005: `d(d-1)/(2r) + (r+1)/2 - 1 + d/r - d` equals
`(d - r)(d - r + 1)/(2r)`, which is nonnegative for integers `d` and `r ≥ 1`. -/
theorem adjacent_tangent (d r : ℤ) (hr : 1 ≤ r) :
    (d : ℝ) * (d - 1) / (2 * r) + (r + 1) / 2 - 1 + d / r - d
        = ((d : ℝ) - r) * (d - r + 1) / (2 * r) ∧
      (d : ℝ) ≤ (d : ℝ) * (d - 1) / (2 * r) + (r + 1) / 2 - 1 + d / r := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast (show (0 : ℤ) < r by omega)
  have hid : (d : ℝ) * (d - 1) / (2 * r) + (r + 1) / 2 - 1 + d / r - d
      = ((d : ℝ) - r) * (d - r + 1) / (2 * r) := by
    field_simp; ring
  refine ⟨hid, ?_⟩
  have hnn : (0 : ℝ) ≤ ((d : ℝ) - r) * (d - r + 1) := by
    have : (0 : ℤ) ≤ (d - r) * (d - r + 1) := by
      rcases le_or_gt 0 (d - r) with h | h
      · exact mul_nonneg h (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    exact_mod_cast this
  have : 0 ≤ ((d : ℝ) - r) * (d - r + 1) / (2 * r) := by positivity
  linarith

/-- The four-factor discount of room note 008: `d/4 ≤ d(d-1)/(2r) + 1/4` for every integer `d`
and `1 ≤ r ≤ 4`. At `r = 4` the gap times eight is `(d - 1)(d - 2) ≥ 0`. -/
theorem quarter_discount (d r : ℤ) (hr1 : 1 ≤ r) (hr4 : r ≤ 4) :
    (d : ℝ) / 4 ≤ (d : ℝ) * (d - 1) / (2 * r) + 1 / 4 := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast (show (0 : ℤ) < r by omega)
  have hr4' : (r : ℝ) ≤ 4 := by exact_mod_cast hr4
  have h12 : (0 : ℝ) ≤ ((d : ℝ) - 1) * (d - 2) := by
    have : (0 : ℤ) ≤ (d - 1) * (d - 2) := by
      rcases le_or_gt 2 d with h | h
      · exact mul_nonneg (by omega) (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    exact_mod_cast this
  have hdd : (0 : ℝ) ≤ (d : ℝ) * (d - 1) := by
    have : (0 : ℤ) ≤ d * (d - 1) := by
      rcases le_or_gt 1 d with h | h
      · exact mul_nonneg (by omega) (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    exact_mod_cast this
  have h8 : (d : ℝ) * (d - 1) / 8 ≤ (d : ℝ) * (d - 1) / (2 * r) :=
    div_le_div_of_nonneg_left hdd (by positivity) (by linarith)
  have : (d : ℝ) / 4 ≤ (d : ℝ) * (d - 1) / 8 + 1 / 4 := by nlinarith
  linarith

/-- The strip prices of note 008: with `r = 2, 3, 4` on `[4, 4.8)`, `[4.8, 6.9)`, `[6.9, 8]`,
the saving `(2r+1)/(2u)` is at least `35/69` and `r/u` is at least `5/12`. -/
theorem single_strip_prices (u : ℝ) (h4 : 4 ≤ u) (h8 : u ≤ 8) :
    (u < 4.8 → 35 / 69 ≤ (2 * 2 + 1) / (2 * u) ∧ 5 / 12 ≤ 2 / u) ∧
      (4.8 ≤ u → u < 6.9 → 35 / 69 ≤ (2 * 3 + 1) / (2 * u) ∧ 5 / 12 ≤ 3 / u) ∧
      (6.9 ≤ u → 35 / 69 ≤ (2 * 4 + 1) / (2 * u) ∧ 5 / 12 ≤ 4 / u) := by
  have hu : 0 < u := by linarith
  refine ⟨fun h => ?_, fun _ h => ?_, fun _ => ?_⟩ <;>
    refine ⟨?_, ?_⟩ <;> rw [div_le_div_iff₀ (by norm_num) (by positivity)] <;> norm_num at * <;>
    linarith

/-- The four-factor volume constants of note 008: `∑_{j ≤ 4} C(4,j) 4^j 6/(3+j)! = 257/21`, and
`(4096/1152)(15/16)^2/(257/21) = 525/2056`. -/
theorem single_volume_constants :
    (∑ j ∈ Finset.range 5, (Nat.choose 4 j : ℚ) * 4 ^ j * 6 / (Nat.factorial (3 + j))) = 257 / 21 ∧
      (4096 / 1152 : ℚ) * (15 / 16) ^ 2 / (257 / 21) = 525 / 2056 := by
  constructor
  · simp [Finset.sum_range_succ, Nat.choose, Nat.factorial]
    norm_num
  · norm_num

/-- The assembly of note 008: if `P + Q/4 ≥ B + (35/69)(525/2056) + 5/288`, `Q ≤ P + 1/8` and
`B > 0.014`, then `P > 0.1037`. The margin is about `9 · 10^-6`. -/
theorem single_assembly (P Q B : ℝ) (hB : 0.014 < B)
    (hsum : B + 35 / 69 * (525 / 2056) + 5 / 288 ≤ P + Q / 4) (hQ : Q ≤ P + 1 / 8) :
    0.1037 < P := by
  norm_num at *
  linarith

/-- Ink's door-note adversary: `D = r + Bernoulli(p)` with `p = 1/2 + r/100` has
`E[D(D-1)] = (1.02) r^2` and mean `1.01 r + 1/2`, for every `r`. -/
theorem ink_rigid_moments (r : ℝ) :
    let p := 1 / 2 + r / 100
    (1 - p) * (r * (r - 1)) + p * ((r + 1) * r) = 1.02 * r ^ 2 ∧
      (1 - p) * r + p * (r + 1) = 1.01 * r + 1 / 2 := by
  intro p
  constructor <;> simp only [p] <;> ring

/-! ### Gap variance (librarian reply 002) -/

/-- The gap bound of Kuna, Lebowitz and Speer (2011, (37)-(39)) in finite form: if every value
`X i` lies outside the open gap `(a, b)` and the weights `p i ≥ 0` sum to one with mean `m`, then
the variance is at least `(b - m)(m - a)`. For a plain count `a = ⌊m⌋`, `b = a + 1`, this is
`{m}(1 - {m})`. -/
theorem gap_variance {ι : Type*} (s : Finset ι) (p X : ι → ℝ) (a b : ℝ)
    (hab : a ≤ b) (hp : ∀ i ∈ s, 0 ≤ p i) (hsum : ∑ i ∈ s, p i = 1)
    (hX : ∀ i ∈ s, X i ≤ a ∨ b ≤ X i) :
    (b - ∑ i ∈ s, p i * X i) * (∑ i ∈ s, p i * X i - a)
      ≤ ∑ i ∈ s, p i * (X i - ∑ i ∈ s, p i * X i) ^ 2 := by
  set m := ∑ i ∈ s, p i * X i
  have pt : ∀ i ∈ s, 0 ≤ p i * ((X i - a) * (X i - b)) := by
    intro i hi
    apply mul_nonneg (hp i hi)
    rcases hX i hi with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · exact mul_nonneg (by linarith) (by linarith)
  have h0 := Finset.sum_nonneg pt
  have e1 : ∑ i ∈ s, p i * ((X i - a) * (X i - b))
      = ∑ i ∈ s, p i * X i ^ 2 - (a + b) * m + a * b := by
    have : ∀ i ∈ s, p i * ((X i - a) * (X i - b))
        = p i * X i ^ 2 - (a + b) * (p i * X i) + a * b * p i := by
      intro i _; ring
    rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, hsum]
    ring
  have e2 : ∑ i ∈ s, p i * (X i - m) ^ 2 = ∑ i ∈ s, p i * X i ^ 2 - m ^ 2 := by
    have : ∀ i ∈ s, p i * (X i - m) ^ 2 = p i * X i ^ 2 - 2 * m * (p i * X i) + m ^ 2 * p i := by
      intro i _; ring
    rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, hsum]
    ring
  rw [e2]
  nlinarith

/-! ### The weight `1 + F/k` (room notes 011 and 013) -/

/-- The assembly for the hit weight `1 + F/k`: if `P + Q/k ≥ B + S` (pair floor `B` plus row
savings `S`) and the signed single gives `Q ≤ P + c`, then `P ≥ (k/(k+1)) (B + S - c/k)`.
Note 008 is `k = 4`, and the dual of note 011 is `k = 3`. -/
theorem weight_assembly (k P Q B S c : ℝ) (hk : 0 < k) (hsum : B + S ≤ P + Q / k)
    (hQ : Q ≤ P + c) : k / (k + 1) * (B + S - c / k) ≤ P := by
  have h1 : Q / k ≤ (P + c) / k := div_le_div_of_nonneg_right hQ hk.le
  have h2 : B + S - c / k ≤ P * ((k + 1) / k) := by
    have : (P + c) / k = P / k + c / k := add_div _ _ _
    have : P * ((k + 1) / k) = P + P / k := by field_simp
    linarith
  calc k / (k + 1) * (B + S - c / k) ≤ k / (k + 1) * (P * ((k + 1) / k)) :=
        mul_le_mul_of_nonneg_left h2 (by positivity)
    _ = P := by field_simp

/-- The budget for the target `P > 1/6` of note 013: at `k = 3` and `c = 1/8`, it suffices that the
row savings satisfy `B + S > 19/72`, so with `B > 0.014` savings `S ≥ 0.2499` are enough. -/
theorem sixth_target_budget (P Q B S : ℝ) (hB : 0.014 < B) (hS : 0.2499 ≤ S)
    (hsum : B + S ≤ P + Q / 3) (hQ : Q ≤ P + 1 / 8) : 1 / 6 < P := by
  have := weight_assembly 3 P Q B S (1 / 8) (by norm_num) hsum hQ
  norm_num at this hB hS ⊢
  linarith

/-! ### The explicit F floor (room note 014) -/

/-- Gate 1 of note 014: `d/3 ≤ d(d-1)/(2r) + 1/3` for every integer `d` and `1 ≤ r ≤ 3`; at
`r = 3` the gap times six is `(d - 1)(d - 2)`. -/
theorem third_discount (d r : ℤ) (hr1 : 1 ≤ r) (hr3 : r ≤ 3) :
    (d : ℝ) / 3 ≤ (d : ℝ) * (d - 1) / (2 * r) + 1 / 3 := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast (show (0 : ℤ) < r by omega)
  have hr3' : (r : ℝ) ≤ 3 := by exact_mod_cast hr3
  have h12 : (0 : ℝ) ≤ ((d : ℝ) - 1) * (d - 2) := by
    have : (0 : ℤ) ≤ (d - 1) * (d - 2) := by
      rcases le_or_gt 2 d with h | h
      · exact mul_nonneg (by omega) (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    exact_mod_cast this
  have hdd : (0 : ℝ) ≤ (d : ℝ) * (d - 1) := by
    have : (0 : ℤ) ≤ d * (d - 1) := by
      rcases le_or_gt 1 d with h | h
      · exact mul_nonneg (by omega) (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    exact_mod_cast this
  have h6 : (d : ℝ) * (d - 1) / 6 ≤ (d : ℝ) * (d - 1) / (2 * r) :=
    div_le_div_of_nonneg_left hdd (by positivity) (by linarith)
  nlinarith

/-- Gate 1 of note 014 at `r = 4`: `d/3 ≤ d(d-1)/8 + 5/12` for every integer `d`; the gap times
twenty-four is `(3d - 5)(d - 2) ≥ 0`. -/
theorem third_discount_four (d : ℤ) : (d : ℝ) / 3 ≤ (d : ℝ) * (d - 1) / 8 + 5 / 12 := by
  have : (0 : ℝ) ≤ (3 * (d : ℝ) - 5) * (d - 2) := by
    have : (0 : ℤ) ≤ (3 * d - 5) * (d - 2) := by
      rcases le_or_gt 2 d with h | h
      · exact mul_nonneg (by omega) (by omega)
      · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    exact_mod_cast this
  nlinarith

/-- Gate 2 of note 014: for an integer `d`, `1 ≤ r ≤ 4` and `0 ≤ c' ≤ 1/2`,
`(1 - c'/3) d ≤ d(d-1)/(2r) + (r+1)/2 - r c'/3`, with difference
`(d - r)(d - r - 1)/(2r) + (c'/3)(d - r)`. Below `r` this needs `c' ≤ 3/r`. -/
theorem giant_triple_tangent (d r : ℤ) (c : ℝ) (hr1 : 1 ≤ r) (hr4 : r ≤ 4) (hc0 : 0 ≤ c)
    (hc : c ≤ 1 / 2) :
    (d : ℝ) * (d - 1) / (2 * r) + (r + 1) / 2 - r * c / 3 - (1 - c / 3) * d
        = ((d : ℝ) - r) * (d - r - 1) / (2 * r) + c / 3 * (d - r) ∧
      (1 - c / 3) * (d : ℝ) ≤ (d : ℝ) * (d - 1) / (2 * r) + (r + 1) / 2 - r * c / 3 := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast (show (0 : ℤ) < r by omega)
  have hr4' : (r : ℝ) ≤ 4 := by exact_mod_cast hr4
  have hid : (d : ℝ) * (d - 1) / (2 * r) + (r + 1) / 2 - r * c / 3 - (1 - c / 3) * d
      = ((d : ℝ) - r) * (d - r - 1) / (2 * r) + c / 3 * (d - r) := by
    field_simp; ring
  refine ⟨hid, ?_⟩
  suffices h : 0 ≤ ((d : ℝ) - r) * (d - r - 1) / (2 * r) + c / 3 * (d - r) by linarith
  rcases le_or_gt r d with h | h
  · have h' : (r : ℝ) ≤ d := by exact_mod_cast h
    rcases h.eq_or_lt with he | he
    · subst he; simp
    · have h'' : (r : ℝ) + 1 ≤ d := by exact_mod_cast he
      have : 0 ≤ ((d : ℝ) - r) * (d - r - 1) / (2 * r) := by
        apply div_nonneg (mul_nonneg (by linarith) (by linarith)) (by positivity)
      have : 0 ≤ c / 3 * ((d : ℝ) - r) := mul_nonneg (by positivity) (by linarith)
      linarith
  · have h' : (d : ℝ) + 1 ≤ r := by exact_mod_cast h
    -- write the sum as `(r - d) ((r - d + 1)/(2r) - c/3)` and use `c ≤ 1/2 ≤ 3/4 ≤ 3/r`
    have e : ((d : ℝ) - r) * (d - r - 1) / (2 * r) + c / 3 * (d - r)
        = ((r : ℝ) - d) * ((r - d + 1) / (2 * r) - c / 3) := by
      field_simp; ring
    rw [e]
    apply mul_nonneg (by linarith)
    have : (2 : ℝ) / (2 * r) ≤ (r - d + 1) / (2 * r) :=
      div_le_div_of_nonneg_right (by linarith) (by positivity)
    have : (1 : ℝ) / 4 ≤ 2 / (2 * r) := by
      rw [div_le_div_iff₀ (by norm_num) (by positivity)]; linarith
    linarith

/-- Gate 3 of note 014: if `(4/3) P ≥ B - c/3 + S₃ + S₄ₙ + S₄g + S₅ + S₆` with `c = 1/8`,
`B ≥ 0.0146`, `S₃ ≥ 0.044`, `S₄ₙ ≥ 0.181`, `S₄g ≥ 0.015`, `S₅ ≥ 0.014` and `S₆ ≥ 0`, then
`P > 1/6`. The savings bounds are float values rounded down, not certified. -/
theorem fexact_assembly (P B S3 S4n S4g S5 S6 : ℝ) (hB : 0.0146 ≤ B) (h3 : 0.044 ≤ S3)
    (h4n : 0.181 ≤ S4n) (h4g : 0.015 ≤ S4g) (h5 : 0.014 ≤ S5) (h6 : 0 ≤ S6)
    (hline : B - 1 / 8 / 3 + S3 + S4n + S4g + S5 + S6 ≤ 4 / 3 * P) : 1 / 6 < P := by
  norm_num at *
  linarith

/-! ### Certified F floor, unsigned count, converse (room notes 016 to 020) -/

/-- The certified assembly of note 020: with `B ≥ .015182`, `S₃ ≥ .044299`, `S₄ₙ ≥ .179932`,
`S₄g ≥ .014935`, `S₅ ≥ .012112`, the line `(4/3) P ≥ B - c/3 + S₃ + S₄ₙ + S₄g + S₅` gives
`P ≥ .19984 - c/4`; at `c = 1/8` this exceeds `1/6`. -/
theorem fcert_assembly (P B S3 S4n S4g S5 c : ℝ) (hB : 0.015182 ≤ B) (h3 : 0.044299 ≤ S3)
    (h4n : 0.179932 ≤ S4n) (h4g : 0.014935 ≤ S4g) (h5 : 0.012112 ≤ S5)
    (hline : B - c / 3 + S3 + S4n + S4g + S5 ≤ 4 / 3 * P) :
    0.19984 - c / 4 ≤ P ∧ (c = 1 / 8 → 1 / 6 < P) ∧ (c < 0.1327 → 1 / 6 < P) := by
  refine ⟨by norm_num at *; linarith, fun hc => ?_, fun hc => ?_⟩
  · subst hc; norm_num at *; linarith
  · norm_num at *; linarith

/-- The block constants `3 K_r(N)` of note 016, rows `r = 1, …, 4` and columns `N = 1, …, 4`. -/
def threeK (r N : ℕ) : ℤ :=
  ([[12, 9, 6, 3], [18, 12, 6, 3], [24, 15, 8, 3], [30, 18, 9, 3]].getD (r - 1) []).getD (N - 1) 0

/-- The 3K table of note 016 is valid for every integer `d ≥ 0`, not only `d ≤ 5`:
`(5 - N) d ≤ 4 d (d-1)/(2r) + K_r(N)`, written times `3r` as
`3 (5 - N) d r - 6 d (d - 1) ≤ 3 K_r(N) r`. -/
theorem unsigned_table (r N : ℕ) (d : ℤ) (hr1 : 1 ≤ r) (hr4 : r ≤ 4) (hN1 : 1 ≤ N)
    (hN4 : N ≤ 4) (hd : 0 ≤ d) :
    3 * (5 - (N : ℤ)) * d * r - 6 * d * (d - 1) ≤ threeK r N * r := by
  interval_cases r <;> interval_cases N <;> simp only [threeK] <;> norm_num <;>
    rcases le_or_gt d 5 with h | h <;>
    first
    | (interval_cases d <;> norm_num)
    | nlinarith

/-- The scalar gates of note 016: with `E < 1.73710`, `D < 8.08148` and `4 log 3 > 4.39444`,
`4 log 3 - (4.04 E + 6.37 + D)/5 > .1005`; at `Z ≤ 6.228` the floor exceeds `.1289`; and
`4.39444 - 1.01 (1.73710) - 2.62527 > .0146`. -/
theorem unsigned_floor (E D : ℝ) (hE : E < 1.73710) (hD : D < 8.08148) :
    0.1005 < 4 * Real.log 3 - (4.04 * E + 6.37 + D) / 5 ∧
      0.1289 < 4 * Real.log 3 - (4.04 * E + 6.228 + D) / 5 ∧
      (0.0146 : ℝ) < 4.39444 - 1.01 * 1.73710 - 2.62527 := by
  have hl := Conf2Round33.Island2.log_three_partial_le 12
  norm_num [Finset.sum_range_succ] at hl
  refine ⟨by linarith, by linarith, by norm_num⟩

/-- The scalar gate of note 017: with `E < 1.73710`, `D < 2.37057`,
`(3/4)(4 log 3 - 1/24 - 1.01 E - D) > .1707`. -/
theorem sixth_floor_gate (E D : ℝ) (hE : E < 1.73710) (hD : D < 2.37057) :
    0.1707 < 3 / 4 * (4 * Real.log 3 - 1 / 24 - 1.01 * E - D) := by
  have hl := Conf2Round33.Island2.log_three_partial_le 12
  norm_num [Finset.sum_range_succ] at hl
  linarith

/-- The finite identity of note 018: if `C - Q/3 = J + D`, `Q = P + c` and
`P = 3 (A - J - D - c/3)/4`, then `C + P = A`. -/
theorem converse_identity (A C Q J D P c : ℝ) (h1 : C - Q / 3 = J + D) (h2 : Q = P + c)
    (h3 : P = 3 * (A - J - D - c / 3) / 4) : C + P = A := by
  subst h2; linarith

/-- The local gate of note 019: for an integer `r ≥ 1` and `0 ≤ y ≤ 2`, every integer `d` has
`(1 - y/r) d - d(d-1)/(2r) ≤ (r+1)/2 - y + (y-1)_+/r`, with equality at `d = r` when `y ≤ 1` and
at `d = r - 1` when `y ≥ 1`. -/
theorem band_local_max (d r : ℤ) (y : ℝ) (hr : 1 ≤ r) (hy0 : 0 ≤ y) (hy2 : y ≤ 2) :
    (1 - y / r) * d - (d : ℝ) * (d - 1) / (2 * r) ≤ (r + 1) / 2 - y + max (y - 1) 0 / r ∧
      (y ≤ 1 → (1 - y / r) * r - (r : ℝ) * (r - 1) / (2 * r) = (r + 1) / 2 - y + max (y - 1) 0 / r) ∧
      (1 ≤ y → (1 - y / r) * ((r : ℝ) - 1) - ((r : ℝ) - 1) * (r - 1 - 1) / (2 * r)
        = (r + 1) / 2 - y + max (y - 1) 0 / r) := by
  have hr' : (0 : ℝ) < r := by exact_mod_cast (show (0 : ℤ) < r by omega)
  refine ⟨?_, fun hy => ?_, fun hy => ?_⟩
  · rcases le_total y 1 with hy | hy
    · rw [max_eq_right (by linarith)]
      have e : (r + 1) / 2 - y + 0 / r - ((1 - y / r) * d - (d : ℝ) * (d - 1) / (2 * r))
          = -(((d : ℝ) - r) * ((1 - 2 * y) - (d - r))) / (2 * r) := by
        field_simp; ring
      have hp : ((d : ℝ) - r) * ((1 - 2 * y) - (d - r)) ≤ 0 := by
        rcases lt_trichotomy d r with h | h | h
        · have : (d : ℝ) + 1 ≤ r := by exact_mod_cast h
          exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
        · subst h; simp
        · have : (r : ℝ) + 1 ≤ d := by exact_mod_cast h
          exact mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
      have : 0 ≤ -(((d : ℝ) - r) * ((1 - 2 * y) - (d - r))) / (2 * r) :=
        div_nonneg (by linarith) (by positivity)
      linarith
    · rw [max_eq_left (by linarith)]
      have e : (r + 1) / 2 - y + (y - 1) / r - ((1 - y / r) * d - (d : ℝ) * (d - 1) / (2 * r))
          = -(((d : ℝ) - r + 1) * ((3 - 2 * y) - (d - r + 1))) / (2 * r) := by
        field_simp; ring
      have hp : ((d : ℝ) - r + 1) * ((3 - 2 * y) - (d - r + 1)) ≤ 0 := by
        rcases lt_trichotomy d (r - 1) with h | h | h
        · have : (d : ℝ) + 1 ≤ r - 1 := by exact_mod_cast h
          exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
        · have : (d : ℝ) = r - 1 := by exact_mod_cast h
          rw [this]; ring_nf; simp
        · have : (r : ℝ) - 1 + 1 ≤ d := by exact_mod_cast h
          exact mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
      have : 0 ≤ -(((d : ℝ) - r + 1) * ((3 - 2 * y) - (d - r + 1))) / (2 * r) :=
        div_nonneg (by linarith) (by positivity)
      linarith
  · rw [max_eq_right (by linarith)]; field_simp; ring
  · rw [max_eq_left (by linarith)]; field_simp; ring

/-! ### Ink's centered mark `G` (door note 002) -/

/-- Three times Ink's score: `3G = L + N + [k even] (5 - 3N)`, with `N` the factors below half and
`L` the light pairs (pair sum below half). -/
def inkThreeG (k N L : ℤ) : ℤ := L + N + (if Even k then 5 - 3 * N else 0)

/-- The payments of door note 002: lengths one, two, three (with or without a giant) pay
`0, 3, 3, 3`; four without a giant pays `0` and with a giant `2`; six at the seventh cut pays `8`. -/
theorem ink_payments :
    inkThreeG 1 0 0 = 0 ∧ inkThreeG 2 1 0 = 3 ∧ inkThreeG 3 3 0 = 3 ∧ inkThreeG 3 2 1 = 3 ∧
      inkThreeG 4 4 3 = 0 ∧ inkThreeG 4 3 3 = 2 ∧ inkThreeG 6 6 15 = 8 := by
  simp [inkThreeG, Int.even_iff]

/-- A four-list without ties at one half has exactly three light pairs: the six pair sums split
into three complementary couples summing to one, and exactly one of each couple is below half. -/
theorem four_light_pairs (a b c d : ℝ) (hs : a + b + c + d = 1) (h1 : a + b ≠ 1 / 2)
    (h2 : a + c ≠ 1 / 2) (h3 : a + d ≠ 1 / 2) :
    ((if a + b < 1 / 2 then 1 else 0) + (if c + d < 1 / 2 then 1 else 0) +
      (if a + c < 1 / 2 then 1 else 0) + (if b + d < 1 / 2 then 1 else 0) +
      (if a + d < 1 / 2 then 1 else 0) + (if b + c < 1 / 2 then 1 else 0) : ℤ) = 3 := by
  have k1 : ∀ x y : ℝ, x + y = 1 → x ≠ 1 / 2 →
      ((if x < 1 / 2 then 1 else 0) + (if y < 1 / 2 then 1 else 0) : ℤ) = 1 := by
    intro x y hxy hx
    rcases lt_or_gt_of_ne hx with h | h
    · rw [if_pos h, if_neg (by linarith)]; rfl
    · rw [if_neg (by linarith), if_pos (by linarith)]; rfl
  have e1 := k1 (a + b) (c + d) (by linarith) h1
  have e2 := k1 (a + c) (b + d) (by linarith) h2
  have e3 := k1 (a + d) (b + c) (by linarith) h3
  omega

/-- At the seventh cut every pair of a six-list is light: if all six shares exceed `1/7` and sum
to one, any two of them sum to less than `3/7 < 1/2`. -/
theorem six_all_light (x : Fin 6 → ℝ) (hx : ∀ i, 1 / 7 < x i) (hs : ∑ i, x i = 1) (i j : Fin 6)
    (hij : i ≠ j) : x i + x j < 1 / 2 := by
  have hrest : 4 / 7 < ∑ l ∈ (Finset.univ.erase i).erase j, x l := by
    have hcard : ((Finset.univ.erase i).erase j).card = 4 := by
      rw [Finset.card_erase_of_mem (by simp [Ne.symm hij]), Finset.card_erase_of_mem (by simp)]
      simp
    have := Finset.sum_lt_sum_of_nonempty (s := (Finset.univ.erase i).erase j)
      (f := fun _ => (1 : ℝ) / 7) (g := x)
      (by rw [← Finset.card_pos, hcard]; norm_num) (fun l _ => hx l)
    simp only [Finset.sum_const, hcard, nsmul_eq_mul] at this
    norm_num at this ⊢
    linarith
  have hsplit : ∑ l, x l = x i + x j + ∑ l ∈ (Finset.univ.erase i).erase j, x l := by
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i),
      ← Finset.add_sum_erase _ _ (by simp [Ne.symm hij] : j ∈ Finset.univ.erase i)]
    ring
  linarith

/-! ### Level of distribution and the unsigned count (room note 026) -/

/-- At level one half the linear-sieve rough mass `8 e^{-γ} f(4)`, with `f(4) = 2 e^γ log 3 / 4`,
is exactly `4 log 3`, for any value of `γ`. -/
theorem level_half_mass (γ : ℝ) :
    8 * Real.exp (-γ) * (2 * Real.exp γ * Real.log 3 / 4) = 4 * Real.log 3 := by
  have h : Real.exp (-γ) * Real.exp γ = 1 := by rw [← Real.exp_add]; simp
  linear_combination (4 * Real.log 3) * h

/-- The floors of note 026 with the input `4 log 3`: if `E < 1.73710`, `D < 8.08148` and
`Z ≤ 1.018 · 6.2268` (level `7/8`), then `4 log 3 - (4.04 E + Z + D)/5 > .106`; with
`Z ≤ 1.002 · 6.2268` (level one) it exceeds `.126`. The sieve ratios are float values. Note 016
needs `Z ≤ 6.37`, and `1.018 · 6.2268 < 6.37`. -/
theorem level_floors (E D Z : ℝ) (hE : E < 1.73710) (hD : D < 8.08148) :
    (Z ≤ 1.018 * 6.2268 → 0.106 < 4 * Real.log 3 - (4.04 * E + Z + D) / 5) ∧
      (Z ≤ 1.002 * 6.2268 → 0.126 < 4 * Real.log 3 - (4.04 * E + Z + D) / 5) ∧
      (1.018 : ℝ) * 6.2268 < 6.37 := by
  have hl := Conf2Round33.Island2.log_three_partial_le 12
  norm_num [Finset.sum_range_succ] at hl
  refine ⟨fun hZ => ?_, fun hZ => ?_, by norm_num⟩
  · norm_num at hZ; linarith
  · norm_num at hZ; linarith

/-! ### Proved marked-factor bounds (room note 028) -/

/-- The level-half marked-factor bound of note 028: with `F(s) = 2 e^γ / s` (valid for `s ≤ 3`,
here `s = 8 (1/2 - θ) ≤ 3` for `θ ≥ 1/8`), `8 e^{-γ} F(8(1/2 - θ)) = 4 / (1 - 2θ)`. -/
theorem marked_level_half (γ θ : ℝ) (h8 : 1 / 8 ≤ θ) (h2 : θ < 1 / 2) :
    8 * (1 / 2 - θ) ≤ 3 ∧
      8 * Real.exp (-γ) * (2 * Real.exp γ / (8 * (1 / 2 - θ))) = 4 / (1 - 2 * θ) := by
  refine ⟨by linarith, ?_⟩
  have h : Real.exp (-γ) * Real.exp γ = 1 := by rw [← Real.exp_add]; simp
  have h1 : (1 : ℝ) - 2 * θ ≠ 0 := by linarith
  have h3 : 8 * ((1 : ℝ) / 2 - θ) ≠ 0 := by linarith
  field_simp
  linear_combination (4 : ℝ) * h

/-- The price switches `u = 6.9` and `u = 4.8` sit at shares `10/69` and `5/24`; the binding
shares `.143` and `.202` of note 028 lie just below them in share (just above in `u`). -/
theorem marked_switch_shares :
    (1 : ℚ) / 6.9 = 10 / 69 ∧ (1 : ℚ) / 4.8 = 5 / 24 ∧
      (0.143 : ℚ) < 10 / 69 ∧ (0.202 : ℚ) < 5 / 24 := by
  norm_num

/-! ### The barrier adversary (room note 030) -/

/-- The tilt window of note 030 keeps every block mean in `[r, r + 1]`: if `u > 0` and
`2r/u ≤ h ≤ 2(r+1)/u` then `r ≤ h u / 2 ≤ r + 1`. -/
theorem barrier_block_mean (u h r : ℝ) (hu : 0 < u) (h0 : 2 * r / u ≤ h)
    (h1 : h ≤ 2 * (r + 1) / u) : r ≤ h * u / 2 ∧ h * u / 2 ≤ r + 1 := by
  rw [div_le_iff₀ hu] at h0
  rw [le_div_iff₀ hu] at h1
  constructor <;> linarith

/-- The upper tilted density of note 030: `8 (4/7) · 7/(16 (.52 - θ)) = 2/(.52 - θ)`, which is at
most `2/(λ - θ)` for `θ < λ ≤ .52`; and `s = 8(λ - θ) ≤ 3.16` once `θ ≥ 1/8`. -/
theorem barrier_upper_density (θ l : ℝ) (hθ : θ < l) (hl : l ≤ 0.52) (h8 : 1 / 8 ≤ θ) :
    8 * (4 / 7) * (7 / (16 * (0.52 - θ))) = 2 / (0.52 - θ) ∧ 2 / (0.52 - θ) ≤ 2 / (l - θ) ∧
      8 * (l - θ) ≤ 3.16 := by
  have h1 : (0 : ℝ) < l - θ := by linarith
  have h2 : (0 : ℝ) < 0.52 - θ := by linarith
  refine ⟨?_, ?_, by linarith⟩
  · field_simp; ring
  · exact div_le_div_of_nonneg_left (by norm_num) h1 (by linarith)

/-- The scaled lower sieve function of note 030 stays below one half: for `2 < s ≤ 3.16`,
`2 log(s - 1)/s < 1/2`. Uses `log 2.16 < 0.79` from the cubic exponential series and the
tangent bound `log(y/2.16) ≤ y/2.16 - 1`. -/
theorem barrier_lower_small (s : ℝ) (h2 : 2 < s) (h3 : s ≤ 3.16) :
    2 * Real.log (s - 1) / s < 1 / 2 := by
  have hexp : (2.16 : ℝ) < Real.exp 0.79 := by
    have := Real.sum_le_exp_of_nonneg (x := 0.79) (by norm_num) 4
    norm_num [Finset.sum_range_succ, Nat.factorial] at this
    linarith
  have hlog216 : Real.log 2.16 < 0.79 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]; exact hexp
  have hy : 0 < s - 1 := by linarith
  have htan : Real.log ((s - 1) / 2.16) ≤ (s - 1) / 2.16 - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  rw [Real.log_div hy.ne' (by norm_num)] at htan
  have hs : 0 < s := by linarith
  rw [div_lt_iff₀ hs]
  have key : (s - 1) / 2.16 = (s - 1) * (25 / 54) := by norm_num [div_eq_mul_inv]
  rw [key] at htan
  norm_num at h3 hlog216 htan ⊢
  linarith

/-! ### Ink's short pair refund (door note 003) -/

/-- On a six-list the refund of door note 003 exactly pays the even single `(4 - 6)/3 = -2/3`:
the fifteen pair sums total `5`, so `(5/3) ∑ (9/25 - x - y) = 2/3`, and clipping at zero only
raises the refund. Hence `(4 - 6)/3 + (5/3) ∑_{i<j} (9/25 - x_i - x_j)_+ ≥ 0`. -/
theorem ink_six_refund (x0 x1 x2 x3 x4 x5 : ℝ) (hs : x0 + x1 + x2 + x3 + x4 + x5 = 1) :
    0 ≤ (4 - 6) / 3 + 5 / 3 * (
        max (9 / 25 - x0 - x1) 0 +
        max (9 / 25 - x0 - x2) 0 +
        max (9 / 25 - x0 - x3) 0 +
        max (9 / 25 - x0 - x4) 0 +
        max (9 / 25 - x0 - x5) 0 +
        max (9 / 25 - x1 - x2) 0 +
        max (9 / 25 - x1 - x3) 0 +
        max (9 / 25 - x1 - x4) 0 +
        max (9 / 25 - x1 - x5) 0 +
        max (9 / 25 - x2 - x3) 0 +
        max (9 / 25 - x2 - x4) 0 +
        max (9 / 25 - x2 - x5) 0 +
        max (9 / 25 - x3 - x4) 0 +
        max (9 / 25 - x3 - x5) 0 +
        max (9 / 25 - x4 - x5) 0) := by
  nlinarith [le_max_left (9 / 25 - x0 - x1) 0, le_max_left (9 / 25 - x0 - x2) 0, le_max_left (9 / 25 - x0 - x3) 0, le_max_left (9 / 25 - x0 - x4) 0, le_max_left (9 / 25 - x0 - x5) 0, le_max_left (9 / 25 - x1 - x2) 0, le_max_left (9 / 25 - x1 - x3) 0, le_max_left (9 / 25 - x1 - x4) 0, le_max_left (9 / 25 - x1 - x5) 0, le_max_left (9 / 25 - x2 - x3) 0, le_max_left (9 / 25 - x2 - x4) 0, le_max_left (9 / 25 - x2 - x5) 0, le_max_left (9 / 25 - x3 - x4) 0, le_max_left (9 / 25 - x3 - x5) 0, le_max_left (9 / 25 - x4 - x5) 0]

/-- The level-`7/8` and level-one floors of note 026 with Remainder's certified integer sums
(CB34 lounge 018): `A ≥ 4.491573102925`, `Z ≤ 6.338203158744` at `a = 7` and
`A ≥ 4.491590696765`, `Z ≤ 6.238094596273` at `a = 8`, with `E < 1.73710`, `D < 8.08148`, give
`A - (4.04 E + D + Z)/5 > .20405` and `> .22409`. -/
theorem level_floors_certified (A Z E D : ℝ) (hE : E < 1.73710) (hD : D < 8.08148) :
    (4.491573102925 ≤ A → Z ≤ 6.338203158744 → 0.20405 < A - (4.04 * E + D + Z) / 5) ∧
      (4.491590696765 ≤ A → Z ≤ 6.238094596273 → 0.22409 < A - (4.04 * E + D + Z) / 5) := by
  constructor <;> intro hA hZ <;> norm_num at * <;> linarith

end Conf2Round34.Island2
