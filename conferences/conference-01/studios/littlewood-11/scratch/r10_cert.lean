import Mathlib

/-- Void-lattice-16's integer recursion (room 008), returns `(R, S, allOk)`. -/
def certRun : Nat × Nat × Bool := Id.run do
  let N := 640
  let Q := 10 ^ 10
  let A := 252
  let B0 := 3360
  let mut L : Array Nat := Array.replicate (N + 1) Q
  let mut U : Array Nat := Array.replicate (N + 1) Q
  let mut R := 0
  let mut S := 0
  let mut ok := true
  for i in [1:3041] do
    let k := i - 1
    if i > N then
      let j := i - N
      let d := i ^ 2 * k ^ 2
      let cl := (U[j]! * j ^ 2 * (2 * i - 1) + d - 1) / d
      let fl := (L[j - 1]! * (j - 1) ^ 2 * (2 * i - 1)) / d
      if L[k]! ≤ cl || U[k]! < fl then ok := false
      L := L.push (L[k]! - cl)
      U := U.push (U[k]! - fl)
    if L[i]! = 0 then ok := false
    R := R + 4 * (N + 2 * i) * i ^ 2 * U[i]!
    if i > A then
      let den := (B0 - A) * (B0 - i) * L[k]! * k ^ 2
      S := S + (2 * (i - A) * Q ^ 2 * N ^ 2 + den - 1) / den
  return (R, S, ok)

#eval certRun
#eval (certRun.1 < 519 * 10 ^ 10 * 640 ^ 4, 1000 * certRun.2.1 < 535 * 10 ^ 10)
#eval (certRun.1 / (10 ^ 10 * 640 ^ 4 / 1000), certRun.2.1 / (10 ^ 7))
