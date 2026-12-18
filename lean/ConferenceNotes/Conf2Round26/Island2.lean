import Mathlib

namespace Conf2Round26.Island2

/-! Round 26, Island 2 (Lean scribe). Room 001: the six exceptional-size multiplier lists of
`shared/tables/s5_lacuna_rows.json` (h = 6, 7, 8, 10, 12, 15, n = 2h+1), replayed over `ℚ` in the coordinates of
`s5_lacuna_rows.py`: coordinates `0..n-1` are `p_1..p_n`, coordinates `n..2n-1` are `r_0..r_{n-1}`, and coordinate `2n` is the constant. -/

/-- The row `a(L)`: part `i` puts `i` on `p_i` and `(-1)^|L| * i` on the matching `r` coordinate. -/
def avec (n : ℕ) (L : List ℕ) (k : ℕ) : ℚ :=
  (L.map fun i => (if k + 1 = i then (i : ℚ) else 0) + (if k = n + i - 1 then (-1) ^ L.length * (i : ℚ) else 0)).sum

/-- `Y_i = a(i, i, n - 2 i) / 2`. -/
def yvec (n i : ℕ) (k : ℕ) : ℚ := avec n [i, i, n - 2 * i] k / 2

/-- The fill row for `i`: `a(i, J)` plus `Y_j` for each `j` in `J`, where `J` is made of `2`s and `1`s totalling `n - i`. -/
def fillvec (n i : ℕ) (k : ℕ) : ℚ :=
  let t := n - i
  let J : List ℕ := List.replicate (1 - t % 2) 2 ++ List.replicate (t - 2 * (1 - t % 2)) 1
  avec n (i :: J) k + (J.map fun j => yvec n j k).sum

/-- The prefix row for `B` (`none` is the prime row `a(n)`). -/
def eqvec (n : ℕ) (B : Option (List ℕ)) (k : ℕ) : ℚ :=
  match B with
  | none => avec n [n] k
  | some B =>
    let m := n - B.sum
    if k = 2 * n then -1 else
      (B.map fun i => if k + 1 = i then (i : ℚ) else 0).sum + (if k < m then 1 else 0)
        - (if k = n + m - 1 then (-1) ^ B.length else 0) + (if k = n + m - 2 then (-1) ^ B.length else 0)

/-- The target right-hand side for `n = 2 h + 1`. -/
def goalvec (h : ℕ) (k : ℕ) : ℚ :=
  let n := 2 * h + 1
  (if k = 0 then (n : ℚ) * (1 - 1 / h) else 0) + (if k = 2 * n then -1 else 0)
    + (avec n [1, h, h] k - yvec n 1 k) / (4 * h)
    + avec n [h, h + 1] k / (h + 1) + avec n [h - 1, h + 2] k / (h + 2)
    + (1 / (2 * h) - 1 / (h + 1)) * fillvec n h k - fillvec n (h - 1) k / (h + 2)

/-- The multiplier list reproduces the goal in every coordinate. -/
def holds (h : ℕ) (rows : List (Option (List ℕ) × ℚ)) : Bool :=
  (List.range (2 * (2 * h + 1) + 1)).all fun k =>
    (rows.map fun r => r.2 * eqvec (2 * h + 1) r.1 k).sum == goalvec h k

/-- Exceptional size `h = 6`: the 15 stored multipliers satisfy lhs - rhs = goal in all `27` coordinates. -/
theorem rows_h6 :
    holds 6 [(none, (-17/24 : ℚ)),
   (some [], (221/24 : ℚ)),
   (some [1], (-221/24 : ℚ)),
   (some [2, 2], (-1/2 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [1, 1], (-49/24 : ℚ)),
   (some [1, 1, 1], (19/8 : ℚ)),
   (some [1, 1, 1, 1], (39/32 : ℚ)),
   (some [1, 1, 1, 1, 1], (77/160 : ℚ)),
   (some [2], (-221/48 : ℚ)),
   (some [2, 1], (221/48 : ℚ)),
   (some [2, 1, 1], (-33/32 : ℚ)),
   (some [2, 1, 1, 1], (41/32 : ℚ))] = true := by
  decide +kernel

/-- Red control at `h = 6`: removing the prime row breaks the identity. -/
theorem rows_h6_red :
    holds 6 [(some [], (221/24 : ℚ)),
   (some [1], (-221/24 : ℚ)),
   (some [2, 2], (-1/2 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [1, 1], (-49/24 : ℚ)),
   (some [1, 1, 1], (19/8 : ℚ)),
   (some [1, 1, 1, 1], (39/32 : ℚ)),
   (some [1, 1, 1, 1, 1], (77/160 : ℚ)),
   (some [2], (-221/48 : ℚ)),
   (some [2, 1], (221/48 : ℚ)),
   (some [2, 1, 1], (-33/32 : ℚ)),
   (some [2, 1, 1, 1], (41/32 : ℚ))] = false := by
  decide +kernel

/-- Exceptional size `h = 7`: the 18 stored multipliers satisfy lhs - rhs = goal in all `31` coordinates. -/
theorem rows_h7 :
    holds 7 [(none, (-83/112 : ℚ)),
   (some [], (1245/112 : ℚ)),
   (some [1], (-1245/112 : ℚ)),
   (some [2, 2], (-43/84 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [6], (-1/6 : ℚ)),
   (some [1, 1], (-731/224 : ℚ)),
   (some [1, 1, 1], (2417/672 : ℚ)),
   (some [1, 1, 1, 1], (131/96 : ℚ)),
   (some [1, 1, 1, 1, 1], (-731/1120 : ℚ)),
   (some [1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2], (-1245/224 : ℚ)),
   (some [2, 1], (1245/224 : ℚ)),
   (some [2, 1, 1], (-201/224 : ℚ)),
   (some [2, 1, 1, 1], (257/224 : ℚ)),
   (some [2, 1, 1, 1, 1], (1/6 : ℚ))] = true := by
  decide +kernel

/-- Exceptional size `h = 8`: the 21 stored multipliers satisfy lhs - rhs = goal in all `35` coordinates. -/
theorem rows_h8 :
    holds 8 [(none, (-229/320 : ℚ)),
   (some [], (3893/320 : ℚ)),
   (some [1], (-3893/320 : ℚ)),
   (some [2, 2], (-67/120 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [6], (-1/6 : ℚ)),
   (some [7], (-1/7 : ℚ)),
   (some [1, 1], (-2197/640 : ℚ)),
   (some [1, 1, 1], (7231/1920 : ℚ)),
   (some [1, 1, 1, 1], (37/30 : ℚ)),
   (some [1, 1, 1, 1, 1], (-19/40 : ℚ)),
   (some [1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1], (1/7 : ℚ)),
   (some [2], (-3893/640 : ℚ)),
   (some [2, 1], (3893/640 : ℚ)),
   (some [2, 1, 1], (-43/40 : ℚ)),
   (some [2, 1, 1, 1], (53/40 : ℚ)),
   (some [2, 1, 1, 1, 1], (-5/6 : ℚ)),
   (some [2, 1, 1, 1, 1, 1], (1 : ℚ))] = true := by
  decide +kernel

/-- Exceptional size `h = 10`: the 27 stored multipliers satisfy lhs - rhs = goal in all `43` coordinates. -/
theorem rows_h10 :
    holds 10 [(none, (-173/240 : ℚ)),
   (some [], (1211/80 : ℚ)),
   (some [1], (-1211/80 : ℚ)),
   (some [2, 2], (-29/48 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [6], (-1/6 : ℚ)),
   (some [7], (-1/7 : ℚ)),
   (some [8], (-1/8 : ℚ)),
   (some [9], (-1/9 : ℚ)),
   (some [1, 1], (-2333/480 : ℚ)),
   (some [1, 1, 1], (831/160 : ℚ)),
   (some [1, 1, 1, 1], (5/4 : ℚ)),
   (some [1, 1, 1, 1, 1], (-107/240 : ℚ)),
   (some [1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1], (-6/7 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1], (1/9 : ℚ)),
   (some [2], (-1211/160 : ℚ)),
   (some [2, 1], (1211/160 : ℚ)),
   (some [2, 1, 1], (-53/48 : ℚ)),
   (some [2, 1, 1, 1], (65/48 : ℚ)),
   (some [2, 1, 1, 1, 1], (-5/6 : ℚ)),
   (some [2, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1], (-7/8 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ))] = true := by
  decide +kernel

/-- Exceptional size `h = 12`: the 33 stored multipliers satisfy lhs - rhs = goal in all `51` coordinates. -/
theorem rows_h12 :
    holds 12 [(none, (-487/672 : ℚ)),
   (some [], (12175/672 : ℚ)),
   (some [1], (-12175/672 : ℚ)),
   (some [2, 2], (-1079/1680 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [6], (-1/6 : ℚ)),
   (some [7], (-1/7 : ℚ)),
   (some [8], (-1/8 : ℚ)),
   (some [9], (-1/9 : ℚ)),
   (some [10], (-1/10 : ℚ)),
   (some [11], (-1/11 : ℚ)),
   (some [1, 1], (-8479/1344 : ℚ)),
   (some [1, 1, 1], (8927/1344 : ℚ)),
   (some [1, 1, 1, 1], (2129/1680 : ℚ)),
   (some [1, 1, 1, 1, 1], (-17/40 : ℚ)),
   (some [1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1], (-6/7 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1], (-8/9 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1/11 : ℚ)),
   (some [2], (-12175/1344 : ℚ)),
   (some [2, 1], (12175/1344 : ℚ)),
   (some [2, 1, 1], (-9/8 : ℚ)),
   (some [2, 1, 1, 1], (11/8 : ℚ)),
   (some [2, 1, 1, 1, 1], (-5/6 : ℚ)),
   (some [2, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1], (-7/8 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1], (-9/10 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ))] = true := by
  decide +kernel

/-- Exceptional size `h = 15`: the 42 stored multipliers satisfy lhs - rhs = goal in all `63` coordinates. -/
theorem rows_h15 :
    holds 15 [(none, (-119/160 : ℚ)),
   (some [], (3689/160 : ℚ)),
   (some [1], (-3689/160 : ℚ)),
   (some [2, 2], (-569/840 : ℚ)),
   (some [3], (-1/3 : ℚ)),
   (some [4], (-1/4 : ℚ)),
   (some [5], (-1/5 : ℚ)),
   (some [6], (-1/6 : ℚ)),
   (some [7], (-1/7 : ℚ)),
   (some [8], (-1/8 : ℚ)),
   (some [9], (-1/9 : ℚ)),
   (some [10], (-1/10 : ℚ)),
   (some [11], (-1/11 : ℚ)),
   (some [12], (-1/12 : ℚ)),
   (some [13], (-1/13 : ℚ)),
   (some [14], (-1/14 : ℚ)),
   (some [1, 1], (-2923/320 : ℚ)),
   (some [1, 1, 1], (9089/960 : ℚ)),
   (some [1, 1, 1, 1], (9949/6720 : ℚ)),
   (some [1, 1, 1, 1, 1], (-193/320 : ℚ)),
   (some [1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1], (-6/7 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1], (-8/9 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (-10/11 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (-12/13 : ℚ)),
   (some [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2], (-3689/320 : ℚ)),
   (some [2, 1], (3689/320 : ℚ)),
   (some [2, 1, 1], (-303/320 : ℚ)),
   (some [2, 1, 1, 1], (383/320 : ℚ)),
   (some [2, 1, 1, 1, 1], (-5/6 : ℚ)),
   (some [2, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1], (-7/8 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1], (-9/10 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (-11/12 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1 : ℚ)),
   (some [2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], (1/14 : ℚ))] = true := by
  decide +kernel


/-! Room 003 (`r26_second.json`, lacuna-second.md): the exact rational scalar gates of the second-prime relaxation. -/

/-- The integer recurrence `a_i = floor ((a_{i-9} + ... + a_{i-1}) / (i - 1))` for `i = 11, ..., 32`, started from ten million. -/
def rhoList : List ℕ :=
  (List.range 22).foldl (fun acc j => acc ++ [(((acc.drop (j + 2)).take 9).sum) / (j + 10)]) (List.replicate 11 (10 ^ 7))

/-- The row radii `10 a_{32-j} / (10^7 (42 - j))`, `j = 0, ..., 9`. -/
def radii : List ℚ := (List.range 10).map fun j => ((rhoList.getD (32 - j) 0 : ℕ) : ℚ) * 10 / (10 ^ 7 * (42 - j))

/-- The recurrence reproduces the 33 stored entries of `rho_lower_num`, and each step is a true lower bound `(i-1) a_i <= sum`, positive, nonincreasing. -/
theorem second_rho_list :
    rhoList = [10000000, 10000000, 10000000, 10000000, 10000000, 10000000, 10000000, 10000000, 10000000, 10000000, 10000000, 9000000, 8090909, 7257575, 6488344, 5774059, 5107392, 4482392, 3894157, 3338601, 2812285, 2362285, 1977004, 1647114, 1365012, 1124426, 920131, 747731, 603503, 484267, 387292, 308549, 244775] ∧
    (List.range 22).all (fun j =>
      (j + 10) * rhoList.getD (j + 11) 0 ≤ ((rhoList.drop (j + 2)).take 9).sum ∧ 0 < rhoList.getD (j + 11) 0 ∧
        rhoList.getD (j + 11) 0 ≤ rhoList.getD (j + 10) 0) = true := by
  decide +kernel

/-- The floor `density * (sum of radii) / 10 - 10^-12` equals the stored fraction, beats the target `0.0016738492`
and `0.002`; the red floor with the last tenth dropped does not reach the target. -/
theorem second_floor :
    let density : ℚ := (1 / 5 - 2 / 125) / 2
    let tiny : ℚ := 1 / 10 ^ 12
    let target : ℚ := 16738492 / 10 ^ 10
    let fl : ℚ := density * radii.sum / 10 - tiny
    let rd : ℚ := density * (radii.take 9).sum / 10 - tiny
    density = 23 / 250 ∧ fl = (1272247699739214043 : ℚ) / 630618417000000000000 ∧ rd = (89333692002885713 : ℚ) / 57328947000000000000 ∧
      rd < target ∧ target < 2 / 1000 ∧ 2 / 1000 < fl ∧ (2 : ℚ) / (Nat.factorial 29 : ℕ) < tiny := by
  decide +kernel

/-- The scale gate: with `lo = 1/2`, `hi = 0.568`, `cut = 21/10`, the error `max (hi - 4/9) (2/3 - lo)` is `1/6`, the scale is `7/10`,
so `c in [0.3, 1.7]`, `1.7 hi < 1` and `1.7 < 4`. -/
theorem second_scale :
    let lo : ℚ := 1 / 2
    let hi : ℚ := 568 / 1000
    let cut : ℚ := 21 / 10
    let err : ℚ := max (hi - 4 / 9) (2 / 3 - lo)
    let sc : ℚ := err * cut / lo
    err = 1 / 6 ∧ sc = 7 / 10 ∧ 0 < 1 - sc ∧ (1 + sc) * hi < 1 ∧ 1 + sc < 4 := by
  decide +kernel

/-- The collision list at `r = 251/2`, `z = 9/10`: the five parts sum to `r`, all but the first exceed `21/10`, `3 < s < 33/10`,
`2 / (33/10) > 568/1000`, `2 (9/10) / (33/10) < 56/100`, and `sum_{j<5} (9/10)^j / j! > 23/10`. -/
theorem second_collision :
    let r : ℚ := 251 / 2
    let v : ℚ := 7 * r / 15 - 1 / 10
    let s : ℚ := r / 30 - 9 / 10
    let parts : List ℚ := [1, v, 28, v - 28, r - 1 - 2 * v]
    parts.sum = r ∧ (parts.drop 1).all (fun x => 21 / 10 < x) = true ∧ 3 < s ∧ s < 33 / 10 ∧ 568 / 1000 < (2 : ℚ) / (33 / 10) ∧
      2 * (9 / 10 : ℚ) / (33 / 10) < 56 / 100 ∧ 23 / 10 < ((List.range 5).map fun j => (9 / 10 : ℚ) ^ j / (Nat.factorial j : ℕ)).sum := by
  decide +kernel

/-! Room 006 (`r26_overlap.json`, lacuna-overlap.md): the scalar proof of the fixed-set erasure lemma. -/

/-- Fifteen-term lower partial sum of the exponential series. -/
def expLo (x : ℚ) : ℚ := ((List.range 16).map fun i => x ^ i / (Nat.factorial i : ℕ)).sum

/-- Lower bound for `log x`, `x > 1`, from the first three terms of the atanh series. -/
def logLo (x : ℚ) : ℚ :=
  let z := (x - 1) / (x + 1)
  2 * (z + z ^ 3 / 3 + z ^ 5 / 5)

/-- The two endpoint gates at `s = 19/6` and `s = 21/5`: the stored fractions are recomputed, and
`(1 - lo) s - 1 - log_lo (s - 2) < 6/25` and `hi s - 2 log_lo (s - 1) < 13/50`, with `lo = 56/100`, `hi = 568/1000`. -/
theorem overlap_endpoints :
    let lo : ℚ := 56 / 100
    let hi : ℚ := 568 / 1000
    let u := fun s : ℚ => (1 - lo) * s - 1 - logLo (s - 2)
    let l := fun s : ℚ => hi * s - 2 * logLo (s - 1)
    u (19 / 6) = (13321027 / 55693950 : ℚ) ∧ l (19 / 6) = (469609351 / 1857074250 : ℚ) ∧
    u (21 / 5) = (122629 / 2048000 : ℚ) ∧ l (21 / 5) = (171499091 / 2552563125 : ℚ) ∧
    u (19 / 6) < 6 / 25 ∧ l (19 / 6) < 13 / 50 ∧ u (21 / 5) < 6 / 25 ∧ l (21 / 5) < 13 / 50 ∧ 0 < logLo (7 / 6) := by
  decide +kernel

/-- The collision bounds: `short`, `near`, `far` equal the stored fractions and all lie below the erased share `5/7`,
using the side gates on `57`, `b / 57 < 0.038`, `59 / b_min - 1 < 37 < exp_lo (3.7)`, `31/19 < exp_lo (0.49)`, `33 < (23/4)^2` and `177 < 196`. -/
theorem overlap_collisions :
    let lo : ℚ := 56 / 100
    let hi : ℚ := 568 / 1000
    let bmin : ℚ := 19 / 12
    let bmax : ℚ := 21 / 10
    let ratio := hi / lo
    let small := ratio * 3 * (303 / 1000) / bmin
    let direct : ℚ := 47 / 10 / 57
    let near := ratio * (direct + 49 / 100 + (23 / 4) / 46)
    let far := ratio * (direct + 1 / 10 + 14 / 28)
    (57 : ℚ) < 7 * (125 / 15) - 1 ∧ 7 * (126 / 15) - 1 < 58 ∧ 2 * bmax < 125 / 15 - 1 ∧ 9 * bmax ≤ 125 / 2 + 19 / 6 ∧
    bmax / 57 < 38 / 1000 ∧ (hi + 38 / 1000) / 2 = 303 / 1000 ∧
    59 / bmin - 1 < 37 ∧ (37 : ℚ) < expLo (37 / 10) ∧ 1 + 1 / bmin = 31 / 19 ∧ (31 / 19 : ℚ) < expLo (49 / 100) ∧
    3 * 11 < (23 / 4 : ℚ) ^ 2 ∧ 3 * 59 < (14 : ℚ) ^ 2 ∧
    small = (193617 / 332500 : ℚ) ∧ near = (564521 / 798000 : ℚ) ∧ far = (27619 / 39900 : ℚ) ∧
    small < 5 / 7 ∧ near < 5 / 7 ∧ far < 5 / 7 := by
  decide +kernel

/-- The reserve gate: with erased share `5/7` the reserve is `8/25`, the multiplier interval is `[3/16, 7/4]`, and the tail upper bound is
`497/500 < 1`. Red control: erasing `3/4` gives `923/875 > 1`. -/
theorem overlap_reserve :
    let lo : ℚ := 56 / 100
    let hi : ℚ := 568 / 1000
    let P : ℚ := 24 / 100
    let N : ℚ := 26 / 100
    let reserve : ℚ := 2 * lo * (1 - 5 / 7)
    let red : ℚ := (1 + P / (2 * lo * (1 - 3 / 4))) * hi
    reserve = 8 / 25 ∧ P / reserve = 3 / 4 ∧ N / reserve = 13 / 16 ∧ 1 - N / reserve > 0 ∧
    (1 + P / reserve) * hi = 497 / 500 ∧ (1 + P / reserve) * hi < 1 ∧
    1 - N / reserve = 3 / 16 ∧ 1 + P / reserve = 7 / 4 ∧ (2 / 7) * 2 * lo = 8 / 25 ∧
    red = 923 / 875 ∧ 1 < red := by
  decide +kernel

/-! Room 008 (`r26_sevenhit.json`, lacuna-sevenhit.md): lists through length seven. -/

/-- Geometry gates at the strip ends `r = 125, 126`: `57 < A < 58`, `T > 65`, `r/15 - 1 > 7`, `2 b < 7`, the side bounds
used for the near and far splits, and the exponential gates `59/b - 1 < exp_lo 3.7`, `1 + 1/b < exp_lo 0.49`, `3/2 < exp_lo 0.41`,
`(T/b) - 1 < exp_lo 3.8`, `hi / (2 b) < 0.18`. -/
theorem sevenhit_geometry :
    let r0 : ℚ := 125
    let r1 : ℚ := 126
    let hi : ℚ := 568 / 1000
    let s0 := r0 / 30 - 1
    let s1 := r1 / 30
    let a0 := 7 * r0 / 15 - 1
    let a1 := 7 * r1 / 15 - 1
    let b0 := s0 / 2
    let b1 := s1 / 2
    57 < a0 ∧ a1 < 58 ∧ 65 < r0 / 2 + s0 ∧ 7 < r0 / 15 - 1 ∧ 2 * b1 < 7 ∧
    59 / b0 - 1 < expLo (37 / 10) ∧ 1 + 1 / b0 < expLo (49 / 100) ∧ (3 / 2 : ℚ) < expLo (41 / 100) ∧
    (a1 + 1) / 2 + 1 < 31 ∧ 28 < (a0 - 1) / 2 ∧ 46 < a0 - 11 ∧ a1 - 10 + 1 < 49 ∧ (a1 + 1) - 2 < 57 ∧
    (65 : ℚ) - 12 = 53 ∧ 65 - 49 = 16 ∧ hi / (2 * b0) < 18 / 100 ∧ (r1 / 2 + s1) / b0 - 1 < expLo (38 / 10) := by
  decide +kernel

/-- The four affected rows: the `short`, `extra` and `total` columns recomputed from the formulas of `lacuna-sevenhit.md` equal the stored
fractions, the worst total is `170636159 / 243190500 < 0.702 < 5/7`, and the red control (unrestricted unused residue in `4near`) is `22827281 / 9177000 > 5/7`. -/
theorem sevenhit_rows :
    let lo : ℚ := 56 / 100
    let hi : ℚ := 568 / 1000
    let b0 : ℚ := 19 / 12
    let b1 : ℚ := 21 / 10
    let R := hi / lo
    let sd : ℚ := 47 / 570
    let short3near := R * (sd + 49 / 100 + 2 / 46)
    let short3far := R * (sd + 1 / 10 + 2 / 28)
    let short4near := R * (sd + 41 / 100 + 3 / 46)
    let short4far := R * (sd + 1 / 10 + 3 / 28)
    let extra3near := b1 / lo * (37 / 10 / 46 / 7 + 2 * (18 / 100) / 53)
    let extra3far := b1 / lo * 3 * (18 / 100) / 16
    let extra4near := 3 * b1 / lo / 46 / 7 + 3 / lo / 53
    let extra4far := b1 / lo * (38 / 10) / 65
    let red := short4near + 3 * R / b0
    short3near = (5733179 / 9177000 : ℚ) ∧ extra3near = (46803 / 682640 : ℚ) ∧ short3near + extra3near = (674411249 / 972762000 : ℚ) ∧
    short3far = (71923 / 279300 : ℚ) ∧ extra3far = (81 / 640 : ℚ) ∧ short3far + extra3far = (3432701 / 8937600 : ℚ) ∧
    short4near = (5190881 / 9177000 : ℚ) ∧ extra4near = (9285 / 68264 : ℚ) ∧ short4near + extra4near = (170636159 / 243190500 : ℚ) ∧
    short4far = (164081 / 558600 : ℚ) ∧ extra4far = (57 / 260 : ℚ) ∧ short4far + extra4far = (3725063 / 7261800 : ℚ) ∧
    short3near + extra3near < 170636159 / 243190500 ∧ short3far + extra3far < 170636159 / 243190500 ∧
    short4far + extra4far < 170636159 / 243190500 ∧ (170636159 / 243190500 : ℚ) < 702 / 1000 ∧ (702 / 1000 : ℚ) < 5 / 7 ∧
    red = (22827281 / 9177000 : ℚ) ∧ 5 / 7 < red := by
  decide +kernel

/-! Room 010 (`r26_length.json`, lacuna-length.md): the integer sums at scale `10^10`; the directed integration is not in Lean. -/

/-- The length-13 lower row (`lower13`), the length-14 upper row (`upper14_last_is_tail`, eleven entries), the length-14 red lower row,
the free lower row and the three-length upper row, all in units of `10^-10`. -/
theorem length_sums :
    let target : ℕ := 16738492
    let lower13 : List ℕ := [1653, 17607, 621500, 1210988, 6646827, 4565816, 2507997, 1026910, 325612, 87368]
    let upper14 : List ℕ := [260, 3190, 130779, 298229, 3259963, 2487806, 2548078, 1045875, 330995, 89023, 23737]
    let red14 : List ℕ := [258, 3167, 129691, 295557, 3220842, 2454425, 2507997, 1026910, 325612, 87368]
    lower13.sum = 17012278 ∧ target < lower13.sum ∧
    upper14.sum = 10217935 ∧ upper14.sum < target ∧
    red14.sum = 10051827 ∧ red14.sum < target ∧
    (List.zipWith (fun a b => decide (a ≤ b)) red14 upper14).all id = true := by
  decide +kernel

/-- The two losses and the any-two floor: the ten losses `free - red14` are nonnegative and equal the stored list, the two worst are
`k = 4` and `k = 3` (`7324267`, `5092142`), the any-two floor is `sum free - 7324267 - 5092142 = 18967443 > 16738492`. -/
theorem length_two_losses :
    let target : ℕ := 16738492
    let free : List ℕ := [362962, 2147743, 5221833, 7619824, 7129776, 4953827, 2507997, 1026910, 325612, 87368]
    let red14 : List ℕ := [258, 3167, 129691, 295557, 3220842, 2454425, 2507997, 1026910, 325612, 87368]
    let losses : List ℕ := [362704, 2144576, 5092142, 7324267, 3908934, 2499402, 0, 0, 0, 0]
    (List.zipWith (fun a b => decide (a ≤ b)) red14 free).all id = true ∧ List.zipWith (· - ·) free red14 = losses ∧
    losses.getD 3 0 = 7324267 ∧ losses.getD 2 0 = 5092142 ∧
    (losses.all fun x => x ≤ 5092142 ∨ x = 7324267) = true ∧
    free.sum - (losses.getD 3 0 + losses.getD 2 0) = 18967443 ∧ target < 18967443 := by
  decide +kernel

/-- The three divisor lengths: the upper row excluding short hits sums to `15529813`, and the required signed short gain is
`16738492 - sum = 1208679`, i.e. `0.0001208679`. -/
theorem length_required_gain :
    let target : ℕ := 16738492
    let tri : List ℕ := [366247, 2177712, 130779, 298229, 3477155, 5041983, 2548078, 1045875, 330995, 89023, 23737]
    tri.sum = 15529813 ∧ target - tri.sum = 1208679 ∧ tri.sum < target := by
  decide +kernel

/-! Room 011 (`r26_xi_pouly_nolam_verify.py`): the integer pointwise cores of `Xi_49` and `Xi_11`. -/

/-- `Xi_49` without the `Phi_even` term: `49 - 31 a - 9 b + 7 pAA - 9 pAB`. -/
def xi49 (a b pAA pAB : ℤ) : ℤ := 49 - 31 * a - 9 * b + 7 * pAA - 9 * pAB

/-- `Xi_11` without the `Phi_even` term: `11 - 7 a - 2 b + 3 pAA - 2 pAB`. -/
def xi11 (a b pAA pAB : ℤ) : ℤ := 11 - 7 * a - 2 * b + 3 * pAA - 2 * pAB

/-- The five `k = 3` cases `(a, b, pAA, pAB)`; there `Phi_even = 0`. -/
def k3Cases : List (ℤ × ℤ × ℤ × ℤ) := [(2, 0, 1, 0), (1, 1, 0, 1), (3, 0, 0, 0), (2, 1, 1, 0), (1, 2, 0, 0)]

/-- The five `k = 4` cases `(a, b, pAA, pAB)`. -/
def k4Cases : List (ℤ × ℤ × ℤ × ℤ) := [(3, 0, 3, 0), (2, 1, 1, 2), (4, 0, 3, 0), (3, 1, 3, 0), (2, 2, 1, 0)]

/-- `Xi_49` integer core: `<= 0` on all five `k = 3` cases (max `0`), `<= -23` on all five `k = 4` cases, and `<= -3` for `k = 5, 6, 7, 8`
on every `(big, b)` with `b <= 2`, not both `big = 1` and `b = 2`, and `pAA = a (a - 1) / 2`. Red control: raising the `pAA` coefficient
from `7` to `8` gives `+25` at `k = 8`, `a = 8`. -/
theorem xi49_pointwise_int :
    (k3Cases.all fun c => decide (xi49 c.1 c.2.1 c.2.2.1 c.2.2.2 ≤ 0)) = true ∧
    (k3Cases.map fun c => xi49 c.1 c.2.1 c.2.2.1 c.2.2.2).max? = some 0 ∧
    (k4Cases.all fun c => decide (xi49 c.1 c.2.1 c.2.2.1 c.2.2.2 ≤ -23)) = true ∧
    ((List.range 4).all fun i =>
      ([0, 1].all fun big => [0, 1, 2].all fun b =>
        (big == 1 && b == 2) || decide ((i + 5 : ℤ) - big - b < 0) ||
          decide (xi49 ((i + 5 : ℤ) - big - b) b ((i + 5 - big - b) * (i + 4 - big - b) / 2) 0 ≤ -3))) = true ∧
    xi49 8 0 28 0 = -3 ∧ 49 - 31 * 8 + 8 * 28 = (25 : ℤ) := by
  decide +kernel

/-- `Xi_11` integer core: `<= 0` on all `k = 3` cases, `<= -1` on all `k = 4` cases (so with `16 Phi_even <= 0.38` the `k = 4` value is negative),
and the `k = 5, 6, 7` gates `max(0, 6 - 3q) <= 6 - (3/2) q` for `q = 0..4`, `14 - 3q >= 0` and `25 - 3q >= 0` for `q = 0..3`, plus the nine other `(big, b)` rows.
Red control: the coefficient `2` in place of `3/2` fails at `q = 4`. -/
theorem xi11_pointwise_int :
    (k3Cases.all fun c => decide (xi11 c.1 c.2.1 c.2.2.1 c.2.2.2 ≤ 0)) = true ∧
    (k4Cases.all fun c => decide (xi11 c.1 c.2.1 c.2.2.1 c.2.2.2 ≤ -1)) = true ∧
    (k4Cases.map fun c => xi11 c.1 c.2.1 c.2.2.1 c.2.2.2).max? = some (-1) ∧
    ((List.range 5).all fun q => decide ((max 0 (6 - 3 * (q : ℚ))) ≤ 6 - 3 / 2 * q)) = true ∧
    ((List.range 4).all fun q => decide (max 0 (14 - 3 * (q : ℤ)) ≤ 14 - 3 * q) && decide (0 ≤ 25 - 3 * (q : ℤ)) &&
      decide (max 0 (25 - 3 * (q : ℤ)) ≤ 25 - 3 * q)) = true ∧
    [(6 - 5, max 0 (11 - 28 + 18)), (6 - 6, max 0 (11 - 28 - 2 + 18)), (6 - 12 + 6, max 0 (11 - 21 - 4 + 9)),
      (14 - 8, max 0 (11 - 35 + 30)), (14 - 10, max 0 (11 - 35 - 2 + 30)), (14 - 20 + 6, max 0 (11 - 28 - 4 + 18)),
      (25 - 11, max 0 (11 - 42 + 45)), (25 - 13, max 0 (11 - 42 - 2 + 45)), (25 - 26 + 3, max 0 (11 - 35 - 4 + 30))].all
        (fun p : ℤ × ℤ => decide (p.2 ≤ p.1)) = true ∧
    decide (max 0 (6 - 3 * (4 : ℚ)) ≤ 6 - 2 * 4) = false := by
  decide +kernel

/-- The `Phi_even` bounds on `k = 4` and `k = 8`: from `sin x <= x` and `pi < 3.15`, `16 sin(pi/16)^4 <= 1/40` and
`256 sin(pi/32)^8 <= 1/10^5`; hence `-23 + 81/40 < 0`, `-1 + 16/40 < 0` and `-3 + 81/10^5 < 0`. -/
theorem phi_even_bounds :
    16 * Real.sin (Real.pi / 16) ^ 4 ≤ 1 / 40 ∧ 256 * Real.sin (Real.pi / 32) ^ 8 ≤ 1 / 10 ^ 5 ∧
    (-23 : ℝ) + 81 * (1 / 40) < 0 ∧ (-1 : ℝ) + 16 * (1 / 40) < 0 ∧ (-3 : ℝ) + 81 * (1 / 10 ^ 5) < 0 := by
  have hpi := Real.pi_lt_d2
  have hpos := Real.pi_pos
  have h16 : Real.sin (Real.pi / 16) ≤ 3.15 / 16 := by
    have := Real.sin_le (show 0 ≤ Real.pi / 16 by positivity)
    linarith
  have h32 : Real.sin (Real.pi / 32) ≤ 3.15 / 32 := by
    have := Real.sin_le (show 0 ≤ Real.pi / 32 by positivity)
    linarith
  have s16 : 0 ≤ Real.sin (Real.pi / 16) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by linarith)
  have s32 : 0 ≤ Real.sin (Real.pi / 32) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by linarith)
  refine ⟨?_, ?_, by norm_num, by norm_num, by norm_num⟩
  · calc 16 * Real.sin (Real.pi / 16) ^ 4 ≤ 16 * (3.15 / 16) ^ 4 := by gcongr
      _ ≤ 1 / 40 := by norm_num
  · calc 256 * Real.sin (Real.pi / 32) ^ 8 ≤ 256 * (3.15 / 32) ^ 8 := by gcongr
      _ ≤ 1 / 10 ^ 5 := by norm_num

/-! Room 014 (`r26_delete.json`, lacuna-delete.md): which divisor lengths may be free. Units `10^-11`; bit `k-1` of a mask means length `k` is free. -/

/-- The mask weight `sum_i bit_i(m) * a_i` over the first ten coordinates. -/
def maskDot (m : ℕ) (a : List ℕ) : ℕ := ((List.range 10).map fun i => ((m / 2 ^ i) % 2) * a.getD i 0).sum

/-- Lower rows `lo`, upper rows `hi` (twelve entries each) and the tail bound of `r26_delete.json`. -/
def delLo : List ℕ := [3643530, 21624509, 52564117, 76826644, 71832449, 49975427, 25277417, 10361167, 3280467, 879426, 187047, 32998]
def delHi : List ℕ := [3648532, 21629522, 52569140, 76831693, 71837486, 49980466, 25282439, 10366186, 3285481, 884440, 192060, 38011]
def delW : List ℕ := [2, 11, 24, 36, 33, 22, 13, 4, 2, 1]

/-- Quota `79`: exactly `444` of the `1024` masks have weight `>= 79`, each has lower sum `>= 167606060` (attained at mask `999`);
the other `580` have upper sum, including the two tail rows and the tail-13 gain `23365 = ceil (212405 * 11 / 100)`, at most `167247192`
(attained at mask `745`), and `167247192 < 167384920 < 167606060`, where `167384920` is the target `0.0016738492`. Red control: mask `745`
has weight `78`, so a quota of `78` would allow a mask whose upper bound lies below the target. -/
theorem delete_masks :
    let target : ℕ := 167384920
    let tailgain : ℕ := 23365
    let win := (List.range 1024).filter fun m => decide (79 ≤ maskDot m delW)
    let lose := (List.range 1024).filter fun m => decide (maskDot m delW < 79)
    win.length = 444 ∧ lose.length = 580 ∧
    (win.all fun m => decide (167606060 ≤ maskDot m delLo)) = true ∧ maskDot 999 delLo = 167606060 ∧ 79 ≤ maskDot 999 delW ∧
    (lose.all fun m => decide (maskDot m delHi + delHi.getD 10 0 + delHi.getD 11 0 + tailgain ≤ 167247192)) = true ∧
    maskDot 745 delHi + delHi.getD 10 0 + delHi.getD 11 0 + tailgain = 167247192 ∧ maskDot 745 delW = 78 ∧
    (212405 * 11 + 99) / 100 = tailgain ∧ 167247192 < target ∧ target < 167606060 := by
  decide +kernel

/-- Deleting lengths `4, 5`: the three-way separation `min (lo 4, lo 5) > max (hi 1..3, hi 6.., tail)`, the lower sum after dropping `4, 5` is
`167826105 > target`, and the upper sum after dropping `3, 4, 5` is `115519542 < target`. -/
theorem delete_pairs :
    let target : ℕ := 167384920
    let th : ℕ := 212405
    min (delLo.getD 3 0) (delLo.getD 4 0) > max ((delHi.take 3).foldl max 0) (max ((delHi.drop 5).foldl max 0) th) ∧
    delLo.sum - delLo.getD 3 0 - delLo.getD 4 0 = 167826105 ∧ target < 167826105 ∧
    delHi.sum - delHi.getD 3 0 - delHi.getD 4 0 + th - delHi.getD 2 0 = 115519542 ∧ 115519542 < target := by
  decide +kernel

/-- Fraction-free-free Gaussian determinant over `Q`, eliminating the first column and recursing on the minor. -/
def gaussDet : ℕ → List (List ℚ) → ℚ
  | 0, _ => 1
  | n + 1, rows =>
    let idx := rows.findIdx fun r => r.headD 0 ≠ 0
    if idx ≥ rows.length then 0 else
      let piv := rows.getD idx []
      let rows' := (rows.set idx (rows.getD 0 [])).set 0 piv
      let sign : ℚ := if idx = 0 then 1 else -1
      sign * piv.headD 0 * gaussDet n (rows'.tail.map fun r =>
        (List.zipWith (fun a b => a - (r.headD 0 / piv.headD 0) * b) r piv).tail)

/-- Minimality of the quota: the six losing mask classes and five winning mask classes, with multiplicities, balance bit by bit
(`72, 30, 74, 36, 42, 6, 50, 72, 62, 36`), the winning side uses `78` masks of weight `79` and the losing side `79` masks of weight `78`, and the
`11 x 11` matrix of the eleven tight rows (mask bits and `-1`) has determinant `-1`. -/
theorem delete_quota_dual :
    let win : List (ℕ × ℕ) := [(52, 2), (114, 4), (205, 10), (399, 26), (981, 36)]
    let lose : List (ℕ × ℕ) := [(469, 42), (487, 1), (655, 17), (845, 7), (910, 7), (939, 5)]
    let bitsum := fun (g : List (ℕ × ℕ)) (i : ℕ) => (g.map fun p => p.2 * ((p.1 / 2 ^ i) % 2)).sum
    (win.all fun p => decide (maskDot p.1 delW = 79)) = true ∧ (lose.all fun p => decide (maskDot p.1 delW = 78)) = true ∧
    (win.map Prod.snd).sum = 78 ∧ (lose.map Prod.snd).sum = 79 ∧
    (List.range 10).map (bitsum win) = [72, 30, 74, 36, 42, 6, 50, 72, 62, 36] ∧ (List.range 10).map (bitsum lose) = [72, 30, 74, 36, 42, 6, 50, 72, 62, 36] ∧
    (List.range 10).map (bitsum win) = (List.range 10).map (bitsum lose) ∧
    gaussDet 11 ((win ++ lose).map fun p => ((List.range 10).map fun i => (((p.1 / 2 ^ i) % 2 : ℕ) : ℚ)) ++ [-1]) = -1 := by
  decide +kernel

/-! Room 017 (`r26_split.json`, lacuna-split.md): the seven gates, units `10^-11`, target `167384920`. -/

/-- The short-parent local bound `U (f + (1 - f) 2 R 10^6 / 561461) + 10^-12` with `R = (1 + 1/Y)/(Y + 2)`. -/
def splitLocal (Y f U : ℚ) : ℚ := U * (f + (1 - f) * 2 * ((1 + 1 / Y) / (Y + 2)) * 10 ^ 6 / 561461) + 1 / 10 ^ 12

/-- The gates: the stored `norm` and `raw` pairs straddle the target, and the stored `short`, `six`, `red` sit on the right sides.
Recomputed from the stored full interval `[316513672, 316530149] * 10^-11`: `upper_at_smaller` and `lower_at_larger` for the normalized
controls `528811` and `528840`; `short` and `six` below the target and the `24%` red control above it. The side conditions on `Y` are included. -/
theorem split_gates :
    let tg : ℚ := 167384920 / 10 ^ 11
    let fl : ℚ := 316513672 / 10 ^ 11
    let fu : ℚ := 316530149 / 10 ^ 11
    167384625 < 167384920 ∧ 167384920 < 167385090 ∧
    167382851 < 167384920 ∧ 167384920 < 167385647 ∧
    166902838 < 167384920 ∧ 166965460 < 167384920 ∧ 167384920 < 168846049 ∧
    fu * 528811 / 10 ^ 6 + 1 / 10 ^ 12 < tg ∧ tg < fl * 528840 / 10 ^ 6 - 1 / 10 ^ 12 ∧
    splitLocal (25 / 3) (23 / 100) fu < tg ∧ splitLocal 6 (1 / 60) fu < tg ∧ tg < splitLocal (25 / 3) (24 / 100) fl ∧
    (2 : ℚ) ≤ 25 / 3 ∧ (25 / 3 : ℚ) ≤ 125 / 15 ∧ (25 / 3 : ℚ) + 2 ≤ 7 * 125 / 15 - 1 - 126 / 15 ∧ (6 : ℚ) + 2 ≤ 7 * 125 / 15 - 1 - 126 / 15 := by
  decide +kernel

/-! Room 018 (`r26_singlecell_mirror_verify.py`): the pointwise cores of `Sigma_18` and `Pi_10`. -/

/-- `base_Sigma(k) = 12 - 6 lambda` with `lambda = (-1)^k`. -/
def sigBase (k : ℤ) : ℤ := 12 - 6 * (if k % 2 = 0 then 1 else -1)

/-- `Sigma_18` value on a list with `x_1 > 1/2`: `H1 = k - 1`, `H2 = (k - 1)(k - 2)/2`. -/
def sigBig (k : ℤ) : ℤ := sigBase k - 6 * (k - 1) + (k - 1) * (k - 2) / 2

/-- `Sigma_18` value on a list with `x_1 <= 1/2`: `H1 = k`, `H2 <= h2max`. -/
def sigBal (k : ℤ) : ℤ := sigBase k - 6 * k + (if k = 3 then 0 else if k = 4 then 3 else k * (k - 1) / 2)

/-- `18 * 1_{k=1} + 7 * 1_{k=3, x_1>1/2} >= Sigma_18` for `1 <= k <= 10`: the `k = 1` value is `12 + 6 = 18`, the `k = 2` semiprimes give `0`,
`k = 3` gives `0` balanced and `7` unbalanced, and `k = 4..10` are `<= 0`. The first break is `k = 11`, with values `+3` and `+7`. -/
theorem sigma18_pointwise :
    (12 + 6 : ℤ) = 18 ∧
    ((List.range 9).all fun i => decide (sigBig ((i : ℤ) + 2) ≤ (if i = 1 then 7 else 0))) = true ∧
    ((List.range 8).all fun i => decide (sigBal ((i : ℤ) + 3) ≤ 0)) = true ∧
    sigBig 3 = 7 ∧ sigBal 3 = 0 ∧ sigBig 2 = 0 ∧ sigBig 5 = 0 ∧ sigBal 9 = 0 ∧
    sigBig 11 = 3 ∧ sigBal 11 = 7 ∧ 0 < sigBig 11 ∧ 0 < sigBal 11 := by
  decide +kernel

/-- `Pi_10` pointwise: `10 * 1_{k=1} + 4 * 1_{k=2, B} >= 8 - 2 lambda - 6 nA - 2 nB + 2 pAA - 2 pAB - H3` for `1 <= k <= 9`. The `k = 2` cases give `0` and `4`,
`k = 3, 4` are `<= 0` on all ten cases, and `k = 5..9` are `<= 0` for every `(big, b)` with `H3 >= 0, 0, 13, 36, 71` at `k = 5..9`. The triple-averaging gates
`(C(k,3) - (hl - 1))/2 + 3 (hl - 1)/10 >= C(k-1, 2)` hold for `k = 7, 8, 9`. Red control: dropping `H3` makes `k = 7`, `big = 0`, `b = 0` give `+10`. -/
theorem pi10_pointwise :
    let pb := fun (k : ℤ) => (8 : ℤ) - 2 * (if k % 2 = 0 then 1 else -1)
    let val := fun (k big b hl : ℤ) =>
      pb k - 6 * (k - big - b) - 2 * b + 2 * ((k - big - b) * (k - big - b - 1) / 2) - hl
    let hlb := fun (k : ℤ) => if k = 7 then 13 else if k = 8 then 36 else if k = 9 then 71 else 0
    (6 - 6 ≤ (0 : ℤ)) ∧ (6 - 2 ≤ (4 : ℤ)) ∧
    max (max (max (10 - 12 + 2) (10 - 6 - 2 - 2)) (max (10 - 18) (10 - 12 - 2 + 2))) (10 - 6 - 4) ≤ (0 : ℤ) ∧
    max (max (max (6 - 18 + 6) (6 - 12 - 2 + 2 - 4)) (max (6 - 24 + 6) (6 - 18 - 2 + 6))) (6 - 12 - 4 + 2) ≤ (0 : ℤ) ∧
    ((List.range 5).all fun i =>
      [0, 1].all fun big => [0, 1, 2].all fun b =>
        (big == 1 && b == 2) || decide (val ((i : ℤ) + 5) big b (hlb ((i : ℤ) + 5)) ≤ 0)) = true ∧
        val 7 0 0 0 = 10 := by
  decide +kernel

/-- The triple-averaging gates behind `H3 >= 13, 36, 71` at `k = 7, 8, 9`: `(C(k,3) - (hl - 1))/2 + 3 (hl - 1)/10 >= C(k-1, 2)`.
The `k = 8, 9` gates are tight (`21 = 21`, `28 = 28`). -/
theorem pi10_triple_gates :
    (15 : ℚ) ≤ (35 - 12) / 2 + 3 * 12 / 10 ∧ (21 : ℚ) ≤ (56 - 35) / 2 + 3 * 35 / 10 ∧ (28 : ℚ) ≤ (84 - 70) / 2 + 3 * 70 / 10 ∧
    (35 - 13 + 1 : ℚ) / 2 + 3 * (13 - 1) / 10 = 15.1 := by
  norm_num

/-! Room 020 (lacuna-transpose.md): the small gate `2^47/47! + 2/48! < 6/10^46`. -/

/-- The unmatched marked reference mass bound: `2^47 / 47! + 2 / 48! < 6 / 10^46`. Red control: the same sum is not below `5 / 10^46`, so the constant `6` is
the right order. -/
theorem transpose_gate :
    (2 : ℚ) ^ 47 / (Nat.factorial 47 : ℕ) + 2 / (Nat.factorial 48 : ℕ) < 6 / 10 ^ 46 ∧
    ¬ ((2 : ℚ) ^ 47 / (Nat.factorial 47 : ℕ) + 2 / (Nat.factorial 48 : ℕ) < 5 / 10 ^ 46) := by
  decide +kernel

/-! Room 022 (`r26_freeze.json`, lacuna-freeze.md): the seven freeze rows, units `10^-11`, target `167384920`. -/

/-- The freeze upper score `U (f + (1 - f) cap 10^6 / 561461) + 10^-12` in units of `10^-11`, with `U = 316530149 / 10^11`. -/
def freezeScore (cap f : ℚ) : ℚ := (316530149 / 10 ^ 11 * (f + (1 - f) * cap * 10 ^ 6 / 561461) + 1 / 10 ^ 12) * 10 ^ 11

/-- For each row `(Y, V, T, cap, gap, upper)`: `(Y - 1) V >= T`, `cap = V/S - (10/121)((Y-1)V - T)/S` with `S = 10^14`, and the stored
`upper` is the ceiling of the score at the stored gap, `upper - 1 < score <= upper`; it lies below the target `167384920` exactly when `gap > 0`.
The seven gaps are `0, 0.058, 0.177, 0.307, 0.376, 0.419, 0.43`. The last row has `Y = 25/3` and gap `43/100`. Red control: the gap `431/1000` at
`Y = 25/3` gives a score above the target, with ceiling `167577479`. -/
theorem freeze_rows :
    let rows : List (ℚ × ℕ × ℕ × ℚ × ℚ × ℕ) := [((4 / 1 : ℚ), 35927823715514, 72963699580964, (1999534476960707 / 6050000000000000 : ℚ), (0 / 1 : ℚ), 186324091),
     ((9 / 2 : ℚ), 31607947564628, 67569583434617, (1696989662452089 / 6050000000000000 : ℚ), (29 / 500 : ℚ), 167318937),
     ((5 / 1 : ℚ), 28114125505576, 62580457710871, (1451524371530183 / 6050000000000000 : ℚ), (177 / 1000 : ℚ), 167343551),
     ((6 / 1 : ℚ), 22922944156790, 54366396279619, (54279824948207 / 302500000000000 : ℚ), (307 / 1000 : ℚ), 167278592),
     ((7 / 1 : ℚ), 19294550805158, 48081204900571, (414444912030087 / 3025000000000000 : ℚ), (47 / 125 : ℚ), 167212504),
     ((8 / 1 : ℚ), 16631839293536, 43144654443486, (29083417009209 / 275000000000000 : ℚ), (419 / 1000 : ℚ), 167266649),
     ((25 / 3 : ℚ), 15897696444743, 41731642469241, (3525319865675479 / 36300000000000000 : ℚ), (43 / 100 : ℚ), 167315699)]
    (rows.all fun r =>
      decide ((r.1 - 1) * (r.2.1 : ℚ) ≥ (r.2.2.1 : ℚ)) &&
      decide (r.2.2.2.1 = (r.2.1 : ℚ) / 10 ^ 14 - 10 / 121 * ((r.1 - 1) * (r.2.1 : ℚ) - (r.2.2.1 : ℚ)) / 10 ^ 14) &&
      decide (((r.2.2.2.2.2 : ℚ) - 1) < freezeScore r.2.2.2.1 r.2.2.2.2.1 && freezeScore r.2.2.2.1 r.2.2.2.2.1 ≤ (r.2.2.2.2.2 : ℚ)) &&
      decide ((r.2.2.2.2.2 < 167384920) ↔ (0 < r.2.2.2.2.1))) = true ∧
    (167384920 < 167577479) ∧
    (let cap : ℚ := (3525319865675479 / 36300000000000000 : ℚ)
     167577479 - 1 < freezeScore cap (431 / 1000) ∧ freezeScore cap (431 / 1000) ≤ 167577479) := by
  decide +kernel

/-! Room 025 (`r26_bias.json`, lacuna-bias.md): the one-sided lower witnesses, units `10^-11`, target `167384920`. -/

/-- The bias witness score `L (f + (1 - f) c 10^6 / 561458) - 10^-12` in units of `10^-11`, with `L = 316513672 / 10^11`. -/
def biasScore (c f : ℚ) : ℚ := (316513672 / 10 ^ 11 * (f + (1 - f) * c * 10 ^ 6 / 561458) - 1 / 10 ^ 12) * 10 ^ 11

/-- Per row `(Y, V, T, c, f, lower, zero_lower, red_lower)`: `(Y - 1) V >= T`, `c = (V - (100/1182)((Y-1)V - T)) / 10^14`, the stored `lower` and `zero_lower`
are the floors of the scores at `f` and at `0`, and `lower` beats the target `167384920`. The first row is `Y = 25/3` with `f = 447/1000` and `lower = 167399331`,
whose red control `160590312` falls below the target. The `z` gate is negative. -/
theorem bias_rows :
    let rows : List (ℚ × ℕ × ℕ × ℚ × ℚ × ℕ × ℕ × ℕ) := [((25 / 3 : ℚ), 15156081050052, 30268129912665, (2456710338930791 / 29550000000000000 : ℚ), (447 / 1000 : ℚ), 167399331, 46867486, 160590312),
     ((8 / 1 : ℚ), 15843628849409, 31412911904137, (5388960147914419 / 59100000000000000 : ℚ), (219 / 500 : ℚ), 167521755, 51403499, 160115916),
     ((7 / 1 : ℚ), 18325245720014, 35422979073005, (1775948864543581 / 14775000000000000 : ℚ), (401 / 1000 : ℚ), 167510668, 67760744, 157672949),
     ((6 / 1 : ℚ), 21690207653828, 40539405702250, (392638795627827 / 2462500000000000 : ℚ), (171 / 500 : ℚ), 167392679, 89886023, 153529672),
     ((5 / 1 : ℚ), 26488682742972, 47322188979978, (530132683395873 / 2462500000000000 : ℚ), (59 / 250 : ℚ), 167417968, 121362227, 145953940),
     ((9 / 2 : ℚ), 29717574510039, 51533871825268, (1867400573429953 / 7387500000000000 : ℚ), (18 / 125 : ℚ), 167558061, 142500108, 139311352)]
    (rows.all fun r =>
      decide ((r.1 - 1) * (r.2.1 : ℚ) ≥ (r.2.2.1 : ℚ)) &&
      decide (r.2.2.2.1 = ((r.2.1 : ℚ) - 100 / 1182 * ((r.1 - 1) * (r.2.1 : ℚ) - (r.2.2.1 : ℚ))) / 10 ^ 14) &&
      decide (((r.2.2.2.2.2.1 : ℚ) ≤ biasScore r.2.2.2.1 r.2.2.2.2.1) && biasScore r.2.2.2.1 r.2.2.2.2.1 < (r.2.2.2.2.2.1 : ℚ) + 1) &&
      decide (((r.2.2.2.2.2.2.1 : ℚ) ≤ biasScore r.2.2.2.1 0) && biasScore r.2.2.2.1 0 < (r.2.2.2.2.2.2.1 : ℚ) + 1) &&
      decide (167384920 < r.2.2.2.2.2.1) && decide (r.2.2.2.2.2.2.1 < 167384920)) = true ∧
    (160590312 < 167384920) ∧ (-180516601156917993300 < (0 : ℤ)) ∧ (39564209 / 12500000000 : ℚ) = 316513672 / 10 ^ 11 := by
  decide +kernel

/-! Room 029 (`r26_reroute.json`, lacuna-reroute.md): short transfer tolerance, units `10^-11`, target `167384920`. -/

/-- The constants `long`, `no_anchor`, `single` of `r26_reroute.py` from `Y = 25/3`, `R`, `C = 0.561461`, `omega <= 0.562` and `vmin = 7*125/15 - 1`. -/
def rrLong : ℚ := 2 * ((1 + 1 / (2 * (25 / 3) * (25 / 3 + 1))) / (25 / 3 + 1)) / (561461 / 10 ^ 6)
def rrNoAnchor : ℚ := 2 * (1 - 10 / 121 * (25 / 3 - 1)) * (562 / 1000) / ((561461 / 10 ^ 6) * (25 / 3))
def rrSingle : ℚ := 2 * (1 - 10 / 121 * (25 / 3 - 1)) / ((561461 / 10 ^ 6) * (7 * 125 / 15 - 1))

/-- The upper score in units of `10^-11` for the first-arrival fraction `f`, transfer fraction `g`, one or two moves. -/
def rrScore (f g : ℚ) (two : Bool) : ℚ :=
  let tail : ℚ := 11015 / 10 ^ 6
  let remote : ℚ := 1 / 10 ^ 6
  let missed1 := rrNoAnchor + (rrLong - rrNoAnchor) * tail
  let missed2 := rrSingle + (rrLong - rrSingle) * remote
  let v := f + g * rrLong
  let v := if two then v + g * missed1 + (1 - f - 2 * g) * missed2 else v + (1 - f - g) * missed1
  (v * (316530149 / 10 ^ 11) + 1 / 10 ^ 12) * 10 ^ 11

/-- The scalar gates: `long`, `no_anchor`, `single` equal the stored fractions and satisfy `0 < single < no_anchor < long < 1`; `R` equals `4227/39200`
and dominates `1/Y - 1/(Y (Y+1))`; `vmin - 126/15 >= 5 Y >= Y + 2`; the grid bounds `29749593 <= 10^-6 * 10^14`, `1101458103455 <= 0.011015 * 10^14`,
`56150661400619 <= 0.562 * 10^14`. The three rows `(f, moves, g, upper, red)`: the score at `g` has ceiling `upper < 167384920`, and at `g + 0.001` has ceiling
`red > 167384920`. Red control: one thousandth more tolerance misses at `0.087 -> 0.088`. -/
theorem reroute_rows :
    rrLong = 10567500 / 27511589 ∧ rrNoAnchor = 584480 / 6176071 ∧ rrSingle = 6500000 / 265571053 ∧
    0 < rrSingle ∧ rrSingle < rrNoAnchor ∧ rrNoAnchor < rrLong ∧ rrLong < 1 ∧
    (1 + 1 / (2 * (25 / 3) * (25 / 3 + 1))) / (25 / 3 + 1) = (4227 / 39200 : ℚ) ∧
    1 / (25 / 3 : ℚ) - 1 / ((25 / 3) * (25 / 3 + 1)) ≤ 4227 / 39200 ∧
    (7 * 125 / 15 - 1 - 126 / 15 : ℚ) ≥ 5 * (25 / 3) ∧ 5 * (25 / 3 : ℚ) ≥ 25 / 3 + 2 ∧
    (29749593 : ℚ) ≤ 10 ^ 14 / 10 ^ 6 ∧ (1101458103455 : ℚ) ≤ 11015 / 10 ^ 6 * 10 ^ 14 ∧ (56150661400619 : ℚ) ≤ 562 / 1000 * 10 ^ 14 ∧
    (let rows : List (ℚ × Bool × ℚ × ℕ × ℕ) :=
      [(9 / 20, false, 87 / 1000, 167352820, 167443438), (9 / 20, true, 3 / 20, 167257483, 167394535), (1 / 2, true, 19 / 500, 167346750, 167483803)]
     (rows.all fun r =>
       decide (((r.2.2.2.1 : ℚ) - 1 < rrScore r.1 r.2.2.1 r.2.1) && rrScore r.1 r.2.2.1 r.2.1 ≤ (r.2.2.2.1 : ℚ)) &&
       decide (r.2.2.2.1 < 167384920) &&
       decide (((r.2.2.2.2 : ℚ) - 1 < rrScore r.1 (r.2.2.1 + 1 / 1000) r.2.1) && rrScore r.1 (r.2.2.1 + 1 / 1000) r.2.1 ≤ (r.2.2.2.2 : ℚ)) &&
       decide (167384920 < r.2.2.2.2)) = true) := by
  decide +kernel

/-! Room 031 (`r26_levels.json`): weight identities, `D = 3306`, endpoint gates, units `10^-11`, target `167384920`. -/

/-- The three transfer rows `(f, g, k, w, b)`: `k = floor ((1 - f) / g)`, `w = g k (1 - (h - k))`, `b = g (k + 1) (h - k)` with `h = (1 - f) / g`,
and `f + w + b = 1`, `w / k + b / (k + 1) = g`, `w, b >= 0`; the two-move row has `k = 3`, `w = 3/20`, `b = 2/5`. Also `floor (7 * 126 / 15) = 58`,
`sum_{j=1}^{58} 2 (j - 1) = 3306`, and the independent-rounding red control: heights `3/2, 1/2` shifted by `3/4, 1/4` floor to `2, 0` with gap `2 > 1 = 3/2 - 1/2`. -/
theorem levels_weights :
    let rows : List (ℚ × ℚ × ℕ × ℚ × ℚ) :=
      [(9 / 20, 87 / 1000, 6, 177 / 500, 49 / 250), (9 / 20, 3 / 20, 3, 3 / 20, 2 / 5), (1 / 2, 19 / 500, 13, 52 / 125, 21 / 250)]
    (rows.all fun r =>
      let h := (1 - r.1) / r.2.1
      decide ((r.2.2.1 : ℚ) = (h.floor : ℚ)) &&
      decide (r.2.2.2.1 = r.2.1 * r.2.2.1 * (1 - (h - r.2.2.1))) &&
      decide (r.2.2.2.2 = r.2.1 * (r.2.2.1 + 1) * (h - r.2.2.1)) &&
      decide (r.1 + r.2.2.2.1 + r.2.2.2.2 = 1) &&
      decide (r.2.2.2.1 / r.2.2.1 + r.2.2.2.2 / (r.2.2.1 + 1) = r.2.1) &&
      decide (0 ≤ r.2.2.2.1) && decide (0 ≤ r.2.2.2.2)) = true ∧
    (7 * 126 / 15 : ℚ).floor = 58 ∧ ((List.range 58).map fun j => 2 * j).sum = 3306 ∧
    ((3 / 2 : ℚ) + 3 / 4).floor - ((1 / 2 : ℚ) + 1 / 4).floor = 2 ∧ (3 / 2 : ℚ) - 1 / 2 = 1 := by
  decide +kernel

/-- The endpoint gates at the singleton: with the singleton bounds `7359637 / 10^11 <= S <= 7360331 / 10^11` and `U = 316530149 / 10^11`,
`L = 316513672 / 10^11`, at `f = 517593 / 10^6` the upper score is `167384465`, and at `f = 64703 / 125000` the lower score is `167385185`;
the other sides are `167375601` and `167394049`; and `167384465 < 167384920 < 167385185`. -/
theorem levels_endpoints :
    let U : ℚ := 316530149 / 10 ^ 11
    let L : ℚ := 316513672 / 10 ^ 11
    let sl : ℚ := 7359637 / 10 ^ 11
    let su : ℚ := 7360331 / 10 ^ 11
    let err : ℚ := 1 / 10 ^ 12
    let f1 : ℚ := 517593 / 10 ^ 6
    let f2 : ℚ := 64703 / 125000
    let top := fun f : ℚ => (f * U + (1 - f) * su + err) * 10 ^ 11
    let bot := fun f : ℚ => (f * L + (1 - f) * sl - err) * 10 ^ 11
    167384465 - 1 < top f1 ∧ top f1 ≤ 167384465 ∧ 167385185 ≤ bot f2 ∧ bot f2 < 167385185 + 1 ∧
    167375601 ≤ bot f1 ∧ bot f1 < 167375601 + 1 ∧ 167394049 - 1 < top f2 ∧ top f2 ≤ 167394049 ∧
    167384465 < 167384920 ∧ 167384920 < 167385185 := by
  decide +kernel

end Conf2Round26.Island2
