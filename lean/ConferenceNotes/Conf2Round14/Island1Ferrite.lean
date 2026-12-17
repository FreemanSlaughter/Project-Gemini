import Mathlib

namespace Conf2Round14Island1Ferrite

/-- `alpha = 9/14`, the rescaled exponent of room R13 017 at `c = 9/2`. -/
def alpha : ℚ := 9 / 14

/-- Coefficient of `x^k` in the alternating Taylor polynomial `F_lo`. -/
def fCoef (k : ℕ) : ℚ := alpha * (-alpha) ^ k / (2 * (k + 1).factorial)

/-- Coefficient of `x^k` in the alternating Taylor polynomial `H_lo`. -/
def hCoef (k : ℕ) : ℚ :=
  (-alpha) ^ k * (Nat.choose (2 * k) k) / (4 ^ k * k.factorial)

/-- Exact value of `int_0^b x^j (b-x)^k dx = b^(j+k+1) j! k! / (j+k+1)!`. -/
def beta (b : ℚ) (j k : ℕ) : ℚ :=
  b ^ (j + k + 1) * j.factorial * k.factorial / (j + k + 1).factorial

/-- The piece `p_1 = int_0^3 F_lo(x) H_lo(3-x) dx` as an exact double sum. -/
def p1 : ℚ :=
  ((List.range 8).map fun j => ((List.range 8).map fun k => fCoef j * hCoef k * beta 3 j k).sum).sum

/-- Room 026 part 1: `p_1 >= 417002/10^6`, by exact rational evaluation. -/
theorem p1_lower : (417002 : ℚ) / 1000000 ≤ p1 := by
  unfold p1 fCoef hCoef beta alpha
  norm_num [List.range, List.range.loop, Nat.factorial, Nat.choose]

/-- Coefficient lists for polynomials in one variable, lowest degree first. -/
abbrev Poly := List ℚ

/-- `F_lo` as a coefficient list of length 8. -/
def Flo : Poly := (List.range 8).map fCoef

/-- `H_lo` as a coefficient list of length 8. -/
def Hlo : Poly := (List.range 8).map hCoef

/-- `F_hi = F_lo + alpha^9 / (2 * 9!) x^8`. -/
def Fhi : Poly := Flo ++ [alpha ^ 9 / (2 * (9 : ℕ).factorial)]

/-- `H_hi = H_lo + alpha^8 C(16,8) / (4^8 * 8!) x^8`. -/
def Hhi : Poly := Hlo ++ [alpha ^ 8 * (Nat.choose 16 8) / (4 ^ 8 * (8 : ℕ).factorial)]

/-- Ordinary polynomial product. -/
def pmul (p q : Poly) : Poly :=
  (List.range (p.length + q.length - 1)).map fun n =>
    ((List.range (n + 1)).map fun j => p.getD j 0 * q.getD (n - j) 0).sum

/-- The convolution `(p * q)(s) = int_0^s p(x) q(s-x) dx`, with the printed coefficients. -/
def pconv (p q : Poly) : Poly :=
  0 :: (List.range (p.length + q.length - 1)).map fun n =>
    ((List.range (n + 1)).map fun j =>
      p.getD j 0 * q.getD (n - j) 0 * (j.factorial * (n - j).factorial : ℕ) /
        ((n + 1).factorial : ℕ)).sum

/-- `P(b - x)` as a polynomial in `x`. -/
def pflip (b : ℚ) (p : Poly) : Poly :=
  (List.range p.length).map fun i =>
    ((List.range p.length).map fun k =>
      if i ≤ k then p.getD k 0 * (Nat.choose k i) * b ^ (k - i) * (-1) ^ i else 0).sum

/-- `int_0^b P(s) ds`. -/
def pint (b : ℚ) (p : Poly) : ℚ :=
  ((List.range p.length).map fun n => p.getD n 0 * b ^ (n + 1) / (n + 1)).sum

/-- The piece `p_2^tot = (1/2) int_0^3 (F_lo * F_lo)(s) H_lo(3-s) ds`. -/
def p2tot : ℚ := pint 3 (pmul (pconv Flo Flo) (pflip 3 Hlo)) / 2

/-- Room 026 part 1: `p_2^tot >= 96895/10^6`. -/
theorem p2tot_lower : (96895 : ℚ) / 1000000 ≤ p2tot := by
  unfold p2tot pint pmul pconv pflip Flo Hlo fCoef hCoef alpha
  norm_num [List.range, List.range.loop, Nat.factorial, Nat.choose]

/-- `P(1 + w)` as a polynomial in `w`. -/
def pshift1 (p : Poly) : Poly :=
  (List.range p.length).map fun i =>
    ((List.range p.length).map fun k => if i ≤ k then p.getD k 0 * (Nat.choose k i) else 0).sum

/-- Evaluation of a coefficient list at `x`. -/
def peval (p : Poly) (x : ℚ) : ℚ :=
  ((List.range p.length).map fun n => p.getD n 0 * x ^ n).sum

/-- The piece `p_{2b,1} = (1/2) int_0^1 (F_hi * F_hi)(s) H_hi(3-s) ds`. -/
def p2b1 : ℚ := pint 1 (pmul (pconv Fhi Fhi) (pflip 3 Hhi)) / 2

/-- The piece `p_{2b,2} = (1/2) int_0^1 (F_{1,hi} * F_{1,hi})(s) H_hi(1-s) ds`. -/
def p2b2 : ℚ := pint 1 (pmul (pconv (pshift1 Fhi) (pshift1 Fhi)) (pflip 1 Hhi)) / 2

/-- The piece `p_3^tot = (1/6) int_0^3 (F_lo * F_lo * F_lo)(s) H_lo(3-s) ds`. -/
def p3tot : ℚ := pint 3 (pmul (pconv (pconv Flo Flo) Flo) (pflip 3 Hlo)) / 6

/-- The piece `p_3^bad = (1/18) F_hi(0)^3 H_hi(1)`. -/
def p3bad : ℚ := (1 / 18) * (peval Fhi 0) ^ 3 * peval Hhi 1

/-- Room 026 part 1: `p_{2b,1} <= 11364/10^6`. -/
theorem p2b1_upper : p2b1 ≤ 11364 / 1000000 := by
  unfold p2b1 pint pmul pconv pflip Fhi Hhi Flo Hlo fCoef hCoef alpha
  norm_num [List.range, List.range.loop, Nat.factorial, Nat.choose]

/-- Room 026 part 1: `p_{2b,2} <= 10530/10^6`. -/
theorem p2b2_upper : p2b2 ≤ 10530 / 1000000 := by
  unfold p2b2 pint pmul pconv pflip pshift1 Fhi Hhi Flo Hlo fCoef hCoef alpha
  norm_num [List.range, List.range.loop, Nat.factorial, Nat.choose]

/-- Room 026 part 1: `p_3^tot >= 10175/10^6`. -/
theorem p3tot_lower : (10175 : ℚ) / 1000000 ≤ p3tot := by
  unfold p3tot pint pmul pconv pflip Flo Hlo fCoef hCoef alpha
  norm_num [List.range, List.range.loop, Nat.factorial, Nat.choose]

/-- Room 026 part 1: `p_3^bad <= 1373/10^6`, with `(1/18) F_hi(0)^3 = 81/43904` and
`H_hi(1) <= 744/1000`. -/
theorem p3bad_upper : p3bad ≤ 1373 / 1000000 ∧ peval Hhi 1 ≤ 744 / 1000 ∧
    (1 / 18 : ℚ) * (peval Fhi 0) ^ 3 = 81 / 43904 := by
  unfold p3bad peval Fhi Hhi Flo Hlo fCoef hCoef alpha
  norm_num [List.range, List.range.loop, Nat.factorial, Nat.choose]

/-- Room 026 part 1, assembled: the exact pieces give `p_1 + p_2^good + p_3^good > 1/2`
for `c = 9/2`. -/
theorem nine_halves_gain : (1 : ℚ) / 2 < p1 + (p2tot - p2b1 - p2b2) + (p3tot - p3bad) := by
  have h1 := p1_lower
  have h2 := p2tot_lower
  have h3 := p2b1_upper
  have h4 := p2b2_upper
  have h5 := p3tot_lower
  have h6 := (p3bad_upper).1
  linarith

end Conf2Round14Island1Ferrite
