import Mathlib

/-!
# Common frequency gate at three quarters

Local sign duals and the limiting tower are inputs. The independent mesh proof
uses linear interpolation on 512 intervals with a curvature remainder.
-/

namespace Conf2Round27SharedFrequency

/-- Cell mass times three times the signed envelope, with a common denominator. -/
def cell (w p m a b c d t u v y : ℕ) : ℕ :=
  let plus := 10^8 * (5120000 : ℕ)^25 + b*u
  let minus := a*t + c*v + d*y
  w * (p*(plus-minus) + m*(minus-plus))

/-- Total over the nine groups, merging the two mixed-sign cells. -/
def score (i : ℕ) : ℕ :=
  let D : ℕ := 5120000
  let r : ℕ := 5201*512+4799*i
  let t := r*D^24
  let u := r^4*D^21
  let v := r^23*D^2
  let y := r^25
  cell 474709 39 75 159819406 59819406 0 0 t u v y +
  cell 6586553 51 123 167886808 79906748 0 0 t u v y +
  cell 471619 29 45 157097407 57097407 0 0 t u v y +
  cell 12962441 39 87 156719193 56749891 0 0 t u v y +
  cell 40044630 51 93 208802109 117502974 0 0 t u v y +
  cell 321801 69 93 207465175 108000224 0 0 t u v y +
  cell 35378503 45 99 162688942 68840851 0 0 t u v y +
  cell 82960171 59 147 185150774 118079637 7181828 9469534 t u v y +
  cell 9036577 93 93 207377575 107377575 0 0 t u v y

set_option maxRecDepth 4096
set_option maxHeartbeats 4000000

/-- All 513 mesh values obey the common envelope budget. -/
theorem mesh : (Nat.rec (motive := fun _ => Bool) true (fun i v =>
    v && decide (score i ≤ 371026000*3*10^8*(5120000 : ℕ)^25)) 513) = true := by
  decide +kernel

/-- Uniform curvature and the part independent of frequency. -/
theorem prices :
    (474709*75*(12*59819406+506*0+600*0) +
     6586553*123*(12*79906748+506*0+600*0) +
     471619*45*(12*57097407+506*0+600*0) +
     12962441*87*(12*56749891+506*0+600*0) +
     40044630*93*(12*117502974+506*0+600*0) +
     321801*93*(12*108000224+506*0+600*0) +
     35378503*99*(12*68840851+506*0+600*0) +
     82960171*147*(12*118079637+506*7181828+600*9469534) +
     9036577*93*(12*107377575+506*0+600*0) : ℤ) < 600*10^9*3*10^8 ∧
    (474709*(219638812-10^8) +
     6586553*(247793556-10^8) +
     471619*(214194814-10^8) +
     12962441*(213469084-10^8) +
     40044630*(326305083-10^8) +
     321801*(315465399-10^8) +
     35378503*(231529793-10^8) +
     82960171*(319881773-10^8) +
     9036577*(314755150-10^8) : ℤ) ≤ 365219849*10^8 := by norm_num

/-- One polynomial remainder is paid with the appropriate endpoint sign. -/
theorem sign_price (r x l h : ℝ) (lo : -l ≤ x) (hi : x ≤ h) :
    r*x ≤ max (h*r) (-l*r) := by
  rcases le_total 0 r with hp | hn
  · exact le_max_of_le_left (by nlinarith)
  · exact le_max_of_le_right (by nlinarith)

/-- Chord remainder and the full budget, in trillionths. -/
theorem charge :
    (4799 : ℚ)/5120000 < 1/1000 ∧
    (600 : ℚ)*10^9*(1/1000)^2/8 = 75000 ∧
    365219849+371026000+75000+351*1414+2561 < (737206463 : ℕ) := by norm_num

#print axioms mesh
#print axioms prices
#print axioms sign_price
#print axioms charge
end Conf2Round27SharedFrequency
