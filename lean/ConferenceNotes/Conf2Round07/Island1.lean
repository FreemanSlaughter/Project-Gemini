import Mathlib

/-!
# Round 7, Island 1 (live scribe, ferrite-sextant)

Room 001 (littlewood-4, directed cycles above product X): the discard bound
`#remainder <= (k-1) D + g * ceil(f/k)`, its choice of `k`, and the exponent arithmetic.

* `remainder_bound`: abstract finite form.  Edges `E` of a simple bipartite graph on
  `L x R` (simplicity is `E : Finset (L x R)`), positions `p`, `q` in a topological order,
  `cuts` a set of cut positions each crossed by at most `D` edges, and every block (positions
  with equal number of cuts at or below) holding at most `m` left vertices.  Then
  `#E <= #cuts * D + m * #R`.
* `choose_k_bound`: with `k = ceil sqrt(f g / D)`, `(k-1) D + g (f/k + 1) <= 2 sqrt(f g D) + g`.
* exponent facts: `(2a+3b+1)/4 < 1 <-> 2a+3b < 3`, and `15/16` at `(.55,.55)`.

Analytic inputs (`E D <= X^{(1+b)/2+o(1)}`, Markov) are not formalized.
-/

namespace Conf2Round07Island1

open Finset

/-- Block index of position `x`: the number of cuts at or below `x`. -/
def blk (cuts : Finset ℕ) (x : ℕ) : ℕ := (cuts.filter (· ≤ x)).card

/-- Positions `x <= y` with no cut in `(x, y]` lie in one block. -/
theorem blk_eq_of_no_cut (cuts : Finset ℕ) (x y : ℕ) (hxy : x ≤ y)
    (h : ∀ t ∈ cuts, ¬ (x < t ∧ t ≤ y)) : blk cuts x = blk cuts y := by
  unfold blk
  congr 1
  ext t
  simp only [mem_filter]
  constructor
  · rintro ⟨ht, htx⟩
    exact ⟨ht, htx.trans hxy⟩
  · rintro ⟨ht, hty⟩
    refine ⟨ht, ?_⟩
    by_contra hx
    exact h t ht ⟨not_le.mp hx, hty⟩

/-- Symmetric form: no cut in `(min x y, max x y]` puts `x`, `y` in one block. -/
theorem blk_eq_of_no_cut_minmax (cuts : Finset ℕ) (x y : ℕ)
    (h : ∀ t ∈ cuts, ¬ (min x y < t ∧ t ≤ max x y)) : blk cuts x = blk cuts y := by
  rcases le_total x y with hxy | hxy
  · rw [min_eq_left hxy, max_eq_right hxy] at h
    exact blk_eq_of_no_cut cuts x y hxy h
  · rw [min_eq_right hxy, max_eq_left hxy] at h
    exact (blk_eq_of_no_cut cuts y x hxy h).symm

/-- Edges of `E` whose endpoint positions straddle the cut `t`. -/
def crossAt {L R : Type*} (E : Finset (L × R)) (p : L → ℕ) (q : R → ℕ) (t : ℕ) :
    Finset (L × R) := by
  classical
  exact E.filter (fun e => min (p e.1) (q e.2) < t ∧ t ≤ max (p e.1) (q e.2))

/-- The discard bound of room 001: cross-block edges are at most `#cuts * D` (prefix cuts),
in-block edges at most `m * #R` (each right vertex sees at most `m` left vertices of its
block). -/
theorem remainder_bound {L R : Type*} [DecidableEq L] [DecidableEq R] [Fintype L] [Fintype R]
    (E : Finset (L × R)) (p : L → ℕ) (q : R → ℕ) (cuts : Finset ℕ) (D m : ℕ)
    (hcut : ∀ t ∈ cuts, (crossAt E p q t).card ≤ D)
    (hm : ∀ b, (univ.filter (fun l : L => blk cuts (p l) = b)).card ≤ m) :
    E.card ≤ cuts.card * D + m * Fintype.card R := by
  classical
  have hsub : E ⊆ E.filter (fun e => blk cuts (p e.1) = blk cuts (q e.2))
      ∪ cuts.biUnion (fun t => crossAt E p q t) := by
    intro e he
    by_cases hb : blk cuts (p e.1) = blk cuts (q e.2)
    · exact mem_union_left _ (mem_filter.mpr ⟨he, hb⟩)
    · apply mem_union_right
      rw [mem_biUnion]
      by_contra hno
      push_neg at hno
      apply hb
      apply blk_eq_of_no_cut_minmax
      intro t ht hc
      apply hno t ht
      unfold crossAt
      simp only [mem_filter]
      exact ⟨he, hc⟩
  have h1 : (cuts.biUnion (fun t => crossAt E p q t)).card ≤ cuts.card * D := by
    calc (cuts.biUnion (fun t => crossAt E p q t)).card
        ≤ ∑ t ∈ cuts, (crossAt E p q t).card := card_biUnion_le
      _ ≤ ∑ _t ∈ cuts, D := sum_le_sum hcut
      _ = cuts.card * D := by simp
  have h2 : (E.filter (fun e => blk cuts (p e.1) = blk cuts (q e.2))).card
      ≤ m * Fintype.card R := by
    have hs : E.filter (fun e => blk cuts (p e.1) = blk cuts (q e.2)) ⊆
        (univ : Finset R).biUnion (fun r =>
          (univ.filter (fun l : L => blk cuts (p l) = blk cuts (q r))).image
            (fun l => (l, r))) := by
      intro e he
      have he' := mem_filter.mp he
      rw [mem_biUnion]
      exact ⟨e.2, mem_univ _, mem_image.mpr ⟨e.1, mem_filter.mpr ⟨mem_univ _, he'.2⟩, rfl⟩⟩
    calc (E.filter (fun e => blk cuts (p e.1) = blk cuts (q e.2))).card
        ≤ ((univ : Finset R).biUnion (fun r =>
            (univ.filter (fun l : L => blk cuts (p l) = blk cuts (q r))).image
              (fun l => (l, r)))).card := card_le_card hs
      _ ≤ ∑ r : R, ((univ.filter (fun l : L => blk cuts (p l) = blk cuts (q r))).image
              (fun l => (l, r))).card := card_biUnion_le
      _ ≤ ∑ _r : R, m := sum_le_sum (fun r _ => card_image_le.trans (hm _))
      _ = m * Fintype.card R := by simp [mul_comm]
  calc E.card
      ≤ (E.filter (fun e => blk cuts (p e.1) = blk cuts (q e.2))
          ∪ cuts.biUnion (fun t => crossAt E p q t)).card := card_le_card hsub
    _ ≤ (E.filter (fun e => blk cuts (p e.1) = blk cuts (q e.2))).card
          + (cuts.biUnion (fun t => crossAt E p q t)).card := card_union_le _ _
    _ ≤ cuts.card * D + m * Fintype.card R := by linarith

/-- Choice of `k = ceil sqrt(f g / D)`: `(k-1) D + g (f/k + 1) <= 2 sqrt(f g D) + g`. -/
theorem choose_k_bound (f g D : ℝ) (hf : 0 < f) (hg : 0 < g) (hD : 0 < D) (k : ℕ)
    (hk : k = ⌈Real.sqrt (f * g / D)⌉₊) :
    ((k : ℝ) - 1) * D + g * (f / k + 1) ≤ 2 * Real.sqrt (f * g * D) + g := by
  set s := Real.sqrt (f * g / D) with hs
  have hfgD : 0 < f * g / D := by positivity
  have hspos : 0 < s := Real.sqrt_pos.mpr hfgD
  have hss : s * s = f * g / D := Real.mul_self_sqrt hfgD.le
  have hsD : s * D = Real.sqrt (f * g * D) := by
    have : f * g * D = (s * D) ^ 2 := by
      have : (s * D) ^ 2 = (s * s) * D * D := by ring
      rw [this, hss]
      field_simp
    rw [this, Real.sqrt_sq (by positivity)]
  have hks : s ≤ (k : ℝ) := by rw [hk]; exact Nat.le_ceil s
  have hks' : (k : ℝ) < s + 1 := by rw [hk]; exact Nat.ceil_lt_add_one hspos.le
  have hkpos : 0 < (k : ℝ) := lt_of_lt_of_le hspos hks
  have h1 : ((k : ℝ) - 1) * D ≤ s * D :=
    mul_le_mul_of_nonneg_right (by linarith) hD.le
  have h2 : f * g / k ≤ s * D := by
    rw [div_le_iff₀ hkpos]
    have hfg : f * g = s * s * D := by rw [hss]; field_simp
    have : s * D * s ≤ s * D * k := mul_le_mul_of_nonneg_left hks (by positivity)
    nlinarith
  have h3 : g * (f / k + 1) = f * g / k + g := by ring
  rw [h3, ← hsD]
  linarith

/-- Loss exponent `(2a+3b+1)/4` is below `1` exactly when `2a+3b < 3`. -/
theorem loss_exponent_lt_one_iff (a b : ℝ) : (2 * a + 3 * b + 1) / 4 < 1 ↔ 2 * a + 3 * b < 3 := by
  constructor <;> intro h <;> linarith

/-- At `a = b = .55` the loss exponent is `15/16`. -/
theorem loss_exponent_at_055 : (2 * (11 / 20 : ℝ) + 3 * (11 / 20) + 1) / 4 = 15 / 16 := by
  norm_num

/-! ### Room 003 (littlewood-4): five-edge paths, exponent side conditions

Hypotheses `0 < a <= b`, `a + b > 1`, `2a+3b+c < 3`, `0 <= c`.  The room uses `delta = (1-b-c)/2 > 0`,
`b > 1/2`, `1-a <= b`, and that the square-root loss `(1+2a+3b+c)/4` dominates the
discrepancy loss `1 - delta = (1+b+c)/2`.  All follow from the three displayed inequalities. -/

/-- `delta = (1-b-c)/2 > 0`, i.e. `b + c < 1` (the room lists it separately but it is implied). -/
theorem path_delta_pos (a b c : ℝ) (hab : a ≤ b) (hsum : 1 < a + b)
    (hloss : 2 * a + 3 * b + c < 3) : 0 < (1 - b - c) / 2 := by
  linarith

/-- `b > 1/2` and `1 - a < b`, the two uses of the estimate at scale `X^t`. -/
theorem path_scales (a b : ℝ) (hab : a ≤ b) (hsum : 1 < a + b) :
    1 / 2 < b ∧ 1 - a < b := by
  constructor <;> linarith

/-- The short-prime cap is below `a`: `c < a`. -/
theorem path_c_lt_a (a b c : ℝ) (hsum : 1 < a + b) (hloss : 2 * a + 3 * b + c < 3) : c < a := by
  linarith

/-- The square-root loss exponent strictly exceeds the discrepancy loss `1 - delta`. -/
theorem path_sqrt_dominates (a b c : ℝ) (hsum : 1 < a + b) (hloss : 2 * a + 3 * b + c < 3) :
    1 - (1 - b - c) / 2 < (1 + 2 * a + 3 * b + c) / 4 := by
  linarith

/-- The pure-prime term `g = X^b` is below the square-root loss exponent. -/
theorem path_g_dominated (a b c : ℝ) (hb : b < 1) (ha : 0 < a) (hc : 0 ≤ c) :
    b < (1 + 2 * a + 3 * b + c) / 4 := by
  linarith

/-- Loss exponent `.9975` at `c = .340`, `a = b = .530`, and it is below `1`. -/
theorem path_example_340 :
    (1 + 2 * (53 / 100 : ℝ) + 3 * (53 / 100) + 34 / 100) / 4 = 399 / 400 ∧
    2 * (53 / 100 : ℝ) + 3 * (53 / 100) + 34 / 100 < 3 := by
  constructor <;> norm_num

/-- `c = .470`, `a = b = .505`: hypotheses hold and the loss exponent is `799/800`. -/
theorem path_example_470 :
    (0 : ℝ) < 505 / 1000 ∧ 1 < 505 / 1000 + (505 / 1000 : ℝ) ∧
    2 * (505 / 1000 : ℝ) + 3 * (505 / 1000) + 47 / 100 < 3 ∧
    (1 + 2 * (505 / 1000 : ℝ) + 3 * (505 / 1000) + 47 / 100) / 4 = 799 / 800 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### Room 005 (littlewood-2): the band lemma and the `2D` floor -/

/-- CRT identity behind the band lemma: with `gb` an inverse of `g` mod `f` and `fb` an inverse of
`f` mod `g`, `(n mod f) gb g + (n mod g) fb f = n` modulo `f g`.  Dividing by `f g` this says the
clockwise arc from `-s fb / g` to `r gb / f` has length `n / (f g)` mod 1, with `r = n mod f`,
`s = n mod g`. -/
theorem band_arc_identity (f g : ℕ) (hco : Nat.Coprime f g) (fb gb : ℤ)
    (hgb : (f : ℤ) ∣ g * gb - 1) (hfb : (g : ℤ) ∣ f * fb - 1) (n : ℤ) :
    ((f : ℤ) * g) ∣ (n % f) * gb * g + (n % g) * fb * f - n := by
  have hcop : IsCoprime (f : ℤ) (g : ℤ) := Nat.isCoprime_iff_coprime.mpr hco
  apply hcop.mul_dvd
  · obtain ⟨u, hu⟩ := hgb
    have e1 := Int.emod_add_mul_ediv n f
    exact ⟨(n % f) * u - n / f + (n % g) * fb, by linear_combination (n % f) * hu + e1⟩
  · obtain ⟨u, hu⟩ := hfb
    have e1 := Int.emod_add_mul_ediv n g
    exact ⟨(n % g) * u - n / g + (n % f) * gb, by linear_combination (n % g) * hu + e1⟩

/-- The `2D` floor: if each class `r` in `s` has plus count minus minus count `c r`, the deleted
plus and minus counts are `a r`, `b r`, deletion balances the class (`c r = a r - b r`), and
`sum c = 0`, then the loss `sum (a r + b r)` is at least twice the positive divergence
`D = sum max (c r) 0`. -/
theorem loss_ge_two_D {ι : Type*} (s : Finset ι) (c : ι → ℤ) (a b : ι → ℕ)
    (hbal : ∀ r ∈ s, c r = (a r : ℤ) - b r) (hsum : ∑ r ∈ s, c r = 0) :
    2 * ∑ r ∈ s, max (c r) 0 ≤ ∑ r ∈ s, ((a r : ℤ) + b r) := by
  have h1 : ∀ r ∈ s, 2 * max (c r) 0 = |c r| + c r := by
    intro r _
    rw [abs_eq_max_neg]
    omega
  have h2 : ∀ r ∈ s, |c r| ≤ (a r : ℤ) + b r := by
    intro r hr
    rw [hbal r hr]
    exact abs_le.mpr ⟨by omega, by omega⟩
  calc 2 * ∑ r ∈ s, max (c r) 0 = ∑ r ∈ s, (|c r| + c r) := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl h1
    _ = ∑ r ∈ s, |c r| := by rw [Finset.sum_add_distrib, hsum, add_zero]
    _ ≤ ∑ r ∈ s, ((a r : ℤ) + b r) := Finset.sum_le_sum h2

/-! ### Room 006 (littlewood-4, fractional paths) and room 008 (remainder-in-flight)

Hypotheses of 006: `1/2 <= a <= b`, `a+b > 1`, `a+2b+c < 2`, `1/3 <= c <= .470`,
`eta = (2-a-2b-c)/3`.  Every exponent comparison the hand proof uses follows from them. -/

/-- `eta > 0`. -/
theorem frac_eta_pos (a b c : ℝ) (hloss : a + 2 * b + c < 2) : 0 < (2 - a - 2 * b - c) / 3 := by
  linarith

/-- The loss exponent `(a+2b+c+eta)/2` equals `1 - eta`. -/
theorem frac_loss_exponent (a b c : ℝ) :
    (a + 2 * b + c + (2 - a - 2 * b - c) / 3) / 2 = 1 - (2 - a - 2 * b - c) / 3 := by
  ring

/-- Thinning cost `X^{c+2 eta} log^2` is `o(X^{1-eta})`: `c + 3 eta < 1`. -/
theorem frac_thin_cost (a b c : ℝ) (hab : a ≤ b) (hsum : 1 < a + b) :
    c + 3 * ((2 - a - 2 * b - c) / 3) < 1 := by
  linarith

/-- The path divergence exponent is below `1`: `b + c + eta < 1`. -/
theorem frac_D_lt_one (a b c : ℝ) (hsum : 1 < a + b) (hloss : a + 2 * b + c < 2) :
    b + c + (2 - a - 2 * b - c) / 3 < 1 := by
  linarith

/-- The one-key misses `X^{b+c+eta}` are below the loss `X^{1-eta}`: `b + c + 2 eta < 1`. -/
theorem frac_misses_dominated (a b c : ℝ) (hsum : 1 < a + b) (hloss : a + 2 * b + c < 2) :
    b + c + (2 - a - 2 * b - c) / 3 < 1 - (2 - a - 2 * b - c) / 3 := by
  linarith

/-- Endpoint discrepancy `X^{(1+b)/2}` is below the divergence exponent `b + c + eta`
(uses `c >= 1/3`). -/
theorem frac_endpoint (a b c : ℝ) (hab : a ≤ b) (hloss : a + 2 * b + c < 2) (hc : 1 / 3 ≤ c) :
    (1 + b) / 2 < b + c + (2 - a - 2 * b - c) / 3 := by
  linarith

/-- At `a = b = .55`, `c = .340`: `eta = 1/300`, 006's range holds and 003's `2a+3b+c < 3`
fails.  So 006 reaches `(.55,.55)` where 003 does not. -/
theorem frac_example :
    (2 - 11 / 20 - 2 * (11 / 20) - 34 / 100 : ℝ) / 3 = 1 / 300 ∧
    (11 / 20 : ℝ) + 2 * (11 / 20) + 34 / 100 < 2 ∧
    ¬ (2 * (11 / 20 : ℝ) + 3 * (11 / 20) + 34 / 100 < 3) := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Room 008: `c + 2 kappa < 1` for `c <= .470` and `kappa < .265`. -/
theorem typical_cell_error (c κ : ℝ) (hc : c ≤ 47 / 100) (hκ : κ < 53 / 200) : c + 2 * κ < 1 := by
  linarith

/-! ### Room 012 (littlewood-4, asymmetric moduli) -/

/-- `(a,b) = (.475,.575)`: `m = max(a+.470, b+.3675) = .945`, `eta = (2-a-b-m)/3 = 1/600`,
loss exponent `(a+b+m+eta)/2 = 599/600`, and `fg` has exponent `1.05`. -/
theorem asym_example :
    max ((475 / 1000 : ℝ) + 470 / 1000) (575 / 1000 + 3675 / 10000) = 945 / 1000 ∧
    (2 - 475 / 1000 - 575 / 1000 - 945 / 1000 : ℝ) / 3 = 1 / 600 ∧
    (475 / 1000 + 575 / 1000 + 945 / 1000 + (1 / 600 : ℝ)) / 2 = 599 / 600 ∧
    (475 / 1000 + 575 / 1000 : ℝ) = 105 / 100 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [max_eq_left] <;> norm_num
  all_goals norm_num

/-- Balancing `a + .470 = b + .3675` forces `b = a + .1025`.  Then `eta > 0` iff `a < 1.4275/3`,
and the supremum of `a + b` is `1 + .1625/3`. -/
theorem asym_balance (a b : ℝ) (hb : b = a + 1025 / 10000) (heta : 0 < 2 - a - b - (a + 47 / 100)) :
    a + b < 1 + 1625 / 10000 / 3 := by
  subst hb
  linarith

/-- The `q` factor bound of room 012: `q^2 r <= 2X` and `r > X^{.265}` give `q^2 < 2 X^{.735}`;
at the level of exponents `(1 - .265)/2 = .3675`. -/
theorem asym_q_exponent : (1 - 265 / 1000 : ℝ) / 2 = 3675 / 10000 := by norm_num

/-! ### Door note 001 (ink-between-pulses): trim for one modulus, slide for the other

Run `L = [a, a + N - D)` in the lower half and `U = L + (N + s)` in the upper half, where
`a = max (-s) 0`, `|s| <= D`, `g | N - D`, `f | N + s`.  Both runs sit in their halves, `U` is
a translate of `L` by a multiple of `f` (so every `f`-class count agrees), and each run is a
whole number of turns mod `g` (so every `g`-class count agrees).  Deleted per half: `D`. -/

/-- A run of `q` complete turns mod `g` has exactly `q` members of each class. -/
theorem run_class_count (g : ℤ) (hg : 0 < g) (q : ℕ) (a v : ℤ) :
    ((Finset.Ico a (a + g * q)).filter (fun x => x ≡ v [ZMOD g])).card = q := by
  have h := Int.Ico_filter_modEq_card a (a + g * q) hg v
  have hg' : (0 : ℚ) < g := by exact_mod_cast hg
  have e : (((a + g * q : ℤ) : ℚ) - v) / g = ((a : ℚ) - v) / g + (q : ℕ) := by
    push_cast
    field_simp
    ring
  rw [e, Int.ceil_add_natCast] at h
  have h2 : (((Finset.Ico a (a + g * q)).filter (fun x => x ≡ v [ZMOD g])).card : ℤ) = q := by
    rw [h]
    simp
  exact_mod_cast h2

/-- The exact interval construction of door note 001, when the worst modulus rounds `N` down. -/
theorem trim_runs (N D s f g a : ℤ) (hD : 0 ≤ D) (hDN : D ≤ N) (hs : |s| ≤ D)
    (hg : 0 < g) (hgN : g ∣ N - D) (hfN : f ∣ N + s) (ha : a = max (-s) 0) :
    Finset.Ico a (a + (N - D)) ⊆ Finset.Ico 0 N ∧
    Finset.Ico (a + (N + s)) (a + (N + s) + (N - D)) ⊆ Finset.Ico N (2 * N) ∧
    (∀ v : ℤ, ((Finset.Ico a (a + (N - D))).filter (fun x => x ≡ v [ZMOD f])).card =
      ((Finset.Ico (a + (N + s)) (a + (N + s) + (N - D))).filter
        (fun x => x ≡ v [ZMOD f])).card) ∧
    (∀ v : ℤ, ((Finset.Ico a (a + (N - D))).filter (fun x => x ≡ v [ZMOD g])).card =
      ((Finset.Ico (a + (N + s)) (a + (N + s) + (N - D))).filter
        (fun x => x ≡ v [ZMOD g])).card) := by
  have hs' := abs_le.mp hs
  have ha1 : 0 ≤ a := by rw [ha]; exact le_max_right _ _
  have ha2 : a ≤ D := by rw [ha]; exact max_le (by linarith [hs'.1]) hD
  have ha3 : 0 ≤ a + s := by
    have := le_max_left (-s) 0
    rw [← ha] at this
    linarith
  have ha4 : a + s ≤ D := by
    rw [ha]
    rcases max_cases (-s) 0 with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> linarith [hs'.2]
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro x hx
    rw [Finset.mem_Ico] at hx ⊢
    constructor <;> linarith [hx.1, hx.2]
  · intro x hx
    rw [Finset.mem_Ico] at hx ⊢
    constructor <;> linarith [hx.1, hx.2]
  · intro v
    apply Finset.card_bij (fun x _ => x + (N + s))
    · intro x hx
      simp only [Finset.mem_filter, Finset.mem_Ico] at hx ⊢
      refine ⟨⟨by linarith [hx.1.1], by linarith [hx.1.2]⟩, ?_⟩
      have h1 : x + (N + s) ≡ x [ZMOD f] :=
        (Int.modEq_iff_dvd.mpr (by simpa using hfN)).symm
      exact h1.trans hx.2
    · intro x _ y _ h
      simpa using h
    · intro y hy
      simp only [Finset.mem_filter, Finset.mem_Ico] at hy
      refine ⟨y - (N + s), ?_, by ring⟩
      simp only [Finset.mem_filter, Finset.mem_Ico]
      refine ⟨⟨by linarith [hy.1.1], by linarith [hy.1.2]⟩, ?_⟩
      have h1 : y - (N + s) ≡ y [ZMOD f] :=
        Int.modEq_iff_dvd.mpr (by simpa using hfN)
      exact h1.trans hy.2
  · intro v
    obtain ⟨q, hq⟩ := hgN
    have hq0 : 0 ≤ q := by
      by_contra hneg
      push_neg at hneg
      nlinarith
    obtain ⟨q', hq'⟩ := Int.eq_ofNat_of_zero_le hq0
    have e : N - D = g * q' := by rw [hq, hq']
    rw [e, run_class_count g hg q' a v, run_class_count g hg q' (a + (N + s)) v]

/-! ### Door note 002 (ink-between-pulses): the upward branch loses a whole turn

`k = m - 1`, `f = (k+1) t + 1`, `g = k t + 1`, `N = k f`.  Then `N + 1 = (k+1) g`,
`f g = N t + f`, `f g | N (N+1)`, `gcd(f,g) = 1`, and any positive `J <= 2 N d` with
`f g | J + N` forces `t <= 2 d`.  (`J` is the upper-minus-lower sum after deleting `d` per half.) -/

/-- The identities of the construction. -/
theorem winding_identities (k t : ℕ) :
    k * ((k + 1) * t + 1) + 1 = (k + 1) * (k * t + 1) ∧
    ((k + 1) * t + 1) * (k * t + 1) = (k * ((k + 1) * t + 1)) * t + ((k + 1) * t + 1) ∧
    Nat.Coprime ((k + 1) * t + 1) (k * t + 1) := by
  refine ⟨by ring, by ring, ?_⟩
  have hc : IsCoprime (((k + 1) * t + 1 : ℕ) : ℤ) ((k * t + 1 : ℕ) : ℤ) :=
    ⟨-(k : ℤ), (k : ℤ) + 1, by push_cast; ring⟩
  exact Nat.isCoprime_iff_coprime.mp hc

/-- `f g` divides `N (N+1)`, hence `J = N^2 = -N` mod `f g` and zero deletions fail. -/
theorem winding_dvd (k t : ℕ) :
    ((k + 1) * t + 1) * (k * t + 1) ∣
      (k * ((k + 1) * t + 1)) * (k * ((k + 1) * t + 1) + 1) :=
  ⟨k * (k + 1), by ring⟩

/-- The cost: a positive `J <= 2 N d` with `f g | J + N` forces `t <= 2 d`, so the loss is
`>= t` while `D_f = 0` and `D_g = 1`. -/
theorem winding_cost (k t d J : ℕ) (hk : 1 ≤ k) (hJ : 0 < J)
    (hle : J ≤ 2 * (k * ((k + 1) * t + 1)) * d)
    (hdvd : ((k + 1) * t + 1) * (k * t + 1) ∣ J + k * ((k + 1) * t + 1)) :
    t ≤ 2 * d := by
  have hpos : 0 < J + k * ((k + 1) * t + 1) := by omega
  have h1 := Nat.le_of_dvd hpos hdvd
  have hN : 0 < k * ((k + 1) * t + 1) := by positivity
  have e : ((k + 1) * t + 1) * (k * t + 1)
      = (k * ((k + 1) * t + 1)) * t + ((k + 1) * t + 1) := by ring
  rw [e] at h1
  by_contra hlt
  push_neg at hlt
  have h2 : (k * ((k + 1) * t + 1)) * (2 * d + 1) ≤ (k * ((k + 1) * t + 1)) * t :=
    Nat.mul_le_mul_left _ hlt
  nlinarith

/-! ### Rooms 016, 017 (littlewood-4): winding lower bounds, and the two-picture example -/

/-- A sum of at most `M` per term over a finite set is at most `#s * M`. -/
theorem sum_le_card_mul {ι : Type*} (s : Finset ι) (k : ι → ℕ) (M : ℕ)
    (hk : ∀ i ∈ s, k i ≤ M) : ∑ i ∈ s, k i ≤ s.card * M := by
  calc ∑ i ∈ s, k i ≤ ∑ _i ∈ s, M := Finset.sum_le_sum hk
    _ = s.card * M := by simp

/-- Room 016 lower bound.  `N = h f` with `g | h f + 1`.  Pairing deleted numbers inside
`f`-classes gives jumps `k_i <= 2h-1` whose total `K` satisfies `g | f K - 1`.  Then `g | K + h`,
so `K >= g - h` and the number of jumps is at least `(g-h)/(2h-1)`. -/
theorem winding_travel_lower {ι : Type*} (s : Finset ι) (k : ι → ℕ) (f g h K : ℕ)
    (hh : 1 ≤ h) (hK : K = ∑ i ∈ s, k i) (hk : ∀ i ∈ s, k i ≤ 2 * h - 1)
    (hN : (g : ℤ) ∣ h * f + 1) (hmod : (g : ℤ) ∣ f * K - 1) :
    g ≤ s.card * (2 * h - 1) + h := by
  have h1 : (g : ℤ) ∣ (K : ℤ) + h := by
    have e : (K : ℤ) + h = ((h : ℤ) * f + 1) * K - h * (f * K - 1) := by ring
    rw [e]
    exact dvd_sub (dvd_mul_of_dvd_left hN _) (dvd_mul_of_dvd_right hmod _)
  have h2 : (g : ℤ) ≤ K + h := Int.le_of_dvd (by omega) h1
  have h2' : g ≤ K + h := by exact_mod_cast h2
  have h3 : K ≤ s.card * (2 * h - 1) := hK ▸ sum_le_card_mul s k (2 * h - 1) hk
  exact h2'.trans (Nat.add_le_add_right h3 h)

/-- Room 017 distance bound: `d` replaced dots, each moving by at most `X - 1` inside an
interval of `X` integers, changing the sum by `f g` (one turn), need `f g <= d (X-1)`. -/
theorem turn_lower {ι : Type*} (s : Finset ι) (δ : ι → ℕ) (f g X : ℕ)
    (hδ : ∀ i ∈ s, δ i ≤ X - 1) (hsum : f * g ≤ ∑ i ∈ s, δ i) :
    f * g ≤ s.card * (X - 1) :=
  hsum.trans (sum_le_card_mul s δ (X - 1) hδ)

/-- Room 017 example, `f = 5`, `g = 7`, interval `(16, 32]`: both pictures have residues
`{1,2,3}` mod 5 and `{0,3,4}` mod 7, and their sums differ by exactly `5 * 7 = 35`. -/
theorem two_pictures_example :
    ({17, 18, 21} : Finset ℕ).image (· % 5) = {1, 2, 3} ∧
    ({32, 28, 31} : Finset ℕ).image (· % 5) = {1, 2, 3} ∧
    ({17, 18, 21} : Finset ℕ).image (· % 7) = {0, 3, 4} ∧
    ({32, 28, 31} : Finset ℕ).image (· % 7) = {0, 3, 4} ∧
    17 + 18 + 21 = 56 ∧ 32 + 28 + 31 = 91 ∧ 91 - 56 = 5 * 7 := by
  refine ⟨by decide, by decide, by decide, by decide, by norm_num, by norm_num, by norm_num⟩

/-! ### Rooms 020, 021 (littlewood-4): median counterexample, central trim -/

/-- Room 020: the median term is `1/2`: `(fg/X) * (h/g) = (g/(2h)) * (h/g) = 1/2`. -/
theorem median_term_half (g h : ℚ) (hg : 0 < g) (hh : 0 < h) : g / (2 * h) * (h / g) = 1 / 2 := by
  field_simp

/-- Room 020: with `g = h t + 1`, the rotated lower bound `(g-h)/h` equals `t - 1 + 1/h`. -/
theorem rotated_bound_value (h t : ℚ) (hh : 0 < h) : (h * t + 1 - h) / h = t - 1 + 1 / h := by
  field_simp
  ring

/-- Rooms 016 and 020 agree: `g = h t + 1` and `g <= n (2h-1) + h` force `t <= 2 n`, so the
loss `2 n` grows like `t` while the median term stays `1/2`. -/
theorem winding_t_le_two_n (h t n : ℕ) (hh : 1 ≤ h) (H : h * t + 1 ≤ n * (2 * h - 1) + h) :
    t ≤ 2 * n := by
  obtain ⟨h', rfl⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
  have e : 2 * (h' + 1) - 1 = 2 * h' + 1 := by omega
  rw [e] at H
  by_contra hlt
  push_neg at hlt
  nlinarith

/-- Translation by a multiple of `f` preserves every `f`-class count of a run. -/
theorem translate_count (f w a l v : ℤ) (hw : f ∣ w) :
    ((Finset.Ico a (a + l)).filter (fun x => x ≡ v [ZMOD f])).card =
    ((Finset.Ico (a + w) (a + w + l)).filter (fun x => x ≡ v [ZMOD f])).card := by
  apply Finset.card_bij (fun x _ => x + w)
  · intro x hx
    simp only [Finset.mem_filter, Finset.mem_Ico] at hx ⊢
    refine ⟨⟨by linarith [hx.1.1], by linarith [hx.1.2]⟩, ?_⟩
    have h1 : x + w ≡ x [ZMOD f] := (Int.modEq_iff_dvd.mpr (by simpa using hw)).symm
    exact h1.trans hx.2
  · intro x _ y _ h
    simpa using h
  · intro y hy
    simp only [Finset.mem_filter, Finset.mem_Ico] at hy
    refine ⟨y - w, ?_, by ring⟩
    simp only [Finset.mem_filter, Finset.mem_Ico]
    refine ⟨⟨by linarith [hy.1.1], by linarith [hy.1.2]⟩, ?_⟩
    have h1 : y - w ≡ y [ZMOD f] := Int.modEq_iff_dvd.mpr (by simpa using hw)
    exact h1.trans hy.2

/-- Room 021: the runs `[0, N-D)` and `[N+D, 2N)` balance mod `f` whenever `f | N-D` or
`f | N+D`. -/
theorem central_trim_balance (f N D : ℤ) (hf : 0 < f) (hD : 0 ≤ D) (hDN : D ≤ N)
    (h : f ∣ N - D ∨ f ∣ N + D) (v : ℤ) :
    ((Finset.Ico 0 (0 + (N - D))).filter (fun x => x ≡ v [ZMOD f])).card =
    ((Finset.Ico (0 + (N + D)) (0 + (N + D) + (N - D))).filter
      (fun x => x ≡ v [ZMOD f])).card := by
  rcases h with h | h
  · obtain ⟨q, hq⟩ := h
    have hq0 : 0 ≤ q := by
      by_contra hneg
      push_neg at hneg
      nlinarith
    obtain ⟨q', hq'⟩ := Int.eq_ofNat_of_zero_le hq0
    have e : N - D = f * q' := by rw [hq, hq']
    rw [e, run_class_count f hf q' 0 v, run_class_count f hf q' (0 + (N + D)) v]
  · exact translate_count f (N + D) 0 (N - D) v h

/-! ### Rooms 022, 024, 025, 026 -/

/-- Room 026: with `L, T >= 0`, `1_[0,L) - 1_[T,T+L) = 1_[0,T) - 1_[L,L+T)` pointwise.  For the
central trim `L = N-D`, `T = N+D` this is the displayed identity. -/
theorem center_indicator_identity (L T x : ℤ) (hL : 0 ≤ L) (hT : 0 ≤ T) :
    ((if 0 ≤ x ∧ x < L then 1 else 0) - (if T ≤ x ∧ x < T + L then 1 else 0) : ℤ) =
    (if 0 ≤ x ∧ x < T then 1 else 0) - (if L ≤ x ∧ x < L + T then 1 else 0) := by
  split_ifs <;> omega

/-- Room 026: the primitive `Q_s = sum_{i<h} A_{s - i f}` satisfies
`Q_s - Q_{s-f} = A_s - A_{s - h f}`. -/
theorem primitive_telescope (A : ℤ → ℤ) (s f : ℤ) (h : ℕ) :
    ∑ i ∈ Finset.range h, A (s - (i : ℤ) * f) - ∑ i ∈ Finset.range h, A (s - f - (i : ℤ) * f)
      = A s - A (s - (h : ℤ) * f) := by
  induction h with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    have e1 : s - f - (n : ℤ) * f = s - ((n : ℤ) + 1) * f := by ring
    rw [e1]
    push_cast
    linarith [ih]

/-- Room 026 size bookkeeping: `H >= 1024`, `R = ceil sqrt H` (`H <= R^2`, `(R-1)^2 < H`).
Then `R >= 32`, `16 R <= H` (so `K = H - 8R >= H/2`), and every jump length `j` with
`H/4 <= j <= H - 7R` has more than `2R` choices on both sides. -/
theorem spread_arith (H R j : ℕ) (hH : 1024 ≤ H) (hR : H ≤ R * R) (hR1 : (R - 1) * (R - 1) < H)
    (hj1 : H ≤ 4 * j) (hj2 : j + 7 * R ≤ H) :
    32 ≤ R ∧ 16 * R ≤ H ∧ 2 * R < j - 1 ∧ 2 * R < H - j := by
  have hR32 : 32 ≤ R := by
    by_contra hc
    push_neg at hc
    nlinarith
  obtain ⟨r, rfl⟩ : ∃ r, R = r + 1 := ⟨R - 1, by omega⟩
  have hr : r * r < H := by simpa using hR1
  have h16 : 16 * (r + 1) ≤ H := by
    by_contra hc
    push_neg at hc
    have h64 : 64 ≤ r := by omega
    nlinarith [Nat.mul_le_mul_right r h64]
  clear hR hR1 hr
  refine ⟨hR32, h16, ?_, ?_⟩ <;> omega

/-- Room 025: `K >= H/2` makes the departure count `ceil(g/K)` at most `ceil(2g/H)`. -/
theorem ceil_compare (g K H : ℕ) (hK : 0 < K) (hH : 0 < H) (h2 : H ≤ 2 * K) :
    ⌈(g : ℚ) / K⌉ ≤ ⌈(2 * g : ℚ) / H⌉ := by
  apply Int.ceil_le_ceil
  have hK' : (0 : ℚ) < K := by exact_mod_cast hK
  have hH' : (0 : ℚ) < H := by exact_mod_cast hH
  have h2' : (H : ℚ) ≤ 2 * K := by exact_mod_cast h2
  rw [div_le_div_iff₀ hK' hH']
  have : (0 : ℚ) ≤ g := Nat.cast_nonneg g
  nlinarith

/-- Room 024 data, `loss = 2 ceil((g-h)/(2h-1))` written as `2 * ((g-h + 2h-2) / (2h-1))`:
`t=40, h=10` (`g=401`, `f=441`, `N=4410`) gives `42`, and `t=30, h=15` (`g=451`, `f=481`)
gives `32`, while `2 + (g-h)/h = 2 + 436/15 < 32`, so `2D + rot` is not an upper bound. -/
theorem rot_loss_examples :
    (401 = 10 * 40 + 1 ∧ 441 = 11 * 40 + 1 ∧ 4410 = 10 * 441 ∧
      2 * ((401 - 10 + (2 * 10 - 1) - 1) / (2 * 10 - 1)) = 42) ∧
    (451 = 15 * 30 + 1 ∧ 481 = 16 * 30 + 1 ∧
      2 * ((451 - 15 + (2 * 15 - 1) - 1) / (2 * 15 - 1)) = 32 ∧
      (2 : ℚ) + (451 - 15) / 15 < 32) := by
  refine ⟨⟨by norm_num, by norm_num, by norm_num, by norm_num⟩,
    by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 022: for `kappa < .055` the fractional-edge count `X^{.945}/h + X^{.575} + h` fits under
`N/h^2`: `.945 + kappa < 1` and `.575 + 2 kappa < 1`. -/
theorem switch_exponents (κ : ℝ) (hκ : κ < 55 / 1000) :
    945 / 1000 + κ < 1 ∧ 575 / 1000 + 2 * κ < 1 := by
  constructor <;> linarith

/-! ### Rooms 028, 029 and door note 003: the ceiling example

`t = 3D+1`, `g = h t + D`, `f = g + t`, `N = h f`. -/

/-- `g = h (3D+1) + D`. -/
def cg (h D : ℤ) : ℤ := h * (3 * D + 1) + D

/-- `f = g + t = g + 3D + 1`. -/
def cf (h D : ℤ) : ℤ := cg h D + (3 * D + 1)

/-- `N = h f = (h+1) g - D`. -/
theorem ceilings_N (h D : ℤ) : h * cf h D + D = (h + 1) * cg h D := by
  unfold cf cg
  ring

/-- `gcd(f,g) = 1`: `(1+3h) f - (4+3h) g = 1`. -/
theorem ceilings_coprime (h D : ℤ) : IsCoprime (cf h D) (cg h D) :=
  ⟨1 + 3 * h, -(4 + 3 * h), by unfold cf cg; ring⟩

/-- `f g > 4 N` for `h >= 1`, `D >= 2`. -/
theorem ceilings_fg_gt (h D : ℤ) (hh : 1 ≤ h) (hD : 2 ≤ D) :
    4 * (h * cf h D) < cf h D * cg h D := by
  have hg : 4 * h < cg h D := by unfold cg; nlinarith
  have hf : 0 < cf h D := by unfold cf cg; nlinarith
  nlinarith

/-- The four step computations mod `g` (room 028): from source `-2D+i` by steps `h, h+1`
to `-D+i+1`, and from `-D-1` by steps `h+2, 2h-1` to `-D`, via `-3D+i` and `4D+1`. -/
theorem ceilings_step_classes (h D i : ℤ) :
    cg h D ∣ (-2 * D + i) + h * cf h D - (-3 * D + i) ∧
    cg h D ∣ (-3 * D + i) + (h + 1) * cf h D - (-D + i + 1) ∧
    cg h D ∣ (-D - 1) + (h + 2) * cf h D - (4 * D + 1) ∧
    cg h D ∣ (4 * D + 1) + (2 * h - 1) * cf h D - (-D) := by
  refine ⟨⟨h + 1, ?_⟩, ⟨h + 2, ?_⟩, ⟨h + 3, ?_⟩, ⟨2 * h + 1, ?_⟩⟩ <;> unfold cf cg <;> ring

/-- Total step length `(D-1)(2h+1) + 3h + 1 = (2h+1) D + h`, and it is below `g`. -/
theorem ceilings_step_sum (h D : ℤ) (hh : 0 < h) (hD : 0 < D) :
    (D - 1) * (2 * h + 1) + 3 * h + 1 = (2 * h + 1) * D + h ∧
    (2 * h + 1) * D + h < cg h D := by
  refine ⟨by ring, ?_⟩
  unfold cg
  nlinarith

/-- No jump goes from `A = [-2D,-D)` to `B = [-D,0)` directly: `g` never divides `j t - d`
for `1 <= j <= 2h-1`, `1 <= d <= 2D-1`. -/
theorem ceilings_no_direct_jump (h D j d : ℤ) (hh : 1 ≤ h) (hD : 2 ≤ D) (hj1 : 1 ≤ j)
    (hj2 : j ≤ 2 * h - 1) (hd1 : 1 ≤ d) (hd2 : d ≤ 2 * D - 1) :
    ¬ (cg h D ∣ j * (3 * D + 1) - d) := by
  rintro ⟨k, hk⟩
  unfold cg at hk
  have hg : 0 < h * (3 * D + 1) + D := by nlinarith
  have hpos : 0 < j * (3 * D + 1) - d := by nlinarith
  have hk1 : 0 < k := by
    by_contra hc
    push_neg at hc
    nlinarith
  have hk2 : k < 2 := by
    by_contra hc
    push_neg at hc
    nlinarith
  have hk3 : k = 1 := by omega
  subst hk3
  have e : (j - h) * (3 * D + 1) = D + d := by linarith
  rcases le_or_gt (j - h) 0 with hm | hm
  · nlinarith
  · nlinarith

/-- `rot > 2D + 1` when `f/(N-1/2)` is taken with `N = h f`, so `max(2D, rot) ~ 2D` while the
exact loss is `4D` (room 028). -/
theorem ceilings_rot_gt (h D f : ℚ) (hh : 1 ≤ h) (hD : 0 < D) (hf : 1 ≤ f) :
    2 * D + 1 < f / (h * f - 1 / 2) * ((2 * h + 1) * D + h) := by
  have hh0 : 0 < h := by linarith
  have hden : 0 < h * f - 1 / 2 := by nlinarith
  have h1 : 1 / h < f / (h * f - 1 / 2) := by
    rw [div_lt_div_iff₀ hh0 hden]
    nlinarith
  have h2 : 1 / h * ((2 * h + 1) * D + h) = 2 * D + D / h + 1 := by
    field_simp
  have h3 : 0 < D / h := by positivity
  have h4 : 0 < (2 * h + 1) * D + h := by positivity
  calc 2 * D + 1 < 2 * D + D / h + 1 := by linarith
    _ = 1 / h * ((2 * h + 1) * D + h) := h2.symm
    _ < f / (h * f - 1 / 2) * ((2 * h + 1) * D + h) := mul_lt_mul_of_pos_right h1 h4

/-- Door note 003: for `H >= 32` and `K = H - 3`, the forbidden residues (`(H+2)/2 - 1` earlier
paths, plus six end positions) number fewer than `K`, so a free residue exists.  Also a jump
length `4 <= j <= K` has `j - 1 >= 3` and `H - j >= 3` realizations. -/
theorem lanes_arith (H j : ℕ) (hH : 32 ≤ H) (hj1 : 4 ≤ j) (hj2 : j ≤ H - 3) :
    ((H + 2) / 2 - 1) + 6 < H - 3 ∧ 3 ≤ j - 1 ∧ 3 ≤ H - j := by
  omega

/-! ### Rooms 030, 033: the ceiling family against `ceil(max(D, D_g, W/H))`

On the room 028 family `D_f = 0`, `D_g = D`, `H = 2h - 1`, `W = (2h+1) D + h`, and `d = 2D`. -/

/-- `D H <= W <= 2 D H` and `W = D H + (2D + h)`: so `W/H` lies in `[D, 2D]` and exceeds `D` by
`(2D+h)/(2h-1)`, which tends to `1/2` as `h` grows.  Hence `max(D_*, W/H) <= 2D <= D_* + W/H`. -/
theorem ceil28_band (D h : ℕ) (hD : 1 ≤ D) (hh : 3 ≤ h) :
    D * (2 * h - 1) ≤ (2 * h + 1) * D + h ∧
    (2 * h + 1) * D + h = D * (2 * h - 1) + (2 * D + h) ∧
    (2 * h + 1) * D + h ≤ 2 * D * (2 * h - 1) := by
  obtain ⟨a, rfl⟩ : ∃ a, D = a + 1 := ⟨D - 1, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, h = b + 3 := ⟨h - 3, by omega⟩
  have e : 2 * (b + 3) - 1 = 2 * b + 5 := by omega
  rw [e]
  refine ⟨by nlinarith, by ring, by nlinarith [Nat.zero_le (a * b)]⟩

/-- Retraction of r7-05: for `D, h >= 3`, `ceil(W/H) <= 2D - 1 < 2D`, so the formula
`ceil(max(D, D_g, W/H))` undershoots the true `d = 2D`. -/
theorem ceil28_retraction (D h : ℕ) (hD : 3 ≤ D) (hh : 3 ≤ h) :
    (2 * h + 1) * D + h ≤ (2 * D - 1) * (2 * h - 1) := by
  obtain ⟨a, rfl⟩ : ∃ a, D = a + 3 := ⟨D - 3, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, h = b + 3 := ⟨h - 3, by omega⟩
  have e1 : 2 * (a + 3) - 1 = 2 * a + 5 := by omega
  have e2 : 2 * (b + 3) - 1 = 2 * b + 5 := by omega
  rw [e1, e2]
  nlinarith [Nat.zero_le (a * b)]

/-- The quoted run `D = 5`, `h = 10`: `W = 115`, `H = 19`, `W/H = 6.05`, formula `7`, truth `10`. -/
theorem ceil28_example :
    (2 * 10 + 1) * 5 + 10 = 115 ∧ 2 * 10 - 1 = 19 ∧ (115 + 18) / 19 = 7 ∧ 7 < 2 * 5 ∧
    (115 : ℚ) / 19 < 6.06 ∧ (6.05 : ℚ) < 115 / 19 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-! ### Room 035 (littlewood-4): the full-stride bound `d <= D + floor((W-D)/H)`

The averaging over the shift `u` modulo `H`, and consistency with room 028's `d = 2D`. -/

/-- Some term of a sum of `H` naturals is at most the floor of its average. -/
theorem exists_le_avg (H S : ℕ) (hH : 0 < H) (N : ℕ → ℕ)
    (hsum : ∑ u ∈ Finset.range H, N u = S) : ∃ u < H, N u ≤ S / H := by
  by_contra hc
  push_neg at hc
  have h1 : ∀ u ∈ Finset.range H, S / H + 1 ≤ N u :=
    fun u hu => hc u (Finset.mem_range.mp hu)
  have h2 : ∑ _u ∈ Finset.range H, (S / H + 1) ≤ ∑ u ∈ Finset.range H, N u :=
    Finset.sum_le_sum h1
  rw [hsum] at h2
  simp only [Finset.sum_const, Finset.card_range, smul_eq_mul] at h2
  have h3 := Nat.div_add_mod S H
  have h4 := Nat.mod_lt S hH
  nlinarith

/-- Room 035's choice of shift: path `i` stops at interior positions `p` with
`p + c_i = u (mod H)` (`c_i = i`).  Each interior position of each path is counted by exactly one
`u`, so some shift has at most `(sum of interior counts) / H` stops. -/
theorem stride_shift_exists {ι : Type*} (paths : Finset ι) (P : ι → Finset ℕ) (c : ι → ℕ)
    (H : ℕ) (hH : 0 < H) :
    ∃ u < H, ∑ i ∈ paths, ((P i).filter (fun p => (p + c i) % H = u)).card
      ≤ (∑ i ∈ paths, (P i).card) / H := by
  apply exists_le_avg H _ hH
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  exact (Finset.card_eq_sum_card_fiberwise
    (f := fun p => (p + c i) % H) (t := Finset.range H)
    (fun p _ => Finset.mem_range.mpr (Nat.mod_lt _ hH))).symm

/-- Total deletions per half: `D` paths, each with `|P_i| = l_i - 1` interior positions,
`sum l_i = W`; there is a shift with `D + stops <= D + (W - D)/H`. -/
theorem full_stride_bound {ι : Type*} (paths : Finset ι) (P : ι → Finset ℕ) (c : ι → ℕ)
    (ℓ : ι → ℕ) (D W H : ℕ) (hH : 0 < H) (hD : paths.card = D)
    (hℓ : ∀ i ∈ paths, (P i).card + 1 = ℓ i) (hW : ∑ i ∈ paths, ℓ i = W) :
    ∃ u < H, D + ∑ i ∈ paths, ((P i).filter (fun p => (p + c i) % H = u)).card
      ≤ D + (W - D) / H := by
  obtain ⟨u, hu, h⟩ := stride_shift_exists paths P c H hH
  have h1 : ∑ i ∈ paths, ((P i).card + 1) = ∑ i ∈ paths, ℓ i := Finset.sum_congr rfl hℓ
  rw [Finset.sum_add_distrib] at h1
  simp only [Finset.sum_const, smul_eq_mul, mul_one, hD, hW] at h1
  have h2 : ∑ i ∈ paths, (P i).card = W - D := by omega
  rw [h2] at h
  exact ⟨u, hu, by omega⟩

/-- Consistency with room 028: `d = 2D` and `2D <= D + (W-D)/H` always, with equality when
`D + h < 2h - 1`, since `W - D = H D + (D + h)`. -/
theorem fullstride_028 (D h : ℕ) (hD : 1 ≤ D) (hh : 4 ≤ h) :
    2 * D ≤ D + ((2 * h + 1) * D + h - D) / (2 * h - 1) ∧
    (D + h < 2 * h - 1 → D + ((2 * h + 1) * D + h - D) / (2 * h - 1) = 2 * D) := by
  obtain ⟨a, rfl⟩ : ∃ a, D = a + 1 := ⟨D - 1, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b, h = b + 4 := ⟨h - 4, by omega⟩
  have e : 2 * (b + 4) - 1 = 2 * b + 7 := by omega
  have e2 : (2 * (b + 4) + 1) * (a + 1) + (b + 4) - (a + 1)
      = (a + 1) * (2 * b + 7) + (a + 1 + (b + 4)) := by
    have : (2 * (b + 4) + 1) * (a + 1) + (b + 4) = (a + 1) * (2 * b + 7) + (a + 1 + (b + 4)) + (a + 1) := by
      ring
    omega
  rw [e, e2]
  refine ⟨?_, ?_⟩
  · have : (a + 1) ≤ ((a + 1) * (2 * b + 7) + (a + 1 + (b + 4))) / (2 * b + 7) := by
      apply (Nat.le_div_iff_mul_le (by omega)).mpr
      nlinarith
    omega
  · intro hlt
    have hlt' : a + 1 + (b + 4) < 2 * b + 7 := by omega
    have : ((a + 1) * (2 * b + 7) + (a + 1 + (b + 4))) / (2 * b + 7) = a + 1 :=
      Nat.div_eq_of_lt_le (by nlinarith) (by nlinarith)
    omega

/-! ### Room 037 (littlewood-4): partial blocks, the family against 033's upper bound

`K = 2h-1`, `m = b h - 1`, `t = 3 b K - 5`, `g = h t + 3`, `f = g + t`, `N = h f + 1`. -/

/-- `t = 3 b (2h-1) - 5`. -/
def pt (b h : ℤ) : ℤ := 3 * b * (2 * h - 1) - 5

/-- `g = h t + 3`. -/
def pg (b h : ℤ) : ℤ := h * pt b h + 3

/-- `f = g + t`. -/
def pf (b h : ℤ) : ℤ := pg b h + pt b h

/-- `N = h f + 1`. -/
def pN (b h : ℤ) : ℤ := h * pf b h + 1

/-- `N = (h+1) g - 2`. -/
theorem partial_N (b h : ℤ) : pN b h = (h + 1) * pg b h - 2 := by
  unfold pN pf pg pt
  ring

/-- The spacing `L = m K` satisfies `3 L = g - h`, so `W = 3 L < g`. -/
theorem partial_L (b h : ℤ) (hh : 0 < h) :
    3 * ((b * h - 1) * (2 * h - 1)) = pg b h - h ∧ pg b h - h < pg b h := by
  refine ⟨by unfold pg pt; ring, by linarith⟩

/-- `t L = (t-1) g / 3 + 1`, i.e. `3 t L = (t - 1) g + 3`. -/
theorem partial_tL (b h : ℤ) :
    3 * (pt b h * ((b * h - 1) * (2 * h - 1))) = (pt b h - 1) * pg b h + 3 := by
  unfold pg pt
  ring

/-- `gcd(f, g) = 1` (because `t = 1` mod `3` and `g = h t + 3`). -/
theorem partial_coprime (b h : ℤ) : IsCoprime (pf b h) (pg b h) :=
  ⟨1 + (b * (2 * h - 1) - 2) * h,
    -(1 + (b * (2 * h - 1) - 2) * h + (b * (2 * h - 1) - 2)), by unfold pf pg pt; ring⟩

/-- `f g > 2 N` for `h >= 4`, `b >= 1`. -/
theorem partial_fg_gt (b h : ℤ) (hh : 4 ≤ h) (hb : 1 ≤ b) : 2 * pN b h < pf b h * pg b h := by
  have ht : 16 ≤ pt b h := by unfold pt; nlinarith
  have hg : 2 * h + 2 < pg b h := by unfold pg; nlinarith
  have hf : 0 < pf b h := by unfold pf; nlinarith
  unfold pN
  nlinarith

/-- The excess of `d = 1 + 3m` over `D_* + W/H = 2 + 3 m K / (2h)` is
`3 b / 2 - 3 / (2 h) - 1`, which is positive for `h >= 4`, `b >= 1` and unbounded in `b`. -/
theorem partial_excess (b h : ℚ) (hh : 4 ≤ h) (hb : 1 ≤ b) :
    (1 + 3 * (b * h - 1)) - (2 + 3 * ((b * h - 1) * (2 * h - 1)) / (2 * h))
      = 3 * b / 2 - 3 / (2 * h) - 1 ∧
    0 < 3 * b / 2 - 3 / (2 * h) - 1 := by
  have hh0 : 0 < h := by linarith
  constructor
  · field_simp
    ring
  · have : 3 / (2 * h) ≤ 3 / 8 := by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith
    linarith

/-- The quoted example `f = 83`, `g = 67`, `N = 333` (`h = 4`, `b = 1`): `D_f = 1`, `D_g = 2`,
`H = 8`, `W = 63`, `d = 10 > 2 + 63/8`. -/
theorem partial_example :
    pt 1 4 = 16 ∧ pg 1 4 = 67 ∧ pf 1 4 = 83 ∧ pN 1 4 = 333 ∧
    333 % 83 = 1 ∧ 333 + 2 = 5 * 67 ∧ 3 * (3 * 7) = 63 ∧ 1 + 3 * 3 = 10 ∧
    (2 : ℚ) + 63 / 8 < 10 := by
  refine ⟨by decide, by decide, by decide, by decide, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num⟩

/-! ### Room 041: the threshold `H >= 11` (i.e. `h >= 6`) in the capacity estimate -/

/-- Small-`l` load: `(l-1) + (K-l+1)/l <= K-l+1` iff `2 l <= K + 1`, for `l >= 2`. -/
theorem partial_load_small (l K : ℚ) (hl : 2 ≤ l) (hK : 2 * l ≤ K + 1) :
    (l - 1) + (K - l + 1) / l ≤ K - l + 1 := by
  have hl0 : 0 < l := by linarith
  rw [← sub_nonneg]
  have e : K - l + 1 - ((l - 1) + (K - l + 1) / l) = (K - l + 1 - l) * (l - 1) / l := by
    field_simp
    ring
  rw [e]
  apply div_nonneg _ hl0.le
  apply mul_nonneg <;> linarith

/-- Large-`l` capacity: `3 + (K-4)/3 <= K - h + 1` for `K = 2h-2` iff `h >= 6`, and for
`K = 2h-1` iff `h >= 4`.  At `h = 5`, `K = 8` it fails, so `H >= 11` is sharp for this step. -/
theorem partial_load_large_threshold :
    (∀ h : ℚ, 6 ≤ h → 3 + (2 * h - 2 - 4) / 3 ≤ (2 * h - 2) - h + 1) ∧
    (∀ h : ℚ, 4 ≤ h → 3 + (2 * h - 1 - 4) / 3 ≤ (2 * h - 1) - h + 1) ∧
    ¬ ((3 : ℚ) + (8 - 4) / 3 ≤ 8 - 5 + 1) := by
  refine ⟨fun h hh => by linarith, fun h hh => by linarith, by norm_num⟩

end Conf2Round07Island1
