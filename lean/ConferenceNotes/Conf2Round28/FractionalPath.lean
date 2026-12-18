import ConferenceNotes.Conf2Round27.Island2

/-!
# Fractional centering of the signed cubic path excess

The first split count uses the fourth factorial moment. Transfers retain the fifth.
The analytic kernel bounds and domination by the original marginals are external.
-/

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- Both first-bin inequalities with the fractional center 6 - p / 200. -/
def counts (p : ℕ) : Bool :=
  (List.range 60).all fun m =>
    decide (200 * (m + 2) + p ≤ 1200 + p * Nat.choose m 4) &&
    decide (200 * Nat.choose (m + 2) 2 + 5 * p ≤ 3000 + 5 * p * Nat.choose m 4)

/-- The positive and negative controls use valid count bounds at every multiplicity. -/
theorem counts_ok : counts 69 = true ∧ counts 71 = true := by
  decide +kernel

/-- Split center, transfer center and total excess in units of 10^(-11) for the last entry. -/
def row (x : ℚ) : ℚ × ℚ × ℚ :=
  let lg : ℚ := 409 / 100
  let near := (6 * (lg ^ 2 - 147 / 100) + 4 * lg) / 121
  let far : ℚ := 6 * (18363 / 141250) + 2 * (201 / 2825)
  let base := (near - 124 / 1000) * exR.getD 0 0 + (far - near) * exR.getD 2 0 +
    12000 * exR.getD 6 0 + 1 / 10 ^ 70
  let L := (16 * lg + 8) * 2 / 121
  let H : ℚ := 16 * (201 / 2825) + 8 * (2 / 113)
  let tr := L * exR.getD 1 0 + (H - L + 14 * (2 / 113)) * exR.getD 2 0 +
    24000 * exR.getD 6 0 + 1 / 10 ^ 70
  let c := pcCost base tr [5, 6, 9, 9, 7]
  let l := exLogs.getD 1 0
  let mass := 51 / 50 * (l ^ 4 + 4 * (87 / 1000) * l ^ 3) / 24
  let diff := x * (pcAlpha.getD 0 0 + 5 * exBeta.getD 0 0)
  (c.1 - diff, c.2.1,
    316530149 * ((c.2.2.1.drop 1).sum + c.2.2.2.1.sum + diff * mass))

/-- The split and both transfers pass at 69/200. At 71/200 the tail exceeds budget. -/
theorem gates :
    let c := row (69 / 200)
    let r := row (71 / 200)
    c.1 < 479916 / 10 ^ 6 ∧ c.2.1 < 59277 / 10 ^ 6 ∧
    37307 < c.2.2 ∧ c.2.2 < 37308 ∧ (37308 : ℕ) < 38170 ∧
    r.1 < 48 / 100 ∧ r.2.1 < 6 / 100 ∧ 38275 < r.2.2 ∧ r.2.2 < 38276 := by
  decide +kernel

/-- The price of the routed paths including the direct fallback and the new excess. -/
theorem total :
    let A : ℚ := 10567500 / 27511589
    let B : ℚ := 584480 / 6176071
    let E := B + (A - B) * (2203 / 200000)
    let t := 316530149 * (48 / 100 + 3 / 100 * (A + E)) + 1 / 10 + (row (69 / 200)).2.2
    156548193 < t ∧ t < 156548194 ∧ t < 167384920 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- The singleton and pair residual coefficients absorb one active prefix occurrence. -/
theorem absorb (a x y ax ay xy axy : ℝ)
    (ha : 45 / 100 ≤ a) (hx : ax ≤ 1) (hy : ay ≤ 1) (hz : -1 ≤ axy) :
    let cx := x - 1
    let cax := ax - a - x + 1
    let cxy := xy - x - y + 1
    let caxy := axy - ax - ay - xy + a + x + y - 1
    cx + cax ≤ 55 / 100 ∧ -(cxy + caxy) ≤ 255 / 100 := by
  dsimp
  constructor <;> linarith

/-- For one active occurrence the smaller residual permits fifteen copies. -/
theorem one_active (c dx dy dxy : ℝ)
    (ha : -55 / 100 ≤ c) (hb : c ≤ 0)
    (hx : -1 ≤ dx) (hx' : dx ≤ 1) (hy : -2 ≤ dy) (hy' : dy ≤ 2)
    (hz : -2 ≤ dxy) (hz' : dxy ≤ 2) :
    |dxy - dx - dy + c| ≤ 555 / 100 ∧ |dy - c| ≤ 255 / 100 := by
  constructor <;> apply abs_le.mpr <;> constructor <;> linarith

/-- When both partners are active their shared residual terms disappear.
The variables are differences of H-values after inserting a or b. -/
theorem both_active (a x y xy : ℝ)
    (ha : |a| ≤ 55 / 100) (hx : |x| ≤ 2) (hy : |y| ≤ 2) (hz : |xy| ≤ 2) :
    |xy - x - y + a| ≤ 655 / 100 ∧ |x - a| ≤ 255 / 100 := by
  simp only [abs_le] at *
  constructor <;> constructor <;> linarith

/-- Reduction of the first split coefficient, per unit of the Dickman tail. -/
def saved : ℚ := (5 * (409 / 100) + 2) * 2 / 121

/-- The new centers and the two failing neighboring allowances. -/
theorem absorb_gates :
    let c := row (69 / 200)
    let s := c.1 - saved * exR.getD 1 0
    let L : ℚ := (16 * (409 / 100) + 8) * 2 / 121
    let L' : ℚ := (2 * (655 / 100) * (409 / 100) + 2 * (255 / 100)) * 2 / 121
    let t := c.2.1 - (L - L') * (exR.getD 1 0 - exR.getD 2 0)
    let A : ℚ := 10567500 / 27511589
    let B : ℚ := 584480 / 6176071
    let E := B + (A - B) * (2203 / 200000)
    let cost := 316530149 * (464 / 1000 + 25 / 1000 * (A + E)) + 1 / 10 + c.2.2
    0 < saved * exR.getD 1 0 ∧ saved * exR.getD 1 0 < pcAlpha.getD 0 0 ∧
    0 < L' ∧ L' < L ∧ L < 16 * (201 / 2825) + 8 * (2 / 113) ∧
    463550 < s * 10 ^ 6 ∧ s * 10 ^ 6 < 463551 ∧
    49258 < t * 10 ^ 6 ∧ t * 10 ^ 6 < 49259 ∧
    150720975 < cost ∧ cost < 150720976 := by
  decide +kernel

/-- Use the original endpoint moments directly to estimate the signed mean. -/
theorem direct_mean :
    let lg : ℚ := 409 / 100
    let near := (6 * (lg ^ 2 - 147 / 100) + 4 * lg) / 121
    let far : ℚ := 6 * (18363 / 141250) + 2 * (201 / 2825)
    let base := (near - 124 / 1000) * exR.getD 0 0 + (far - near) * exR.getD 2 0 +
      12000 * exR.getD 6 0 + 1 / 10 ^ 70 - saved * exR.getD 1 0
    let m : List ℚ := [19, 24, 27, 31, 33]
    let n : List ℚ := [12, 22, 31, 40, 0]
    let z := base + ((List.range 5).map fun j =>
      (pcAlpha.getD j 0 * m.getD j 0 + exBeta.getD j 0 * n.getD j 0) / 10).sum
    0 < z ∧ z < 380448 / 10 ^ 6 ∧ 120423149 < z * 316530149 ∧ z * 316530149 < 120423150 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- The normalized mixed increment of a cubic is affine. -/
noncomputable def mixed (c b d i j : ℝ) : ℝ := c + (i - 1) * b / 2 + (j - 1) * d / 2

/-- Two rectangles isolate the mixed pair coefficient. -/
theorem isolate (c b d i j : ℝ) :
    2 * mixed c b d i j - mixed c b d (2*i-1) (2*j-1) = c := by
  unfold mixed
  ring

/-- The empty configuration contributes one, giving unequal bounds. -/
theorem corners (h x y : ℝ) (hh : |h| ≤ 1) (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    -2 ≤ h - x - y + 1 ∧ h - x - y + 1 ≤ 4 := by
  simp only [abs_le] at *
  constructor <;> linarith

/-- After normalizing by the two areas, the positive bound dominates both signs. -/
theorem area_bound (p q u v : ℝ) (hu : -2*p ≤ u ∧ u ≤ 4*p)
    (hv : -2*q ≤ v ∧ v ≤ 4*q) (hq : q ≤ p) :
    |2*u - v| ≤ 8*p + 2*q := by
  apply abs_le.mpr
  constructor <;> linarith

/-- One or two active alternatives cost at most four plus the mixed coefficients. -/
theorem change (p q c d z : ℝ) (hp : |p| ≤ 2) (hq : |q| ≤ 2)
    (hc : |c| ≤ z) (hd : |d| ≤ z) :
    |p - q - c| ≤ 4 + z ∧ |p - q - (c - d)| ≤ 4 + 2*z := by
  simp only [abs_le] at *
  constructor <;> constructor <;> linarith

/-- Upper endpoint, two repetitions, ceiling in hundredths, power of two, gain in hundredths. -/
def bins : List (ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) :=
  [(2,8,8,14,1,10), (4,9,4,24,2,20), (8,10,2,44,3,19),
   (12,7,2,63,3,20), (20,11,1,83,4,31), (31,8,1,114,5,41)]

/-- First three terms of the odd series for log. -/
def lowerLog (t : ℚ) : ℚ :=
  let z := (t - 1) / (t + 1)
  2*z*(1 + z^2/3 + z^4/5)

/-- Copy margins, coefficient bounds, logarithm reductions and total kernel saving. -/
theorem bins_ok :
    let rows := bins.map fun (t,i,j,c,n,g) =>
      let a : ℚ := i*j
      let b : ℚ := (2*(i : ℚ)-1)*(2*(j : ℚ)-1)
      let w : ℚ := 61*t/(62-(t : ℚ))/2^n
      (decide (2*(2*(2*i-1)+t*(2*j-1)) < 125 ∧ 0 < a ∧ a ≤ b ∧
        8/a + 2/b ≤ (c : ℚ)/100 ∧ 1 ≤ w ∧ w < 2),
        (g : ℚ)/100 * (n*lowerLog 2 + lowerLog w)/62)
    let s := (rows.map Prod.snd).sum
    (rows.all Prod.fst = true) ∧ 65199 < s * 10^6 ∧ s * 10^6 < 65200 := by
  decide +kernel

/-- Compute the modified center and charge, using the same fourth moment as before. -/
def improved (x : ℚ) : ℚ × ℚ × ℚ :=
  let r := row x
  let z := (65 / 1000 : ℚ)
  let w := 2*z - 55/100 * (409/100) * 2/121
  let l := exLogs.getD 1 0
  let m := 51 / 50 * (l ^ 4 + 4 * (87 / 1000) * l ^ 3) / 24
  let s := r.1 - (saved + (5-x)*z) * exR.getD 1 0
  let t := r.2.1 - ((16 - 2 * (655 / 100)) * (409/100) * 2/121 +
    (8 - 2 * (255 / 100)) * 2/121 + 2*w) * (exR.getD 1 0 - exR.getD 2 0)
  (s,t,r.2.2 - 316530149 * x * z * exR.getD 1 0 * m)

/-- Exact control for both new fractional centers, tail, total price and signed mean.
The input 120423150 is the old strict direct bound rounded up in strip units. -/
theorem rectangle_gates :
    let c := improved (2/5)
    let r := improved (21/50)
    let A : ℚ := 10567500 / 27511589
    let B : ℚ := 584480 / 6176071
    let E := B + (A-B) * (2203 / 200000)
    let cost := 316530149 * (45/100 + 21/1000 * (A+E)) + 1/10 + c.2.2
    let z := (65 / 1000 : ℚ)
    let w := 2*z - 55/100 * (409/100) * 2/121
    let L := (2 * (655 / 100 : ℚ) * (409/100) + 2 * (255 / 100)) * 2/121
    counts 80 = true ∧ counts 84 = true ∧ 0 < 2*w ∧ 2*w < L ∧
    z * exR.getD 1 0 < pcAlpha.getD 0 0 ∧
    c.1 * 10^6 < 449264 ∧ c.2.1 * 10^6 < 41637 ∧
    37087 < c.2.2 ∧ c.2.2 < 37088 ∧ 38746 < r.2.2 ∧ r.2.2 < 38747 ∧
    145679144 < cost ∧ cost < 145679145 ∧
    120423150 - 316530149 * z * exR.getD 1 0 * (9/10) < 119606550 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- Only a lower bound on the mixed coefficient is needed.
Here p and q stand for 2/i and 4/k, respectively. -/
theorem one_sided (c d i k p q : ℝ) (hi : 1 < i) (hk : i < k)
    (lo : -p ≤ c + (i-1)*d) (up : c + (k-1)*d ≤ q) :
    -c ≤ ((k-1)*p + (i-1)*q)/(k-i) := by
  apply (le_div_iff₀ (sub_pos.mpr hk)).mpr
  nlinarith [mul_le_mul_of_nonneg_left lo (show 0 ≤ k-1 by linarith),
    mul_le_mul_of_nonneg_left up (show 0 ≤ i-1 by linarith)]

/-- Retain the same nonpositive singleton in both samples.
The inputs u and v are the nonnegative corrections (-c_y)/i and (-c_y)/k. -/
theorem shared_singleton (c d i k p q u v : ℝ) (hi : 1 < i) (hk : i < k)
    (hv : 0 ≤ v) (hu : v ≤ u)
    (lo : -p + u ≤ c + (i-1)*d) (up : c + (k-1)*d ≤ q + v) :
    -c ≤ ((k-1)*p + (i-1)*q)/(k-i) := by
  have h := one_sided (c-v) d i k p q hi hk (by linarith) (by linarith)
  linarith

/-- Replacing the first difference by the mixed pair leaves the other difference intact. -/
theorem triple_rewrite (x y z xy xz yz xyz : ℝ) :
    xyz - xy - xz - yz + x + y + z - 1 =
      (xyz - yz) - (xz - z) - (xy - x - y + 1) := by
  ring

/-- Three terms of the log series after scaling by powers of two. -/
def stripLog (t : ℚ) : ℚ :=
  let h := rtHalve 6 t
  h.1 * lowerLog 2 + lowerLog h.2

/-- Compute one disjoint box. The old price is the step value from the ratio proof. -/
def strip (k : ℕ) : Bool × ℤ :=
  let i := (2*k+3)/5
  let steps : List (ℕ × ℚ) :=
    [(7,28),(8,15),(9,10),(12,28),(15,19),(20,21),(24,12),(30,12),(40,12)]
  let b := (200 - ((steps.filter fun j => j.1 ≤ k).map Prod.snd).sum)/100
  let t : ℚ := k
  let j : ℚ := i
  let c := (2*(t-1)/j + 2*(j-1)/t)/(t-j)
  let h := min (t-1) (111/2-t)
  let m := stripLog (t/(t-1)) * stripLog h / 63
  (decide (1 < i ∧ i < k ∧ 1 < h ∧ h ≤ t-1 ∧ h + t ≤ 111/2 ∧ c < b ∧ 0 < m),
    ⌊(b-c)*m*10^8⌋)

/-- Sum all fifty-one downward-rounded savings in units of 10^(-8). -/
theorem strips_ok :
    let rows := (List.range 51).map fun i => strip (4+i)
    rows.all Prod.fst = true ∧ (rows.map Prod.snd).sum = 4290510 ∧
      (429 : ℕ) * 10000 < 4290510 := by
  decide +kernel

/-- The improvement affects only the split center and the signed mean. -/
theorem strip_gates :
    let c := improved (2/5)
    let z : ℚ := 429/10000
    let s := c.1 - z * exR.getD 0 0
    let A : ℚ := 10567500 / 27511589
    let B : ℚ := 584480 / 6176071
    let E := B + (A-B) * (2203 / 200000)
    let cost := 316530149 * (430/1000 + 21/1000 * (A+E)) + 1/10 + c.2.2
    124/1000 + z < (6*((409/100)^2-147/100) + 4*(409/100))/121 ∧
    429358 < s * 10^6 ∧ s * 10^6 < 429359 ∧
    139348541 < cost ∧ cost < 139348542 ∧
    119606550 - 316530149 * z * exR.getD 0 0 < 113305829 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- Subtract the two rectangles before taking absolute values.
The common terms for the residual multiset and the empty list cancel. -/
theorem coupled (a b ax bx x : ℝ)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) (hu : |ax| ≤ 1) (hv : |bx| ≤ 1) :
    |(ax - a - x + 1) - (bx - b - x + 1)| ≤ 4 := by
  simp only [abs_le] at *
  constructor <;> linarith

/-- Shared residual bound after the two area normalizations. -/
theorem coupled_area (p q u v : ℝ) (hu : |u| ≤ 4*p) (hv : |v| ≤ 4*q) :
    |2*u - v| ≤ 8*p + 4*q := by
  simp only [abs_le] at *
  constructor <;> linarith

/-- Replace both prefix partners while retaining the same residual.
The last two inputs are the mixed coefficients on the old and new pair. -/
theorem two_partners (a b c d e f x u v : ℝ) (ha : |a| ≤ 1) (hb : |b| ≤ 1)
    (hc : |c| ≤ 1) (hd : |d| ≤ 1) (he : |e| ≤ 1) (hf : |f| ≤ 1)
    (hu : |u| ≤ 35/100) (hv : |v| ≤ 35/100) :
    |(a - b - c + x - u) - (d - e - f + x - v)| ≤ 67/10 := by
  simp only [abs_le] at *
  constructor <;> linarith

/-- The six coupled bounds, the next bin and both small-prefix bounds. -/
theorem coupled_bins :
    let costs : List ℚ := [15,26,48,68,92,127,255]
    let rows := bins.zipIdx.map fun ((t,i,j,_,n,_),k) =>
      let a : ℚ := i*j
      let b : ℚ := (2*(i : ℚ)-1)*(2*(j : ℚ)-1)
      let w : ℚ := 61*t/(62-(t : ℚ))/2^n
      let g := costs.getD (k+1) 0 - costs.getD k 0
      (decide (8/a + 4/b < costs.getD k 0 / 100 ∧ 0 < g),
        g/100 * (n*lowerLog 2 + lowerLog w)/62)
    let s := (rows.map Prod.snd).sum
    rows.all Prod.fst = true ∧ 1277 < s * 10000 ∧ s * 10000 < 1278 ∧
    (8/5 + 4/9 : ℚ) < 205/100 ∧ 2*(3*9+31) < 125 ∧ 2*3*20 < 125 ∧
    2*6*9 < 125 ∧ (8/25 + 4/81 : ℚ) < 37/100 ∧ (8/25 + 2/81 : ℚ) < 35/100 := by
  decide +kernel

/-- Transfer center and positive excess using the fourth moment for both costs.
The split has the same fractional parameter x as before. -/
def moveRow (x : ℚ) : ℚ × ℚ × ℚ :=
  let c := improved x
  let k1 : ℚ := 2/113
  let k2 : ℚ := 201/2825
  let w : ℚ := 2*(65/1000) - 55/100 * (409/100) * 2/121
  let h := 16*k2 + 8*k1
  let j := 121/10*k2 + 558/100*k1
  let ks := [5,6,9,9,7]
  let adj : ℚ := (pcV.zipWith (fun (a : ℚ) (b : ℕ) => a * (b : ℚ)) ks).sum
  let t := c.2.1 - 2*(1277/10000-w)*(exR.getD 1 0 - exR.getD 2 0) -
    (h-j)*(exR.getD 2 0 - exR.getD 3 0) - 73/10*k1*exR.getD 2 0 -
    363/800*adj - 437/800*pcV.getD 0 0
  let old := (pcCost 0 0 ks).2.2.2.1
  let newMove := (pcCost 0 0 [4,6,9,9,7]).2.2.2.1
  let price := c.2.2 + 316530149 * (437/800*newMove.sum - old.sum)
  (c.1 - 429/10000 * exR.getD 0 0, t, price)

/-- The tighter transfer threshold, rerouted total, and overspend at the old split center. -/
theorem move_gates :
    let c := moveRow (37/100)
    let r := moveRow (2/5)
    let A : ℚ := 10567500 / 27511589
    let B : ℚ := 584480 / 6176071
    let E := B + (A-B) * (2203 / 200000)
    let cost := 316530149 * (43/100 + 7/400 * (A+E)) + 1/10 + c.2.2
    let l : ℚ := (131/10 * (409/100) + 51/10)*2/121 - 2*(1277/10000)
    let h : ℚ := 16*(201/2825) + 8*(2/113)
    let j : ℚ := 121/10*(201/2825) + 558/100*(2/113)
    counts 74 = true ∧ 0 < l ∧ l < j ∧ j < h ∧
    ((List.range 60).all fun m => decide (m+1 ≤ 4 + Nat.choose m 4)) = true ∧
    429872 < c.1*10^6 ∧ c.1*10^6 < 429873 ∧
    34900 < c.2.1*10^6 ∧ c.2.1*10^6 < 34901 ∧
    36209 < c.2.2 ∧ c.2.2 < 36210 ∧ 38697 < r.2.2 ∧ r.2.2 < 38698 ∧
    138813748 < cost ∧ cost < 138813749 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- The primary transfers and the first fallback move have large sum.
A small second sum forces the original labelled child past 16/3. -/
theorem large_parent (x y u : ℝ) (hx : 1 ≤ x) (hy : 25/3 < y) :
    25/3 < x+y ∧ (1 ≤ x-u → 25/3 < x-u+y) ∧
    (x+y-u < 4 → 16/3 < u) := by
  constructor
  · linarith
  constructor <;> intro h <;> linarith

/-- Choose the smaller child. Whenever the forward route fails, the second
transfer sum is large. A short child permits a reverse route for a small anchor. -/
theorem small_first (x y u : ℝ) (hu : u ≤ y-u) (h : 25/3 < x+u) :
    25/3 < x+y-u ∧ (u ≤ 11/3 → 1 ≤ x-u) := by
  constructor
  · linarith
  · intro h₁
    linarith

/-- At most one of the two partners is visible below half their common sum. -/
theorem one_visible (x y t : ℝ) (ht : 2*t < x+y) (hx : x ≤ t) : t < y := by
  linarith

/-- Both partners on the final side of the original fallback can be below two. -/
theorem order_control :
    let x : ℚ := 3/2
    let y : ℚ := 35/4
    let u : ℚ := 7
    y > 25/3 ∧ 11/3 < u ∧ u ≤ 22/3 ∧ 25/3 < x+u ∧
    1 ≤ x ∧ x < 2 ∧ 1 ≤ y-u ∧ y-u < 2 ∧ x+y-u < 4 ∧ 1 ≤ x+y-1-u := by
  decide +kernel

/-- Excess increases by at most the change in the allowance. -/
theorem excess_shift (a b c : ℝ) (h : b ≤ c) :
    max (a-b) 0 ≤ max (a-c) 0 + (c-b) := by
  have h₁ := le_max_left (a-c) (0 : ℝ)
  have h₂ := le_max_right (a-c) (0 : ℝ)
  apply max_le <;> linarith

/-- Centers, cost of the exceptional second move, and both routed prices.
The control weakens the Dickman divisor from 16/3 to 5. -/
theorem route_gates :
    let c := moveRow (37/100)
    let l : ℚ := (131/10 * (409/100) + 51/10)*2/121 - 2*(1277/10000)
    let h : ℚ := 16*(201/2825) + 8*(2/113)
    let j : ℚ := 121/10*(201/2825) + 558/100*(2/113)
    let r := fun k => exR.getD k 0
    let d := c.2.1 - l*(r 1-r 2)/2 - 67/10*(2/113)*(r 2-r 4)
    let e := d - (j*(r 2-r 3)+h*(r 3-r 4))/2 - 67/10*(2/113)*r 4 -
      437/1600*(4*pcV.getD 0 0 + 6*pcV.getD 1 0)
    let A : ℚ := 10567500 / 27511589
    let B : ℚ := 584480 / 6176071
    let T : ℚ := 2203/200000
    let E := B + (A-B) * T
    let extra := 316530149 * A * (3/400) * T
    let price := c.2.2 + extra / (16/3)
    let red := c.2.2 + extra / 5
    let cost := 316530149 * (43/100 + 1/100 * (A+E)) + 1/10 + price
    let alt := 316530149 * (43/100 + 87/10000 * (A+E)) + 1/10 + c.2.2
    19872 < d*10^6 ∧ d*10^6 < 19873 ∧ 17375 < e*10^6 ∧ e*10^6 < 17376 ∧
    38092 < price ∧ price < 38093 ∧ 38218 < red ∧ red < 38219 ∧
    137671528 < cost ∧ cost < 137671529 ∧ 137471333 < alt ∧ alt < 137471334 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.FractionalPath

open Conf2Round27.Island2

/-- The forward replacement creates no part below two. -/
theorem forward_protect (x y u : ℝ) (hx : 1 ≤ x) (hy : 25/3 < y)
    (hl : 1 ≤ u) (hu : u ≤ y-u) : 2 ≤ x+u ∧ 2 ≤ y-u := by
  constructor <;> linarith

/-- The intermediate partner and its complement both stay above the open bin
except when the smaller child lies above 19/3. -/
theorem fallback_protect (x y u : ℝ) (h : 25/3 < x+u) (hu : u ≤ y-u)
    (hl : 1 ≤ u) (hs : u ≤ 22/3) :
    let b := min 2 (25/3-u)
    1 ≤ b ∧ 2 ≤ b+u ∧ b+u ≤ 25/3 ∧ 2 ≤ x+y-u-b ∧ (b < 2 → 19/3 < u) := by
  dsimp
  rcases le_total 2 (25/3-u) with h₁|h₁
  · rw [min_eq_left h₁]
    refine ⟨by norm_num, by linarith, by linarith, by linarith, ?_⟩
    intro h₂
    linarith
  · rw [min_eq_right h₁]
    refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
    intro h₂
    linarith

/-- The protected counts, exceptional charge and total with two moves per large parent. -/
theorem protected_gates :
    let c := moveRow (37/100)
    let a := pcAlpha.getD 0 0 - 65/1000 * exR.getD 1 0
    let s := c.1 - a - (5-37/100) * exBeta.getD 0 0
    let A : ℚ := 10567500 / 27511589
    let price := c.2.2 + 316530149*A*(17/1000)*(2203/200000)/(16/3)/(19/3)
    let cost := 316530149*(413/1000 + 2*(87/10000)*A) + 1/10 + price
    ((List.range 60).all fun m =>
      decide (100*(m+1)+37 ≤ 500+37*Nat.choose m 4) &&
      decide (100*Nat.choose (m+1) 2 + 148 ≤ 1000+185*Nat.choose m 4)) = true ∧
    412839 < s*10^6 ∧ s*10^6 < 412840 ∧ 36883 < price ∧ price < 36884 ∧
    132879373 < cost ∧ cost < 132879374 := by
  decide +kernel

end Conf2Round28.FractionalPath

namespace Conf2Round28.DepressedTent

/-- Absolute numerator bound for the odd cosine coefficients after two integrations. -/
theorem coefficients (d s x y : ℝ) (hd : 0 ≤ d) (hs : 0 ≤ s) (hu : s + 4*d ≤ 8)
    (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    |-4 + s*x + (8-s-4*d)*y| ≤ 12 := by
  have h := abs_le.mp hx
  have k := abs_le.mp hy
  have q : 0 ≤ 8-s-4*d := by linarith
  apply abs_le.mpr
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left h.1 hs, mul_le_mul_of_nonneg_left k.1 q]
  · nlinarith [mul_le_mul_of_nonneg_left h.2 hs, mul_le_mul_of_nonneg_left k.2 q]

/-- A depressed endpoint survives the entire alternating error on every odd composite. -/
theorem negative (d q : ℝ) (hd : 0 < d) (he : |q+d| ≤ 7*d/16) :
    -23*d/16 ≤ q ∧ q ≤ -9*d/16 ∧ q < 0 := by
  have h := abs_le.mp he
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Odd reference mass at most t and d*t at most one quarter suffice. -/
theorem reference (d t r v : ℝ) (hd : 0 ≤ d) (ht : d*t ≤ 1/4) (hr : r ≤ t)
    (hv : 1 - (23/16)*d*r ≤ v) : 41/64 ≤ v := by
  nlinarith [mul_le_mul_of_nonneg_left hr hd]

/-- After normalization by d the error is 7/16. The multiplier seven loses strictness. -/
theorem truncation :
    (4*12 : ℕ) < 6*3^2 ∧ (14 : ℕ) < 16*4*3*8 ∧
    (14/(2*16) : ℚ) = 7/16 ∧ (14/(2*7) : ℚ) = 1 ∧
    (1-(1+7/16)/4 : ℚ) = 41/64 := by
  decide +kernel

end Conf2Round28.DepressedTent
