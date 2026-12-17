/-!
# Round 10, Island 2: independent implementation of the `1/70` table of `r10/006` and `r10/012`

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`).
Source: Cusp-Chime `round-10/island-2/room/012` Section 3 item 3 (exact formulas for `C_P_70`,
`Y_70`, `X_70`), void-lattice-16 `006`. Lean 4 core, integer arithmetic scaled by 70. The vertex
data `z`, `p`, `rho`, the partitions, the forbid rule, and the tuple `(A,q,f,(e_i),l)` follow my
Round 9 `Island2Table.lean`. Only `X_70` and `Y_70` are new, and I typed them from `012`.
`#eval` output is printed by the checker. Nothing here proves the table for all `(A, q)`:
it enumerates `1 <= A, q <= N` only.
-/

namespace ConferenceNotes.Round10.Island2Table70

/-- `ceil (n / 2)` for an integer `n`. -/
def ceilHalf (n : Int) : Int := (n + 1) / 2

/-- Local data at one vertex with `e = v_P(E_i)`, scaled by 70: `(X, Y, Y allowed)`. -/
def vertex (forbid : Bool) (A q f e : Nat) : Int × Int × Bool :=
  let Ai : Int := A
  let qi : Int := q
  let fi : Int := f
  let ei : Int := e
  let z : Int := max (if e = A then 1 else 0) (ceilHalf (ei - max (Ai - qi) (min ei (Ai - ei))))
  let pRaw : Int := qi + 1 - fi - Ai + ei - 2 * z
  let p : Int := max pRaw 0
  let rho : Int := (qi + ei - p) % 2
  let u : Int := max p rho
  let ind : Int := if p > 0 then 1 else 0
  let C : Int := if f = 0 then 70 + 35 * (Ai % 2) else 70 * (2 - fi)
  let b1 : Int := -70 * (qi + ei + 3 * z) + 10 * (6 * u - 5 * qi + 3 * rho - ind)
  let b2 : Int := -70 * (qi + ei + 3 * z) - 28 * (qi - u) + 7 * rho
  let b3 : Int := -70 * (qi + 2 * ei + 3 * z)
  let b4 : Int := -70 * (qi + 2 * ei + 2 * z)
  let b5 : Int := -56 * qi - 140 * p - 140 * ei - 280 * z
  let X : Int := C + max b1 (max b2 (max b3 (max b4 b5)))
  let Y : Int := C + 35 * qi - 140 * p - 280 * ei - 280 * z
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

/-- Score of one assignment, scaled by 70: `sum X` plus the `l` largest `Y - X` among allowed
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

/-- All `(A, q, f, es, l, score)` over `1 <= A, q <= N`, `l = 0 .. 4`. -/
def table (forbid : Bool) (N : Nat) :
    Array (Nat × Nat × Nat × (Nat × Nat × Nat × Nat) × Nat × Int) := Id.run do
  let mut res := #[]
  for A in List.range (N + 1) do
    for q in List.range (N + 1) do
      if A ≥ 1 && q ≥ 1 then
        for es in (parts A q).toList do
          for f in fRange A q do
            for l in List.range 5 do
              match score forbid A q f es l with
              | some s => res := res.push (A, q, f, es, l, s)
              | none => pure ()
  return res

/-- Summary: number of assignments, maximum score in 70ths, and every assignment with
positive score. -/
def report (forbid : Bool) (N : Nat) : String :=
  let t := table forbid N
  let mx : Int := t.foldl (fun m r => max m r.2.2.2.2.2) (-100000)
  let pos := t.filter (fun r => r.2.2.2.2.2 > 0)
  s!"N={N} forbid={forbid} assignments={t.size} max_score_70ths={mx} positive={pos.size}\n" ++
    String.intercalate "\n" (pos.toList.map (fun r =>
      s!"(A,q,f,e,l)=({r.1},{r.2.1},{r.2.2.1},{r.2.2.2.1},{r.2.2.2.2.1}) score_70ths={r.2.2.2.2.2}"))

#eval report true 7

-- Sensitivity witness: without the rule forbidding `Y` at `p = 0` and `q + e` odd.
#eval report false 7

#eval report true 12

end ConferenceNotes.Round10.Island2Table70
