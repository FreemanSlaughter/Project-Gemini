import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.NormNum

/-!
# Four open bins at t = 467/50

The finite checker maximises over the representative of each complementary
pair independently. The proof relating actual lists to this envelope and
the directed rectangle bounds are external. The table is r24_moved.json.
-/

namespace Conf2Round24.Moved

/-- Four multiplicities in increasing order of exponent. -/
structure Counts where
  a : Nat
  b : Nat
  c : Nat
  d : Nat

/-- Lower endpoint sum in units of 1/28020. -/
def low (v : Counts) := 3000*v.a + 4203*v.b + 4670*v.c + 7005*v.d

/-- Upper endpoint sum in the same units. -/
def high (v : Counts) := 4203*v.a + 4670*v.b + 7005*v.c + 14010*v.d

/-- Integer key for a word with digits below ten. -/
def key (v : Counts) := 1000*v.a + 100*v.b + 10*v.c + v.d

/-- All possible visible words and their signed scores. -/
def table : List (Counts × Int) := [
  (⟨1, 0, 0, 0⟩, -1446),
  (⟨0, 1, 0, 0⟩, -1176),
  (⟨0, 0, 1, 0⟩, -636),
  (⟨0, 0, 0, 1⟩, -636),
  (⟨2, 0, 0, 0⟩, 1092),
  (⟨1, 1, 0, 0⟩, 822),
  (⟨1, 0, 1, 0⟩, 282),
  (⟨1, 0, 0, 1⟩, 282),
  (⟨0, 2, 0, 0⟩, 552),
  (⟨0, 1, 1, 0⟩, 12),
  (⟨0, 1, 0, 1⟩, 12),
  (⟨0, 0, 2, 0⟩, -528),
  (⟨0, 0, 1, 1⟩, -528),
  (⟨3, 0, 0, 0⟩, -1158),
  (⟨2, 1, 0, 0⟩, -618),
  (⟨2, 0, 1, 0⟩, 282),
  (⟨2, 0, 0, 1⟩, 147),
  (⟨1, 2, 0, 0⟩, -78),
  (⟨1, 1, 1, 0⟩, 282),
  (⟨1, 0, 2, 0⟩, 282),
  (⟨0, 3, 0, 0⟩, -78),
  (⟨0, 2, 1, 0⟩, 282),
  (⟨0, 1, 2, 0⟩, 191),
  (⟨4, 0, 0, 0⟩, 549),
  (⟨3, 1, 0, 0⟩, 12),
  (⟨3, 0, 1, 0⟩, -636)]

/-- Coefficient of a complementary word. -/
def coeff (v : Counts) : Int :=
  match table.find? (fun p => key p.1 == key v) with
  | some p => p.2
  | none => 0

/-- Twice the charge, including the number of labelled choices.
When either side is possible, each receives the larger weight once. -/
def charge (v : Counts) (hidden : Bool) (p : Counts × Int) : Int :=
  let x := p.1
  if x.a > v.a ∨ x.b > v.b ∨ x.c > v.c ∨ x.d > v.d then 0 else
  let y : Counts := ⟨v.a-x.a, v.b-x.b, v.c-x.c, v.d-x.d⟩
  let mult := v.a.choose x.a * v.b.choose x.b * v.c.choose x.c * v.d.choose x.d
  let w := if hidden ∨ high x ≤ 14010 ∨ low y ≥ 14010 then 2*p.2
           else if high y ≤ 14010 then 0 else max p.2 (coeff y)
  (mult : Int) * w

/-- A necessary sum test followed by the complementary envelope. -/
def passes (k z : Nat) (v : Counts) : Bool :=
  if low v ≥ (2-z)*14010 ∨ (z = 0 ∧ high v ≤ 28020) then true else
    let s := (table.map (charge v (z == 1))).sum
    let fee : Int := if k = 7 then 2*6837 else
      if z = 0 ∧ (key v = 2012 ∨ key v = 2003) then 720 else 0
    decide (s + (if k%2 = 0 then 1272 else 3600) ≤ fee)

/-- Enumerate every visible histogram with either zero or one hidden part. -/
def covers (k : Nat) : Bool :=
  [0,1].all fun z =>
    (List.range (k-z+1)).all fun a =>
      (List.range (k-z-a+1)).all fun b =>
        (List.range (k-z-a-b+1)).all fun c =>
          passes k z ⟨a,b,c,k-z-a-b-c⟩

/-- All table entries have lower endpoint below half. -/
theorem entries : table.all (fun p => low p.1 < 14010) = true := by decide +kernel

/-- Finitely many letters fit through half. Every possible visible count
vector of size one through four has a nonzero coefficient. -/
theorem complete : (List.range 5).all (fun a =>
    (List.range 5).all (fun b =>
      (List.range 5).all (fun c =>
        (List.range 5).all (fun d =>
          let v : Counts := ⟨a,b,c,d⟩
          decide (low v = 0 ∨ 14010 ≤ low v ∨ coeff v ≠ 0))))) = true := by
  decide +kernel

/-- Length 2 with the exceptional histogram allowances. -/
theorem covers_2 : covers 2 = true := by decide +kernel

/-- Length 3 with the exceptional histogram allowances. -/
theorem covers_3 : covers 3 = true := by decide +kernel

/-- Length 4 with the exceptional histogram allowances. -/
theorem covers_4 : covers 4 = true := by decide +kernel

/-- Length 5 with the exceptional histogram allowances. -/
theorem covers_5 : covers 5 = true := by decide +kernel

/-- Length 6 with the exceptional histogram allowances. -/
theorem covers_6 : covers 6 = true := by decide +kernel

/-- Length 7 with the exceptional histogram allowances. -/
theorem covers_7 : covers 7 = true := by decide +kernel

/-- Length 8 with the exceptional histogram allowances. -/
theorem covers_8 : covers 8 = true := by decide +kernel

/-- Length 9 with the exceptional histogram allowances. -/
theorem covers_9 : covers 9 = true := by decide +kernel

/-- A visible CD pays the entire AACDD exceptional allowance. -/
theorem switch : 360 ≤ coeff ⟨2,0,0,1⟩ - coeff ⟨0,0,1,1⟩ := by decide +kernel

/-- Signed reference endpoint from the directed quadrature. -/
def raw : ℚ :=
    ([63872262817547914872,
      -25568434561357509894,
      -6497572208371775160,
      -13523106072902627040,
      -23117877222182712888,
      3255327978775685904,
      1531365942984804510,
      2021784511746899310,
      1987952862082490868,
      160664745993489096,
      26882603850732816,
      20732369880755844,
      -2276032327736207040,
      -1800306056858274768,
      -388009446866337342,
      -194111567502085704,
      306483653896653096,
      8547553940952138,
      -7655410709050572,
      131498845987238910,
      64351330216050108,
      -797368223099058,
      7897259856593868,
      859474998868202,
      5609578043011392,
      13063597013856,
      -22639821452712] : List ℚ).sum /
      (1800 * 10000000000000000)

/-- Reciprocal used in the two secants. -/
def g (u : ℚ) := 1 / ((1 + u) * (1 + 2*u)^2)

/-- Five-factor triangle bound. -/
def triangle : ℚ :=
  let a : ℚ := 67/400
  (8/3)*a^4*(7+50*g (a/2)+23*g a)/960

/-- Net including both exceptional costs, with the product sieve external. -/
def net : ℚ :=
  raw - (16/3)*(360*triangle + 6837*651626250423/10000000000000000)/1800

/-- Remaining conditional margin after allowing the signed error. -/
theorem reserve : 1/50000 < net - (582/1800)*(1/3000) := by
  norm_num [net, raw, triangle, g, List.sum_cons]

end Conf2Round24.Moved
