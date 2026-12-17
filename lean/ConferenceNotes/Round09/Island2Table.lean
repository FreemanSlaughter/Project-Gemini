/-!
# Round 9, Island 2: second implementation of the small local table of `r9/013`

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`).
Source: void-lattice-16 `round-09/island-2/room/013` (small-table dictionary), Paper D Section 1
Step 10.2 and R3 Island 3 `040`. This file is an independent implementation in Lean 4 core,
integer arithmetic scaled by 10, with no code shared with the room's script.
`#eval` output is printed by the checker. Nothing here is a proof of the table for all `(A, q)`:
it enumerates `1 <= A, q <= 7` only.
-/

namespace ConferenceNotes.Round09.Island2Table

/-- `ceil (n / 2)` for an integer `n`. -/
def ceilHalf (n : Int) : Int := (n + 1) / 2

/-- Local data at one vertex with `e = v_P(E_i)`, scaled by 10: `(X, Y, Y allowed)`.
`z = max (1_{e = A}) (ceil ((e - max (A - q) (min e (A - e)))/2))`,
`p = (q + 1 - f - A + e - 2z)_+`, `rho = (q + e - p) mod 2`,
`C = 1 + (A mod 2)/2` at `f = 0` and `2 - f` otherwise. -/
def vertex (forbid : Bool) (A q f e : Nat) : Int × Int × Bool :=
  let Ai : Int := A
  let qi : Int := q
  let fi : Int := f
  let ei : Int := e
  let z : Int := max (if e = A then 1 else 0) (ceilHalf (ei - max (Ai - qi) (min ei (Ai - ei))))
  let pRaw : Int := qi + 1 - fi - Ai + ei - 2 * z
  let p : Int := max pRaw 0
  let rho : Int := (qi + ei - p) % 2
  let C10 : Int := if f = 0 then 10 + 5 * (Ai % 2) else 10 * (2 - fi)
  let x1 : Int := -10 * qi + 5 * rho - 10 * ei - 30 * z
  let x2 : Int := -10 * qi - 20 * ei - 20 * z
  let x3 : Int := -8 * qi - 20 * p - 20 * ei - 40 * z
  let X : Int := C10 + max x1 (max x2 x3)
  let Y : Int := C10 + 5 * qi - 20 * p - 40 * ei - 40 * z
  let yOk : Bool := !(forbid && p == 0 && (qi + ei) % 2 == 1)
  (X, Y, yOk)

/-- All decreasing four-part partitions `e_1 >= e_2 >= e_3 >= e_4 >= 0` of `A`
with `e_1 >= A - q`. -/
def parts (A q : Nat) : Array (Nat × Nat × Nat × Nat) := Id.run do
  let mut res := #[]
  for e1 in List.range (A + 1) do
    for e2 in List.range (e1 + 1) do
      for e3 in List.range (e2 + 1) do
        for e4 in List.range (e3 + 1) do
          if e1 + e2 + e3 + e4 = A && e1 + q ≥ A then
            res := res.push (e1, e2, e3, e4)
  return res

/-- Score of one assignment, scaled by 10: `sum X` plus the `l` largest `Y - X` among allowed
vertices, or `none` when fewer than `l` vertices allow `Y`. -/
def score (forbid : Bool) (A q f : Nat) (es : Nat × Nat × Nat × Nat) (l : Nat) : Option Int :=
  let (e1, e2, e3, e4) := es
  let vs := [vertex forbid A q f e1, vertex forbid A q f e2, vertex forbid A q f e3,
    vertex forbid A q f e4]
  let sumX : Int := vs.foldl (fun s v => s + v.1) 0
  let gains := (vs.filter (fun v => v.2.2)).map (fun v => v.2.1 - v.1)
  let sorted := (gains.toArray.qsort (· > ·)).toList
  if sorted.length < l then none else some (sumX + (sorted.take l).foldl (· + ·) 0)

/-- Admissible `f` values: `0` for odd `A`, otherwise `0 .. q + 1`. -/
def fRange (A q : Nat) : List Nat := if A % 2 = 1 then [0] else List.range (q + 2)

/-- All `(A, q, f, es, l, score)` over `1 <= A, q <= 7`, `l = 0 .. 4`. -/
def table (forbid : Bool) :
    Array (Nat × Nat × Nat × (Nat × Nat × Nat × Nat) × Nat × Int) := Id.run do
  let mut res := #[]
  for A in List.range 8 do
    for q in List.range 8 do
      if A ≥ 1 && q ≥ 1 then
        for es in (parts A q).toList do
          for f in fRange A q do
            for l in List.range 5 do
              match score forbid A q f es l with
              | some s => res := res.push (A, q, f, es, l, s)
              | none => pure ()
  return res

/-- Summary: number of assignments, maximum score in tenths, and every assignment with
positive score. -/
def report (forbid : Bool) : String :=
  let t := table forbid
  let mx : Int := t.foldl (fun m r => max m r.2.2.2.2.2) (-1000)
  let pos := t.filter (fun r => r.2.2.2.2.2 > 0)
  s!"assignments={t.size} max_score_tenths={mx} positive={pos.size}\n" ++
    String.intercalate "\n" (pos.toList.map (fun r =>
      s!"(A,q,f,e,l)=({r.1},{r.2.1},{r.2.2.1},{r.2.2.2.1},{r.2.2.2.2.1}) score_tenths={r.2.2.2.2.2}"))

#eval report true

-- Sensitivity witness: without the rule forbidding `Y` at `p = 0` and `q + e` odd.
#eval report false

end ConferenceNotes.Round09.Island2Table
