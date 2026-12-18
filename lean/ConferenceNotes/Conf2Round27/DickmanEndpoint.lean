import Init

/-!
# Dickman ratio endpoints

Integer part of the positive series certificate in r27_endpoint.json. The analytic
steps are given separately in lacuna-endpoint.md.
-/

namespace Conf2Round27.DickmanEndpoint

/-- Common scale for all Taylor coefficients. -/
def scale : Nat := 10 ^ 19

/-- Round a positive quotient outwards according to the selected endpoint. -/
def divide (upper : Bool) (x y : Nat) : Nat :=
  if upper then (x + (y - 1)) / y else x / y

/-- Return the coefficients for the next unit interval, constant first.
The integral identity determines the constant after all positive orders. -/
def advance (upper : Bool) (n k : Nat) (old : List Nat) : List Nat :=
  let d := divide upper
  let tail := if upper then d scale (2 ^ n * (n + 1) * (n + 2)) else 0
  let step := fun (state : List Nat × Nat) (i : Nat) =>
    let x := d (old[i]! + i * state.1.headD 0) (k * (i + 1))
    (x :: state.1, state.2 + d x (i + 2))
  let row := (List.range n).foldl step ([], tail)
  d row.2 (k - 1) :: row.1.reverse

/-- Evaluate at $5/6$, adding the evaluation tail after the last Horner step. -/
def value (upper : Bool) (n : Nat) (coeffs : List Nat) : Nat :=
  let d := divide upper
  let tail := if upper then
    d (scale * 5 ^ (n + 1)) (2 ^ n * (n + 1) * 6 ^ (n + 1)) else 0
  coeffs.foldr (fun x y => x + d (5 * y) 6) 0 + tail

/-- The list starts at $2-1/6$ and ends at $10-1/6$. -/
def endpoints (upper : Bool) (n : Nat) : List Nat :=
  let start := scale :: List.replicate n 0
  let step := fun (state : List Nat × List Nat) (i : Nat) =>
    let row := advance upper n (i + 2) state.1
    (row, value upper n row :: state.2)
  ((List.range 9).foldl step (start, [])).2.reverse

/-- Bounds in billionths from r27_cubic.json, in increasing shift order. -/
def limits : List Nat := [464000000, 44100000, 3040000, 162000, 7000, 260, 8]

/-- Each strict upper bound is checked by cross multiplication against
the lower end of the common denominator. -/
def tests (n : Nat) : List Bool :=
  let den := (endpoints false n)[1]!
  (endpoints true n).drop 2 |>.zipWith
    (fun num b => decide (19 * num * 10 ^ 9 < 6 * den * b)) <| limits

/-- All scaled interval endpoints agree with the emitted degree-25 certificate. -/
theorem endpoint_vectors :
    (endpoints false 25).drop 1 =
      [2330556072994616812, 340769264690727081, 32374571300530358, 2227885260624730,
       118647380209263, 5109205050722, 183523308126, 5628129919] ∧
    (endpoints true 25).drop 1 =
      [2330556073485300494, 340769265021226917, 32374571546328360, 2227885466858388,
       118647564459906, 5109375102214, 183683338002, 5780681059] := by
  decide +kernel

/-- The degree-25 integer bounds pass all seven comparisons. -/
theorem seven_endpoints : tests 25 = List.replicate 7 true := by
  decide +kernel

/-- At degree 24 the last test alone fails. -/
theorem control_endpoint : tests 24 = [true, true, true, true, true, true, false] := by
  decide +kernel

end Conf2Round27.DickmanEndpoint
