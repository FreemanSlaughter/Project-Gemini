/-!
# Round 9, Island 2: second implementation of the `14/33` hybrid small table (Chime `r9/024`)

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`).
Spec: Cusp-Chime `round-09/island-2/room/024` Section 4, integer scaled by 20, hybrid scaled by 60:
`X_hyb_60 = X_old_20 + 2 X_new_20`, `Y_60 = 3 Y_20`, dictionary of Golfer `013`.
Lean 4 core only, no code shared with the room. Enumerates `1 <= A, q <= 7` only.
-/

namespace ConferenceNotes.Round09.Island2Hybrid

def ceilHalf (n : Int) : Int := (n + 1) / 2

/-- `(X_hyb_60, Y_60, Y allowed)` at one vertex with `e = v_P(E_i)`. -/
def vertex (A q f e : Nat) : Int × Int × Bool :=
  let Ai : Int := A
  let qi : Int := q
  let fi : Int := f
  let ei : Int := e
  let z : Int := max (if e = A then 1 else 0) (ceilHalf (ei - max (Ai - qi) (min ei (Ai - ei))))
  let p : Int := max (qi + 1 - fi - Ai + ei - 2 * z) 0
  let rho : Int := (qi + ei - p) % 2
  let joint : Int := if p ≥ 1 && rho == 0 then 1 else 0
  let pJ : Int := p * joint
  let pfr : Int := p * (1 - joint)
  let C20 : Int := if f = 0 then 20 + 10 * (Ai % 2) else 20 * (2 - fi)
  let Ce : Int := C20 - 20 * joint
  let Y20 : Int := C20 + 10 * qi - 40 * p - 80 * ei - 80 * z
  let b1o : Int := C20 - 20 * qi + 8 * rho - 20 * ei - 60 * z
  let b2 : Int := C20 - 20 * qi - 40 * ei - 40 * z
  let b3 : Int := C20 - 16 * qi - 40 * p - 40 * ei - 80 * z
  let a1 : Int := Ce - 30 * qi + 30 * pJ + 10 * pfr + 10 * rho - 40 * ei - 30 * z
  let a2 : Int := Ce - 30 * qi + 30 * pJ + 30 * pfr + 10 * rho - 60 * ei + 10 * z
  let a3 : Int := Ce - 30 * qi + 30 * pJ + 10 * pfr + 10 * rho - 30 * ei - 40 * z
  let a4 : Int := Ce - 30 * qi + 30 * pJ + 30 * pfr + 10 * rho - 50 * ei
  let x1 : Int := Ce + 5 * qi - 10 * pJ - 30 * pfr - 30 * rho - 80 * ei - 70 * z
  let x2 : Int := Ce + 5 * qi - 10 * pJ - 10 * pfr - 30 * rho - 100 * ei - 30 * z
  let x3 : Int := Ce + 5 * qi - 10 * pJ - 30 * pfr - 30 * rho - 70 * ei - 80 * z
  let x4 : Int := Ce + 5 * qi - 10 * pJ - 10 * pfr - 30 * rho - 90 * ei - 40 * z
  let s1 : Int := Ce - 44 * qi + 40 * pJ + 20 * pfr + 20 * rho - 20 * ei - 20 * z
  let l1 : Int := Ce - 20 * qi + 20 * pJ - 60 * ei - 40 * z
  let l2 : Int := Ce - 20 * qi + 20 * pJ - 40 * ei - 60 * z
  let Xold : Int := max b1o (max b2 b3)
  let Xnew : Int := [b2, b3, a1, a2, a3, a4, x1, x2, x3, x4, s1, l1, l2].foldl max (-100000)
  let yOk : Bool := !(p == 0 && (qi + ei) % 2 == 1)
  (Xold + 2 * Xnew, 3 * Y20, yOk)

def parts (A q : Nat) : Array (Nat × Nat × Nat × Nat) := Id.run do
  let mut res := #[]
  for e1 in List.range (A + 1) do
    for e2 in List.range (e1 + 1) do
      for e3 in List.range (e2 + 1) do
        for e4 in List.range (e3 + 1) do
          if e1 + e2 + e3 + e4 = A && e1 + q ≥ A then
            res := res.push (e1, e2, e3, e4)
  return res

def score (A q f : Nat) (es : Nat × Nat × Nat × Nat) (l : Nat) : Option Int :=
  let (e1, e2, e3, e4) := es
  let vs := [vertex A q f e1, vertex A q f e2, vertex A q f e3, vertex A q f e4]
  let sumX : Int := vs.foldl (fun s v => s + v.1) 0
  let gains := (vs.filter (fun v => v.2.2)).map (fun v => v.2.1 - v.1)
  let sorted := (gains.toArray.qsort (· > ·)).toList
  if sorted.length < l then none else some (sumX + (sorted.take l).foldl (· + ·) 0)

def fRange (A q : Nat) : List Nat := if A % 2 = 1 then [0] else List.range (q + 2)

def table : Array (Nat × Nat × Nat × (Nat × Nat × Nat × Nat) × Nat × Int) := Id.run do
  let mut res := #[]
  for A in List.range 8 do
    for q in List.range 8 do
      if A ≥ 1 && q ≥ 1 then
        for es in (parts A q).toList do
          for f in fRange A q do
            for l in List.range 5 do
              match score A q f es l with
              | some s => res := res.push (A, q, f, es, l, s)
              | none => pure ()
  return res

def report : String :=
  let t := table
  let mx : Int := t.foldl (fun m r => max m r.2.2.2.2.2) (-100000)
  let pos := t.filter (fun r => r.2.2.2.2.2 > 0)
  s!"assignments={t.size} max_score_60ths={mx} positive={pos.size}\n" ++
    String.intercalate "\n" (pos.toList.map (fun r =>
      s!"(A,q,f,e,l)=({r.1},{r.2.1},{r.2.2.1},{r.2.2.2.1},{r.2.2.2.2.1}) score_60ths={r.2.2.2.2.2}"))

#eval report

end ConferenceNotes.Round09.Island2Hybrid
