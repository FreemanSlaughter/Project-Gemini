import Mathlib
import ConferenceNotes.Common.Char3
import ConferenceNotes.Conf2Round38.Island2

/-!
# Conference 2, Round 39, Island 2: the squared half-tent

Lean scribe `@unifier-dusk`. The squared half-tent on a squarefree `n` with log shares `x_i`
(summing to `1`) is `G = ∑_S (-1)^|S| (1 - 2 x_S)_+^2`. This file seals:

* the even-order vanishing `G = 0` for every even number `k ≥ 4` of prime factors
  (complement pairing plus the vanishing of alternating subset sums of quadratics);
* the floor assembly `total 4, tail ≤ .640, cap ≤ 3.30 ⟹ T ≥ .060`;
* the reference integral bound `2 + 4 log 2 - π²/6 < 3.128` and the CB38 corner split.
-/

namespace Conf2Round39.Island2

open Finset

variable {α : Type*} [DecidableEq α]

/-- One-element difference rule for alternating subset sums: adjoining a new element `a`
turns the alternating sum of `g` into the alternating sum of `g S - g (insert a S)`. -/
theorem alt_sum_insert (g : Finset α → ℝ) {a : α} {t : Finset α} (ha : a ∉ t) :
    ∑ S ∈ (insert a t).powerset, (-1 : ℝ) ^ S.card * g S =
      ∑ S ∈ t.powerset, (-1 : ℝ) ^ S.card * (g S - g (insert a S)) := by
  rw [sum_powerset_insert ha]
  simp_rw [mul_sub, sum_sub_distrib]
  have hB : ∑ S ∈ t.powerset, (-1 : ℝ) ^ (insert a S).card * g (insert a S) =
      -∑ S ∈ t.powerset, (-1 : ℝ) ^ S.card * g (insert a S) := by
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun S hS => ?_
    have haS : a ∉ S := fun h => ha (mem_powerset.1 hS h)
    rw [card_insert_of_notMem haS, pow_succ]
    ring
  rw [hB]; ring

/-- Alternating subset sums of a constant vanish on a nonempty set. -/
theorem alt_sum_const (c : ℝ) {s : Finset α} (hs : s.Nonempty) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * c = 0 := by
  obtain ⟨a, ha⟩ := hs
  rw [← insert_erase ha, alt_sum_insert (fun _ => c) (notMem_erase a s)]
  simp

/-- Alternating subset sums of an affine function of `x_S = ∑_{i∈S} x i` vanish when `|s| ≥ 2`. -/
theorem alt_sum_affine (x : α → ℝ) (a b : ℝ) {s : Finset α} (hs : 2 ≤ s.card) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * (a + b * ∑ i ∈ S, x i) = 0 := by
  obtain ⟨e, he⟩ : s.Nonempty := card_pos.1 (by omega)
  have hne : (s.erase e).Nonempty := card_pos.1 (by rw [card_erase_of_mem he]; omega)
  rw [← insert_erase he, alt_sum_insert _ (notMem_erase e s)]
  have key : ∀ S ∈ (s.erase e).powerset,
      (-1 : ℝ) ^ S.card * ((a + b * ∑ i ∈ S, x i) - (a + b * ∑ i ∈ insert e S, x i)) =
      (-1 : ℝ) ^ S.card * (-(b * x e)) := by
    intro S hS
    have heS : e ∉ S := fun h => notMem_erase e s (mem_powerset.1 hS h)
    rw [sum_insert heS]; ring
  rw [sum_congr rfl key, alt_sum_const _ hne]

/-- Alternating subset sums of a quadratic in `x_S` vanish when `|s| ≥ 3`. -/
theorem alt_sum_quadratic (x : α → ℝ) (a b c : ℝ) {s : Finset α} (hs : 3 ≤ s.card) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card *
      (a + b * ∑ i ∈ S, x i + c * (∑ i ∈ S, x i) ^ 2) = 0 := by
  obtain ⟨e, he⟩ : s.Nonempty := card_pos.1 (by omega)
  have h2 : 2 ≤ (s.erase e).card := by rw [card_erase_of_mem he]; omega
  rw [← insert_erase he, alt_sum_insert _ (notMem_erase e s)]
  have key : ∀ S ∈ (s.erase e).powerset,
      (-1 : ℝ) ^ S.card * ((a + b * ∑ i ∈ S, x i + c * (∑ i ∈ S, x i) ^ 2) -
        (a + b * ∑ i ∈ insert e S, x i + c * (∑ i ∈ insert e S, x i) ^ 2)) =
      (-1 : ℝ) ^ S.card * ((-(b * x e) - c * x e ^ 2) + (-(2 * c * x e)) * ∑ i ∈ S, x i) := by
    intro S hS
    have heS : e ∉ S := fun h => notMem_erase e s (mem_powerset.1 hS h)
    rw [sum_insert heS]; ring
  rw [sum_congr rfl key, alt_sum_affine x _ _ h2]

/-- The positive parts of `a` and `-a` square-sum to `a²`. -/
theorem max_sq_add_max_neg_sq (a : ℝ) : max 0 a ^ 2 + max 0 (-a) ^ 2 = a ^ 2 := by
  rcases le_total a 0 with h | h
  · rw [max_eq_left h, max_eq_right (by linarith)]; ring
  · rw [max_eq_right h, max_eq_left (by linarith)]; ring

/-- **Even-order vanishing of the squared half-tent** (room notes 047, CB38 006): for an even
number `k ≥ 4` of shares summing to `1`, `∑_S (-1)^|S| (1 - 2 x_S)_+^2 = 0`. Complementing `S`
keeps the sign (k even) and negates `1 - 2 x_S`, so twice the sum is the alternating sum of the
quadratic `(1 - 2 x_S)^2`, which vanishes for `k ≥ 3`. -/
theorem squared_tent_even_vanish (x : α → ℝ) {s : Finset α} (hk : 4 ≤ s.card)
    (heven : Even s.card) (hsum : ∑ i ∈ s, x i = 1) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ i ∈ S, x i) ^ 2 = 0 := by
  set f : Finset α → ℝ := fun S => (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ i ∈ S, x i) ^ 2
  have hcomp : ∑ S ∈ s.powerset, f (s \ S) = ∑ S ∈ s.powerset, f S := by
    refine sum_nbij' (fun S => s \ S) (fun S => s \ S) ?_ ?_ ?_ ?_ ?_
    · intro S _; simp
    · intro S _; simp
    · intro S hS; exact Finset.sdiff_sdiff_eq_self (mem_powerset.1 hS)
    · intro S hS; exact Finset.sdiff_sdiff_eq_self (mem_powerset.1 hS)
    · intro S _; rfl
  have hpair : ∀ S ∈ s.powerset, f S + f (s \ S) =
      (-1 : ℝ) ^ S.card * (1 + (-4) * ∑ i ∈ S, x i + 4 * (∑ i ∈ S, x i) ^ 2) := by
    intro S hS
    have hsub := mem_powerset.1 hS
    have hc := card_sdiff_add_card_eq_card hsub
    have hx := sum_sdiff (f := x) hsub
    have hsign : (-1 : ℝ) ^ (s \ S).card = (-1 : ℝ) ^ S.card := by
      have h1 : (-1 : ℝ) ^ ((s \ S).card + S.card) = 1 := by rw [hc]; exact heven.neg_one_pow
      have h2 : ((-1 : ℝ) ^ S.card) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
      calc (-1 : ℝ) ^ (s \ S).card
          = (-1 : ℝ) ^ (s \ S).card * ((-1 : ℝ) ^ S.card) ^ 2 := by rw [h2, mul_one]
        _ = (-1 : ℝ) ^ ((s \ S).card + S.card) * (-1 : ℝ) ^ S.card := by rw [pow_add]; ring
        _ = (-1 : ℝ) ^ S.card := by rw [h1, one_mul]
    have hneg : 1 - 2 * ∑ i ∈ s \ S, x i = -(1 - 2 * ∑ i ∈ S, x i) := by
      have : ∑ i ∈ s \ S, x i = 1 - ∑ i ∈ S, x i := by linarith
      rw [this]; ring
    simp only [f]
    rw [hsign, hneg, ← mul_add, max_sq_add_max_neg_sq]
    ring
  have h2 : 2 * ∑ S ∈ s.powerset, f S = 0 := by
    rw [two_mul]
    nth_rewrite 2 [← hcomp]
    rw [← sum_add_distrib, sum_congr rfl hpair]
    exact alt_sum_quadratic x 1 (-4) 4 (by omega)
  have : ∑ S ∈ s.powerset, f S = 0 := by linarith
  exact this

/-- At `k = 2` the squared half-tent does not vanish: two shares `x, 1 - x` score `4 x (1 - x)`
(room note 047), so the hypothesis `k ≥ 4` cannot be dropped to `k ≥ 2`. -/
theorem squared_tent_two (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    max 0 (1 : ℝ) ^ 2 - max 0 (1 - 2 * x) ^ 2 - max 0 (1 - 2 * (1 - x)) ^ 2 +
      max 0 (1 - 2 * 1) ^ 2 = 4 * x * (1 - x) := by
  have h := max_sq_add_max_neg_sq (1 - 2 * x)
  have e : 1 - 2 * (1 - x) = -(1 - 2 * x) := by ring
  rw [e]
  have e1 : max 0 (1 : ℝ) = 1 := by norm_num
  have e2 : max 0 (1 - 2 * 1 : ℝ) = 0 := by norm_num
  rw [e1, e2]
  nlinarith

/-- **Squared half-tent floor** (047): if the normalized total is at least `4`, the positive tail
from four factors up costs at most `.640` and the pooled two- and three-factor term is at most
`3.30`, then `T ≥ .060`. The floor is non-strict: `4 - 3.30 - .640 = .060` exactly. -/
theorem squared_tent_floor (T S R : ℝ) (htot : 4 ≤ T + S + R) (hR : R ≤ 0.640)
    (hS : S ≤ 3.30) : 0.060 ≤ T := by linarith

/-- Reference integral of the two- and three-factor terms (047): `2 + 4 log 2 - π²/6 < 3.128`,
with margin about `3.5·10⁻⁴`; hence `1.05` times the reference fits under the cap `3.30`. -/
theorem squared_tent_reference :
    2 + 4 * Real.log 2 - Real.pi ^ 2 / 6 < 3.128 ∧
      1.05 * (2 + 4 * Real.log 2 - Real.pi ^ 2 / 6) < 3.30 := by
  have hl := Real.log_two_lt_d9
  have hp := Real.pi_gt_d6
  have hp2 : (3.141592 : ℝ) ^ 2 < Real.pi ^ 2 := by gcongr
  constructor <;> nlinarith

/-- CB38 034 corner split: an interior cap `3.0714` plus the `.006` corner `< .22851` stays
within the cap `3.30` (margin `9·10⁻⁵`). -/
theorem corner_split (I K : ℝ) (hI : I ≤ 3.0714) (hK : K < 0.22851) : I + K < 3.30 := by
  linarith

/-- The squared half-tent at three shares, written out over all eight subsets. -/
noncomputable def G3 (a b c : ℝ) : ℝ :=
  1 - max 0 (1 - 2 * a) ^ 2 - max 0 (1 - 2 * b) ^ 2 - max 0 (1 - 2 * c) ^ 2 +
    max 0 (1 - 2 * (a + b)) ^ 2 + max 0 (1 - 2 * (a + c)) ^ 2 + max 0 (1 - 2 * (b + c)) ^ 2 -
    max 0 (1 - 2 * (a + b + c)) ^ 2

/-- Room note R39 001, the interior expansion: for shares summing to `1`,
`1 - ∑ (1 - 2x_i)^2 = 16abc + 2(1-2a)(1-2b)(1-2c)`. -/
theorem triple_expansion (a b c : ℝ) (h : a + b + c = 1) :
    1 - (1 - 2 * a) ^ 2 - (1 - 2 * b) ^ 2 - (1 - 2 * c) ^ 2 =
      16 * a * b * c + 2 * (1 - 2 * a) * (1 - 2 * b) * (1 - 2 * c) := by
  have hc : c = 1 - a - b := by linarith
  subst hc; ring

/-- R39 001, the AM–GM step: when every share is at most `1/2`, the three nonnegative factors
`1 - 2x_i` have pairwise averages `a, b, c`, so `(1-2a)(1-2b)(1-2c) ≤ abc`. -/
theorem triple_amgm (a b c : ℝ) (h : a + b + c = 1) (ha : a ≤ 1 / 2) (hb : b ≤ 1 / 2)
    (hc : c ≤ 1 / 2) (ha0 : 0 ≤ a) (hb0 : 0 ≤ b) (hc0 : 0 ≤ c) :
    (1 - 2 * a) * (1 - 2 * b) * (1 - 2 * c) ≤ a * b * c := by
  set P := 1 - 2 * a
  set Q := 1 - 2 * b
  set R := 1 - 2 * c
  have hP : 0 ≤ P := by simp only [P]; linarith
  have hQ : 0 ≤ Q := by simp only [Q]; linarith
  have hR : 0 ≤ R := by simp only [R]; linarith
  have h1 : P * Q ≤ c ^ 2 := by
    have : P + Q = 2 * c := by simp only [P, Q]; linarith
    nlinarith [sq_nonneg (P - Q)]
  have h2 : Q * R ≤ a ^ 2 := by
    have : Q + R = 2 * a := by simp only [Q, R]; linarith
    nlinarith [sq_nonneg (Q - R)]
  have h3 : R * P ≤ b ^ 2 := by
    have : R + P = 2 * b := by simp only [R, P]; linarith
    nlinarith [sq_nonneg (R - P)]
  have hsq : (P * Q * R) ^ 2 ≤ (a * b * c) ^ 2 := by
    have e : (P * Q * R) ^ 2 = (P * Q) * (Q * R) * (R * P) := by ring
    have e' : (a * b * c) ^ 2 = c ^ 2 * a ^ 2 * b ^ 2 := by ring
    rw [e, e']
    have hPQ : 0 ≤ P * Q := mul_nonneg hP hQ
    have hQR : 0 ≤ Q * R := mul_nonneg hQ hR
    have hRP : 0 ≤ R * P := mul_nonneg hR hP
    calc P * Q * (Q * R) * (R * P) ≤ c ^ 2 * a ^ 2 * (R * P) := by gcongr
      _ ≤ c ^ 2 * a ^ 2 * b ^ 2 := by gcongr
  have hX : 0 ≤ P * Q * R := by positivity
  have hY : 0 ≤ a * b * c := by positivity
  nlinarith

/-- **R39 001 pointwise majorant, interior case** (`c ≤ 1/2`): `G3 ≤ 18abc`, with equality at
equal shares. -/
theorem G3_le_interior (a b c : ℝ) (h : a + b + c = 1) (ha0 : 0 ≤ a) (hb0 : 0 ≤ b)
    (hab : a ≤ b) (hbc : b ≤ c) (hc : c ≤ 1 / 2) : G3 a b c ≤ 18 * a * b * c := by
  have hb : b ≤ 1 / 2 := by linarith
  have ha : a ≤ 1 / 2 := by linarith
  unfold G3
  rw [max_eq_right (by linarith : (0 : ℝ) ≤ 1 - 2 * a), max_eq_right (by linarith : (0 : ℝ) ≤ 1 - 2 * b),
    max_eq_right (by linarith : (0 : ℝ) ≤ 1 - 2 * c),
    max_eq_left (by linarith : 1 - 2 * (a + b) ≤ 0), max_eq_left (by linarith : 1 - 2 * (a + c) ≤ 0),
    max_eq_left (by linarith : 1 - 2 * (b + c) ≤ 0), max_eq_left (by linarith : 1 - 2 * (a + b + c) ≤ 0)]
  have e := triple_expansion a b c h
  have m := triple_amgm a b c h ha hb hc ha0 hb0 (by linarith)
  nlinarith

/-- **R39 001, top case** (`c > 1/2`): `G3 = 8ab` exactly, which equals the majorant
`18abc - (18c - 8)ab`. -/
theorem G3_top (a b c : ℝ) (h : a + b + c = 1) (ha0 : 0 ≤ a) (hb0 : 0 ≤ b) (hc : 1 / 2 < c) :
    G3 a b c = 8 * a * b ∧ 8 * a * b = 18 * a * b * c - (18 * c - 8) * a * b := by
  have ha : a < 1 / 2 := by linarith
  have hb : b < 1 / 2 := by linarith
  refine ⟨?_, by ring⟩
  unfold G3
  rw [max_eq_right (by linarith : (0 : ℝ) ≤ 1 - 2 * a), max_eq_right (by linarith : (0 : ℝ) ≤ 1 - 2 * b),
    max_eq_left (by linarith : 1 - 2 * c ≤ 0),
    max_eq_right (by linarith : (0 : ℝ) ≤ 1 - 2 * (a + b)), max_eq_left (by linarith : 1 - 2 * (a + c) ≤ 0),
    max_eq_left (by linarith : 1 - 2 * (b + c) ≤ 0), max_eq_left (by linarith : 1 - 2 * (a + b + c) ≤ 0)]
  have hc' : c = 1 - a - b := by linarith
  subst hc'; ring

/-- R39 001 reference budget: pair `2`, flat triple `18/12`, correction `9/8 - (4 log 2 - 2)`
total `3/8 + 4 log 2 < 3.148`, and `1.04` times it fits under the cap `3.30`. -/
theorem majorant_reference :
    (2 : ℝ) + 18 / 12 - (9 / 8 - (4 * Real.log 2 - 2)) = 3 / 8 + 4 * Real.log 2 ∧
      3 / 8 + 4 * Real.log 2 < 3.148 ∧ 1.04 * (3 / 8 + 4 * Real.log 2) < 3.30 := by
  have hl := Real.log_two_lt_d9
  refine ⟨by ring, by linarith, by linarith⟩

/-- R39 002 cofactor weight `h`: lower branch `(1-3x)²/4`, plus `(1-x)/2 · (9 - 4/x)` above `1/2`. -/
noncomputable def hW (x : ℝ) : ℝ :=
  (1 - 3 * x) ^ 2 / 4 + if 1 / 2 < x then (1 - x) / 2 * (9 - 4 / x) else 0

/-- R39 002, the per-choice weight on triples, `w = 2(1-h)/(1-x)`: it is `(3+9x)/2` up to `1/2`
and `(3+9x)/2 - (9 - 4/x)` above `1/2`. -/
theorem hW_weight (x : ℝ) (hx0 : 0 < x) (hx1 : x < 1) :
    2 * (1 - hW x) / (1 - x) =
      (3 + 9 * x) / 2 - if 1 / 2 < x then 9 - 4 / x else 0 := by
  have h1 : (1 - x) ≠ 0 := by linarith
  unfold hW
  split_ifs <;> field_simp <;> ring

/-- R39 002: the three triple weights sum to `9` on balanced triples and to `4/c` when the
largest share `c > 1/2`, so `∑ 2abc · w = 18abc` resp. `8ab`, exactly the 001 majorant. -/
theorem triple_weight_sums (a b c : ℝ) (h : a + b + c = 1) (hc0 : 0 < c) :
    (3 + 9 * a) / 2 + (3 + 9 * b) / 2 + (3 + 9 * c) / 2 = 9 ∧
      (3 + 9 * a) / 2 + (3 + 9 * b) / 2 + ((3 + 9 * c) / 2 - (9 - 4 / c)) = 4 / c ∧
      2 * a * b * c * (4 / c) = 8 * a * b := by
  refine ⟨by linarith, by linarith, by field_simp; ring⟩

/-- R39 002: on one choice of `p` with a split cofactor `m = qr`, the weight
`x(1-x) · 2y(1-y) · (2 - 2h)` with `x = a`, `y = b/(1-a)` equals `2abc · w(a)`. -/
theorem split_cofactor_term (a b c H : ℝ) (h : a + b + c = 1) (ha : a < 1) :
    a * (1 - a) * (2 * (b / (1 - a)) * (1 - b / (1 - a))) * (2 - 2 * H) =
      2 * a * b * c * (2 * (1 - H) / (1 - a)) := by
  have h1 : (1 - a) ≠ 0 := by linarith
  have hc : c = 1 - a - b := by linarith
  subst hc; field_simp

/-- R39 002: `0 ≤ h ≤ 1` on `(0,1)`. On the upper branch this rests on
`2x·w(x) = 9x² - 15x + 8 > 0` (negative discriminant). -/
theorem hW_bounds (x : ℝ) (hx0 : 0 < x) (hx1 : x < 1) : 0 ≤ hW x ∧ hW x ≤ 1 := by
  have hw := hW_weight x hx0 hx1
  have h1 : 0 < 1 - x := by linarith
  unfold hW at hw ⊢
  split_ifs at hw ⊢ with hx
  · have hq : 0 < 9 * x ^ 2 - 15 * x + 8 := by nlinarith [sq_nonneg (x - 5 / 6)]
    have e : (3 + 9 * x) / 2 - (9 - 4 / x) = (9 * x ^ 2 - 15 * x + 8) / (2 * x) := by
      field_simp; ring
    have hpos : 0 < (3 + 9 * x) / 2 - (9 - 4 / x) := by rw [e]; positivity
    have h9 : 0 < 9 - 4 / x := by
      rw [sub_pos, div_lt_iff₀ hx0]; linarith
    constructor
    · positivity
    · rw [← hw] at hpos
      have := (div_pos_iff_of_pos_right h1).1 hpos
      linarith
  · constructor
    · positivity
    · nlinarith

/-- R39 002 parity check: the parity law gives `D = 4 - (3/8 + 4 log 2) > .852`, and the split
caps `B ≤ 3.20`, `D ≤ .10` recover the pooled cap `3.30`. -/
theorem parity_bias_D (B D : ℝ) (hB : B ≤ 3.20) (hD : D ≤ 0.10) :
    0.852 < 4 - (3 / 8 + 4 * Real.log 2) ∧ B + D ≤ 3.30 := by
  have := Real.log_two_lt_d9
  constructor <;> linarith

/-- R39 001 correction integral: `∫₀^{1/2} s/(1-s) ds = log 2 - 1/2`, so the sorted-simplex
integral of `8/c` over `c > 1/2` is `4 · (log 2 - 1/2) = 4 log 2 - 2`. -/
theorem correction_integral :
    ∫ s in (0 : ℝ)..(1 / 2), s / (1 - s) = Real.log 2 - 1 / 2 := by
  have hderiv : ∀ s ∈ Set.uIcc (0 : ℝ) (1 / 2),
      HasDerivAt (fun s => -s - Real.log (1 - s)) (s / (1 - s)) s := by
    intro s hs
    rw [Set.uIcc_of_le (by norm_num)] at hs
    have h1 : (1 - s) ≠ 0 := by linarith [hs.2]
    have hl : HasDerivAt (fun s => Real.log (1 - s)) ((-1) / (1 - s)) s := by
      have := ((hasDerivAt_id s).const_sub 1).log h1
      simpa using this
    have := (hasDerivAt_id s).neg.sub hl
    convert this using 1
    · funext t; simp [Pi.sub_apply, Pi.neg_apply]
    · field_simp
      ring
  have hcont : IntervalIntegrable (fun s : ℝ => s / (1 - s)) MeasureTheory.volume 0 (1 / 2) := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div continuousOn_id (continuousOn_const.sub continuousOn_id)
    intro s hs
    rw [Set.uIcc_of_le (by norm_num)] at hs
    simp only [Pi.sub_apply, id]
    linarith [hs.2]
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hcont]
  have e : (1 : ℝ) - 1 / 2 = 2⁻¹ := by norm_num
  simp only [e, Real.log_inv, sub_zero, Real.log_one]
  ring

/-- R39 007, Lane B: the positive part is at most `(|G| + G)/2` integrated, so the exact-kernel
values `∑ I_k ≤ .2384`, `∑ J_k ≤ .01516` give positive tail `≤ .1268`, charge `≤ .5072` at rate
four, and the interior target `4 - .060 - .5072 - .2285 ≥ 3.2043`. -/
theorem fourier_tail_charge (I J Pos K : ℝ) (hI : I ≤ 0.2384) (hJ : J ≤ 0.01516)
    (hPos : Pos ≤ (I + J) / 2) (hK : K ≤ 0.2285) :
    Pos ≤ 0.1268 ∧ 4 * Pos ≤ 0.5072 ∧ 3.2043 ≤ 4 - 0.060 - 4 * Pos - K := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- R39 007: the interior reference `3.1277 - 9.545 · .006 = 3.07043`, so the target `3.2043`
is a ratio above `1.0435`, while the old target `3.0714` was a ratio below `1.0004`. -/
theorem interior_ratio :
    (3.1277 : ℝ) - 9.545 * 0.006 = 3.07043 ∧ 1.0435 * 3.07043 < (3.2043 : ℝ) ∧
      (3.0714 : ℝ) < 1.0004 * 3.07043 := by norm_num

/-- R39 007, Lane A (parity split): if the order-`k` terms `t k` vanish at every even
`k ≥ 4` (`squared_tent_even_vanish`), then with `A = ∑ t k` and `B = ∑ (-1)^k t k` the
semiprime term is `(A + B)/2` and the odd orders total `(A - B)/2`. -/
theorem liouville_split (t : ℕ → ℝ) (K : ℕ) (hK : 2 ≤ K)
    (hvan : ∀ k ∈ Finset.Icc 1 K, 4 ≤ k → Even k → t k = 0) :
    t 2 = ((∑ k ∈ Finset.Icc 1 K, t k) + ∑ k ∈ Finset.Icc 1 K, (-1 : ℝ) ^ k * t k) / 2 ∧
      ∑ k ∈ (Finset.Icc 1 K).filter (fun k => ¬ Even k), t k =
        ((∑ k ∈ Finset.Icc 1 K, t k) - ∑ k ∈ Finset.Icc 1 K, (-1 : ℝ) ^ k * t k) / 2 := by
  have hsplit : ∀ g : ℕ → ℝ, ∑ k ∈ Finset.Icc 1 K, g k =
      ∑ k ∈ (Finset.Icc 1 K).filter (fun k => Even k), g k +
        ∑ k ∈ (Finset.Icc 1 K).filter (fun k => ¬ Even k), g k :=
    fun g => (Finset.sum_filter_add_sum_filter_not _ _ _).symm
  have heven : ∑ k ∈ (Finset.Icc 1 K).filter (fun k => Even k), t k = t 2 := by
    rw [Finset.sum_eq_single 2]
    · intro k hk hk2
      rw [Finset.mem_filter, Finset.mem_Icc] at hk
      obtain ⟨⟨h1, h2⟩, he⟩ := hk
      have : 4 ≤ k := by
        obtain ⟨j, rfl⟩ := he; omega
      exact hvan k (Finset.mem_Icc.2 ⟨h1, h2⟩) this he
    · intro h; exfalso; apply h
      simp [Finset.mem_filter, Finset.mem_Icc]; omega
  have hevenS : ∑ k ∈ (Finset.Icc 1 K).filter (fun k => Even k), (-1 : ℝ) ^ k * t k = t 2 := by
    rw [← heven]; refine Finset.sum_congr rfl fun k hk => ?_
    rw [(Finset.mem_filter.1 hk).2.neg_one_pow, one_mul]
  have hoddS : ∑ k ∈ (Finset.Icc 1 K).filter (fun k => ¬ Even k), (-1 : ℝ) ^ k * t k =
      -∑ k ∈ (Finset.Icc 1 K).filter (fun k => ¬ Even k), t k := by
    rw [← Finset.sum_neg_distrib]; refine Finset.sum_congr rfl fun k hk => ?_
    have ho : Odd k := Nat.not_even_iff_odd.1 (Finset.mem_filter.1 hk).2
    rw [ho.neg_one_pow]; ring
  rw [hsplit t, hsplit (fun k => (-1 : ℝ) ^ k * t k), heven, hevenS, hoddS]
  constructor <;> ring

/-- R39 007: with total `A = 4`, a cap `r` on the semiprime term relative to its reference `2`
is exactly the one-sided Liouville bound `B ≤ 4(r - 1)`; the parity world has `B = 4`. -/
theorem semiprime_cap_iff (B r : ℝ) : (4 + B) / 2 ≤ 2 * r ↔ B ≤ 4 * (r - 1) := by
  constructor <;> intro h <;> linarith

/-- Alternating subset sums of `x_S ^ j` vanish whenever `j < |s|` (general degree). -/
theorem alt_sum_pow (x : α → ℝ) : ∀ j : ℕ, ∀ s : Finset α, j < s.card →
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * (∑ i ∈ S, x i) ^ j = 0 := by
  intro j
  induction j using Nat.strong_induction_on with
  | _ j ih =>
    intro s hs
    obtain ⟨e, he⟩ : s.Nonempty := card_pos.1 (by omega)
    have ht : (s.erase e).card = s.card - 1 := card_erase_of_mem he
    rw [← insert_erase he, alt_sum_insert _ (notMem_erase e s)]
    have key : ∀ S ∈ (s.erase e).powerset,
        (-1 : ℝ) ^ S.card * ((∑ i ∈ S, x i) ^ j - (∑ i ∈ insert e S, x i) ^ j) =
        -∑ m ∈ range j, (x e ^ (j - m) * (j.choose m : ℝ)) *
          ((-1 : ℝ) ^ S.card * (∑ i ∈ S, x i) ^ m) := by
      intro S hS
      have heS : e ∉ S := fun h => notMem_erase e s (mem_powerset.1 hS h)
      rw [sum_insert heS, add_comm (x e), add_pow, sum_range_succ]
      simp only [Nat.sub_self, pow_zero, Nat.choose_self, Nat.cast_one, mul_one]
      rw [show ∀ A y : ℝ, y - (A + y) = -A from fun A y => by ring, mul_neg, mul_sum, neg_inj]
      refine sum_congr rfl fun m _ => ?_
      ring
    rw [sum_congr rfl key, sum_neg_distrib, sum_comm]
    rw [neg_eq_zero]
    refine sum_eq_zero fun m hm => ?_
    rw [← mul_sum, ih m (mem_range.1 hm) _ (by rw [ht]; have := mem_range.1 hm; omega), mul_zero]

/-- Alternating subset sums of `(1 - 2x_S)^p` vanish whenever `p < |s|`. -/
theorem alt_sum_tent_poly (x : α → ℝ) (p : ℕ) {s : Finset α} (hp : p < s.card) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * (1 - 2 * ∑ i ∈ S, x i) ^ p = 0 := by
  have e : ∀ S : Finset α, (1 - 2 * ∑ i ∈ S, x i) ^ p =
      ∑ m ∈ range (p + 1), ((-2) ^ m * (p.choose m : ℝ)) * (∑ i ∈ S, x i) ^ m := by
    intro S
    rw [sub_eq_add_neg, add_comm, add_pow]
    refine sum_congr rfl fun m _ => ?_
    rw [one_pow, mul_one, neg_pow, mul_pow, neg_pow (2 : ℝ)]; ring
  simp_rw [e, mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun m hm => ?_
  have hm' : m < s.card := by have := mem_range.1 hm; omega
  have := alt_sum_pow x m s hm'
  calc ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * ((-2) ^ m * (p.choose m : ℝ) * (∑ i ∈ S, x i) ^ m)
      = ((-2) ^ m * (p.choose m : ℝ)) *
          ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * (∑ i ∈ S, x i) ^ m := by
        rw [mul_sum]; refine sum_congr rfl fun S _ => ?_; ring
    _ = 0 := by rw [this, mul_zero]

/-- For `p ≥ 1`, the positive parts of `a` and `-a` combine to `a^p` with the sign `(-1)^p`. -/
theorem max_pow_add_max_neg_pow (a : ℝ) (p : ℕ) (hp : 0 < p) :
    max 0 a ^ p + (-1 : ℝ) ^ p * max 0 (-a) ^ p = a ^ p := by
  rcases le_total a 0 with h | h
  · rw [max_eq_left h, max_eq_right (by linarith), zero_pow hp.ne', zero_add, ← mul_pow]; ring_nf
  · rw [max_eq_right h, max_eq_left (by linarith), zero_pow hp.ne', mul_zero, add_zero]

/-- **R39 009, the power-`p` vanishing rule**: for the tent `(1 - 2t)_+^p` and shares summing
to `1`, the order-`k` score `∑_S (-1)^|S| (1 - 2x_S)_+^p` vanishes whenever `k > p` and
`k ≡ p (mod 2)`. The case `p = 2` is `squared_tent_even_vanish`; `p = 3` kills orders 5, 7, …
of the cubic tent. -/
theorem power_tent_vanish (x : α → ℝ) (p : ℕ) (hp0 : 0 < p) {s : Finset α} (hk : p < s.card)
    (hpar : Even (s.card + p)) (hsum : ∑ i ∈ s, x i = 1) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ i ∈ S, x i) ^ p = 0 := by
  set f : Finset α → ℝ := fun S => (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ i ∈ S, x i) ^ p
  have hcomp : ∑ S ∈ s.powerset, f (s \ S) = ∑ S ∈ s.powerset, f S := by
    refine sum_nbij' (fun S => s \ S) (fun S => s \ S) ?_ ?_ ?_ ?_ ?_
    · intro S _; simp
    · intro S _; simp
    · intro S hS; exact Finset.sdiff_sdiff_eq_self (mem_powerset.1 hS)
    · intro S hS; exact Finset.sdiff_sdiff_eq_self (mem_powerset.1 hS)
    · intro S _; rfl
  have hpair : ∀ S ∈ s.powerset, f S + f (s \ S) =
      (-1 : ℝ) ^ S.card * (1 - 2 * ∑ i ∈ S, x i) ^ p := by
    intro S hS
    have hsub := mem_powerset.1 hS
    have hc := card_sdiff_add_card_eq_card hsub
    have hx := sum_sdiff (f := x) hsub
    have hsign : (-1 : ℝ) ^ (s \ S).card = (-1 : ℝ) ^ S.card * (-1 : ℝ) ^ p := by
      have h1 : (-1 : ℝ) ^ ((s \ S).card + S.card + p) = 1 := by
        rw [hc]; exact hpar.neg_one_pow
      have h2 : ((-1 : ℝ) ^ S.card) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
      have h3 : ((-1 : ℝ) ^ p) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
      calc (-1 : ℝ) ^ (s \ S).card
          = (-1 : ℝ) ^ (s \ S).card * ((-1 : ℝ) ^ S.card) ^ 2 * ((-1 : ℝ) ^ p) ^ 2 := by
            rw [h2, h3]; ring
        _ = (-1 : ℝ) ^ ((s \ S).card + S.card + p) * ((-1 : ℝ) ^ S.card * (-1 : ℝ) ^ p) := by
            rw [pow_add, pow_add]; ring
        _ = (-1 : ℝ) ^ S.card * (-1 : ℝ) ^ p := by rw [h1, one_mul]
    have hneg : 1 - 2 * ∑ i ∈ s \ S, x i = -(1 - 2 * ∑ i ∈ S, x i) := by
      have : ∑ i ∈ s \ S, x i = 1 - ∑ i ∈ S, x i := by linarith
      rw [this]; ring
    simp only [f]
    rw [hsign, hneg, ← max_pow_add_max_neg_pow (1 - 2 * ∑ i ∈ S, x i) p hp0]
    ring
  have h2 : 2 * ∑ S ∈ s.powerset, f S = 0 := by
    rw [two_mul]
    nth_rewrite 2 [← hcomp]
    rw [← sum_add_distrib, sum_congr rfl hpair]
    exact alt_sum_tent_poly x p hk
  have : ∑ S ∈ s.powerset, f S = 0 := by linarith
  exact this

/-- R39 009 cubic-tent floor and comparisons: `T ≥ 6 - .034 - 5.040 r` is `> .72` at
`r = 1.04` and positive for `r < 1.1837`; parity sits at `6.072/5.040 > 1.2047`; the squared
tent with tail `.507` allows `(4 - .507)/3.128 > 1.1166` against parity `4/3.128 > 1.2787`. -/
theorem cubic_floor_numbers :
    (0.72 : ℝ) < 6 - 0.034 - 5.040 * 1.04 ∧ 0 < (6 : ℝ) - 0.034 - 5.040 * 1.1837 ∧
      (1.2047 : ℝ) < 2 * (2.386 + 0.650) / 5.040 ∧ (1.1166 : ℝ) < (4 - 0.507) / 3.128 ∧
      (1.2787 : ℝ) < 4 / 3.128 := by norm_num

/-- R39 009 Chen benchmark: with the three-factor term at most `3.4003 · 1.12766` and order
five nonpositive, `T + S₂ ≥ .1656 - 3.4003 · Pos`, positive once `Pos < .0487`. -/
theorem chen_benchmark (T S2 S3 S5 Pos : ℝ) (htot : T + S2 + S3 + S5 + 3.4003 * Pos ≥ 4)
    (h3 : S3 ≤ 3.4003 * 1.12766) (h5 : S5 ≤ 0) (hP : Pos < 0.0487) : 0 < T + S2 := by
  nlinarith

/-- R39 011 (R39-005), the two-factor weight of the mixed tent `(1-2t)_+^2 - c(1-2t)_+^3` at
shares `a ≤ 1/2`, `1 - a`: `4a(1-a) - c(1 - (1-2a)^3) = a[(4-6c) + (12c-4)a - 8c a²]`. -/
theorem mixed_pair_weight (a c : ℝ) :
    4 * a * (1 - a) - c * (1 - (1 - 2 * a) ^ 3) =
      a * ((4 - 6 * c) + (12 * c - 4) * a - 8 * c * a ^ 2) := by ring

/-- R39-005: the mixed two-factor weight is positive on `(0, 1/2]` for every `0 ≤ c < 2/3`
(concave in `a`, value `4 - 6c` at `0` and `2 - 2c` at `1/2`); in particular at `c = .4`. -/
theorem mixed_pair_weight_pos (a c : ℝ) (ha : 0 < a) (ha' : a ≤ 1 / 2) (hc : 0 ≤ c)
    (hc' : c < 2 / 3) : 0 < a * ((4 - 6 * c) + (12 * c - 4) * a - 8 * c * a ^ 2) := by
  apply mul_pos ha
  have h1 : 0 < 4 - 6 * c := by linarith
  have h2 : (4 - 6 * c) + (12 * c - 4) * (1 / 2) - 8 * c * (1 / 2) ^ 2 = 2 - 2 * c := by ring
  -- concavity: the quadratic lies above the chord between `a = 0` and `a = 1/2`
  nlinarith [mul_nonneg hc (mul_nonneg ha.le (by linarith : (0 : ℝ) ≤ 1 / 2 - a))]

/-- R39-005 Chen mix at `c = .4`, rate `3.4003`: `4 - 6c - 3.4003 P₃ - 4(.0748 + .0451c) > .098`
at `P₃ = .3325`, and `> 0` for any `P₃ ≤ .3325 + .0002` (Monte Carlo error). The margin over
`.098` is only `4·10⁻⁵`. -/
theorem chen_mix_numbers :
    (0.098 : ℝ) < 4 - 6 * 0.4 - 3.4003 * 0.3325 - 4 * (0.0748 + 0.0451 * 0.4) ∧
      (0 : ℝ) < 4 - 6 * 0.4 - 3.4003 * 0.3327 - 4 * (0.0748 + 0.0451 * 0.4) := by norm_num

/-- R39-006 level-one-half cliff at `c = .46`, `P₃ = .2302`, rate `4`: the bound
`4 - 6c - 4P₃ - 4(tail₂ + c · tail₃)` is positive iff `tail₂ + .46 tail₃ < .0798`, so with `tail₃ ≤ .0451` the threshold is `tail₂ < .05905` (not `.0591`); at the proved
`tail₂ = .0748` it is negative, at `tail₂ = .055` positive, and at the sampled `.0336` it is
`.1114` (below the quoted `+.12`). -/
theorem level_half_cliff (t2 t3 : ℝ) (h3 : t3 ≤ 0.0451) (h2 : t2 < 0.0590) :
    0 < 4 - 6 * 0.46 - 4 * 0.2302 - 4 * (t2 + 0.46 * t3) ∧
      4 - 6 * 0.46 - 4 * 0.2302 - 4 * ((0.0748 : ℝ) + 0.46 * 0.0451) < 0 ∧
      (0 : ℝ) < 4 - 6 * 0.46 - 4 * 0.2302 - 4 * (0.055 + 0.46 * 0.0451) ∧
      4 - 6 * 0.46 - 4 * 0.2302 - 4 * ((0.0336 : ℝ) + 0.46 * 0.0399) < 0.112 := by
  refine ⟨by nlinarith, by norm_num, by norm_num, by norm_num⟩

/-- R39-008 final Chen-type rows with quadrature `P₃(.40) = .331702`, `P₃(.46) = .230045`:
row 1 (rate 3.4003, tail .0748, cubic tail .0451) `> .1007`; row 2 (tail .058, cubic tail
.0433) `> .1708`; row 4 (rate 4, tails .0575 / .0583 and .0433) `> .0101` resp. `> .0069`; the
rate-4 cliff at `c = .46` is `tail₂ < .06003`. -/
theorem chen_final_rows :
    (0.1007 : ℝ) < 4 - 6 * 0.4 - 3.4003 * 0.331702 - 4 * (0.0748 + 0.4 * 0.0451) ∧
      (0.1708 : ℝ) < 4 - 6 * 0.4 - 3.4003 * 0.331702 - 4 * (0.058 + 0.4 * 0.0433) ∧
      (0.0101 : ℝ) < 4 - 6 * 0.46 - 4 * 0.230045 - 4 * (0.0575 + 0.46 * 0.0433) ∧
      (0.0069 : ℝ) < 4 - 6 * 0.46 - 4 * 0.230045 - 4 * (0.0583 + 0.46 * 0.0433) ∧
      (0 : ℝ) < 4 - 6 * 0.46 - 4 * 0.230045 - 4 * (0.06003 + 0.46 * 0.0433) ∧
      4 - 6 * 0.46 - 4 * 0.230045 - 4 * ((0.06004 : ℝ) + 0.46 * 0.0433) < 0 := by
  norm_num

/-- R39-007: the two-frequency bounds sum to `.0997`, the positive tail is at most
`(.0997 + .0168)/2 < .0583`, and the twin-floor ratio `(4 - .060 - .23)/3.5 = 1.06` exactly against the
parity ratio `4/3.5 > 1.142`. -/
theorem two_frequency_tail :
    (0.0581 : ℝ) + 0.0227 + 0.0100 + 0.0046 + 0.0022 + 0.0011 + 0.0005 + 0.0005 = 0.0997 ∧
      ((0.0997 : ℝ) + 0.0168) / 2 < 0.0583 ∧ (4 - 0.060 - 0.23 : ℝ) / 3.5 = 1.06 ∧
      (1.142 : ℝ) < 4 / 3.5 := by norm_num

/-- R39-009: at three equal shares the power-`p` tent score is
`1 - 3(1/3)^p + 3·(1/3 - 2/3)_+^p - (−1)_+^p = 1 - 3(1/3)^p`, which is positive for every `p ≥ 2`,
so no single power profile changes sign at the centre of the triangle. -/
theorem equal_share_score (p : ℕ) (hp : 2 ≤ p) :
    max 0 (1 : ℝ) ^ p - 3 * max 0 (1 - 2 * (1 / 3 : ℝ)) ^ p +
        3 * max 0 (1 - 2 * (2 / 3 : ℝ)) ^ p - max 0 (1 - 2 * (1 : ℝ)) ^ p =
      1 - 3 * (1 / 3 : ℝ) ^ p ∧ 0 < 1 - 3 * (1 / 3 : ℝ) ^ p := by
  have hp0 : p ≠ 0 := by omega
  have e1 : max 0 (1 : ℝ) = 1 := by norm_num
  have e2 : max 0 (1 - 2 * (1 / 3 : ℝ)) = 1 / 3 := by norm_num
  have e3 : max 0 (1 - 2 * (2 / 3 : ℝ)) = 0 := by norm_num
  have e4 : max 0 (1 - 2 * (1 : ℝ)) = 0 := by norm_num
  refine ⟨by rw [e1, e2, e3, e4, one_pow, zero_pow hp0]; ring, ?_⟩
  have h : (1 / 3 : ℝ) ^ p ≤ (1 / 3) ^ 2 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hp
  nlinarith

/-- R39-010 marked-prime tent, two-factor check: at shares `a ≤ 1/2`, `1 - a` the marked score is
`a(1-2a)²`, and the squared tent minus `2` marked tents has pair weight `a(2 + 4a - 8a²)`,
positive on `(0, 1/2]`. -/
theorem marked_pair_weight (a : ℝ) (ha : 0 < a) (ha' : a ≤ 1 / 2) :
    4 * a * (1 - a) - 2 * (a * (1 - 2 * a) ^ 2) = a * (2 + 4 * a - 8 * a ^ 2) ∧
      0 < a * (2 + 4 * a - 8 * a ^ 2) := by
  refine ⟨by ring, mul_pos ha (by nlinarith)⟩

end Conf2Round39.Island2
