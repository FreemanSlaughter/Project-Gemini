/-!
# Round 10, Island 2: independent implementation of the fortieths table of `r10/015`, `r10/016`

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`).
Source: void-lattice-16 `round-10/island-2/room/016` (first four branches inside `X`, scaled by 40)
and `015` (all other local entries unchanged: the two old branches `-(q + 2e + 2z)` and
`-0.8 q - 2p - 2e - 4z`, `C_P`, `Y`, admissibility, forbid rule). Lean 4 core, integers scaled by 40.
Vertex data `z`, `p`, `rho`, partitions, forbid rule, and tuple `(A,q,f,(e_i),l)` follow my Round 9
code. `#eval` output is printed by the checker. Only `1 <= A, q <= N` is enumerated.
At the positive maximum the deltas `Y - X` per vertex are also printed.
-/

namespace ConferenceNotes.Round10.Island2Table40

/-- `ceil (n / 2)` for an integer `n`. -/
def ceilHalf (n : Int) : Int := (n + 1) / 2

/-- Local data at one vertex with `e = v_P(E_i)`, scaled by 40: `(X, Y, Y allowed)`. -/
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
  let j : Int := if p > 0 then 1 else 0
  let C : Int := if f = 0 then 40 + 20 * (Ai % 2) else 40 * (2 - fi)
  let base : Int := -40 * (qi + ei + 3 * z)
  let a1 : Int := 34 * u - 22 * qi + 14 * rho - 9 * j - 10 * ei
  let a2 : Int := 28 * u - 16 * qi + 16 * rho - 12 * j - 20 * ei
  let a3 : Int := 16 * (u - qi) + 4 * rho
  let a4 : Int := -40 * ei
  let b4 : Int := -40 * (qi + 2 * ei + 2 * z)
  let b5 : Int := -32 * qi - 80 * p - 80 * ei - 160 * z
  let X : Int := C + max (base + max a1 (max a2 (max a3 a4))) (max b4 b5)
  let Y : Int := C + 20 * qi - 80 * p - 160 * ei - 160 * z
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

/-- Score of one assignment, scaled by 40. -/
def score (forbid : Bool) (A q f : Nat) (es : Nat × Nat × Nat × Nat) (l : Nat) : Option Int :=
  let (e1, e2, e3, e4) := es
  let vs := [vertex forbid A q f e1, vertex forbid A q f e2, vertex forbid A q f e3,
    vertex forbid A q f e4]
  let sumX : Int := vs.foldl (fun s v => s + v.1) 0
  let gains := (vs.filter (fun v => v.2.2)).map (fun v => v.2.1 - v.1)
  let sorted := (gains.toArray.qsort (· > ·)).toList
  if sorted.length < l then none else some (sumX + (sorted.take l).foldl (· + ·) 0)

/-- Deltas `Y - X` at the four vertices (ignoring admissibility). -/
def deltas (forbid : Bool) (A q f : Nat) (es : Nat × Nat × Nat × Nat) : List Int :=
  let (e1, e2, e3, e4) := es
  [vertex forbid A q f e1, vertex forbid A q f e2, vertex forbid A q f e3,
    vertex forbid A q f e4].map (fun v => v.2.1 - v.1)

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

/-- Summary: number of assignments, maximum score in 40ths, positive assignments with deltas. -/
def report (forbid : Bool) (N : Nat) : String :=
  let t := table forbid N
  let mx : Int := t.foldl (fun m r => max m r.2.2.2.2.2) (-100000)
  let pos := t.filter (fun r => r.2.2.2.2.2 > 0)
  s!"N={N} forbid={forbid} assignments={t.size} max_score_40ths={mx} positive={pos.size}\n" ++
    String.intercalate "\n" (pos.toList.map (fun r =>
      s!"(A,q,f,e,l)=({r.1},{r.2.1},{r.2.2.1},{r.2.2.2.1},{r.2.2.2.2.1}) score_40ths={r.2.2.2.2.2} deltas={deltas forbid r.1 r.2.1 r.2.2.1 r.2.2.2.1}"))

#eval report true 7

-- Sensitivity witness: without the rule forbidding `Y` at `p = 0` and `q + e` odd.
#eval report false 7

#eval report true 12

end ConferenceNotes.Round10.Island2Table40
