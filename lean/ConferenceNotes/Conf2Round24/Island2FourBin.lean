import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.NormNum

/-!
# Four open bins at t = 233/25

The finite checker maximises over the representative of each complementary
pair independently. The proof relating actual lists to this envelope and
the directed rectangle bounds are external. See r24_fourbin.json and r24_waive.json.
-/

namespace Conf2Round24.FourBin

/-- Four multiplicities in increasing order of exponent. -/
structure Counts where
  a : Nat
  b : Nat
  c : Nat
  d : Nat

/-- Lower endpoint sum in units of 1/22368. -/
def low (v : Counts) := 2400*v.a + 3495*v.b + 3728*v.c + 5592*v.d

/-- Upper endpoint sum in the same units. -/
def high (v : Counts) := 3495*v.a + 3728*v.b + 5592*v.c + 11184*v.d

/-- Integer key for a word with digits below ten. -/
def key (v : Counts) := 1000*v.a + 100*v.b + 10*v.c + v.d

/-- All possible visible words and their signed scores. -/
def table : List (Counts × Int) := [
  (⟨1, 0, 0, 0⟩, -10),
  (⟨0, 1, 0, 0⟩, -7),
  (⟨0, 0, 1, 0⟩, -4),
  (⟨0, 0, 0, 1⟩, -4),
  (⟨2, 0, 0, 0⟩, 8),
  (⟨1, 1, 0, 0⟩, 5),
  (⟨1, 0, 1, 0⟩, 2),
  (⟨1, 0, 0, 1⟩, 2),
  (⟨0, 2, 0, 0⟩, 2),
  (⟨0, 1, 1, 0⟩, -1),
  (⟨0, 1, 0, 1⟩, -1),
  (⟨0, 0, 2, 0⟩, -4),
  (⟨0, 0, 1, 1⟩, -4),
  (⟨3, 0, 0, 0⟩, -10),
  (⟨2, 1, 0, 0⟩, -4),
  (⟨2, 0, 1, 0⟩, 2),
  (⟨2, 0, 0, 1⟩, -1),
  (⟨1, 2, 0, 0⟩, 2),
  (⟨1, 1, 1, 0⟩, 2),
  (⟨1, 0, 2, 0⟩, 2),
  (⟨0, 3, 0, 0⟩, -7),
  (⟨0, 2, 1, 0⟩, -8),
  (⟨0, 1, 2, 0⟩, -19),
  (⟨4, 0, 0, 0⟩, -40),
  (⟨3, 1, 0, 0⟩, -9),
  (⟨3, 0, 1, 0⟩, -10)]

/-- Coefficient of a complementary word. -/
def coeff (v : Counts) : Int :=
  match table.find? (fun p => key p.1 == key v) with
  | some p => p.2
  | none => 0

/-- Twice the charge, including the number of labelled choices.
When either side is possible, each receives the larger weight once. -/
def charge (waive : Bool) (v : Counts) (hidden : Bool) (p : Counts × Int) : Int :=
  let x := p.1
  if x.a > v.a ∨ x.b > v.b ∨ x.c > v.c ∨ x.d > v.d then 0 else
  let y : Counts := ⟨v.a-x.a, v.b-x.b, v.c-x.c, v.d-x.d⟩
  let mult := v.a.choose x.a * v.b.choose x.b * v.c.choose x.c * v.d.choose x.d
  let wx := if waive && key x == 2001 then 0 else p.2
  let wy := if waive && key y == 2001 then 0 else coeff y
  let w := if hidden ∨ high x ≤ 11184 ∨ low y ≥ 11184 then 2*wx
           else if high y ≤ 11184 then 0 else max wx wy
  (mult : Int) * w

/-- A necessary sum test followed by the complementary envelope. -/
def passes (waive : Bool) (k z : Nat) (v : Counts) : Bool :=
  if low v ≥ (2-z)*11184 ∨ (z = 0 ∧ high v ≤ 22368) then true else
    let s := (table.map (charge waive v (z == 1))).sum
    let fee : Int := if waive && z == 0 && key v == 2012 then 4 else 0
    decide (s + (if k%2 = 0 then 8 else 24) ≤ fee)

/-- Enumerate every visible histogram with either zero or one hidden part. -/
def covers (k : Nat) (waive : Bool := false) : Bool :=
  [0,1].all fun z =>
    (List.range (k-z+1)).all fun a =>
      (List.range (k-z-a+1)).all fun b =>
        (List.range (k-z-a-b+1)).all fun c =>
          passes waive k z ⟨a,b,c,k-z-a-b-c⟩

/-- All table entries have lower endpoint below half. -/
theorem entries : table.all (fun p => low p.1 < 11184) = true := by decide +kernel

/-- Finitely many letters fit through half. Every possible visible count
vector of size one through four has a nonzero coefficient. -/
theorem complete : (List.range 5).all (fun a =>
    (List.range 5).all (fun b =>
      (List.range 5).all (fun c =>
        (List.range 5).all (fun d =>
          let v : Counts := ⟨a,b,c,d⟩
          decide (low v = 0 ∨ 11184 ≤ low v ∨ coeff v ≠ 0))))) = true := by
  decide +kernel

/-- The complementary test at length 2. -/
theorem covers_2 : covers 2 = true := by decide +kernel

/-- The complementary test at length 3. -/
theorem covers_3 : covers 3 = true := by decide +kernel

/-- The complementary test at length 4. -/
theorem covers_4 : covers 4 = true := by decide +kernel

/-- The complementary test at length 5. -/
theorem covers_5 : covers 5 = true := by decide +kernel

/-- The complementary test at length 6. -/
theorem covers_6 : covers 6 = true := by decide +kernel

/-- The complementary test at length 7. -/
theorem covers_7 : covers 7 = true := by decide +kernel

/-- The complementary test at length 8. -/
theorem covers_8 : covers 8 = true := by decide +kernel

/-- The complementary test at length 9. -/
theorem covers_9 : covers 9 = true := by decide +kernel

/-- Weakening AAD by one gives a positive composite score. -/
theorem overpay : (12 + 2*(-10) - 4 - 8 + 8 + 2*2 + 4*2 + 2 + 2*0 : Int) = 2 := by
  decide

/-- The signed lower endpoints give a strict positive prime floor. -/
theorem floor : (617 : ℚ) / 1000000 <
    ([4186224774625728,
      -1966844166554500,
      -236404180196464,
      -848694277518944,
      -1450849535657700,
      295692500211608,
      63460342600485,
      159489336161254,
      153663154141756,
      2179093108306,
      -13695228157601,
      -10244938176008,
      -172063804226932,
      -136100457228208,
      -46313104557270,
      -9542722615728,
      25430355853534,
      -557350107774,
      819117200058,
      5605228258676,
      4564449759434,
      -164151096109,
      -531700831968,
      -205911970261,
      -4142430448280,
      -30960227322,
      -2807845810] : List ℚ).sum /
      (12 * 100000000000000) := by
  norm_num [List.sum_cons]

/-- At length 2 allow two points on AACDD after removing AAD. -/
theorem waived_2 : covers 2 true = true := by decide +kernel

/-- At length 3 allow two points on AACDD after removing AAD. -/
theorem waived_3 : covers 3 true = true := by decide +kernel

/-- At length 4 allow two points on AACDD after removing AAD. -/
theorem waived_4 : covers 4 true = true := by decide +kernel

/-- At length 5 allow two points on AACDD after removing AAD. -/
theorem waived_5 : covers 5 true = true := by decide +kernel

/-- At length 6 allow two points on AACDD after removing AAD. -/
theorem waived_6 : covers 6 true = true := by decide +kernel

/-- At length 7 allow two points on AACDD after removing AAD. -/
theorem waived_7 : covers 7 true = true := by decide +kernel

/-- At length 8 allow two points on AACDD after removing AAD. -/
theorem waived_8 : covers 8 true = true := by decide +kernel

/-- At length 9 allow two points on AACDD after removing AAD. -/
theorem waived_9 : covers 9 true = true := by decide +kernel

/-- Lower endpoint after removing the AAD term. -/
theorem raw : (648987305867 : ℚ) / 600000000000000 =
    ([4186224774625728,
      -1966844166554500,
      -236404180196464,
      -848694277518944,
      -1450849535657700,
      295692500211608,
      63460342600485,
      159489336161254,
      153663154141756,
      2179093108306,
      -13695228157601,
      -10244938176008,
      -172063804226932,
      -136100457228208,
      -46313104557270,
      -9542722615728,
      25430355853534,
      0,
      819117200058,
      5605228258676,
      4564449759434,
      -164151096109,
      -531700831968,
      -205911970261,
      -4142430448280,
      -30960227322,
      -2807845810] : List ℚ).sum /
      (12 * 100000000000000) := by
  norm_num [List.sum_cons]

/-- Secant values for the reciprocal in the triangle integral. -/
def g (u : ℚ) := 1 / ((1 + u) * (1 + 2*u)^2)

/-- Triangle estimate using the two secants. The integral is external. -/
def triangle : ℚ :=
  let a : ℚ := 33/200
  (8/3)*a^4*(7+50*g (a/2)+23*g a)/960

/-- The exceptional area fraction is 3/4 and the pointwise loss is 2/12. -/
def net : ℚ :=
  648987305867 / 600000000000000 - (2/12)*(16/3)*(3/4)*triangle

/-- Strict margin after the allowance of 3/1000 in the signed sum. -/
theorem reserve : 1/100000 < net - (3/1000)/3 := by
  norm_num [net, triangle, g]

/-- The slightly stronger endpoint would fail. -/
theorem tooHigh : net < 10101/10000000 := by
  norm_num [net, triangle, g]

end Conf2Round24.FourBin
