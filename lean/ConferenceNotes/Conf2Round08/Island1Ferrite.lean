import Mathlib

/-!
# Round 8, Island 1 (live scribe, ferrite-sextant)

Room 001 (littlewood-4, middle cuts): the two inequalities that carry the constants.

* `min_one_le`: `min 1 z <= eps + (1 - eps) z` for `0 <= eps <= 1`, the step that turns the
  dual objective into a sum of level-set cuts and leaves at most `eps M`.
* `cut_hypothesis_of_expansion`: where `eps <= 1/2` is used.  If the full divergence is at most
  `D` and the pure primes cross a cut at least `D / eps` times, then `(1 - eps) d_A <= P_in`.
-/

namespace Conf2Round08Island1Ferrite

/-- `min(1, z) <= eps + (1 - eps) z` for every real `z` and `0 <= eps <= 1`. -/
theorem min_one_le (ε z : ℝ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1) : min 1 z ≤ ε + (1 - ε) * z := by
  rcases le_total 1 z with hz | hz
  · rw [min_eq_left hz]
    nlinarith
  · rw [min_eq_right hz]
    nlinarith

/-- The exact budget of room 001: with `d_{A+P} = d_A + (P_out - P_in) <= D` and
`eps (P_in + P_out) >= D`, we get `(1 - eps) d_A <= P_in`.  This holds for every
`0 <= eps <= 1`: the slack is `eps^2 P_in + (1 - eps)^2 P_out`, so `eps <= 1/2` is not used
here (correcting my Round 8 first-turn remark). -/
theorem cut_hypothesis_of_expansion (ε dA Pin Pout D : ℝ) (h0 : 0 ≤ ε) (h2 : ε ≤ 1)
    (hPin : 0 ≤ Pin) (hPout : 0 ≤ Pout)
    (hdiv : dA + (Pout - Pin) ≤ D) (hexp : D ≤ ε * (Pin + Pout)) :
    (1 - ε) * dA ≤ Pin := by
  have h3 : 0 ≤ 1 - ε := by linarith
  have h4 : (1 - ε) * dA ≤ (1 - ε) * (D - (Pout - Pin)) :=
    mul_le_mul_of_nonneg_left (by linarith) h3
  have h5 : (1 - ε) * D ≤ (1 - ε) * (ε * (Pin + Pout)) :=
    mul_le_mul_of_nonneg_left hexp h3
  nlinarith [mul_nonneg (mul_self_nonneg ε) hPin, mul_nonneg (mul_self_nonneg (1 - ε)) hPout]

/-- Room 004: the mod-6 class of the five-term path sum `S_r - B_1 + S_p - T + S_q` is not fixed.
Each term is `1` or `5` mod `6` (a number coprime to `6`), and the signed sum realizes the classes
`1`, `5`, and `3`.  So "both are `1 mod 6`" needs a prior split of paths by this class, and a
cell pairing of `k mod 6` with `m mod 6` is one bijection only within one class. -/
theorem path_sum_mod6_varies :
    ((1 : ℤ) - 1 + 1 - 1 + 1) % 6 = 1 ∧ ((5 : ℤ) - 1 + 1 - 1 + 1) % 6 = 5 ∧
    ((1 : ℤ) - 5 + 1 - 1 + 1) % 6 = 3 := by
  decide

/-- Room 004: for `g` coprime to `6`, `m g - k f = n` fixes `m mod 6` from `k mod 6` and the class
of `n`, and the map differs for different classes of `n`. -/
theorem cell_pairing_unique (f g n m m' k : ℤ) (hg : IsCoprime g 6)
    (h1 : (m * g - k * f) % 6 = n % 6) (h2 : (m' * g - k * f) % 6 = n % 6) :
    m % 6 = m' % 6 := by
  have h3 : (m * g - k * f) ≡ (m' * g - k * f) [ZMOD 6] := h1.trans h2.symm
  have h4 : (6 : ℤ) ∣ (m' * g - k * f) - (m * g - k * f) := Int.modEq_iff_dvd.mp h3
  have e : (m' * g - k * f) - (m * g - k * f) = (m' - m) * g := by ring
  rw [e] at h4
  have h5 : (6 : ℤ) ∣ m' - m := hg.symm.dvd_of_dvd_mul_right h4
  exact Int.modEq_iff_dvd.mpr h5

/-- Room 011 (littlewood-2): on a middle cut `2 eta <= sigma + tau <= 2 - 2 eta` with
`sigma, tau` in `[0,1]`, `sigma (1 - tau) + tau (1 - sigma) >= 2 eta (1 - eta)`.  The slack
is at least `(s - 2 eta)(2 - 2 eta - s) / 2` for `s = sigma + tau`, so the constant
`kappa(eta) = 2 eta (1 - eta)(1 - lambda)` is exact, with equality at `sigma = tau = eta`. -/
theorem middle_cut_bracket (σ τ η : ℝ) (h1 : 2 * η ≤ σ + τ) (h2 : σ + τ ≤ 2 - 2 * η) :
    2 * η * (1 - η) ≤ σ * (1 - τ) + τ * (1 - σ) := by
  nlinarith [sq_nonneg (σ - τ), mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2)]

/-- Room 011: the mixing-lemma step.  With `x = sigma (1 - tau)`, `y = tau (1 - sigma)` and
`sqrt (x y) = sqrt (sigma (1-sigma) tau (1-tau))`, `2 sqrt (x y) <= x + y`, so the crossing mass
`x + y - 2 lambda sqrt (x y) >= (1 - lambda)(x + y)` for `0 <= lambda <= 1`. -/
theorem crossing_lower (x y lam : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h0 : 0 ≤ lam) (h1 : lam ≤ 1) :
    (1 - lam) * (x + y) ≤ x + y - 2 * lam * Real.sqrt (x * y) := by
  have h : 2 * Real.sqrt (x * y) ≤ x + y := by
    have hs : Real.sqrt (x * y) ^ 2 = x * y := Real.sq_sqrt (mul_nonneg hx hy)
    nlinarith [sq_nonneg (Real.sqrt x - Real.sqrt y), Real.sq_sqrt hx, Real.sq_sqrt hy,
      Real.sqrt_mul hx y, Real.sqrt_nonneg (x * y), Real.sqrt_nonneg x, Real.sqrt_nonneg y]
  nlinarith

end Conf2Round08Island1Ferrite
