/-!
# Round 11, Island 2: table programs for `008` (void-lattice-16) and `007` (Cusp-Chime)

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`). No theorem here: every result
is `#eval` output, tag `[Computation]`. Lean core only, integer arithmetic.
Vertex data `z`, `p`, `rho`, partitions, forbid rule and `Y` as in `Round10/Island2Table70.lean`.
Mode `0`: the `X` of `039` in 70ths, `X = C - 2e - 2z + max{u - q - j a - z, -q, -b q - 2p - 2z}`
with `a = jt/70` and `b = bq/70` (void-lattice-16 `008` takes `a = 1/2`, any `b >= 1/2`).
Mode `1`: the exact `1700`-scaled formulas of Cusp-Chime `007` Section 3 for `23/54`.
-/

namespace ConferenceNotes.Round11.Island2Table

/-- `ceil (n / 2)` for an integer `n`. -/
def ceilHalf (n : Int) : Int := (n + 1) / 2

/-- `(X, Y, Y allowed)`. Scale: `70` in mode `0`, `1700` in mode `1`. -/
def vertex (mode : Nat) (forbid : Bool) (jt bq : Int) (A q f e : Nat) : Int × Int × Bool :=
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
  let C : Int :=
    if mode = 0 then (if f = 0 then 70 + 35 * (Ai % 2) else 70 * (2 - fi))
    else if mode = 2 then (if f = 0 then 210 + 105 * (Ai % 2) else 210 * (2 - fi))
    else (if f = 0 then 1700 + 850 * (Ai % 2) else 1700 * (2 - fi))
  let jstar : Int := if A = 1 && q = 1 && e = 0 then 1 else 0
  let b1a : Int := -2550 * qi + 1700 * u + 425 * rho - 425 * ind - 2125 * ei - 5100 * z
  let b1b : Int := -2550 * qi + 1275 * u + 850 * rho - 425 * ind - 2125 * ei - 5100 * z
  let b1c : Int := -2448 * qi + 1428 * u + 102 * rho - 170 * ind - 2210 * ei - 5100 * z
  let b1d : Int := -1700 * qi - 3400 * ei - 5100 * z
  let b2 : Int := -1700 * qi - 3400 * ei - 3400 * z
  let b3 : Int := -1300 * qi - 3400 * p - 3400 * ei - 6800 * z
  let X : Int :=
    if mode = 0 then
      C - 140 * ei - 140 * z +
        max (70 * (u - qi - z) - jt * ind) (max (-70 * qi) (-bq * qi - 140 * p - 140 * z))
    else if mode = 2 then
      C - 420 * ei - 420 * z +
        max (210 * (u - qi - z) - jt * jstar) (max (-210 * qi) (-420 * p - 420 * z))
    else C + max b1a (max b1b (max b1c (max b1d (max b2 b3))))
  let Y : Int :=
    if mode = 0 then C + 35 * qi - 140 * p - 280 * ei - 280 * z
    else if mode = 2 then C + 105 * qi - 420 * p - 840 * ei - 840 * z
    else C + 850 * qi - 3400 * p - 6800 * ei - 6800 * z
  let yOk : Bool := !(forbid && p == 0 && (qi + ei) % 2 == 1)
  (X, Y, yOk)

/-- All decreasing four-part partitions of `A` with `e_1 >= A - q`. -/
def parts (A q : Nat) : Array (Nat × Nat × Nat × Nat) := Id.run do
  let mut res := #[]
  for e1 in List.range (A + 1) do
    for e2 in List.range (e1 + 1) do
      for e3 in List.range (e2 + 1) do
        for e4 in List.range (e3 + 1) do
          if e1 + e2 + e3 + e4 = A && e1 + q ≥ A then
            res := res.push (e1, e2, e3, e4)
  return res

/-- Score of one assignment, or `none` when fewer than `l` vertices allow `Y`. -/
def score (mode : Nat) (forbid : Bool) (jt bq : Int) (A q f : Nat)
    (es : Nat × Nat × Nat × Nat) (l : Nat) : Option Int :=
  let (e1, e2, e3, e4) := es
  let vs := [vertex mode forbid jt bq A q f e1, vertex mode forbid jt bq A q f e2,
    vertex mode forbid jt bq A q f e3, vertex mode forbid jt bq A q f e4]
  let sumX : Int := vs.foldl (fun s v => s + v.1) 0
  let gains := (vs.filter (fun v => v.2.2)).map (fun v => v.2.1 - v.1)
  let sorted := (gains.toArray.qsort (· > ·)).toList
  if sorted.length < l then none else some (sumX + (sorted.take l).foldl (· + ·) 0)

/-- Admissible `f` values. -/
def fRange (A q : Nat) : List Nat := if A % 2 = 1 then [0] else List.range (q + 2)

/-- All `(A, q, f, es, l, score)` over `1 <= A, q <= N`, `l = 0 .. 4`. -/
def table (mode : Nat) (forbid : Bool) (jt bq : Int) (N : Nat) :
    Array (Nat × Nat × Nat × (Nat × Nat × Nat × Nat) × Nat × Int) := Id.run do
  let mut res := #[]
  for A in List.range (N + 1) do
    for q in List.range (N + 1) do
      if A ≥ 1 && q ≥ 1 then
        for es in (parts A q).toList do
          for f in fRange A q do
            for l in List.range 5 do
              match score mode forbid jt bq A q f es l with
              | some s => res := res.push (A, q, f, es, l, s)
              | none => pure ()
  return res

/-- Summary and every positive assignment. -/
def report (mode : Nat) (forbid : Bool) (jt bq : Int) (N : Nat) : String :=
  let t := table mode forbid jt bq N
  let mx : Int := t.foldl (fun m r => max m r.2.2.2.2.2) (-1000000)
  let pos := t.filter (fun r => r.2.2.2.2.2 > 0)
  s!"mode={mode} N={N} forbid={forbid} jt={jt} bq={bq} assignments={t.size} max={mx} positive={pos.size}\n" ++
    String.intercalate "\n" (pos.toList.map (fun r =>
      s!"(A,q,f,e,l)=({r.1},{r.2.1},{r.2.2.1},{r.2.2.2.1},{r.2.2.2.2.1}) score={r.2.2.2.2.2}"))

-- 008: a = 1/2, b = 1/2, every Y allowed.
#eval report 0 false 35 35 5
#eval report 0 false 35 35 7
#eval report 0 false 35 35 12
-- 008 sharpness: a = 0.4 (jt = 28), b = 1/2.
#eval report 0 false 28 35 5
-- 008 sharpness: a = 1/2, b = 0.4 (bq = 28).
#eval report 0 false 35 28 5
-- 007: the 1700-scaled 23/54 formulas.
#eval report 1 true 0 0 7
#eval report 1 false 0 0 7
#eval report 1 true 0 0 12
-- 013: mode 2 (scale 210): K = min(q - u + j_*/3 + z, q, 2p + 2z), forbid rule on.
#eval report 2 true 70 0 5
#eval report 2 true 70 0 7
#eval report 2 true 70 0 12
-- 013 sharpness: replace 1/3 by a < 1/3 (jt = 60 is a = 2/7).
#eval report 2 true 60 0 5
-- 013 without the forbid rule (red).
#eval report 2 false 70 0 5

end ConferenceNotes.Round11.Island2Table
