import Mathlib

/-!
# Round 14, Island 1, Weft-Pulsar: scalar ledger lemmas

Status: live draft. Kernel-certified means arithmetic on stated numbers only. Savings bounds,
charges, bills and analytic estimates are outside Lean.
-/

namespace ConferenceNotes.Round14.Island1Weft

/-- Weight family `w = (alpha - r)/delta`, `t = (beta - r)/delta`: the earned amount
`r w + (4 - r) t` equals `(r (alpha - beta - 4) + 4 beta)/delta` for every `r`. -/
theorem family_earn (r alpha beta delta : Real) :
    r * ((alpha - r) / delta) + (4 - r) * ((beta - r) / delta) =
      (r * (alpha - beta - 4) + 4 * beta) / delta := by
  rw [← mul_div_assoc, ← mul_div_assoc, ← add_div]
  congr 1
  ring

/-- The family earns the same amount `4 beta / delta` for every `r` exactly when `alpha = beta + 4`
(for `r = 0` and `r = 1` comparison, `delta` nonzero). -/
theorem family_constant (alpha beta delta : Real) (hd : delta ≠ 0) :
    (∀ r : Real, r * ((alpha - r) / delta) + (4 - r) * ((beta - r) / delta) = 4 * beta / delta) ↔
      alpha = beta + 4 := by
  constructor
  · intro h
    have h0 := h 0
    have h1 := h 1
    field_simp at h0 h1
    linarith
  · intro h r
    subst h
    rw [family_earn]
    congr 1
    ring

/-- Note 035 as an instance: `alpha = 20`, `beta = 16`, `delta = 48` earn `4/3` for every `r`. -/
theorem earn_035 (r : Real) :
    r * ((20 - r) / 48) + (4 - r) * ((16 - r) / 48) = 4 / 3 := by
  rw [family_earn]
  ring

/-- General row slack at `A = 2, q = 1`, no `z`: with `a` loaded seconds and the lower bounds
`s1 = 5 (1 - w)/2`, `s0 = 1/2`, `l1 = 3 - 5 t`, `l0 = 1 - t`, the total minus `4` equals
`a (4 t - 5 w/2) + 4 - 12 t - r/2 + r t`. -/
theorem row_general (r a w t : Real) :
    a * (5 * (1 - w) / 2) + (r - a) * (1 / 2) + (2 - a) * (3 - 5 * t) + (2 - r + a) * (1 - t) - 4 =
      a * (4 * t - 5 * w / 2) + 4 - 12 * t - r / 2 + r * t := by
  ring

/-- Note 035's row from the general row: `w = (20 - r)/48`, `t = (16 - r)/48` give
`(2 r (4 - r) + (28 - 3 r) a)/96`. -/
theorem row_035_from_general (r a : Real) :
    a * (4 * ((16 - r) / 48) - 5 * ((20 - r) / 48) / 2) + 4 - 12 * ((16 - r) / 48) - r / 2 +
        r * ((16 - r) / 48) = (2 * r * (4 - r) + (28 - 3 * r) * a) / 96 := by
  ring

/-- Mass exponent convention: amplitude exponent `A`, fourth-moment exponent `E`, mass exponent
`E - 4 A`. At `A = 27k` this is `E - 108k`. -/
theorem mass_exponent (E k : Real) : E - 4 * (27 * k) = E - 108 * k := by
  ring

/-- Two-tail balance: `max (a - D) (b + D) = (a + b)/2 + |D - (a - b)/2|`, so the tails meet at
`D = (a - b)/2` with common value `(a + b)/2`. -/
theorem tail_balance (a b D : Real) :
    max (a - D) (b + D) = (a + b) / 2 + |D - (a - b) / 2| := by
  rcases le_total D ((a - b) / 2) with h | h
  · rw [abs_of_nonpos (by linarith), max_eq_left (by linarith)]
    ring
  · rw [abs_of_nonneg (by linarith), max_eq_right (by linarith)]
    ring

/-- The note 037 instance: `a = 98k`, `b = 92k` balance at `D = 3k` with value `95k`. -/
theorem tail_balance_037 (k : Real) :
    max (98 * k - 3 * k) (92 * k + 3 * k) = 95 * k := by
  rw [tail_balance]
  have h : 3 * k - (98 * k - 92 * k) / 2 = 0 := by ring
  rw [h, abs_zero]
  ring

/-- Glint r14-01, line 114 of the frozen Theorem 5 draft: the five hypothesis rows. With
`s = m/6000`, `T <= 37 s`, `D = m/12`, `X + Dg + 2 d0 <= T`, `0 <= c, d, e <= Dg`,
`0 <= L, W <= X`, `d0 >= 0`, `Mp = m - L - c`, `Ys = m/2 - W - d0 - c`, `7m/4 < beta`,
`p = beta - Dg`. Row 2 holds with `2 T` (the draft prints `3 T`, which is weaker). -/
theorem line114_rows (m s T D X Dg d0 c d e L W Mp Ys beta p : Real)
    (hm : 0 < m) (hs : s = m / 6000) (hT : T ≤ 37 * s) (hD : D = m / 12)
    (hX : X + Dg + 2 * d0 ≤ T) (hc : 0 ≤ c) (hcd : c ≤ Dg) (hdD : d ≤ Dg)
    (heD : e ≤ Dg) (hL : 0 ≤ L) (hLX : L ≤ X) (hWX : W ≤ X)
    (hd0 : 0 ≤ d0) (hMp : Mp = m - L - c) (hYs : Ys = m / 2 - W - d0 - c)
    (hbeta : 7 * m / 4 < beta) (hp : p = beta - Dg) :
    (m - 2 * T ≤ Mp - d ∧ 0 < m - 2 * T) ∧
    (5 * m / 12 - 2 * T ≤ Ys - e - D ∧ 0 < 5 * m / 12 - 2 * T) ∧
    (3 * m / 4 - 37 * s ≤ p - Mp ∧ 2 * D ≤ 3 * m / 4 - 37 * s) ∧
    (p - Mp) + d + 2 * D < p ∧ 3 * m / 2 < p := by
  subst hs hD hMp hYs hp
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩ <;> linarith

/-- Threshold for the second row: `0 < 5m/12 - 2T` for every `T <= 37 s` but not for
`T <= 1300 s`, since `2 * 1300 s = 2600 m/6000 > 5m/12 = 2500 m/6000`. -/
theorem row2_threshold (m : Real) (hm : 0 < m) :
    5 * m / 12 - 2 * (1300 * (m / 6000)) < 0 ∧ 0 < 5 * m / 12 - 2 * (1000 * (m / 6000)) := by
  constructor <;> linarith

/-- Glint r14-02 counterexample and sharpness for row 2, `m = 6000`, `s = 1`, `D = 500`: with
`T = Dg = c = e = 1300`, `Ys - e - D = 3000 - 1300 - 1300 - 500 = -100 < 0`. With `T = Dg = c = e = 37`,
`Ys - e - D = 2426 = 5m/12 - 2T` exactly. -/
theorem row2_counterexample :
    (3000 - 1300 - 1300 - 500 : Real) = -100 ∧ (-100 : Real) < 0 ∧
      (3000 - 37 - 37 - 500 : Real) = 5 * 6000 / 12 - 2 * 37 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Lemma 5.1, line 45: `sum_{h < Y} 3^(Y + M - h) <= (3/2) 3^(M + Y)`. -/
theorem geom_5_1 (M Y : Nat) :
    ∑ h ∈ Finset.range Y, (3 : Real) ^ (Y + M - h) ≤ 3 / 2 * 3 ^ (M + Y) := by
  have hterm : ∀ h ∈ Finset.range Y, (3 : Real) ^ (Y + M - h) = 3 ^ (M + Y) * (1 / 3) ^ h := by
    intro h hh
    have hh' : h ≤ Y + M := by have := Finset.mem_range.mp hh; omega
    have h3 : (3 : Real) ^ (Y + M - h) * 3 ^ h = 3 ^ (Y + M) := by
      rw [← pow_add, Nat.sub_add_cancel hh']
    have h3h : (3 : Real) ^ h * (1 / 3) ^ h = 1 := by
      rw [← mul_pow]; norm_num
    calc (3 : Real) ^ (Y + M - h) = 3 ^ (Y + M - h) * (3 ^ h * (1 / 3) ^ h) := by rw [h3h]; ring
      _ = 3 ^ (Y + M) * (1 / 3) ^ h := by rw [← mul_assoc, h3]
      _ = 3 ^ (M + Y) * (1 / 3) ^ h := by rw [add_comm Y M]
  rw [Finset.sum_congr rfl hterm, ← Finset.mul_sum]
  have hg : ∑ h ∈ Finset.range Y, (1 / 3 : Real) ^ h ≤ 3 / 2 := by
    rw [geom_sum_eq (by norm_num)]
    have hp : (0 : Real) ≤ (1 / 3) ^ Y := by positivity
    rw [div_le_iff_of_neg (by norm_num)]
    linarith
  have hpos : (0 : Real) ≤ 3 ^ (M + Y) := by positivity
  calc (3 : Real) ^ (M + Y) * ∑ h ∈ Finset.range Y, (1 / 3 : Real) ^ h
      ≤ 3 ^ (M + Y) * (3 / 2) := mul_le_mul_of_nonneg_left hg hpos
    _ = 3 / 2 * 3 ^ (M + Y) := by ring

end ConferenceNotes.Round14.Island1Weft
