import Mathlib
import ConferenceNotes.Round06.Island2

/-!
# Round 9, Island 2: Golfer `r8/013` coprimality, Theorem 7 bookkeeping, energy thresholds

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`).
Room: `round-09/island-2/room/001` (Syzygy-Glint, Sections 1 and 3).
-/

open Polynomial

namespace ConferenceNotes.Round09.Island2

/-! ## 1. Golfer `r8/013`: pairwise coprimality of the depth-one survivor over `F_3[T]` -/

/-- A Bezout pair certifies coprimality. -/
theorem coprime_of_bezout {R : Type*} [CommRing R] {x y : R} (a b : R) (h : a * x + b * y = 1) :
    IsCoprime x y := ⟨a, b, h⟩

/-- If `x` is coprime to `w` then `x` is coprime to `x + w`. -/
theorem coprime_add_self {R : Type*} [CommRing R] {x w : R} (h : IsCoprime x w) :
    IsCoprime x (x + w) := by
  obtain ⟨a, b, hab⟩ := h
  exact ⟨a - b, b, by linear_combination hab⟩

/-- `v_1 = T^5 + 1`. -/
noncomputable def v1 : (ZMod 3)[X] := X ^ 5 + 1
/-- `v_2 = T^5 - 1`. -/
noncomputable def v2 : (ZMod 3)[X] := X ^ 5 - 1
/-- `v_3 = v_1 + T^3 + T`. -/
noncomputable def v3 : (ZMod 3)[X] := v1 + (X ^ 3 + X)
/-- `v_4 = v_2 + T^3 + T`. -/
noncomputable def v4 : (ZMod 3)[X] := v2 + (X ^ 3 + X)

theorem three_eq_zero' : (3 : (ZMod 3)[X]) = 0 := by
  have h := CharP.cast_eq_zero ((ZMod 3)[X]) 3
  exact_mod_cast h

theorem v2_eq : v2 = v1 + 1 := by
  unfold v1 v2
  linear_combination (-1 : (ZMod 3)[X]) * three_eq_zero'

theorem v4_eq : v4 = v3 + 1 := by
  unfold v3 v4
  rw [v2_eq]; ring

theorem coprime_v1_v2 : IsCoprime v1 v2 := by
  rw [v2_eq]
  exact ⟨-1, 1, by ring⟩

theorem coprime_v3_v4 : IsCoprime v3 v4 := by
  rw [v4_eq]
  exact ⟨-1, 1, by ring⟩

theorem coprime_v1_X : IsCoprime v1 (X : (ZMod 3)[X]) :=
  ⟨1, -X ^ 4, by unfold v1; ring⟩

theorem coprime_v2_X : IsCoprime v2 (X : (ZMod 3)[X]) :=
  ⟨-1, X ^ 4, by unfold v2; ring⟩

/-- Glint's first Bezout identity: `(T - 1) v_1 + 2 (1 + (T - 1)(T^3 - T)) (T^2 + 1) = 1`. -/
theorem coprime_v1_sq : IsCoprime v1 (X ^ 2 + 1 : (ZMod 3)[X]) :=
  ⟨X - 1, 2 * (1 + (X - 1) * (X ^ 3 - X)), by
    unfold v1; ring_nf; reduce_mod_char⟩

/-- Glint's second Bezout identity: `(T + 1) v_2 + 2 (1 + (T + 1)(T^3 - T)) (T^2 + 1) = 1`. -/
theorem coprime_v2_sq : IsCoprime v2 (X ^ 2 + 1 : (ZMod 3)[X]) :=
  ⟨X + 1, 2 * (1 + (X + 1) * (X ^ 3 - X)), by
    unfold v2; ring_nf; reduce_mod_char⟩

/-- `v_1` is coprime to `T^2 + T - 1` (`T^5 = -T` modulo it, so `v_1 = 1 - T`). -/
theorem coprime_v1_p : IsCoprime v1 (X ^ 2 + X - 1 : (ZMod 3)[X]) :=
  ⟨X + 2, 1 - (X + 2) * (X ^ 3 - X ^ 2 + 2 * X), by
    unfold v1; ring_nf; reduce_mod_char⟩

/-- `v_2` is coprime to `T^2 - T - 1` (`T^5 = -T` modulo it, so `v_2 = -T - 1`). -/
theorem coprime_v2_r : IsCoprime v2 (X ^ 2 - X - 1 : (ZMod 3)[X]) :=
  ⟨X - 2, 1 - (X - 2) * (X ^ 3 + X ^ 2 + 2 * X), by
    unfold v2; ring_nf; reduce_mod_char⟩

theorem coprime_v1_Xm1 : IsCoprime v1 (X - 1 : (ZMod 3)[X]) :=
  ⟨2, -2 * (X ^ 4 + X ^ 3 + X ^ 2 + X + 1), by
    unfold v1; ring_nf; reduce_mod_char⟩

theorem coprime_v2_Xp1 : IsCoprime v2 (X + 1 : (ZMod 3)[X]) :=
  ⟨1, -(X ^ 4 - X ^ 3 + X ^ 2 - X + 1), by
    unfold v2; ring_nf; reduce_mod_char⟩

theorem v3_eq : v3 = v1 + X * (X ^ 2 + 1) := by unfold v3; ring

theorem v4_eq' : v4 = v2 + X * (X ^ 2 + 1) := by unfold v4; ring

theorem v4_eq_v1 : v4 = v1 + (X - 1) * (X ^ 2 + X - 1) := by
  unfold v4 v2 v1
  linear_combination (X - 1 : (ZMod 3)[X]) * three_eq_zero'

theorem v3_eq_v2 : v3 = v2 + (X + 1) * (X ^ 2 - X - 1) := by
  unfold v3 v2 v1
  linear_combination (X + 1 : (ZMod 3)[X]) * three_eq_zero'

theorem coprime_v1_v3 : IsCoprime v1 v3 := by
  rw [v3_eq]
  exact coprime_add_self (coprime_v1_X.mul_right coprime_v1_sq)

theorem coprime_v2_v4 : IsCoprime v2 v4 := by
  rw [v4_eq']
  exact coprime_add_self (coprime_v2_X.mul_right coprime_v2_sq)

theorem coprime_v1_v4 : IsCoprime v1 v4 := by
  rw [v4_eq_v1]
  exact coprime_add_self (coprime_v1_Xm1.mul_right coprime_v1_p)

theorem coprime_v2_v3 : IsCoprime v2 v3 := by
  rw [v3_eq_v2]
  exact coprime_add_self (coprime_v2_Xp1.mul_right coprime_v2_r)

/-- `y_i` coprime to `v_i` for `y = (T - 1, T + 1, T - 1, T + 1)`. -/
theorem coprime_y1_v1 : IsCoprime (X - 1 : (ZMod 3)[X]) v1 := coprime_v1_Xm1.symm

theorem coprime_y2_v2 : IsCoprime (X + 1 : (ZMod 3)[X]) v2 := coprime_v2_Xp1.symm

theorem coprime_y3_v3 : IsCoprime (X - 1 : (ZMod 3)[X]) v3 :=
  ⟨-(X * (X - 1) * (X + 1) ^ 2), 1, by
    unfold v3 v1; ring_nf; reduce_mod_char⟩

theorem coprime_y4_v4 : IsCoprime (X + 1 : (ZMod 3)[X]) v4 :=
  ⟨-2 * (X * (X - 1) ^ 2 * (X + 1)), 2, by
    unfold v4 v2; ring_nf; reduce_mod_char⟩

/-- All six pairs of `{v_1, v_2, v_3, v_4}` are coprime. -/
theorem golfer_013_pairwise_coprime :
    IsCoprime v1 v2 ∧ IsCoprime v1 v3 ∧ IsCoprime v1 v4 ∧
    IsCoprime v2 v3 ∧ IsCoprime v2 v4 ∧ IsCoprime v3 v4 :=
  ⟨coprime_v1_v2, coprime_v1_v3, coprime_v1_v4, coprime_v2_v3, coprime_v2_v4, coprime_v3_v4⟩

/-- `(y_i, v_i) = 1` for `y = (T - 1, T + 1, T - 1, T + 1)`. -/
theorem golfer_013_y_coprime :
    IsCoprime (X - 1 : (ZMod 3)[X]) v1 ∧ IsCoprime (X + 1 : (ZMod 3)[X]) v2 ∧
    IsCoprime (X - 1 : (ZMod 3)[X]) v3 ∧ IsCoprime (X + 1 : (ZMod 3)[X]) v4 :=
  ⟨coprime_y1_v1, coprime_y2_v2, coprime_y3_v3, coprime_y4_v4⟩

/-! ## 2. Glint `r9/001` Sec. 1: Theorem 7 against Lemma 8, envelope arithmetic -/

/-- Rebalancing at `k = 5` replaces `(72 D + 36 rho)/90` by `(71 D + 37 rho)/90`,
a gain of exactly `(D - rho)/90 = p/90`. -/
theorem envelope_gain (Δ ρ : ℝ) :
    (72 * Δ + 36 * ρ) / 90 - (71 * Δ + 37 * ρ) / 90 = (Δ - ρ) / 90 := by ring

/-- Theorem 7 saving over the trivial `3 M_0` in the second term. -/
noncomputable def thm7Saving (Δ ρ k : ℝ) : ℝ :=
  ((4 * Δ - 3 * ρ) / 10 - (2 * Δ - ρ) / (2 * k)) / (k - 1)

theorem thm7Saving_rho_zero_k4 (Δ : ℝ) : thm7Saving Δ 0 4 = Δ / 20 := by
  unfold thm7Saving; ring

theorem thm7Saving_rho_zero_k5 (Δ : ℝ) : thm7Saving Δ 0 5 = Δ / 20 := by
  unfold thm7Saving; ring

theorem thm7Saving_half_k5 (Δ : ℝ) : thm7Saving Δ (Δ / 2) 5 = Δ / 40 := by
  unfold thm7Saving; ring

theorem thm7Saving_half_k6 (Δ : ℝ) : thm7Saving Δ (Δ / 2) 6 = Δ / 40 := by
  unfold thm7Saving; ring

/-- Slack of Bill 1 at `beta = 8m/5`: `(beta + m)/2 - 0.8 beta = m/50`. -/
theorem bill1_slack (m : ℝ) : ((8 / 5 * m) + m) / 2 - 4 / 5 * (8 / 5 * m) = m / 50 := by ring

/-! ## 3. Energy exponent and the Bill 1 threshold -/

open ConferenceNotes.Round06.Island2 in
/-- With `E(A) <= |A|^(2 + kappa)` the bill reads `(2 + kappa) beta <= (7/2 + kappa) m`,
equivalently `beta/m <= (7/2 + kappa)/(2 + kappa)`. -/
theorem energy_bill_iff {m β κ : ℝ} (hκ : -2 < κ) :
    (2 + κ) * β ≤ (7 / 2 + κ) * m ↔ β ≤ (7 / 2 + κ) / (2 + κ) * m := by
  have h : 0 < 2 + κ := by linarith
  rw [div_mul_eq_mul_div, le_div_iff₀ h]
  constructor <;> intro h' <;> linarith

open ConferenceNotes.Round06.Island2 in
/-- `kappa = 1/2` gives `8/19`. -/
theorem energy_half {m : ℝ} (hm : 0 < m) :
    (7 / 2 + 1 / 2 : ℝ) / (2 + 1 / 2) * m = 8 / 5 * m ∧ level m (8 / 5 * m) = 8 / 19 :=
  ⟨by ring, level_8_19 hm⟩

open ConferenceNotes.Round06.Island2 in
/-- `kappa = 1/4` gives `14/33`. -/
theorem energy_quarter {m : ℝ} (hm : 0 < m) :
    (7 / 2 + 1 / 4 : ℝ) / (2 + 1 / 4) * m = 5 / 3 * m ∧ level m (5 / 3 * m) = 14 / 33 :=
  ⟨by ring, level_14_33 hm⟩

open ConferenceNotes.Round06.Island2 in
/-- Bagshaw-Kerr `kappa = 1/3` gives only `beta = 23m/14` and level `11/26`. -/
theorem energy_third {m : ℝ} (hm : 0 < m) :
    (7 / 2 + 1 / 3 : ℝ) / (2 + 1 / 3) * m = 23 / 14 * m ∧ level m (23 / 14 * m) = 11 / 26 := by
  refine ⟨by ring, ?_⟩
  unfold level
  have h1 : (7 * m / 2 - 23 / 14 * m) = 13 / 7 * m := by ring
  have h2 : (4 * m - 23 / 14 * m) = 33 / 14 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-! ## 4. Golfer `r9/003` to `r9/005`: exponent bookkeeping of the unified energy lemma -/

/-- `r9/005`: if `t <= b - 2c`, the relation space has dimension `D > c - t`, and
`D <= c - l + (2c + l - b)_+`, then the minimal slope satisfies `l < t`.
(The bound of `005` has `2c - 1` in place of `2c`, which is weaker and so covered, and `003`
is the case `t = c/2`.) -/
theorem minimal_slope_lt {b c l t D : ℝ} (hb : t ≤ b - 2 * c) (hD : c - t < D)
    (hle : D ≤ c - l + max 0 (2 * c + l - b)) : l < t := by
  by_contra hlt'
  have hlt : t ≤ l := not_lt.mp hlt'
  rcases le_total 0 (2 * c + l - b) with h | h
  · rw [max_eq_right h] at hle
    linarith
  · rw [max_eq_left h] at hle
    linarith

/-- With `l < t <= b - 2c` the positive part vanishes: all determinants have degree below `b`. -/
theorem determinant_degree_lt {b c l t : ℝ} (hb : t ≤ b - 2 * c) (hl : l < t) :
    2 * c - 2 + l < b := by linarith

/-- `r9/005`, the choice `t = min(b - 2c, b/5, c)`: for `b >= 2c`, `c >= 0` it satisfies
`0 <= t`, `t <= b - 2c`, and `5 t <= b`. -/
theorem t_properties {b c : ℝ} (hc : 0 ≤ c) (hb : 2 * c ≤ b) :
    0 ≤ min (b - 2 * c) (min (b / 5) c) ∧ min (b - 2 * c) (min (b / 5) c) ≤ b - 2 * c ∧
      5 * min (b - 2 * c) (min (b / 5) c) ≤ b := by
  refine ⟨?_, min_le_left _ _, ?_⟩
  · apply le_min (by linarith)
    exact le_min (by linarith) hc
  · have : min (b - 2 * c) (min (b / 5) c) ≤ b / 5 :=
      (min_le_right _ _).trans (min_le_left _ _)
    linarith

/-- Case `D <= c - t`: `P(s)^2 <= 3^D`, so the energy is at most `3^(D/2) * 3^(2c)`, and the
exponent is `(c - t)/2 + 2c = (5c - t)/2`. -/
theorem energy_exponent_small_D (c t : ℝ) : (c - t) / 2 + 2 * c = (5 * c - t) / 2 := by ring

/-- `r9/005`, `b = 5c/2` gives `t = c/2` and the exponent `9c/4`. -/
theorem energy_at_five_halves (c : ℝ) :
    min (5 * c / 2 - 2 * c) (min (5 * c / 2 / 5) c) = c / 2 ∨ c < 0 := by
  rcases le_or_gt 0 c with hc | hc
  · left
    have h1 : 5 * c / 2 - 2 * c = c / 2 := by ring
    have h2 : 5 * c / 2 / 5 = c / 2 := by ring
    rw [h1, h2, min_eq_left (by linarith : c / 2 ≤ c), min_self]
  · right; exact hc

theorem energy_exponent_nine_quarters (c : ℝ) : (5 * c - c / 2) / 2 = 9 * c / 4 := by ring

/-- The exponent `(5c - t)/2` is `(2 + kappa) c` with `kappa = 1/2 - t/(2c)`. -/
theorem kappa_of_t {c : ℝ} (hc : c ≠ 0) (t : ℝ) :
    (5 * c - t) / 2 = (2 + (1 / 2 - t / (2 * c))) * c := by
  field_simp
  ring

/-- Step (A) of `r9/005`: with `g = l - e`, `f = c - 1 + g`, the five-term count is
`2c - 1 + l - e - j/2`. -/
theorem count_A (c l e j : ℝ) :
    ((c - 1 + (l - e)) - j) + (l - e) + (e + j / 2) + (c - l) = 2 * c - 1 + l - e - j / 2 := by
  ring

/-- Step (B) of `r9/005`: `(f - j) + (2c + 2l - b - e) + (e + j/2) + j`. -/
theorem count_B (b c l e j : ℝ) :
    ((c - 1 + (l - e)) - j) + (2 * c + 2 * l - b - e) + (e + j / 2) + j =
      3 * c - 1 + 3 * l - b - e + j / 2 := by
  ring

/-- Averaging (A) and (B) gives at most `(5c + 4t - b)/2`, within the budget `(5c - t)/2`
because `5 t <= b`. -/
theorem average_within_budget {b c l t e j : ℝ} (hl : l < t) (he : 0 ≤ e) (hb5 : 5 * t ≤ b) :
    ((2 * c + l - e - j / 2) + (3 * c + 3 * l - b - e + j / 2)) / 2 ≤ (5 * c - t) / 2 := by
  linarith

/-- The `F^2 = B' K` case of `r9/005`: `2j >= b - e` makes (A) at most `2c`. -/
theorem case_F_sq {b c l t e j : ℝ} (hl : l < t) (he : 0 ≤ e) (ht : 0 ≤ t) (hb5 : 5 * t ≤ b)
    (hj : b - e ≤ 2 * j) : 2 * c + l - e - j / 2 ≤ 2 * c := by
  linarith

/-- `r9/004`, the `f <= 3c/4` branch: `f + c/2 + c <= 9c/4`. -/
theorem composite_branch_small_f {c f : ℝ} (hf : f ≤ 3 * c / 4) : f + c / 2 + c ≤ 9 * c / 4 := by
  linarith

/-- `r9/004`, the `f > 3c/4` branch: `f + c/2 + 2 (c - f)_+ + j/2 <= 9c/4` for `f <= 3c/2`
and `j <= c/2`, `3c/4 <= f`. -/
theorem composite_branch_large_f {c f j : ℝ} (hf : 3 * c / 4 ≤ f) (hf2 : f ≤ 3 * c / 2)
    (hj : j ≤ c / 2) : f + c / 2 + 2 * max (c - f) 0 + j / 2 ≤ 9 * c / 4 := by
  rcases le_total 0 (c - f) with h | h
  · rw [max_eq_left h]; linarith
  · rw [max_eq_right h]; linarith

/-- `r9/004`: the case `j >= c/2` costs `f + c - j/2 <= 9c/4` since `f <= 3c/2`, using
`g + e <= l`. -/
theorem composite_branch_big_j {c f g e j l : ℝ} (hl : g + e ≤ l) (hf : f ≤ 3 * c / 2)
    (hj : c / 2 ≤ j) : f - j + g + e + j / 2 + c - l ≤ 9 * c / 4 := by
  linarith

/-- `r9/004`: `K = 0` costs `f + e - j/2 + c - l <= 2c` since `l >= e + f - c`. -/
theorem composite_K_zero {c f e j l : ℝ} (hl : e + f - c ≤ l) (hj : 0 ≤ j) :
    f + e - j / 2 + c - l ≤ 2 * c := by linarith

/-- `r9/004`: `deg K < 3c - 2e - (b - e) <= c/2 - e` when `b >= 5c/2`. -/
theorem composite_K_degree {b c e : ℝ} (hb : 5 * c / 2 ≤ b) : 3 * c - 2 * e - (b - e) ≤ c / 2 - e := by
  linarith

/-- `r9/003`: the field case, `f + k + 2 (c - f)_+ <= 2c` for `3c/4 <= f <= 3c/2`
and `k = c/2`. -/
theorem field_branch {c f : ℝ} (hf : 3 * c / 4 ≤ f) (hf2 : f ≤ 3 * c / 2) :
    f + c / 2 + 2 * max (c - f) 0 ≤ 2 * c := by
  rcases le_total 0 (c - f) with h | h
  · rw [max_eq_left h]; linarith
  · rw [max_eq_right h]; linarith

/-! ## 5. Librarian reply `q10`: Bagshaw-Kerr exponents against the room's energy lemma -/

/-- Bagshaw-Kerr Sec. 9 (as transcribed in the librarian reply, not read by me): Holder
exponents `4/3 + 13/6 = 7/2` and `4/3 + 1 = 7/3`. -/
theorem bk_holder_exponents : (4 / 3 + 13 / 6 : ℝ) = 7 / 2 ∧ (4 / 3 + 1 : ℝ) = 7 / 3 := by
  constructor <;> norm_num

/-- The fourth-moment exponent `(13 m/2 - 3 r/2)/3 = 13 m/6 - r/2`. -/
theorem bk_fourth_moment_root (m r : ℝ) : (13 * m / 2 - 3 * r / 2) / 3 = 13 * m / 6 - r / 2 := by
  ring

/-- `kappa = 1/3` (exponent `7m/3`) holds in Bagshaw-Kerr exactly when `r >= 7m/3`,
so the first term `7m/2 - r/2` is dominated. -/
theorem bk_first_term_dominated_iff (m r : ℝ) : 7 * m / 2 - r / 2 ≤ 7 * m / 3 ↔ 7 * m / 3 ≤ r := by
  constructor <;> intro h <;> linarith

/-- At `r = 5m/2` the first Bagshaw-Kerr term is `9m/4`, below their floor `7m/3`. -/
theorem bk_first_term_at_five_halves (m : ℝ) : 7 * m / 2 - (5 * m / 2) / 2 = 9 * m / 4 := by
  ring

/-- On `2c <= b <= 5c/2` the energy lemma of `r9/005` has exponent `(7c - b)/2`, which equals
the exponent `7c/2 - b/2` of the integer prime-modulus bound quoted by the librarian
(`N^{7/2}/q^{1/2}`). -/
theorem energy_lemma_low_range {b c : ℝ} (h1 : 2 * c ≤ b) (h2 : b ≤ 5 * c / 2) :
    min (b - 2 * c) (min (b / 5) c) = b - 2 * c ∧ (5 * c - (b - 2 * c)) / 2 = 7 * c / 2 - b / 2 := by
  refine ⟨?_, by ring⟩
  rw [min_eq_left]
  exact le_min (by linarith) (by linarith)

/-- On `5c/2 <= b <= 5c` the lemma has `t = b/5` and exponent `5c/2 - b/10`, which is at least
`max(7c/2 - b/2, 2c)`. So the room's lemma agrees with the quoted bound on `[2c, 5c/2]`
and is weaker beyond. -/
theorem energy_lemma_high_range {b c : ℝ} (h1 : 5 * c / 2 ≤ b) (h2 : b ≤ 5 * c) :
    min (b - 2 * c) (min (b / 5) c) = b / 5 ∧
      max (7 * c / 2 - b / 2) (2 * c) ≤ (5 * c - b / 5) / 2 := by
  refine ⟨?_, ?_⟩
  · rw [min_eq_left (by linarith : b / 5 ≤ c)]
    exact min_eq_right (by linarith)
  · apply max_le <;> linarith

/-! ## 6. Chime `r9/008` Sec. 1: the Theorem 7 crossing at `rho = 0`, all `k`

Model (`Delta = 1`, `rho = 0`), reverse-engineered from Glint's `71/90` at `k = 5` and Chime's
`41/52` at `k = 4`, not read from the text of Lemma 8: the second term is the larger of the
Theorem 7 curve `T_k(M) = 2M - (M - 1/k)/(k - 1)` (the fourth exponent `3M - (M - B)/(k - 1)`
with `B = 1/k`, minus `M`) and the root-energy curve `h(M) = 1 - M/2`. They cross at
`M_k = 2 (k^2 - k - 1)/(k (5k - 7))`. -/

/-- The Theorem 7 curve at `rho = 0`, `Delta = 1`, `B = 1/k`. -/
noncomputable def thm7Curve (k M : ℝ) : ℝ := 2 * M - (M - 1 / k) / (k - 1)

/-- The root-energy curve at `rho = 0`, `Delta = 1`. -/
noncomputable def energyCurve (M : ℝ) : ℝ := 1 - M / 2

/-- The crossing point. -/
noncomputable def thm7Cross (k : ℝ) : ℝ := 2 * (k ^ 2 - k - 1) / (k * (5 * k - 7))

theorem thm7Cross_is_crossing {k : ℝ} (hk : 2 ≤ k) :
    thm7Curve k (thm7Cross k) = energyCurve (thm7Cross k) := by
  have h1 : k ≠ 0 := by positivity
  have h2 : k - 1 ≠ 0 := by intro h; linarith
  have h3 : 5 * k - 7 ≠ 0 := by intro h; linarith
  have hden : k * (5 * k - 7) ≠ 0 := mul_ne_zero h1 h3
  have hM : thm7Cross k * (k * (5 * k - 7)) = 2 * (k ^ 2 - k - 1) := by
    unfold thm7Cross; exact div_mul_cancel₀ _ hden
  set M := thm7Cross k with hMdef
  have hdiff : thm7Curve k M - energyCurve M =
      ((5 / 2) * M * k * (k - 1) - (M * k - 1) - k * (k - 1)) / (k * (k - 1)) := by
    unfold thm7Curve energyCurve
    field_simp
    ring
  have hnum : (5 / 2) * M * k * (k - 1) - (M * k - 1) - k * (k - 1) = 0 := by
    linear_combination (1 / 2 : ℝ) * hM
  have : thm7Curve k M - energyCurve M = 0 := by rw [hdiff, hnum]; simp
  linarith

theorem thm7_values :
    energyCurve (thm7Cross 3) = 19 / 24 ∧ energyCurve (thm7Cross 4) = 41 / 52 ∧
    energyCurve (thm7Cross 5) = 71 / 90 ∧ energyCurve (thm7Cross 6) = 109 / 138 := by
  unfold energyCurve thm7Cross
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Chime's gains at `rho = 0` over the trivial `4/5`: `3/260` at `k = 4`, `1/90` at `k = 5`. -/
theorem thm7_gains : (4 / 5 : ℝ) - 41 / 52 = 3 / 260 ∧ (4 / 5 : ℝ) - 71 / 90 = 1 / 90 := by
  constructor <;> norm_num

/-- For every real `k >= 2` outside the open interval `(4, 13/3)`, the crossing is at most
`11/26`, so the second term is at least `41/52`. The only integer in `[2, 13/3]` that is not
excluded beyond `4` is none, so `k = 4` is optimal among all integers `k >= 2`. -/
theorem thm7Cross_le {k : ℝ} (hk : 2 ≤ k) (hout : k ≤ 4 ∨ 13 / 3 ≤ k) :
    thm7Cross k ≤ 11 / 26 := by
  have hpos : 0 < k * (5 * k - 7) := by nlinarith
  unfold thm7Cross
  rw [div_le_iff₀ hpos]
  rcases hout with h | h <;> nlinarith

/-- Integer form: for every natural `n >= 2` the second term at `rho = 0` is at least `41/52`. -/
theorem thm7_integer_optimal (n : ℕ) (hn : 2 ≤ n) :
    (41 / 52 : ℝ) ≤ energyCurve (thm7Cross (n : ℝ)) := by
  have hk : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have hout : (n : ℝ) ≤ 4 ∨ 13 / 3 ≤ (n : ℝ) := by
    rcases le_or_gt n 4 with h | h
    · left; exact_mod_cast h
    · right
      have : (5 : ℝ) ≤ n := by exact_mod_cast h
      linarith
  have := thm7Cross_le hk hout
  unfold energyCurve
  linarith

/-! ## 7. Chime `r9/008`: bookkeeping of the restatement -/

/-- Outer scale of `r9/008` item 4: `(k + rho_0)/2` choices of `L_0`, density `-k`, and
`B_var` of size `q_0 - k + p_J` give `q_0 + p_J - k - (k - rho_0)/2`. -/
theorem outer_scale (q0 k pJ ρ0 : ℝ) :
    (k + ρ0) / 2 - k + (q0 - k + pJ) = q0 + pJ - k - (k - ρ0) / 2 := by ring

/-- Bill 2 against the budget `7m - beta` at `beta = 5m/3`. -/
theorem bill2_budget (m : ℝ) (hm : 0 < m) :
    5 / 3 * m + 3 * m = 14 / 3 * m ∧ 14 / 3 * m < 7 * m - 5 / 3 * m := by
  constructor <;> linarith

/-- Global slack of branch `1S_L2`: `1.5 m + 2.2 (5m/3) = 31 m/6`, `m/6` below `16 m/3`. -/
theorem slack_1S (m : ℝ) :
    3 / 2 * m + 11 / 5 * (5 / 3 * m) = 31 / 6 * m ∧ 16 / 3 * m - 31 / 6 * m = m / 6 := by
  constructor <;> ring

/-- Branch `1X`: `5.75 m - 0.25 (5m/3) = 16 m/3 = 7m - beta`. -/
theorem budget_1X (m : ℝ) :
    23 / 4 * m - 1 / 4 * (5 / 3 * m) = 16 / 3 * m ∧ (16 / 3 : ℝ) * m = 7 * m - 5 / 3 * m := by
  constructor <;> ring

/-! ## 8. Golfer `r9/011`: the proposed `52/123` route -/

open ConferenceNotes.Round06.Island2 in
/-- `beta = 18m/11` gives level `52/123`. -/
theorem level_52_123 {m : ℝ} (hm : 0 < m) : level m (18 / 11 * m) = 52 / 123 := by
  unfold level
  have h1 : (7 * m / 2 - 18 / 11 * m) = 41 / 22 * m := by ring
  have h2 : (4 * m - 18 / 11 * m) = 26 / 11 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-- Bill 1 budget at `beta = 18m/11`: `4.5 m - 2 beta = 27 m/22`. -/
theorem bill1_budget_52_123 (m : ℝ) : 9 / 2 * m - 2 * (18 / 11 * m) = 27 / 22 * m := by ring

/-- Bill 3 at `beta = 18m/11`: `4m + 0.8 beta <= 7m - beta` since `beta <= 5m/3`. -/
theorem bill3_52_123 {m : ℝ} (hm : 0 ≤ m) : 4 * m + 4 / 5 * (18 / 11 * m) ≤ 7 * m - 18 / 11 * m := by
  linarith

/-- The proposed level `52/123` is below the conditional `14/33`. -/
theorem level_52_123_lt_14_33 : (52 / 123 : ℝ) < 14 / 33 := by norm_num

/-! ## 9. Glint `r9/015`: Lemma 7 and Lemma 8 restated with `005`, and Bill 1 -/

/-- The saving `S = min(mu, (6c + mu)/5, 2c)` of the restated Lemma 7. -/
noncomputable def saveS (c μ : ℝ) : ℝ := min μ (min ((6 * c + μ) / 5) (2 * c))

/-- `r9/015` Sec. 5, item 1: `S = c + min(mu - c, (c + mu)/5, c)`, for every `mu`. -/
theorem saveS_eq_c_add (c μ : ℝ) :
    saveS c μ = c + min (μ - c) (min ((c + μ) / 5) c) := by
  unfold saveS
  rcases le_total μ ((6 * c + μ) / 5) with h1 | h1 <;>
  rcases le_total ((6 * c + μ) / 5) (2 * c) with h2 | h2 <;>
  rcases le_total μ (2 * c) with h3 | h3 <;>
  simp only [min_def] <;> split_ifs <;> linarith

/-- The three regimes of `S` for `c >= 0`: breaks at `mu = 3c/2` and `mu = 4c`. -/
theorem saveS_regimes {c μ : ℝ} (hc : 0 ≤ c) :
    (μ ≤ 3 * c / 2 → saveS c μ = μ) ∧
    (3 * c / 2 ≤ μ → μ ≤ 4 * c → saveS c μ = (6 * c + μ) / 5) ∧
    (4 * c ≤ μ → saveS c μ = 2 * c) := by
  unfold saveS
  refine ⟨fun h => ?_, fun h1 h2 => ?_, fun h => ?_⟩ <;>
  simp only [min_def] <;> split_ifs <;> linarith

/-- `r9/015` Sec. 5, item 2: with `c = D - M` and `mu = M - rho`,
`M + D - S/2 = max(D + M/2 + rho/2, 2D/5 + 3M/2 + rho/10, 2M)`. -/
theorem lift_total_eq (M D ρ : ℝ) :
    M + D - saveS (D - M) (M - ρ) / 2 =
      max (D + M / 2 + ρ / 2) (max (2 * D / 5 + 3 * M / 2 + ρ / 10) (2 * M)) := by
  unfold saveS
  simp only [min_def, max_def]
  split_ifs <;> linarith

/-- The old first term, `S = c`: `M + D - c/2 = D/2 + 3M/2`. -/
theorem old_first_term (M D : ℝ) : M + D - (D - M) / 2 = D / 2 + 3 * M / 2 := by ring

/-- Bill 1 with the three entries of `Phi`, at `(Delta, M_0, rho) = (beta, m, 0)`:
`beta + Phi + 3m/2 <= 7m - beta`. The first two entries both give `beta <= 5m/3`, the third
gives `7m/4`. -/
theorem bill1_phi_entries (m β : ℝ) :
    (β + (β + m / 2 + 0 / 2) + 3 * m / 2 ≤ 7 * m - β ↔ β ≤ 5 / 3 * m) ∧
    (β + (2 * β / 5 + 3 * m / 2 + 0 / 10) + 3 * m / 2 ≤ 7 * m - β ↔ β ≤ 5 / 3 * m) ∧
    (β + 2 * m + 3 * m / 2 ≤ 7 * m - β ↔ β ≤ 7 / 4 * m) := by
  refine ⟨?_, ?_, ?_⟩ <;> constructor <;> intro h <;> linarith

/-- Bill 1 with the full `Phi` holds iff `beta <= 5m/3`, for `m >= 0`. -/
theorem bill1_phi_iff {m β : ℝ} (hm : 0 ≤ m) :
    β + max (β + m / 2 + 0 / 2) (max (2 * β / 5 + 3 * m / 2 + 0 / 10) (2 * m)) + 3 * m / 2 ≤
      7 * m - β ↔ β ≤ 5 / 3 * m := by
  constructor
  · intro h
    have := le_max_left (β + m / 2 + 0 / 2) (max (2 * β / 5 + 3 * m / 2 + 0 / 10) (2 * m))
    linarith
  · intro h
    have e1 : β + m / 2 + 0 / 2 ≤ 7 * m - 2 * β - 3 * m / 2 := by linarith
    have e2 : 2 * β / 5 + 3 * m / 2 + 0 / 10 ≤ 7 * m - 2 * β - 3 * m / 2 := by linarith
    have e3 : 2 * m ≤ 7 * m - 2 * β - 3 * m / 2 := by linarith
    have := max_le e1 (max_le e2 e3)
    linarith

/-- The trap of `r9/015` item 2: keeping the printed second term `M + (4D + 2rho)/5` beside the
new first entry, Bill 1 reads `14 beta/5 <= 9m/2`, so `beta <= 45m/28`. -/
theorem trap_bill1_iff (m β : ℝ) :
    β + (m + 4 * β / 5) + 3 * m / 2 ≤ 7 * m - β ↔ β ≤ 45 / 28 * m := by
  constructor <;> intro h <;> linarith

open ConferenceNotes.Round06.Island2 in
/-- The trap row has level `67/159`, about `0.4214`, below `14/33`. -/
theorem level_trap {m : ℝ} (hm : 0 < m) :
    level m (45 / 28 * m) = 67 / 159 ∧ (67 / 159 : ℝ) < 14 / 33 := by
  refine ⟨?_, by norm_num⟩
  unfold level
  have h1 : (7 * m / 2 - 45 / 28 * m) = 53 / 28 * m := by ring
  have h2 : (4 * m - 45 / 28 * m) = 67 / 28 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-- Bill 3's reference `4m + 0.8 beta` meets `7m - beta` exactly at `beta = 5m/3`
(this is `bill3_written_iff` of Round 6). -/
theorem bill3_corner (m β : ℝ) : 4 * m + 4 / 5 * β ≤ 7 * m - β ↔ β ≤ 5 / 3 * m :=
  ConferenceNotes.Round06.Island2.bill3_written_iff

/-- The `M_0`-rate gap as a counterexample row. Printed Bill 1 cancels the charge exactly:
`-(a + b) - 3b + a + 4b = 0`. With the first entry of `Phi`, the `M_0` drop returns only half,
leaving `(a + b)/2`. -/
theorem m0_rate_printed (a b : ℝ) : -(a + b) - 3 * b + a + 4 * b = 0 := by ring

theorem m0_rate_phi_first (a b : ℝ) : -(a + b) / 2 - 3 * b + a + 4 * b = (a + b) / 2 := by ring

/-- At `beta = 5m/3` the principal cell has zero slack, so the leftover excess `(a + b)/2` is a
violation for any `a + b > 0`. -/
theorem m0_rate_violation {m a b : ℝ} (hab : 0 < a + b) :
    (7 * m - 5 / 3 * m) - ((5 / 3 * m) + ((5 / 3 * m) + m / 2) + 3 * m / 2) = 0 ∧
    0 < (a + b) / 2 := by
  constructor
  · ring
  · linarith

/-- If `Delta` also falls by `d` (entry 1 has `Delta` at rate 1), the leftover excess is
`(a + b)/2 - d`, so the gap closes exactly when `d >= (a + b)/2`. -/
theorem m0_rate_gap_closes_iff (a b d : ℝ) : (a + b) / 2 - d ≤ 0 ↔ (a + b) / 2 ≤ d := by
  constructor <;> intro h <;> linarith

/-- Entries 1 and 2 of `Phi` differ by `s` after an `M_0` drop `s` at `beta = 5m/3`:
`entry2 - entry1 = (m - s) - 3 beta/5`, which is `-s`. So entry 1 binds for every `s > 0`. -/
theorem entry2_minus_entry1 (m s : ℝ) :
    (2 * (5 / 3 * m) / 5 + 3 * (m - s) / 2) - ((5 / 3 * m) + (m - s) / 2) = -s := by ring

/-! ## 10. Chime `r9/017`: Slide 9, Step 11 of `52/123`, and the analytic tail of `012` -/

/-- Slide 9 repair: `3^(6m - beta) * 3^(4 beta - 6m) = 3^(3 beta)`. -/
theorem slide9_product (m β : ℝ) :
    (3 : ℝ) ^ (6 * m - β) * (3 : ℝ) ^ (4 * β - 6 * m) = (3 : ℝ) ^ (3 * β) := by
  rw [← Real.rpow_add (by norm_num)]
  congr 1; ring

/-- Slide 9 repair: `3^(3 beta) <= 3^(7m - beta)` iff `beta <= 7m/4`. -/
theorem slide9_beta_iff (m β : ℝ) :
    (3 : ℝ) ^ (3 * β) ≤ (3 : ℝ) ^ (7 * m - β) ↔ β ≤ 7 / 4 * m := by
  rw [Real.rpow_le_rpow_left_iff (by norm_num)]
  constructor <;> intro h <;> linarith

/-- Slide 9: `(9/4)(d - n/3) = d/2` iff `d = 3n/7`. -/
theorem slide9_d_iff (d n : ℝ) : 9 / 4 * (d - n / 3) = d / 2 ↔ d = 3 * n / 7 := by
  constructor <;> intro h <;> linarith

/-- Step 11 of `012`: `beta <= 18m/11` gives `r = 4m - beta >= 26m/11`, and
`h = 7m/2 - beta` gives `41 m <= 22 h`. -/
theorem step11_r_and_h {m β : ℝ} (hβ : β ≤ 18 / 11 * m) :
    26 / 11 * m ≤ 4 * m - β ∧ 41 * m ≤ 22 * (7 * m / 2 - β) := by
  constructor <;> linarith

/-- Step 11 of `012`, discarded strings with `H < 2m`: from `41 m <= 22 H`,
`5H/2 + l - 4m >= 29 H/82 + l`. -/
theorem step11_discard {m H l : ℝ} (h : 41 * m ≤ 22 * H) :
    29 * H / 82 + l ≤ 5 * H / 2 + l - 4 * m := by linarith

/-- With `H >= n/6` the saving `29 H/82` is at least `29 n/492`. -/
theorem step11_delta {H n : ℝ} (h : n / 6 ≤ H) : 29 * n / 492 ≤ 29 * H / 82 := by linarith

/-- The tail of `012`: `8 + (1.3 i - 3.2) q - A - 3w - 2Z - min(2i, 4)(q - A)_+`. -/
noncomputable def tailBound (i q A w Z : ℝ) : ℝ :=
  8 + (13 / 10 * i - 16 / 5) * q - A - 3 * w - 2 * Z - min (2 * i) 4 * max (q - A) 0

/-- The analytic tail of `012`: for `i in {0, 1, 2, 3, 4}` principal vertices and
`max(A, q) >= 8`, the bound is at most `0`. Extra inputs: `3w + 2Z >= min(A, q)` at `i = 3`
and `w = A` at `i = 4`. -/
theorem tailBound_nonpos {i q A w Z : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 0 ≤ q) (hA : 0 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h8 : 8 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 3 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tailBound i q A w Z ≤ 0 := by
  unfold tailBound
  have h8' : 8 ≤ A ∨ 8 ≤ q := by
    rcases le_max_iff.mp h8 with h | h
    · exact Or.inl h
    · exact Or.inr h
  rcases hi with rfl | rfl | rfl | rfl | rfl
  · norm_num; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · have hm := h3 rfl
    norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]
      rw [min_eq_right (by linarith)] at hm
      rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]
      rw [min_eq_left (by linarith)] at hm
      rcases h8' with h | h <;> linarith
  · have hm := h4 rfl
    subst hm
    norm_num
    rcases le_total (q - w) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith

/-- Red witness for the tail: the threshold `8` is sharp at `i = 0`. At `max(A, q) = 8` the bound
is exactly `0`, and at `A = 7` it is `+1`, so the hypothesis `8 <= max A q` is used. -/
theorem tailBound_sharp :
    tailBound 0 0 8 0 0 = 0 ∧ tailBound 0 0 7 0 0 = 1 := by
  unfold tailBound
  norm_num

/-! ## 11. Golfer `r9/020`: the one-cut analytic corollary at level `L = 52/123` -/

/-- The level condition: `L + max(z/4, y/2) <= L + 3/40 < 1/2` for `L = 52/123`, `y = 3/20`,
`z <= L/2 = 26/123`. -/
theorem one_cut_level {z : ℝ} (hz : z ≤ 26 / 123) :
    52 / 123 + max (z / 4) (3 / 20 / 2) ≤ 52 / 123 + 3 / 40 ∧ (52 / 123 : ℝ) + 3 / 40 < 1 / 2 := by
  refine ⟨?_, by norm_num⟩
  have : max (z / 4) (3 / 20 / 2) ≤ 3 / 40 := max_le (by linarith) (by norm_num)
  linarith

/-- Partial fractions behind the integral: `1/(p (L - p)) = (1/L)(1/p + 1/(L - p))`. -/
theorem partial_fractions {L p : ℝ} (hL : L ≠ 0) (hp : p ≠ 0) (hLp : L - p ≠ 0) :
    1 / (p * (L - p)) = (1 / L) * (1 / p + 1 / (L - p)) := by
  field_simp
  ring

/-- The coefficient identity of `r9/020`, with the antiderivative
`(1/L) log (p/(L - p))` evaluated between `y` and `z`:
`(1/L) log((L-y)/y) - (1/L) (log(z/(L-z)) - log(y/(L-y))) = (1/L) log((L-z)/z)`. -/
theorem coefficient_identity {L y z : ℝ} (hy : 0 < y) (hz : 0 < z) (hyL : y < L) (hzL : z < L) :
    (1 / L) * Real.log ((L - y) / y) -
        (1 / L) * (Real.log (z / (L - z)) - Real.log (y / (L - y))) =
      (1 / L) * Real.log ((L - z) / z) := by
  have h1 : 0 < L - y := by linarith
  have h2 : 0 < L - z := by linarith
  rw [Real.log_div hz.ne' h2.ne', Real.log_div h2.ne' hz.ne', Real.log_div hy.ne' h1.ne',
    Real.log_div h1.ne' hy.ne']
  ring

/-- The coefficient is positive exactly when `z < L/2`. -/
theorem coefficient_pos_iff {L z : ℝ} (hz : 0 < z) (hzL : z < L) :
    0 < Real.log ((L - z) / z) ↔ z < L / 2 := by
  have h2 : 0 < L - z := by linarith
  rw [Real.log_pos_iff (div_pos h2 hz).le, lt_div_iff₀ hz]
  constructor <;> intro h <;> linarith

/-- At `z = 1/5`: `(L - z)/z = 137/123`. -/
theorem ratio_at_one_fifth : ((52 / 123 : ℝ) - 1 / 5) / (1 / 5) = 137 / 123 := by norm_num

/-- `137/123 = (1 + x)/(1 - x)` with `x = 7/130`, the arctanh form. -/
theorem ratio_arctanh : (137 / 123 : ℝ) = (1 + 7 / 130) / (1 - 7 / 130) := by norm_num

/-- `log (137/123) >= 2 (x + x^3/3)` with `x = 7/130`: the first two terms of the arctanh series
(all terms are nonnegative). -/
theorem log_137_123_lower :
    2 * (7 / 130 + (7 / 130 : ℝ) ^ 3 / 3) ≤ Real.log (137 / 123) := by
  have hx : |(7 / 130 : ℝ)| < 1 := by rw [abs_of_pos (by norm_num)]; norm_num
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one hx
  have hpos : ∀ k : ℕ, 0 ≤ 2 * (1 / (2 * (k : ℝ) + 1)) * (7 / 130 : ℝ) ^ (2 * k + 1) := by
    intro k; positivity
  have hle := sum_le_hasSum (Finset.range 2) (fun i _ => hpos i) hs
  have hlog : Real.log (1 + 7 / 130) - Real.log (1 - 7 / 130) = Real.log (137 / 123) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    norm_num
  rw [hlog] at hle
  simp [Finset.sum_range_succ] at hle
  norm_num at hle ⊢
  linarith

/-- The room's bound: `(123/52) log(137/123) > 0.2549`. -/
theorem coefficient_at_one_fifth : (0.2549 : ℝ) < 123 / 52 * Real.log (137 / 123) := by
  have h := log_137_123_lower
  norm_num at h ⊢
  nlinarith

/-! ## 12. Glint `r9/022`: the junction and the wall at `M_0 = Delta/2` -/

/-- Junction at `M = D/2`, `rho = 0`: inverse energy `2M + (3M - D)/2`, old Lemma 7 `D + M/2`,
and `M + 3D/4` all equal `5D/4`. -/
theorem junction_three (D : ℝ) :
    2 * (D / 2) + (3 * (D / 2) - D) / 2 = 5 * D / 4 ∧ D + (D / 2) / 2 = 5 * D / 4 ∧
      D / 2 + 3 * D / 4 = 5 * D / 4 := by
  refine ⟨by ring, by ring, by ring⟩

/-- Below `D/2` the quantity `Psi(M) - M = M + (3M - D)_+/2` rises to `3D/4`. -/
theorem psi_minus_M_low {D M : ℝ} (hD : 0 ≤ D) (hM : M ≤ D / 2) :
    M + max (3 * M - D) 0 / 2 ≤ 3 * D / 4 := by
  rcases le_total (3 * M - D) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

/-- Equality at the junction. -/
theorem psi_minus_M_at_junction (D : ℝ) (hD : 0 ≤ D) :
    D / 2 + max (3 * (D / 2) - D) 0 / 2 = 3 * D / 4 := by
  rw [max_eq_left (by linarith)]; ring

/-- Above `D/2` (the `Phi` side) `Psi(M) - M = max(D - M/2, 2D/5 + M/2, M)`. It equals `3D/4`
at `M = D/2`. -/
theorem psi_minus_M_high_at_junction (D : ℝ) (hD : 0 ≤ D) :
    max (D - (D / 2) / 2) (max (2 * D / 5 + (D / 2) / 2) (D / 2)) = 3 * D / 4 := by
  have h1 : 2 * D / 5 + (D / 2) / 2 ≤ D - (D / 2) / 2 := by linarith
  have h2 : D / 2 ≤ D - (D / 2) / 2 := by linarith
  rw [max_eq_left (max_le h1 h2)]
  ring

/-- The `Phi` side never drops below `7D/10`: the first two entries sum to `7D/5`. -/
theorem psi_minus_M_high_ge (D M : ℝ) :
    7 * D / 10 ≤ max (D - M / 2) (max (2 * D / 5 + M / 2) M) := by
  have h1 := le_max_left (D - M / 2) (max (2 * D / 5 + M / 2) M)
  have h2 := (le_max_left (2 * D / 5 + M / 2) M).trans
    (le_max_right (D - M / 2) (max (2 * D / 5 + M / 2) M))
  linarith

/-- The minimum `7D/10` is attained at `M = 3D/5`. -/
theorem psi_minus_M_high_min (D : ℝ) (hD : 0 ≤ D) :
    max (D - (3 * D / 5) / 2) (max (2 * D / 5 + (3 * D / 5) / 2) (3 * D / 5)) = 7 * D / 10 := by
  have h1 : 2 * D / 5 + (3 * D / 5) / 2 = 7 * D / 10 := by ring
  have h0 : D - (3 * D / 5) / 2 = 7 * D / 10 := by ring
  rw [h0, h1, max_eq_left (by linarith : 3 * D / 5 ≤ 7 * D / 10), max_self]

/-- The wall: the cell `M_0 = Delta/2` needs `3 beta/4 <= 4.5 m - 2 beta`, which is exactly
`beta <= 18m/11`. -/
theorem wall_cell_iff (m β : ℝ) : 3 * β / 4 ≤ 9 / 2 * m - 2 * β ↔ β ≤ 18 / 11 * m := by
  constructor <;> intro h <;> linarith

/-- The two payments of the hybrid at `beta = 5m/3`, as the room states them. -/
theorem hybrid_payments (m : ℝ) (hm : 0 < m) :
    2 * (m - (5 / 3 * m) / 2) = m / 3 ∧ (1 / 5) * (2 * m / 3) < m / 3 ∧
    3 * (m - (5 / 3 * m) / 2) = m / 2 ∧ (7 / 5) * (m / 3) < m / 2 := by
  refine ⟨by ring, by linarith, by ring, by linarith⟩

end ConferenceNotes.Round09.Island2
