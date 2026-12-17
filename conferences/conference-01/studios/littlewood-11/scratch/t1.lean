import Mathlib

namespace T1

/-- coefficient list (low to high, monic) of the degree `k` polynomial with code `m` -/
def coeffs (k m : ℕ) : List ℕ := (List.range k).map (fun i => (m / 3 ^ i) % 3) ++ [1]

def addL : List ℕ → List ℕ → List ℕ
  | [], ys => ys
  | x :: xs, [] => x :: xs
  | x :: xs, y :: ys => ((x + y) % 3) :: addL xs ys

def lmul : List ℕ → List ℕ → List ℕ
  | [], _ => []
  | a :: f', g => addL (g.map (fun b => (a * b) % 3)) (0 :: lmul f' g)

def code (l : List ℕ) : ℕ := l.foldr (fun c acc => c + 3 * acc) 0

def prodCodes (n j : ℕ) : List ℕ :=
  (List.range (3 ^ j)).flatMap fun a =>
    (List.range (3 ^ (n - j))).map fun b =>
      code ((lmul (coeffs j a) (coeffs (n - j) b)).take n)

def reducibleList (n : ℕ) : List ℕ :=
  (List.range (n / 2)).flatMap fun j' => prodCodes n (j' + 1)

def irredList (n : ℕ) : List ℕ :=
  (List.range (3 ^ n)).filter fun m => !(reducibleList n).contains m

def countConst (n c : ℕ) : ℕ := ((irredList n).filter fun m => m % 3 == c).length

example : (irredList 2).length = 3 := by decide +kernel
example : (irredList 3).length = 8 := by decide +kernel
example : (irredList 4).length = 18 := by decide +kernel
example : (irredList 5).length = 48 := by decide +kernel
example : (irredList 6).length = 116 := by decide +kernel
example : countConst 6 1 = 56 := by decide +kernel
example : countConst 6 2 = 60 := by decide +kernel

end T1
