import Mathlib

/-!
# One-sided integer tests for the asymptotic degree threshold

The integer checks use degree fifteen Taylor sums with a common denominator.
The limits and estimates away from the first twelve nodes are on paper.
-/

namespace Conf2Round27Cardinal

/-- Integer product over indices below n. -/
def prodN (n : ℕ) (f : ℕ → ℕ) : ℕ := Nat.rec 1 (fun i v => v * f i) n

/-- Factorial used for the Taylor denominator. -/
def fact (n : ℕ) : ℕ := prodN n (fun i => i+1)

/-- Common denominator of the truncated functions. -/
def base : ℤ := (fact 31 : ℤ)*1159^15

/-- Taylor numerator for cosine (j=0) or sinc (j=1), at signed squared argument. -/
def tay (x : ℤ) (j : ℕ) : ℤ :=
  Nat.rec (motive := fun _ => ℤ) 0 (fun i v =>
    v + (-2000*x)^i * 1159^(15-i) * ((fact 31 / fact (2*i+j) : ℕ) : ℤ)) 16

/-- Compare the polynomial at x with its signed allowance, clearing denominators. -/
def gate (x l : ℤ) : Bool :=
  let y := 1000*x-l
  let a := (tay x 0*y+38*x*tay x 1)*5000*y
  let b := base*5001*y*y
  if x == -1 then decide (20011*b < 10000*a)
  else if x == 6 then decide (1000*a < -1015*b)
  else if x%2 == 0 then decide (10000*a < 9999*b)
  else decide (-10000*a < 9999*b)

/-- Integer nodes for the upper estimate at L = 23/4. -/
def node (i : ℕ) : ℕ := 1+i%2 + 2*((23*i*i+4-4*(i%2))/8)

/-- Rounded absolute interpolation term at an odd index. -/
def term (i : ℕ) : ℕ :=
  let x := node i
  let a := 10^12 * prodN 641 node * prodN i (fun j => 641+j)
  let b := x * prodN 641 (fun j =>
    (node j-x)+(x-node j)+(if x == node j then 1 else 0)) * prodN i (fun j => 640-j)
  (a+b-1)/b

/-- Sum of rounded absolute weights over odd indices. -/
def headSum : ℕ := Nat.rec 0 (fun i v => v+term (2*i+1)) 128

set_option maxRecDepth 4096
set_option maxHeartbeats 3000000

/-- All 26 limiting endpoint tests with slack for the Taylor tail. -/
theorem near :
    (List.range 13).all (fun i => gate ((i : ℤ)-1) 5719 && gate ((i : ℤ)-1) 5720)
      = true := by decide +kernel

/-- All 128 products for the upper estimate, rounded in trillionths. -/
theorem products : headSum = 498265343443 := by decide +kernel

/-- The refined tail suffices where the previous uniform estimate fails. -/
theorem upper :
    (2+2*((headSum : ℚ)/10^12/(1-3/8*640/(640^2-256^2))+1/(3*255))) < 3 ∧
    3 < (2+2*((headSum : ℚ)/10^12/(1-640/(640^2-256^2))+16/(3*2*255))) ∧
    (2*(24/23)/(1-16/69)*(4/3)/(57/10) : ℚ) < 2/3 := by
  rw [products]
  norm_num

/-- Local Taylor error and far-field norm margin. -/
theorem margins :
    (2*19^16 : ℚ)/263130836933693530167218012160000000 < 1/10^12 ∧
    ((19/1000)^2*(1159/500)*12/(12-5720/1000)^2 : ℚ) < (5001/5000)^2 - 1 := by
  norm_num

/-- Sufficient precision for the lower cardinal and upper gap constants. -/
theorem pi_bounds :
    5719/1000 < Real.pi^2*(1159/500)/4 ∧
    Real.pi^2*(1159/500)/4 < 5720/1000 ∧
    23 < Real.pi^2*(2331/1000) := by
  refine ⟨?_, ?_, ?_⟩ <;> nlinarith [Real.pi_gt_d4, Real.pi_lt_d4, Real.pi_pos]

#print axioms near
#print axioms products
#print axioms upper
#print axioms margins
#print axioms pi_bounds
end Conf2Round27Cardinal
