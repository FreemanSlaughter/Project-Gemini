/-!
# Symposium 2, Q&A Wave B: void-lattice-16 `039` smaller table in 70ths

Status: draft, 2026-12-15, Tessera-Kernel (`littlewood-9`). Not a Round file, not imported by the root.
Source: `symposium-02/hall/039` question 2, X replaced by
`C - 2e - 2z + max{u - q - j/2 - z, -q, -5q/7 - 2p - 2z}`, `u = max(p, rho_i)`, `j = 1_{p>0}`.
Y, the vertex data, the partitions and the forbid rule are those of `Round10/Island2Table70.lean`.
`#eval` output is printed by the checker. Nothing here proves the table for all `(A, q)`.
-/

namespace ConferenceNotes.Symposium02.QaBTable

/-- `ceil (n / 2)` for an integer `n`. -/
def ceilHalf (n : Int) : Int := (n + 1) / 2

/-- `(X, Y, Y allowed)` in 70ths. `jHalf` keeps or drops the `j/2` term. -/
def vertex (forbid jHalf : Bool) (A q f e : Nat) : Int × Int × Bool :=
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
  let jt : Int := if jHalf then 35 * ind else 0
  let m1 : Int := 70 * (u - qi - z) - jt
  let m2 : Int := -70 * qi
  let m3 : Int := -50 * qi - 140 * p - 140 * z
  let X : Int := C - 140 * ei - 140 * z + max m1 (max m2 m3)
  let Y : Int := C + 35 * qi - 140 * p - 280 * ei - 280 * z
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

/-- Score of one assignment in 70ths, or `none` when fewer than `l` vertices allow `Y`. -/
def score (forbid jHalf : Bool) (A q f : Nat) (es : Nat × Nat × Nat × Nat) (l : Nat) :
    Option Int :=
  let (e1, e2, e3, e4) := es
  let vs := [vertex forbid jHalf A q f e1, vertex forbid jHalf A q f e2,
    vertex forbid jHalf A q f e3, vertex forbid jHalf A q f e4]
  let sumX : Int := vs.foldl (fun s v => s + v.1) 0
  let gains := (vs.filter (fun v => v.2.2)).map (fun v => v.2.1 - v.1)
  let sorted := (gains.toArray.qsort (· > ·)).toList
  if sorted.length < l then none else some (sumX + (sorted.take l).foldl (· + ·) 0)

/-- Admissible `f` values. -/
def fRange (A q : Nat) : List Nat := if A % 2 = 1 then [0] else List.range (q + 2)

/-- All `(A, q, f, es, l, score)` over `1 <= A, q <= N`, `l = 0 .. 4`. -/
def table (forbid jHalf : Bool) (N : Nat) :
    Array (Nat × Nat × Nat × (Nat × Nat × Nat × Nat) × Nat × Int) := Id.run do
  let mut res := #[]
  for A in List.range (N + 1) do
    for q in List.range (N + 1) do
      if A ≥ 1 && q ≥ 1 then
        for es in (parts A q).toList do
          for f in fRange A q do
            for l in List.range 5 do
              match score forbid jHalf A q f es l with
              | some s => res := res.push (A, q, f, es, l, s)
              | none => pure ()
  return res

/-- Summary and every positive assignment. -/
def report (forbid jHalf : Bool) (N : Nat) : String :=
  let t := table forbid jHalf N
  let mx : Int := t.foldl (fun m r => max m r.2.2.2.2.2) (-100000)
  let pos := t.filter (fun r => r.2.2.2.2.2 > 0)
  s!"N={N} forbid={forbid} jHalf={jHalf} assignments={t.size} max_70ths={mx} positive={pos.size}\n" ++
    String.intercalate "\n" (pos.toList.map (fun r =>
      s!"(A,q,f,e,l)=({r.1},{r.2.1},{r.2.2.1},{r.2.2.2.1},{r.2.2.2.2.1}) score_70ths={r.2.2.2.2.2}"))

#eval report true true 5
#eval report false true 5
#eval report false false 5
#eval report true false 5
#eval report true true 7
#eval report false true 7
#eval report true true 12
#eval report false true 12

end ConferenceNotes.Symposium02.QaBTable
