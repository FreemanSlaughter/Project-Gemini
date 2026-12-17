import Mathlib

namespace Conf2Round17Island1Ferrite

/-- The cell map of `R * C` on a 2 x 2 square. Row `i` of `R` swaps the two columns when
`s i = true`, and column `j` of `C` swaps the two rows when `t j = true`. -/
def rc (s t : Fin 2 → Bool) (x : Fin 2 × Fin 2) : Fin 2 × Fin 2 :=
  let y : Fin 2 × Fin 2 := (if t x.2 then x.1 + 1 else x.1, x.2)
  (y.1, if s y.1 then y.2 + 1 else y.2)

/-- Number of cycles of a self-map of the 2 x 2 square, counting cell `k` when `k` is
minimal on its forward orbit. -/
def cyc (f : Fin 2 × Fin 2 → Fin 2 × Fin 2) : ℕ :=
  (Finset.univ.filter (fun k : Fin 2 × Fin 2 =>
    ∀ n ∈ Finset.range 5, k.1.val * 2 + k.2.val ≤
      ((f^[n] k).1.val * 2 + (f^[n] k).2.val))).card

/-- The sign `sgn C` of the column permutation. -/
def sgnC (t : Fin 2 → Bool) : ℤ := ∏ j : Fin 2, (if t j then -1 else 1)

/-- Coefficient of `z^c` in `P_2 (z) = sum_{R,C} sgn C * z^(cycles (R C))`. -/
def P2coeff (c : ℕ) : ℤ :=
  ∑ s : Fin 2 → Bool, ∑ t : Fin 2 → Bool, if cyc (rc s t) = c then sgnC t else 0

/-- Room 003, `m = 2`: `P_2 (z) = z^4 - z^2 = prod_{i,j in {1,2}} (z + j - i)`. -/
theorem P2_coefficients :
    P2coeff 4 = 1 ∧ P2coeff 2 = -1 ∧ P2coeff 1 = 0 ∧ P2coeff 3 = 0 := by
  unfold P2coeff
  decide +kernel

/-- Sum of two coefficient lists. -/
def ladd : List ℤ → List ℤ → List ℤ
  | [], b => b
  | a, [] => a
  | x :: xs, y :: ys => (x + y) :: ladd xs ys

/-- Product of two coefficient lists (lowest degree first). -/
def lmul : List ℤ → List ℤ → List ℤ
  | [], _ => []
  | x :: xs, b => ladd (b.map (fun y => x * y)) (0 :: lmul xs b)

/-- `n`-th power of a coefficient list. -/
def lpow (a : List ℤ) : ℕ → List ℤ
  | 0 => [1]
  | n + 1 => lmul a (lpow a n)

/-- The content polynomial `u^6 * prod_{j=1}^{11} (u - j^2)^(12-j)` of room 005, as a
coefficient list in `u = z^2`. -/
def content : List ℤ :=
  (List.range 6).map (fun _ => (0 : ℤ)) ++
  ((List.range 11).foldl
    (fun acc k => lmul acc (lpow [-(((k + 1 : ℕ) : ℤ) ^ 2), 1] (12 - (k + 1)))) [1])

/-- Room 005: the scalar of the 144-label square packet. Truncating the ramp polynomial
at `z`-degree 100 means summing the coefficients of `u^0..u^50`, and the result is
`741430683844003658969325541494943719968579400`. -/
theorem content_scalar :
    ((content.take 51).sum : ℤ) = 741430683844003658969325541494943719968579400 := by
  decide +kernel

/-- Room 005, consistency: the full coefficient sum vanishes, so the factor `(u - 1)` divides
the content polynomial and the truncated sum is a single extracted coefficient. -/
theorem content_total_zero : (content.sum : ℤ) = 0 := by
  decide +kernel

/-- Room 017, signal gain of the 150-atom one-column construction, exactly:
`2 (150/1.000001)^150 (.66/150)^148 (74!)^2 61^98 / (150! 98! xi^2)` with `xi = 10^29`. -/
def renewalGain : ℚ :=
  2 * ((150 : ℚ) / (1000001 / 1000000)) ^ 150 * ((66 / 100 : ℚ) / 150) ^ 148
    * ((Nat.factorial 74 : ℕ) : ℚ) ^ 2 * 61 ^ 98
    / (((Nat.factorial 150 : ℕ) : ℚ) * ((Nat.factorial 98 : ℕ) : ℚ) * ((10 : ℚ) ^ 29) ^ 2)

/-- Room 017, cost of all other splits: `4 (y/w)^98 / 98!` with `y/w = 2`. -/
def renewalError : ℚ := 4 * 2 ^ 98 / ((Nat.factorial 98 : ℕ) : ℚ)

/-- Room 017 margins: gain `> 1.6 * 10^-107`, error `< 2 * 10^-124`, and
gain - error - 10^-108 `> 1.4 * 10^-107`, all exactly over `ℚ`. -/
theorem renewal_margins :
    (16 : ℚ) / 10 ^ 108 < renewalGain ∧ renewalError < 2 / 10 ^ 124 ∧
      (14 : ℚ) / 10 ^ 108 < renewalGain - renewalError - 1 / 10 ^ 108 := by
  unfold renewalGain renewalError
  decide +kernel

/-- Room 026 constants (`drafts/echo_tilt.py`, final block, `n = 118`, `N = 2 n`). -/
def tiltW : ℚ := 1 / (236 * (69 / 100 : ℚ)) / 2
/-- Room 026: the mass `M = a^N / w^2` with `a = .79`. -/
def tiltM : ℚ := (79 / 100 : ℚ) ^ 236 / tiltW ^ 2
/-- Room 026: the target signal. -/
def tiltTarget : ℚ :=
  2 * tiltM / 236 * (63 / 100 : ℚ) ^ 236 / 118 ^ 2 * 63 ^ 98 / (125 * 10 ^ 28 : ℚ) ^ 2
    / ((Nat.factorial 98 : ℕ) : ℚ)
/-- Room 026: the relative error from the shift terms. -/
def tiltErr : ℚ :=
  236 * ∑ j ∈ Finset.Icc 1 98, (Nat.choose 98 j : ℚ)
    * (2 * (8 / 10 ^ 8 : ℚ) * 1400) ^ (min 40 j) * 212 ^ (j - 40) / 63 ^ j
/-- Room 026: the jump fraction. -/
def tiltJump : ℚ :=
  236 * (106 / 63 : ℚ) ^ 98 * (2 * 1400 / (125 * 10 ^ 28 : ℚ)
    + 10 * 1400 ^ 4 / (125 * 10 ^ 28 : ℚ) ^ 2)
/-- Room 026: the flat, other, mixed and baseline error terms. -/
def tiltRest : ℚ :=
  4 * 1400 ^ 48 * (8 / 10 ^ 8 : ℚ) ^ 48 * 106 ^ 50 * tiltM / ((Nat.factorial 98 : ℕ) : ℚ)
  + 8 * 200 ^ 2 * (64 / 300 : ℚ) ^ 236 * tiltM * 106 ^ 98
      / (125 * 10 ^ 28 : ℚ) ^ 2 / ((Nat.factorial 98 : ℕ) : ℚ)
  + 4 * 236 ^ 2 * (2 * 10 ^ 9 / (125 * 10 ^ 28 : ℚ)) ^ 20 * 10 ^ 236 * 106 ^ 98
      / ((Nat.factorial 98 : ℕ) : ℚ)
  + 8 * (22 / 7 : ℚ) ^ 100 / ((Nat.factorial 102 : ℕ) : ℚ)

/-- Room 026: the balanced signal `target (1 - err - jump) - rest` exceeds `2 * 10^-111`. -/
theorem tilt_margin :
    (2 : ℚ) / 10 ^ 111 < tiltTarget * (1 - tiltErr - tiltJump) - tiltRest := by
  unfold tiltTarget tiltErr tiltJump tiltRest tiltM tiltW
  decide +kernel

/-- Lower Taylor sum `sum_{k<m} x^k/k!` of `exp x`, for `x >= 0`. -/
def tlower (x : ℚ) (m : ℕ) : ℚ := ∑ k ∈ Finset.range m, x ^ k / ((Nat.factorial k : ℕ) : ℚ)

/-- Upper Taylor bound `tlower x m + x^m/m! / (1 - x/(m+1))`, valid for `0 <= x < m + 1`. -/
def tupper (x : ℚ) (m : ℕ) : ℚ :=
  tlower x m + x ^ m / ((Nat.factorial m : ℕ) : ℚ) / (1 - x / ((m : ℚ) + 1))

/-- Room 031, final block of `drafts/echo_inverse.py` (four-frequency inverse packet):
`target (1 - err - third - jump) - flat - mixed - base > 10^-105`, exactly over `ℚ`. -/
def invTarget : ℚ :=
  4 * (56 / 100 : ℚ) ^ 2 * (1 / tupper ((75 / 100 : ℚ) / (498 / 100000)) 550) * 63 ^ 98
    / (((Nat.factorial 98 : ℕ) : ℚ) * (5 * 10 ^ 30 : ℚ) ^ 2)

/-- Room 031: relative shift error. -/
def invErr : ℚ :=
  100 * ∑ j ∈ Finset.Icc 1 98, (Nat.choose 98 j : ℚ)
    * (2 * (2 / 10 ^ 8 : ℚ) * 24000) ^ (min 40 j) * 212 ^ (j - 40) / 63 ^ j

/-- Room 031: jump fraction. -/
def invJump : ℚ :=
  100 * (106 / 63 : ℚ) ^ 98 * (2 * 24000 / (5 * 10 ^ 30 : ℚ)
    + 10 * 24000 ^ 4 / (5 * 10 ^ 30 : ℚ) ^ 2)

/-- Room 031: the third-frequency fraction. -/
def invThird : ℚ := 10 ^ 5 * (106 / 63 : ℚ) ^ 98 / tlower 120 300

/-- Room 031: flat, mixed and baseline terms. -/
def invRest : ℚ :=
  5000 * (24000 * (2 / 10 ^ 8 : ℚ)) ^ 60 * 106 ^ 38 / ((Nat.factorial 98 : ℕ) : ℚ)
  + 10 ^ 5 * 106 ^ 98 / ((Nat.factorial 98 : ℕ) : ℚ) * (1 / 10 ^ 200)
  + 8 * (22 / 7 : ℚ) ^ 100 / ((Nat.factorial 102 : ℕ) : ℚ)

/-- Room 031: the four-frequency margin exceeds `10^-105`. -/
theorem inverse_margin :
    (1 : ℚ) / 10 ^ 105 < invTarget * (1 - invErr - invJump - invThird) - invRest := by
  unfold invTarget invErr invJump invThird invRest tupper tlower
  decide +kernel

/-- Room 038, `drafts/echo_twelve.py`, final block (twelve-frequency packet):
`b = .00399`, `y = 8 * 10^-8`, `xi = 1.25 * 10^30`, `D = 24000`, base `66`. -/
def twTarget : ℚ :=
  4 * (56 / 100 : ℚ) ^ 2 * (1 / tupper ((683 / 1000 : ℚ) / (399 / 100000)) 550) * 66 ^ 98
    / (((Nat.factorial 98 : ℕ) : ℚ) * (125 * 10 ^ 28 : ℚ) ^ 2)

/-- Room 038: relative shift error. -/
def twErr : ℚ :=
  100 * ∑ j ∈ Finset.Icc 1 98, (Nat.choose 98 j : ℚ)
    * (2 * (8 / 10 ^ 8 : ℚ) * 24000) ^ (min 40 j) * 212 ^ (j - 40) / 66 ^ j

/-- Room 038: jump fraction. -/
def twJump : ℚ :=
  100 * (106 / 66 : ℚ) ^ 98 * (2 * 24000 / (125 * 10 ^ 28 : ℚ)
    + 10 * 24000 ^ 4 / (125 * 10 ^ 28 : ℚ) ^ 2)

/-- Room 038: third-frequency fraction. -/
def twThird : ℚ := 10 ^ 6 * (106 / 66 : ℚ) ^ 98 / tlower 150 340

/-- Room 038: flat, mixed and baseline terms. -/
def twRest : ℚ :=
  5000 * (24000 * (8 / 10 ^ 8 : ℚ)) ^ 60 * 106 ^ 38 / ((Nat.factorial 98 : ℕ) : ℚ)
  + 10 ^ 5 * 106 ^ 98 / ((Nat.factorial 98 : ℕ) : ℚ) * (1 / 10 ^ 200)
  + 8 * (22 / 7 : ℚ) ^ 100 / ((Nat.factorial 102 : ℕ) : ℚ)

/-- Room 038: the twelve-frequency margin exceeds `2.9 * 10^-111`. -/
theorem twelve_margin :
    (29 : ℚ) / 10 ^ 112 < twTarget * (1 - twErr - twJump - twThird) - twRest := by
  unfold twTarget twErr twJump twThird twRest tupper tlower
  decide +kernel

/-- Room 045, `drafts/echo_99635.py`, final block: `b = .00361`, `y = 4 * 10^-7`,
`xi = 2.5 * 10^29`, `D = 20000`, base `66`. -/
def swTarget : ℚ :=
  4 * (43 / 100 : ℚ) ^ 2 * 66 ^ 98
    / (((Nat.factorial 98 : ℕ) : ℚ) * (25 * 10 ^ 28 : ℚ) ^ 2
      * tupper ((635 / 1000 : ℚ) / (361 / 100000)) 550)

/-- Room 045: relative shift error. -/
def swErr : ℚ :=
  10 * ∑ j ∈ Finset.Icc 1 98, (Nat.choose 98 j : ℚ)
    * (2 * (4 / 10 ^ 7 : ℚ) * 20000) ^ (min 40 j) * 212 ^ (j - 40) / 66 ^ j

/-- Room 045: jump fraction. -/
def swJump : ℚ :=
  10 * (106 / 66 : ℚ) ^ 98 * (2 * 20000 / (25 * 10 ^ 28 : ℚ)
    + 10 * 20000 ^ 4 / (25 * 10 ^ 28 : ℚ) ^ 2)

/-- Room 045: third-frequency fraction. -/
def swThird : ℚ := 10 ^ 6 * (106 / 66 : ℚ) ^ 98 / tlower 115 300

/-- Room 045: flat, mixed and baseline terms. -/
def swRest : ℚ :=
  5000 * (20000 * (4 / 10 ^ 7 : ℚ)) ^ 60 * 106 ^ 38 / ((Nat.factorial 98 : ℕ) : ℚ)
  + 10 ^ 5 * 106 ^ 98 / ((Nat.factorial 98 : ℕ) : ℚ) * (1 / 10 ^ 200)
  + 8 * (22 / 7 : ℚ) ^ 100 / ((Nat.factorial 102 : ℕ) : ℚ)

/-- Room 045: the fixed-`K` two-plateau margin exceeds `3.4 * 10^-112`. -/
theorem switch_margin :
    (34 : ℚ) / 10 ^ 113 < swTarget * (1 - swErr - swJump - swThird) - swRest := by
  unfold swTarget swErr swJump swThird swRest tupper tlower
  decide +kernel

/-- Room 060, first optional target: `2/(3/5 - s) <= 10/3 + 6 s` for `0 <= s <= 2/45`. -/
theorem maynard_ratio_bound (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 2 / 45) :
    2 / (3 / 5 - s) ≤ 10 / 3 + 6 * s := by
  have hp : 0 < 3 / 5 - s := by linarith
  rw [div_le_iff₀ hp]
  nlinarith [mul_nonneg h0 (sub_nonneg.mpr h1)]

/-- Room 060, `040` `A_14` fix polynomial: for `0 <= t <= 27/100`,
`0 <= t - t^2/3 + t^3/12` and `t - t^2/3 + t^3/12 <= t - (31/100) t^2`. -/
theorem A14_fix_polynomial (t : ℝ) (h0 : 0 ≤ t) (h1 : t ≤ 27 / 100) :
    0 ≤ t - t ^ 2 / 3 + t ^ 3 / 12 ∧ t - t ^ 2 / 3 + t ^ 3 / 12 ≤ t - (31 / 100) * t ^ 2 := by
  constructor
  · nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0, mul_nonneg h0 (sub_nonneg.mpr h1)]
  · nlinarith [mul_nonneg (mul_nonneg h0 h0) (sub_nonneg.mpr h1)]

end Conf2Round17Island1Ferrite
