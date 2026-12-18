import Mathlib

/-!
# The three-to-eight comparison at cap 47/20

The input is the bound for the eight-mode positive composite charge
and the lower bound on the reference integral. The analytic estimates
and quadrature enumeration are separate from these real consequences.
-/
namespace Conf2Round30.ProjectedGap

/-- Assemble the PB-half charge and compare it with the three-mode cap. -/
theorem charge :
    (1174057789 : ℚ)/50000000 +
      (223327007/10000000 + 153751111/25000000 + 21377241/20000000)/2 =
      12242227/320000 ∧
    (8996837949 : ℚ)/100000000 - (47/20)*(12242227/320000) =
      51619967/800000000 ∧
    (2351686 : ℚ)/1000000 < 17993675898/7651391875 ∧
    (17993675898 : ℚ)/7651391875 < 2351687/1000000 := by
  norm_num

/-- With residuals E minus observed for each difference against frequency one,
the deficit pays for the errors of the first two and last five differences. -/
theorem budget {p r₃ r₅ r₇ r₉ r₁₁ r₁₃ r₁₅ u v : ℝ}
    (h : 8996837949/100000000 ≤ 8626702731/100000000*p +
      47/20*(12242227/320000) - 56*r₃ - 4*r₅ + 2*r₇ - 2*r₉ - 3*r₁₁ + 2*r₁₃ - r₁₅)
    (a : -r₃ ≤ u) (b : -r₅ ≤ u) (c : r₇ ≤ v) (d : -r₉ ≤ v)
    (e : -r₁₁ ≤ v) (f : r₁₃ ≤ v) (g : -r₁₅ ≤ v) :
    51619967/800000000 ≤ 8626702731/100000000*p + 60*u + 10*v := by
  linarith

/-- The last five oriented residuals cannot all be small at zero prime mass. -/
theorem miss {v : ℝ} (h : 51619967/800000000 ≤ 10*v) :
    129/20000 < v ∧ 51619967/8000000000 ≤ v := by
  constructor <;> linarith

/-- The same cap forces a positive atom under exact projected agreement. -/
theorem positive {p : ℝ} (h : 51619967/800000000 ≤ 8626702731/100000000*p) :
    74796/100000000 < p ∧ 51619967/69013621848 ≤ p := by
  constructor <;> linarith

/-- Independent errors on both groups can also be bounded by a common tolerance. -/
theorem common {v : ℝ} (h : 51619967/800000000 ≤ 60*v + 10*v) :
    7374281/8000000000 ≤ v := by
  linarith

/-- The quadrature margin for each of the three boxes in the five-mode converse. -/
theorem box_error :
    let ρ := (5 : ℚ)/2
    let K := (32 : ℚ)*64*8^5*4*4^6/576
    (1 : ℚ) - 3*(ρ + 1/ρ - 2)/4 > 1/4 ∧
      9*(22/7)* (ρ - 1/ρ)/16 < 4 ∧
      4*K*(2/10^17 + 4/ρ^40)*ρ/(ρ-1) + 1/10^10 < 1/10^5 := by
  norm_num

#print axioms charge
#print axioms budget
#print axioms miss
#print axioms positive
#print axioms common
#print axioms box_error
end Conf2Round30.ProjectedGap
