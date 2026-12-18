import Mathlib

/-!
# Alternating Chebyshev nodes

Integer replay for the first 128 odd interpolation weights.
The limiting products and translation are external.
-/

namespace Conf2Round27CosGrid

/-- Product over the natural numbers strictly below n. -/
def runProd (n : ℕ) (f : ℕ → ℕ) : ℕ := Nat.rec 1 (fun i v => v * f i) n

/-- Nearest parity-compatible node at scale b/50 with ties up. -/
def node (b i : ℕ) : ℕ := 1 + i%2 + 2*((b*i*i + 50 - 50*(i%2))/100)

/-- Unit for a repeated node and ordinary distance otherwise. -/
def gap (x y : ℕ) : ℕ := (x-y) + (y-x) + (if x == y then 1 else 0)

/-- Ceiling in trillionths after division by the finite quadratic-grid correction. -/
def upper (b i : ℕ) : ℕ :=
  let x := node b i
  let num := 10^12 * runProd 641 (node b) * runProd i (fun j => 641+j)
  let den := x * runProd 641 (fun j => gap x (node b j)) * runProd i (fun j => 640-j)
  (num+den-1)/den

/-- Sum over m odd indices. -/
def heads (b m : ℕ) : ℕ := Nat.rec 0 (fun i v => v + upper b (2*i+1)) m

set_option maxRecDepth 4096
set_option maxHeartbeats 3000000

/-- Exact baseline at L = 2. -/
theorem red_sum : heads 100 128 = 1988248210810 := by decide +kernel

/-- Exact absolute sum over odd indices, rounded up term by term at L = 51/25. -/
theorem sharp_sum : heads 102 128 = 1921051041150 := by decide +kernel

/-- Alternate scale at L = 103/50. -/
theorem wider_sum : heads 103 128 = 1890194927007 := by decide +kernel

/-- Upper gate including the infinite-product correction and the index tail. -/
theorem green :
    (2 + 2*((heads 102 128 : ℚ)/10^12 / (1-640/(640^2-256^2)) +
      16/(3*2*255))) < 587018/100000 := by
  rw [sharp_sum]
  norm_num

/-- Upper gate at the wider scale. -/
theorem wide :
    (2 + 2*((heads 103 128 : ℚ)/10^12 / (1-640/(640^2-256^2)) +
      16/(3*2*255))) < 581/100 := by
  rw [wider_sum]
  norm_num

/-- Even a lower bound for the initial terms at L = 2 exceeds the budget. -/
theorem red :
    (2 + 2*(((heads 100 128 : ℚ)-128)/10^12)*(1-640/(640^2-256^2))) > 591/100 := by
  rw [red_sum]
  norm_num

/-- The largest Chebyshev node will fit in the padding budget. -/
theorem fit : 4*(51/25)*(6/5) < Real.pi^2 ∧ 4*(103/50)*(119/100) < Real.pi^2 := by
  constructor <;> nlinarith [Real.pi_gt_d2]

/-- Reflection recovers a binary rate strictly above 1.18. -/
theorem rate : (118/100 : ℚ)^4*960 < 6^4*(6/5)^2 := by norm_num

#print axioms red_sum
#print axioms sharp_sum
#print axioms wider_sum
#print axioms green
#print axioms wide
#print axioms red
#print axioms fit
#print axioms rate
end Conf2Round27CosGrid
