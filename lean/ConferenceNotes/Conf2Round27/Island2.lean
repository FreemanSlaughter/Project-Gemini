import Mathlib

namespace Conf2Round27.Island2

/-! Round 27, Island 2 (Lean scribe). Exact finite checks of the Round 27 scalar certificates. -/

/-- Room 001 (`r27_padstrip.json`): with `L = 316513672 / 10^11`, `U = 316530149 / 10^11`, `err = 10^-12` and `D = 10567500 / 27511589` (R26 029 `long`),
the short-pair width mass `L - err - U D` equals the stored fraction `53628617046361491 / 27511589000000000000` and exceeds `0.00194`. The budget
`target - 167346750 / 10^11` is `3817 / 10^10` (`0.00000038170`). At split allowance `f = 1/2` the full excess `(1 - f) * short` exceeds `2540` budgets, and at
`theta = 501/1000` the mixed excess `(theta - f) * short` exceeds `5` budgets. Red control: at `theta = 1/2` the mixed excess is zero. -/
theorem padstrip_gates :
    let L : ℚ := 316513672 / 10 ^ 11
    let U : ℚ := 316530149 / 10 ^ 11
    let err : ℚ := 1 / 10 ^ 12
    let D : ℚ := 10567500 / 27511589
    let short := L - err - U * D
    let budget : ℚ := 4184623 / 2500000000 - 167346750 / 10 ^ 11
    let f : ℚ := 1 / 2
    short = 53628617046361491 / 27511589000000000000 ∧ 194 / 100000 < short ∧ budget = 3817 / 10 ^ 10 ∧
    2540 * budget < (1 - f) * short ∧ 5 * budget < (501 / 1000 - f) * short ∧ (1 / 2 - f) * short = 0 ∧
    (39564209 / 12500000000 : ℚ) = L := by
  decide +kernel

/-- Room 003 (`r27_twocopies.json`): the constant bounds of the two-copy proof at `n >= 125`. The surrogate `6 + 12 * 125/122 = 1116/61 < 19`; the exceptional-size
cost `5 * 23 * (2 * 125/120) = 2875/12 < 240`; six dyadic bins cover `[p, 63 p)` since `63 < 2^6`; the signed term is `6 * 4 = 24`; the oriented error is `240 + 24 = 264`
and the split error `2 * 264 = 528`; `125/2 + 19/6 > 65`; five steps of at most `1/2` from `16/5` reach `7/10` (`16/5 - 5/2 <= 1`); the width bound
`2 (5/32)^5 / (21/5) = 15625/352321536 > 4/10^5`; and the transfer ratio `(7/64!) / width` is below `10^-83`. Red control: it is not below `10^-85`. -/
theorem twocopies_gates :
    let width : ℚ := 2 * (5 / 32) ^ 5 / (21 / 5)
    let transfer : ℚ := 7 / (Nat.factorial 64 : ℕ)
    6 + 12 * (125 / 122 : ℚ) = 1116 / 61 ∧ (1116 / 61 : ℚ) < 19 ∧
    5 * 23 * (2 * 125 / 120 : ℚ) = 2875 / 12 ∧ (2875 / 12 : ℚ) < 240 ∧
    63 < 2 ^ 6 ∧ 6 * 4 = 24 ∧ 240 + 24 = 264 ∧ 2 * 264 = 528 ∧ (125 / 2 + 19 / 6 : ℚ) > 65 ∧ (16 / 5 - 5 * (1 / 2) : ℚ) ≤ 1 ∧
    width = 15625 / 352321536 ∧ (4 / 100000 : ℚ) < width ∧
    transfer / width < 1 / 10 ^ 83 ∧ ¬ (transfer / width < 1 / 10 ^ 85) := by
  decide +kernel

/-- Round 26 verifier `r26_xi_pouly_nolam_verify.py`, `Xi_49` at `k = 2A` (`x` in `(1/9, 1/3]`): `|Phi_even| = 4 sin(pi/36) sin(2 pi/9)` at `x = 1/9`
satisfies `18 <= 81 |Phi_even|`, so `18 - 81 |Phi_even| <= 0`. The margin is about `0.4%` (`4 * 0.0871 * 2 * 0.3412 * 0.9382 * 81 > 18.06`); the proof uses `Real.sin_bound`,
`Real.cos_bound`, the double-angle identity and `3.1415 < pi < 3.1416`. -/
theorem xi49_k2A : (18 : ℝ) ≤ 81 * (4 * Real.sin (Real.pi / 36) * Real.sin (2 * Real.pi / 9)) := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  have hp := Real.pi_pos
  -- sin(pi/36)
  have hs := Real.sin_bound (x := Real.pi / 36) (by rw [abs_of_pos (by positivity)]; linarith)
  have hs' := (abs_le.mp hs).1
  rw [abs_of_pos (by positivity : (0:ℝ) < Real.pi / 36)] at hs'
  -- sin(pi/9), cos(pi/9)
  have hs9 := Real.sin_bound (x := Real.pi / 9) (by rw [abs_of_pos (by positivity)]; linarith)
  have hs9' := (abs_le.mp hs9).1
  rw [abs_of_pos (by positivity : (0:ℝ) < Real.pi / 9)] at hs9'
  have hc9 := Real.cos_bound (x := Real.pi / 9) (by rw [abs_of_pos (by positivity)]; linarith)
  have hc9' := (abs_le.mp hc9).1
  rw [abs_of_pos (by positivity : (0:ℝ) < Real.pi / 9)] at hc9'
  have e : Real.sin (2 * Real.pi / 9) = 2 * Real.sin (Real.pi / 9) * Real.cos (Real.pi / 9) := by
    rw [← Real.sin_two_mul]; ring_nf
  rw [e]
  -- numeric bounds
  have a1 : Real.sin (Real.pi / 36) ≥ 0.0871 := by nlinarith [pow_pos hp 3, pow_pos hp 4]
  have a2 : Real.sin (Real.pi / 9) ≥ 0.3412 := by nlinarith [pow_pos hp 3, pow_pos hp 4]
  have p2 : Real.pi ^ 2 ≤ 9.8697 := by nlinarith
  have p4 : Real.pi ^ 4 ≤ 97.42 := by nlinarith
  have a3 : Real.cos (Real.pi / 9) ≥ 0.9382 := by
    have : (Real.pi / 9) ^ 2 = Real.pi ^ 2 / 81 := by ring
    have h4 : (Real.pi / 9) ^ 4 = Real.pi ^ 4 / 6561 := by ring
    rw [this, h4] at hc9'
    linarith
  nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ Real.sin (Real.pi/36) - 0.0871) (by linarith : (0:ℝ) ≤ Real.sin (Real.pi/9) - 0.3412)]


/-- `Xi_49` at `k = 2B` (`x` in `(1/3, 1/2)`): `|Phi_even| >= 4 sin(pi/12) sin(pi/6) = 2 sin(pi/12) > 0.5`, so `40 <= 81 |Phi_even|` holds with room (`81 * 0.5176 = 41.9`). -/
theorem xi49_k2B : (40 : ℝ) ≤ 81 * (4 * Real.sin (Real.pi / 12) * Real.sin (Real.pi / 6)) := by
  have h1 := Real.pi_gt_d4
  have h2 := Real.pi_lt_d4
  have hp := Real.pi_pos
  have hs := Real.sin_bound (x := Real.pi / 12) (by rw [abs_of_pos (by positivity)]; linarith)
  have hs' := (abs_le.mp hs).1
  rw [abs_of_pos (by positivity : (0:ℝ) < Real.pi / 12)] at hs'
  rw [Real.sin_pi_div_six]
  have p2 : Real.pi ^ 2 ≤ 9.8697 := by nlinarith
  have p3 : Real.pi ^ 3 ≤ 31.01 := by
    have := pow_le_pow_left₀ hp.le h2.le 3
    norm_num at this ⊢
    linarith
  have p5 : Real.pi ^ 5 ≤ 306.1 := by
    have := pow_le_pow_left₀ hp.le h2.le 5
    norm_num at this ⊢
    linarith
  have h3 : (Real.pi / 12) ^ 3 = Real.pi ^ 3 / 1728 := by ring
  have h5 : (Real.pi / 12) ^ 5 = Real.pi ^ 5 / 248832 := by ring
  rw [h3, h5] at hs'
  nlinarith

/-- Room 006 (`r27_threefill.json`): the scalar gates for signed pair interactions. The stencil `1, -3, 3, -1` annihilates `1, i, i^2`, has absolute sum minus one equal to `7`,
and `3 (14 + 28/2) = 84`. With `s = 19/6` and `space = 125/2 - 6 = 113/2`: `leave = s - (s + 6)/3 = 1/9`, `21/5 + 6 < space`, `126/2 - s < 60`, `gap = (s - 3)/2 = 1/12`,
`inside = (6 - 21/5)/3 = 3/5`, `g = 6`, `g3 = 14`, `mid = 1/120`, `ratio = s/(2 s - 1) = 19/32`, `tail = 1/(4 * 5 * 6 * 7 * 8 * 9) = 1/60480`. The ten-term exponential sum at `21/5`
exceeds `62`. The split bound equals the stored fraction and is below `157/1000`; the transfer bound equals the stored fraction and is below `11/1000`. Red control: the split bound is
not below `156/1000`. -/
theorem threefill_gates :
    let s : ℚ := 19 / 6
    let space : ℚ := 125 / 2 - 6
    let ratio : ℚ := s / (2 * s - 1)
    let tail : ℚ := 1 / ((List.range 6).map fun i => (i + 4 : ℚ)).prod
    let mid : ℚ := 1 / (4 * 5 * 6)
    let lb : ℚ := 21 / 5
    let tiny : ℚ := 1 / 10 ^ 80
    let split := ratio * ((6 + (14 - 6) * mid + 2 * lb) / space + (482 + 8) * tail) + tiny
    let transfer := ratio * (8 / (2 * space * (s + 1)) + 16 * tail) + tiny
    let stencil : List ℤ := (List.range 4).map fun i => (-1) ^ i * (Nat.choose 3 i : ℤ)
    stencil = [1, -3, 3, -1] ∧
    (List.range 3).all (fun j => decide (((List.range 4).map fun i => stencil.getD i 0 * (i : ℤ) ^ j).sum = 0)) = true ∧
    (stencil.map Int.natAbs).sum - 1 = 7 ∧ 3 * (14 + 28 / 2) = 84 ∧
    space = 113 / 2 ∧ s - (s + 6) / 3 = 1 / 9 ∧ lb + 6 < space ∧ (126 / 2 - s : ℚ) < 60 ∧ (s - 3) / 2 = 1 / 12 ∧ (6 - lb) / 3 = 3 / 5 ∧
    mid = 1 / 120 ∧ ratio = 19 / 32 ∧ tail = 1 / 60480 ∧
    62 < ((List.range 10).map fun k => lb ^ k / (Nat.factorial k : ℕ)).sum ∧
    split = (47851425781250000000000000000000000000000000000000000000000000000000000000000003051 / 305100000000000000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ transfer = (21881468750000000000000000000000000000000000000000000000000000000000000000000021357 / 2135700000000000000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧
    split < 157 / 1000 ∧ ¬ (split < 156 / 1000) ∧ transfer < 11 / 1000 := by
  decide +kernel

/-- Room 009 (`r27_antichain.json`): the rational end inequalities for signed antichains and pure triples. With `s = 19/6`, the exponential lower sums `e0 = 4331/2048`,
`e1 = 71449/31104` satisfy `e0 * 0.475 > 1` and `e1 * 0.437 > 1`. The ratios `r0 = 741/1400`, `r1 = 2082951/32900000`, `r2 = 6248853/921200000`, `r6 = r0/60480` match the stored fractions,
`125/2 - 2 > 60`, `2 r0 / 60! < 10^-75`, and the ten-term exponential sum at `21/5` exceeds `62`. The four gates `split`, `transfer`, `triple`, `move` equal the stored fractions, their
ceilings in millionths are `301693, 36088, 9431, 4836`, and they lie below `0.302, 0.037, 0.0095, 0.005`. Red control: the triple gate is not below `0.009`. -/
theorem antichain_gates :
    let expLB := fun (x : ℚ) (m : ℕ) => ((List.range (m + 1)).map fun i => x ^ i / (Nat.factorial i : ℕ)).sum
    let s : ℚ := 19 / 6
    let e0 := expLB (3 / 4) 4
    let e1 := expLB (5 / 6) 4
    let r0 := s * (1 + 2 * (475 / 1000)) / (4 * s - 1)
    let r1 := r0 * (1 + 2 * (437 / 1000)) / (4 * (s + 1) - 1)
    let r2 := r1 / (2 * (s + 2) - 1)
    let r6 := r0 / 60480
    let W : ℚ := 57 / 100
    let eps : ℚ := 1 / 10 ^ 70
    let split := W * r0 + eps
    let transfer := W * r1 + eps
    let K : ℚ := (21 / 5) / (113 / 2)
    let triple := 2 * (K * r1 + r6) + eps
    let move := K * r1 + r2 / (113 / 2) + r6 + eps
    e0 = 4331 / 2048 ∧ e1 = 71449 / 31104 ∧ 1 < e0 * (475 / 1000) ∧ 1 < e1 * (437 / 1000) ∧
    r0 = 741 / 1400 ∧ r1 = 2082951 / 32900000 ∧ r2 = 6248853 / 921200000 ∧ r6 = 247 / 28224000 ∧
    (125 / 2 - 2 : ℚ) > 60 ∧ 2 * r0 / (Nat.factorial 60 : ℕ) < 1 / 10 ^ 75 ∧ 62 < expLB (21 / 5) 9 ∧ K = 42 / 565 ∧
    split = (21118500000000000000000000000000000000000000000000000000000000000000007 / 70000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ transfer = (118728207000000000000000000000000000000000000000000000000000000000000329 / 3290000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ triple = (220869476652500000000000000000000000000000000000000000000000000000002342151 / 23421510000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ move = (113246722176250000000000000000000000000000000000000000000000000000002342151 / 23421510000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧
    (301693 : ℚ) - 1 < split * 10 ^ 6 ∧ split * 10 ^ 6 ≤ 301693 ∧ (36088 : ℚ) - 1 < transfer * 10 ^ 6 ∧ transfer * 10 ^ 6 ≤ 36088 ∧
    (9431 : ℚ) - 1 < triple * 10 ^ 6 ∧ triple * 10 ^ 6 ≤ 9431 ∧ (4836 : ℚ) - 1 < move * 10 ^ 6 ∧ move * 10 ^ 6 ≤ 4836 ∧
    split < 302 / 1000 ∧ transfer < 37 / 1000 ∧ triple < 95 / 10000 ∧ move < 5 / 1000 ∧ ¬ (triple < 9 / 1000) := by
  decide +kernel

/-- Room 011 (`r27_cubic.json`): the scalar upper bound on the mean score of signed nested cubics. The Dickman mesh inequalities behind `R` are taken as stored. With
`L = 402/100`: `loss = sum_{j<=10} ((54/55)^j - (1/55)^j)/j^2` equals the stored fraction and exceeds `147/100`, the twenty-one term exponential sum at `L` exceeds `111/2`,
`K1 = 2/113`, `K2 = L K1`, `K3 = (L^2 - 147/100)/113`. The prefix gates: `6 * 1770 + 240 < 12000`; `exp(l_i) >= i` for the six logs `0, 0.7, 1.1, 1.39, 1.61, 1.8`;
`a1 <= m1` and `a2 <= m2` with `c = 51/50`, `b = 87/1000`; `57/100 <= 0.561458 c` and `2/23 <= b`. The five `cells`, `base` and `total` equal the stored fractions, `total < 49/100`
and `U * 49/100 < 1552/10^6 < 16738492/10^10`. Red control: `total` is not below `48/100`. -/
theorem cubic_gates :
    let expF := fun (x : ℚ) => ((List.range 21).map fun k => x ^ k / (Nat.factorial k : ℕ)).sum
    let L : ℚ := 402 / 100
    let loss : ℚ := ((List.range 10).map fun i => (((54 : ℚ) / 55) ^ (i + 1) - ((1 : ℚ) / 55) ^ (i + 1)) / ((i + 1 : ℕ) : ℚ) ^ 2).sum
    let K1 : ℚ := 2 / 113
    let K2 := L * K1
    let K3 := (L * L - 147 / 100) / 113
    let R : List ℚ := [(58 / 125 : ℚ), (441 / 10000 : ℚ), (19 / 6250 : ℚ), (81 / 500000 : ℚ), (7 / 1000000 : ℚ), (13 / 50000000 : ℚ), (1 / 125000000 : ℚ)]
    let logs : List ℚ := [(0 / 1 : ℚ), (7 / 10 : ℚ), (11 / 10 : ℚ), (139 / 100 : ℚ), (161 / 100 : ℚ), (9 / 5 : ℚ)]
    let c : ℚ := 102 / 100
    let b : ℚ := 87 / 1000
    let a1 : List ℚ := (List.range 6).map fun j => 1 + c * (logs.getD j 0 + b * j)
    let a2 : List ℚ := (List.range 6).map fun j => c * (logs.getD j 0 + b * j + (logs.getD j 0) * (logs.getD j 0) / 2 + b * j * logs.getD j 0)
    let m1 : List ℚ := [(19 / 10 : ℚ), (12 / 5 : ℚ), (27 / 10 : ℚ), (31 / 10 : ℚ), (33 / 10 : ℚ)]
    let m2 : List ℚ := [(0 / 1 : ℚ), (6 / 5 : ℚ), (11 / 5 : ℚ), (31 / 10 : ℚ), (4 / 1 : ℚ)]
    let base := (6 * K3 + 2 * K2) * R.getD 0 0 + 12000 * R.getD 6 0 + 1 / 10 ^ 70
    let cells : List ℚ := (List.range 5).map fun i => R.getD (i + 1) 0 * ((8 * K2 + 4 * K1) * m1.getD i 0 + 6 * K1 * m2.getD i 0)
    let total := base + cells.sum
    loss = (8653207571262994281937 / 5849183990986875000000 : ℚ) ∧ 147 / 100 < loss ∧ 111 / 2 < expF L ∧ K2 = 201 / 2825 ∧ K3 = 18363 / 141250 ∧
    6 * (60 * 59 / 2) + 4 * 60 < 12000 ∧
    ((List.range 6).all fun i => decide ((i : ℚ) + 1 ≤ expF (logs.getD i 0))) = true ∧
    (57 / 100 : ℚ) ≤ 561458 / 10 ^ 6 * c ∧ (2 / 23 : ℚ) ≤ b ∧
    ((List.range 5).all fun i => decide (a1.getD (i + 1) 0 ≤ m1.getD i 0)) = true ∧
    ((List.range 5).all fun i => decide (a2.getD i 0 ≤ m2.getD i 0)) = true ∧
    cells = [(8379 / 156250 : ℚ), (223212 / 44140625 : ℚ), (561087 / 1765625000 : ℚ), (114359 / 7062500000 : ℚ), (58227 / 88281250000 : ℚ)] ∧ base = (483700416000000000000000000000000000000000000000000000000000000000000113 / 1130000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ total = (550389709625600000000000000000000000000000000000000000000000000000000113 / 1130000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧
    total < 49 / 100 ∧ ¬ (total < 48 / 100) ∧
    316530149 / 10 ^ 11 * (49 / 100) < (1552 : ℚ) / 10 ^ 6 ∧ (1552 : ℚ) / 10 ^ 6 < 16738492 / 10 ^ 10 := by
  decide +kernel

/-! Room 014 (`r27_excess.json`): the scalar chain for the direct positive split excess. The 26,602-box saving sum is not in Lean. -/

/-- The cubic-file lists `R` (Dickman mesh limits) and `logs`, taken as stored. -/
def exR : List ℚ := [(58 / 125 : ℚ), (441 / 10000 : ℚ), (19 / 6250 : ℚ), (81 / 500000 : ℚ), (7 / 1000000 : ℚ), (13 / 50000000 : ℚ), (1 / 125000000 : ℚ)]
def exLogs : List ℚ := [(0 / 1 : ℚ), (7 / 10 : ℚ), (11 / 10 : ℚ), (139 / 100 : ℚ), (161 / 100 : ℚ), (9 / 5 : ℚ)]

/-- The five rows `(alpha, beta)` of the prefix charges. -/
def exAlpha : List ℚ := [(555 / 100 * (201 / 2825) + 255 / 100 * (2 / 113)) * exR.getD 1 0] ++ (List.range 4).map fun j => (8 * (201 / 2825) + 4 * (2 / 113)) * exR.getD (j + 2) 0
def exBeta : List ℚ := (List.range 4).map (fun j => 6 * (2 / 113) * exR.getD (j + 2) 0) ++ [0]

/-- Center and tails for the thresholds `ks`, at thresholds `t = 2, ..., 6`; the center starts at `base`. -/
def exCalc (base : ℚ) (ks : List ℕ) : ℚ × List ℚ :=
  let rows := (List.range 5).map fun i =>
    let t := i + 2
    let k : ℕ := ks.getD i 0
    let l := exLogs.getD (t - 1) 0
    let a := exAlpha.getD i 0
    let d := exBeta.getD i 0
    let moment : ℚ := 51 / 50 * (l ^ k + 87 / 1000 * k * (t - 1) * l ^ (k - 1)) / (Nat.factorial k : ℕ)
    (a * k + d * (Nat.choose k 2 : ℕ), (a + d * k) * moment)
  (base + (rows.map Prod.fst).sum, rows.map Prod.snd)

/-- The ten interpolation stencils: for nodes `(0, a, e, k)` the coefficients `prod_(j != i) (1 - j)/(i - j) - [i = 0]` equal the stored ones, reproduce `m != 0` moments
`0..3` exactly, and their absolute sum is at most the stored `up/100` (the first difference bound). -/
theorem excess_stencils :
    let sts : List (List ℕ × ℚ) := [([0, 15, 45, 60], (29 / 100 : ℚ)), ([0, 10, 30, 40], (43 / 100 : ℚ)), ([0, 8, 23, 30], (11 / 20 : ℚ)), ([0, 6, 18, 24], (67 / 100 : ℚ)), ([0, 5, 15, 20], (79 / 100 : ℚ)), ([0, 4, 11, 15], (1 / 1 : ℚ)), ([0, 3, 9, 12], (119 / 100 : ℚ)), ([0, 2, 7, 9], (147 / 100 : ℚ)), ([0, 2, 6, 8], (157 / 100 : ℚ)), ([0, 2, 5, 7], (43 / 25 : ℚ))]
    let stored : List (List ℚ) := [[(-1039 / 10125 : ℚ), (1298 / 10125 : ℚ), (-413 / 10125 : ℚ), (154 / 10125 : ℚ)], [(-607 / 4000 : ℚ), (377 / 2000 : ℚ), (-117 / 2000 : ℚ), (87 / 4000 : ℚ)], [(-527 / 2760 : ℚ), (29 / 120 : ℚ), (-29 / 345 : ℚ), (1 / 30 : ℚ)], [(-637 / 2592 : ℚ), (391 / 1296 : ℚ), (-115 / 1296 : ℚ), (85 / 2592 : ℚ)], [(-109 / 375 : ℚ), (133 / 375 : ℚ), (-38 / 375 : ℚ), (14 / 375 : ℚ)], [(-4 / 11 : ℚ), (5 / 11 : ℚ), (-3 / 22 : ℚ), (1 / 22 : ℚ)], [(-37 / 81 : ℚ), (44 / 81 : ℚ), (-11 / 81 : ℚ), (4 / 81 : ℚ)], [(-13 / 21 : ℚ), (24 / 35 : ℚ), (-4 / 35 : ℚ), (1 / 21 : ℚ)], [(-61 / 96 : ℚ), (35 / 48 : ℚ), (-7 / 48 : ℚ), (5 / 96 : ℚ)], [(-23 / 35 : ℚ), (4 / 5 : ℚ), (-1 / 5 : ℚ), (2 / 35 : ℚ)]]
    ((sts.zip stored).all fun p =>
      let ns := p.1.1.map (fun x => (x : ℚ))
      let co := (List.range 4).map fun i => (((List.range 4).filter (· ≠ i)).map fun j => (1 - ns.getD j 0) / (ns.getD i 0 - ns.getD j 0)).prod - (if i = 0 then 1 else 0)
      decide (co = p.2) &&
      (List.range 4).all (fun m => decide (((List.range 4).map fun i => co.getD i 0 * (ns.getD i 0) ^ m).sum = if m = 0 then 0 else 1)) &&
      decide ((co.map fun x => |x|).sum ≤ p.1.2)) = true := by
  decide +kernel

/-- The prefix scalar chain: `log = 4.09`, the eighteen-term exponential sum exceeds `119/2`, `15 * 2 + 63/2 < 125/2`, `30 * 2 < 125/2`, `near < far`; `base`, `center`, `price`, `red`, the
five `tails` and `redtails` equal the stored fractions; `k t <= 45` for all rows; the tail-comparison inequality `a (j+1) + d C(j+1, 2) <= a k + d C(k,2) + (a + d k) C(j, k)`
holds for `j < 60`; `center < 1/2`; the price `U * sum tails` has ceiling `15500` in units `10^-11`, below the budget `3817/10^10`; the red control (threshold `5 -> 4`)
has ceiling `100169` and is not below the budget. -/
theorem excess_chain :
    let lg : ℚ := 409 / 100
    let K2 : ℚ := 201 / 2825
    let K3 : ℚ := 18363 / 141250
    let near := (6 * (lg ^ 2 - 147 / 100) + 4 * lg) / 121
    let far := 6 * K3 + 2 * K2
    let base := (near - 1 / 10) * exR.getD 0 0 + (far - near) * exR.getD 2 0 + 12000 * exR.getD 6 0 + 1 / 10 ^ 70
    let ks : List ℕ := [5, 8, 9, 9, 7]
    let rks : List ℕ := [4, 8, 9, 9, 7]
    let U : ℚ := 316530149 / 10 ^ 11
    let budget : ℚ := 3817 / 10 ^ 10
    let cc := exCalc base ks
    let rc := exCalc base rks
    let price := U * cc.2.sum
    let red := U * rc.2.sum
    119 / 2 < ((List.range 18).map fun i => lg ^ i / (Nat.factorial i : ℕ)).sum ∧
    15 * 2 + (63 : ℚ) / 2 < 125 / 2 ∧ (30 * 2 : ℚ) < 125 / 2 ∧ near < far ∧
    base = (50260175285440000000000000000000000000000000000000000000000000000000013673 / 136730000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ cc.1 = (66298751980944000000000000000000000000000000000000000000000000000000013673 / 136730000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ price = (4729005270044055369998985634945142099 / 30510000000000000000000000000000000000000000 : ℚ) ∧ red = (30561551558659821753597900634945142099 / 30510000000000000000000000000000000000000000 : ℚ) ∧
    exAlpha = [(10963701 / 565000000 : ℚ), (152 / 78125 : ℚ), (81 / 781250 : ℚ), (7 / 1562500 : ℚ), (13 / 78125000 : ℚ)] ∧ exBeta = [(114 / 353125 : ℚ), (243 / 14125000 : ℚ), (21 / 28250000 : ℚ), (39 / 1412500000 : ℚ), (0 / 1 : ℚ)] ∧ cc.2 = [(110033820711759 / 2260000000000000000 : ℚ), (542241894095693 / 2118750000000000000000 : ℚ), (25572287149094433217068461 / 1582000000000000000000000000000000 : ℚ), (17362045381565632975004099 / 6102000000000000000000000000000000 : ℚ), (37935852903 / 6835937500000000000 : ℚ)] ∧ rc.2 = [(8932056595161 / 28250000000000000 : ℚ), (542241894095693 / 2118750000000000000000 : ℚ), (25572287149094433217068461 / 1582000000000000000000000000000000 : ℚ), (17362045381565632975004099 / 6102000000000000000000000000000000 : ℚ), (37935852903 / 6835937500000000000 : ℚ)] ∧
    ((List.range 5).all fun i => decide ((ks.getD i 0) * (i + 2) ≤ 45)) = true ∧
    ((List.range 5).all fun i => (List.range 60).all fun j =>
      let k := ks.getD i 0
      decide (exAlpha.getD i 0 * (j + 1 : ℕ) + exBeta.getD i 0 * (Nat.choose (j + 1) 2 : ℕ) ≤
        exAlpha.getD i 0 * k + exBeta.getD i 0 * (Nat.choose k 2 : ℕ) + (exAlpha.getD i 0 + exBeta.getD i 0 * k) * (Nat.choose j k : ℕ))) = true ∧
    cc.1 < 1 / 2 ∧ rc.1 < 1 / 2 ∧
    (15500 : ℚ) - 1 < price * 10 ^ 11 ∧ price * 10 ^ 11 ≤ 15500 ∧ price < budget ∧
    (100169 : ℚ) - 1 < red * 10 ^ 11 ∧ red * 10 ^ 11 ≤ 100169 ∧ ¬ (red < budget) := by
  decide +kernel

/-! Room 016 (`r27_pathcharge.json`): the R26 029 path charge at `(.50, .038)`; units `10^-11`, budget `38170`. -/

/-- Prefix rows for the path charge: the first `alpha` uses the smaller `K1, K2` in the first bin; `beta` is that of `r27_excess`; `v = 16 K1 R_j`. -/
def pcAlpha : List ℚ := [(555 / 100 * (409 / 100) + 255 / 100) * 2 * exR.getD 1 0 / 121] ++ (exAlpha.drop 1)
def pcV : List ℚ := (List.range 4).map (fun j => 16 * (2 / 113) * exR.getD (j + 2) 0) ++ [0]

/-- Split center, transfer center, split charges, transfer charges, moments for thresholds `ks` at `t = 2, ..., 6`. -/
def pcCost (base tr : ℚ) (ks : List ℕ) : ℚ × ℚ × List ℚ × List ℚ × List ℚ :=
  let rows := (List.range 5).map fun j =>
    let k : ℕ := ks.getD j 0
    let l := exLogs.getD (j + 1) 0
    let mass : ℚ := 51 / 50 * (l ^ k + 87 / 1000 * k * j.succ * l ^ (k - 1)) / (Nat.factorial k : ℕ)
    let a := pcAlpha.getD j 0
    let d := exBeta.getD j 0
    let v := pcV.getD j 0
    (a * (k + 1 : ℕ) + d * (Nat.choose (k + 1) 2 : ℕ), v * k, (a + d * (k + 1 : ℕ)) * mass, v * mass, mass)
  (base + (rows.map fun r => r.1).sum, tr + (rows.map fun r => r.2.1).sum,
    rows.map fun r => r.2.2.1, rows.map fun r => r.2.2.2.1, rows.map fun r => r.2.2.2.2)

/-- The path charge: with thresholds `ks = 5, 6, 9, 9, 7` the stored `alpha`, `v`, `moments`, `split`, `move` lists, the centers `split_center`, `transfer_center`, and the charges equal the
stored fractions; `k t <= 45`; the counting inequalities `C(m+2, 2) <= C(k+1, 2) + (k+1) C(m, k)` and `m + 1 <= k + C(m, k)` hold for `m < 60`; the centers are below `1/2` and `76/1000`
(ceilings `497958` and `61992` in millionths); the split charge has ceiling `18122`, the transfer charge `703`, the price `18824`, all below the budget `3817/10^10`; the red control
(threshold `5 -> 4`) has ceiling `104248` and is not below the budget. -/
theorem pathcharge_gates :
    let lg : ℚ := 409 / 100
    let K2 : ℚ := 201 / 2825
    let K3 : ℚ := 18363 / 141250
    let near := (6 * (lg ^ 2 - 147 / 100) + 4 * lg) / 121
    let far := 6 * K3 + 2 * K2
    let base := (near - 1 / 10) * exR.getD 0 0 + (far - near) * exR.getD 2 0 + 12000 * exR.getD 6 0 + 1 / 10 ^ 70
    let tr := (16 * K2 + 8 * (2 / 113)) * exR.getD 1 0 + 14 * (2 / 113) * exR.getD 2 0 + 24000 * exR.getD 6 0 + 1 / 10 ^ 70
    let ks : List ℕ := [5, 6, 9, 9, 7]
    let rks : List ℕ := [4, 6, 9, 9, 7]
    let U : ℚ := 316530149 / 10 ^ 11
    let budget : ℚ := 3817 / 10 ^ 10
    let c := pcCost base tr ks
    let r := pcCost base tr rks
    let splitCh := U * c.2.2.1.sum
    let moveCh := U * c.2.2.2.1.sum
    let price := splitCh + moveCh
    let red := U * (r.2.2.1.sum + r.2.2.2.1.sum)
    pcAlpha = [(22270059 / 1210000000 : ℚ), (152 / 78125 : ℚ), (81 / 781250 : ℚ), (7 / 1562500 : ℚ), (13 / 78125000 : ℚ)] ∧ pcV = [(304 / 353125 : ℚ), (81 / 1765625 : ℚ), (7 / 3531250 : ℚ), (13 / 176562500 : ℚ), (0 / 1 : ℚ)] ∧ exBeta = [(114 / 353125 : ℚ), (243 / 14125000 : ℚ), (21 / 28250000 : ℚ), (39 / 1412500000 : ℚ), (0 / 1 : ℚ)] ∧
    c.2.2.2.2 = [(9265459 / 4000000000 : ℚ), (183437089 / 37500000000 : ℚ), (8857737148976249815403 / 60480000000000000000000000 : ℚ), (2599497736422463388981 / 4320000000000000000000000 : ℚ), (2918142531 / 87500000000 : ℚ)] ∧ c.2.2.1 = [(25770590636668353 / 546920000000000000000 : ℚ), (26765855967257 / 2648437500000000000 : ℚ), (115850344171460371335655837 / 7119000000000000000000000000000000 : ℚ), (8731712896643054523587179 / 3051000000000000000000000000000000 : ℚ), (37935852903 / 6835937500000000000 : ℚ)] ∧ c.2.2.2.1 = [(176043721 / 88281250000000 : ℚ), (4952801403 / 22070312500000000 : ℚ), (8857737148976249815403 / 30510000000000000000000000000000 : ℚ), (33793470573492024056753 / 762750000000000000000000000000000 : ℚ), (0 / 1 : ℚ)] ∧
    c.1 = (68085750410416000000000000000000000000000000000000000000000000000000013673 / 136730000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧ c.2.1 = (70050348800000000000000000000000000000000000000000000000000000000000113 / 1130000000000000000000000000000000000000000000000000000000000000000000000 : ℚ) ∧
    splitCh = (1672482617291005515372864651753257118827 / 9229275000000000000000000000000000000000000000 : ℚ) ∧ moveCh = (133927214005662983839733315990918093 / 19068750000000000000000000000000000000000000 : ℚ) ∧ price = (1737303388869746399551295576692861475839 / 9229275000000000000000000000000000000000000000 : ℚ) ∧ red = (9621295462048179098389197832942861475839 / 9229275000000000000000000000000000000000000000 : ℚ) ∧
    ((List.range 5).all fun j => decide ((ks.getD j 0) * (j + 2) ≤ 45)) = true ∧
    ((List.range 5).all fun j => (List.range 60).all fun m =>
      let k := ks.getD j 0
      decide ((Nat.choose (m + 2) 2 : ℕ) ≤ Nat.choose (k + 1) 2 + (k + 1) * Nat.choose m k) && decide (m + 1 ≤ k + Nat.choose m k)) = true ∧
    c.1 < 1 / 2 ∧ c.2.1 < 76 / 1000 ∧ r.1 < 1 / 2 ∧ r.2.1 < 76 / 1000 ∧
    (497958 : ℚ) - 1 < c.1 * 10 ^ 6 ∧ c.1 * 10 ^ 6 ≤ 497958 ∧ (61992 : ℚ) - 1 < c.2.1 * 10 ^ 6 ∧ c.2.1 * 10 ^ 6 ≤ 61992 ∧
    (18122 : ℚ) - 1 < splitCh * 10 ^ 11 ∧ splitCh * 10 ^ 11 ≤ 18122 ∧ (703 : ℚ) - 1 < moveCh * 10 ^ 11 ∧ moveCh * 10 ^ 11 ≤ 703 ∧
    (18824 : ℚ) - 1 < price * 10 ^ 11 ∧ price * 10 ^ 11 ≤ 18824 ∧ price < budget ∧
    (104248 : ℚ) - 1 < red * 10 ^ 11 ∧ red * 10 ^ 11 ≤ 104248 ∧ ¬ (red < budget) := by
  decide +kernel

/-! Room 018 (`r27_ratio.json`): two endpoints replace the 26,602 triple boxes. -/

/-- `term t = 2 z (1 + z^2/3)` with `z = (t - 1)/(t + 1)`, the two-term lower bound for `log t`. -/
def rtTerm (t : ℚ) : ℚ := 2 * ((t - 1) / (t + 1)) * (1 + ((t - 1) / (t + 1)) ^ 2 / 3)

/-- Halve `t` until it drops below `2`, counting the halvings (fuel `fuel`). -/
def rtHalve : ℕ → ℚ → ℕ × ℚ
  | 0, t => (0, t)
  | fuel + 1, t => if 2 ≤ t then let r := rtHalve fuel (t / 2); (r.1 + 1, r.2) else (0, t)

/-- The floor in thousandths of `j term(2) + term(t')` for `t = 2^j t'`. -/
def rtLogMilli (t : ℚ) : ℕ × ℤ :=
  let h := rtHalve 20 t
  (h.1, ((h.1 : ℚ) * rtTerm 2 + rtTerm h.2) * 1000 |>.floor)

/-- The saving at one endpoint `W`: bounds `log W * log(W/(k-1)) - 1.65 + (k-1)/W` weighted by the incremental gains over `W + 1`. -/
def rtSaving (W : ℚ) : List ℕ × List ℤ × ℚ :=
  let ks : List ℚ := [7, 8, 9, 12, 15, 20, 24, 30, 40]
  let gains : List ℚ := [28, 15, 10, 28, 19, 21, 12, 12, 12].map fun x => x / 100
  let ratios : List ℚ := W :: ks.map fun k => W / (k - 1)
  let lm := ratios.map rtLogMilli
  let logs := lm.map Prod.snd
  let b := (List.range 9).map fun j => (logs.getD 0 0 : ℚ) * (logs.getD (j + 1) 0 : ℚ) / 10 ^ 6 - 165 / 100 + (ks.getD j 0 - 1) / W
  (lm.map Prod.fst, logs, (((List.range 9).map fun j => b.getD j 0 * gains.getD j 0).sum) / (W + 1))

/-- The incremental gains `2 - 1.72, 1.72 - 1.57, ...` come from the stencil bounds `up/100` of `r27_excess` for `k = 7, 8, 9, 12, 15, 20, 24, 30, 40`;
the cost `sum_{j<=10} 1/j^2 + 1/10 = 2095337/1270080 < 1.65`; the two endpoint savings at `W = 111/2` and `W = 62` have the stored powers, log floors and
fractions; the least exceeds `0.124` and does not exceed `0.125` (red control). With `f = 0.49`, `g = 0.031`: `split = split_center - 0.024 R0 < f`, `transfer < 2 g`,
and the total path upper bound equals the stored fraction, with ceiling `159847559` in `10^-11` units, below the target `167384920`. -/
theorem ratio_gates :
    let ups : List ℚ := [172, 157, 147, 119, 100, 79, 67, 55, 43].map fun x => x / 100
    let gains : List ℚ := (2 :: ups).zipWith (· - ·) ups
    let s0 := rtSaving (111 / 2)
    let s1 := rtSaving 62
    let G := min ((s0.2.2 : ℚ)) s1.2.2
    let lg : ℚ := 409 / 100
    let K2 : ℚ := 201 / 2825
    let K3 : ℚ := 18363 / 141250
    let near := (6 * (lg ^ 2 - 147 / 100) + 4 * lg) / 121
    let far := 6 * K3 + 2 * K2
    let base := (near - 1 / 10) * exR.getD 0 0 + (far - near) * exR.getD 2 0 + 12000 * exR.getD 6 0 + 1 / 10 ^ 70
    let tr := (16 * K2 + 8 * (2 / 113)) * exR.getD 1 0 + 14 * (2 / 113) * exR.getD 2 0 + 24000 * exR.getD 6 0 + 1 / 10 ^ 70
    let c := pcCost base tr [5, 6, 9, 9, 7]
    let U : ℚ := 316530149 / 10 ^ 11
    let D : ℚ := 10567500 / 27511589
    let H : ℚ := 584480 / 6176071
    let Lt : ℚ := 11015 / 10 ^ 6
    let E1 := H + (D - H) * Lt
    let price : ℚ := (1737303388869746399551295576692861475839 / 9229275000000000000000000000000000000000000000 : ℚ)
    let total := U * (49 / 100 + 31 / 1000 * D + 31 / 1000 * E1) + 1 / 10 ^ 12 + price
    gains = [28 / 100, 15 / 100, 10 / 100, 28 / 100, 19 / 100, 21 / 100, 12 / 100, 12 / 100, 12 / 100] ∧
    ((List.range 10).map fun j => (1 : ℚ) / (((j + 1 : ℕ) : ℚ) ^ 2)).sum + 1 / 10 = 2095337 / 1270080 ∧ (2095337 / 1270080 : ℚ) < 165 / 100 ∧
    s0.1 = [5, 3, 2, 2, 2, 1, 1, 1, 0, 0] ∧ s0.2.1 = [4006, 2219, 2065, 1932, 1614, 1373, 1070, 879, 647, 352] ∧ s0.2.2 = (810228127 / 6532812500 : ℚ) ∧
    s1.1 = [5, 3, 3, 2, 2, 2, 1, 1, 1, 0] ∧ s1.2.1 = [4116, 2329, 2175, 2042, 1725, 1484, 1180, 989, 758, 463] ∧ s1.2.2 = (66058679 / 525000000 : ℚ) ∧
    (4000 : ℤ) < s0.2.1.getD 0 0 ∧ (124 / 1000 : ℚ) < G ∧ ¬ ((125 / 1000 : ℚ) < G) ∧
    c.1 - 24 / 1000 * exR.getD 0 0 < 49 / 100 ∧ c.2.1 < 2 * (31 / 1000) ∧
    (486821 : ℚ) < (c.1 - 24 / 1000 * exR.getD 0 0) * 10 ^ 6 ∧ (c.1 - 24 / 1000 * exR.getD 0 0) * 10 ^ 6 ≤ 486822 ∧
    E1 = 296044668247 / 3026274790000 ∧ total = (405872166558255146946884484353323491984157215998171 / 253912020567975000000000000000000000000000000000000000 : ℚ) ∧
    (159847558 : ℚ) < total * 10 ^ 11 ∧ total * 10 ^ 11 ≤ 159847559 ∧ total < 4184623 / 2500000000 := by
  decide +kernel

/-- Room 022 (`r27_rough_3mode_k3kill`), unbalanced `k = 3`: for `y` in `[0, 1/2]`, `sin(5 pi y / 4) - sin(3 pi y / 4) = 2 cos(pi y) sin(pi y / 4) >= 0`. -/
theorem k3kill_sin (y : ℝ) (h0 : 0 ≤ y) (h1 : y ≤ 1 / 2) :
    0 ≤ Real.sin (5 * Real.pi / 4 * y) - Real.sin (3 * Real.pi / 4 * y) := by
  have e : Real.sin (5 * Real.pi / 4 * y) - Real.sin (3 * Real.pi / 4 * y) =
      2 * Real.sin (Real.pi / 4 * y) * Real.cos (Real.pi * y) := by
    rw [Real.sin_sub_sin]
    congr 3 <;> ring_nf
  rw [e]
  have hp := Real.pi_pos
  have hs : 0 ≤ Real.sin (Real.pi / 4 * y) :=
    Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
  have hc : 0 ≤ Real.cos (Real.pi * y) :=
    Real.cos_nonneg_of_mem_Icc ⟨by nlinarith, by nlinarith⟩
  positivity

/-- Room 022, unbalanced `k = 3`: for `x` in `[1/2, 1]`, `cos(3 pi x / 4) + cos(5 pi x / 4) = 2 cos(pi x) cos(pi x / 4) <= 0`. -/
theorem k3kill_cos (x : ℝ) (h0 : 1 / 2 ≤ x) (h1 : x ≤ 1) :
    Real.cos (3 * Real.pi / 4 * x) + Real.cos (5 * Real.pi / 4 * x) ≤ 0 := by
  have e : Real.cos (3 * Real.pi / 4 * x) + Real.cos (5 * Real.pi / 4 * x) =
      2 * Real.cos (Real.pi * x) * Real.cos (Real.pi / 4 * x) := by
    rw [add_comm, Real.cos_add_cos]
    congr 3 <;> ring_nf
  rw [e]
  have hp := Real.pi_pos
  have hc : Real.cos (Real.pi * x) ≤ 0 :=
    Real.cos_nonpos_of_pi_div_two_le_of_le (by nlinarith) (by nlinarith)
  have hd : 0 ≤ Real.cos (Real.pi / 4 * x) :=
    Real.cos_nonneg_of_mem_Icc ⟨by nlinarith, by nlinarith⟩
  have := mul_nonneg (neg_nonneg.mpr hc) hd
  nlinarith

/-- Room 025, `Xi_32 = 32 - 18 nA - 7 nB + 4 pAA - 7 pAB` and `Xi_25 = 25 - 14 nA - 6 nB + 3 pAA - 6 pAB` without the Pouly terms. -/
def xi32 (a b pAA pAB : ℤ) : ℤ := 32 - 18 * a - 7 * b + 4 * pAA - 7 * pAB
def xi25 (a b pAA pAB : ℤ) : ℤ := 25 - 14 * a - 6 * b + 3 * pAA - 6 * pAB

/-- The `(big, a, b)` cases for `k = 5..8`, with `a = k - big - b`, `pAA = a (a - 1) / 2` and `pAB = 0`. -/
def bigCases (k : ℤ) : List ℤ × List ℤ :=
  let cs : List (ℤ × ℤ) := [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1)]
  (cs.map fun c => xi32 (k - c.1 - c.2) c.2 ((k - c.1 - c.2) * (k - c.1 - c.2 - 1) / 2) 0,
   cs.map fun c => xi25 (k - c.1 - c.2) c.2 ((k - c.1 - c.2) * (k - c.1 - c.2 - 1) / 2) 0)

/-- The integer case tables of room 025: for `k = 3` (maxima `0` and `0`), `k = 4` (`-10` and `-8`), and `k = 5, 6, 7, 8` (`Xi_32` maxima `-16, -16, -10, 0`;
`Xi_25` maxima `-13, -14, -10, -3`), with the stored value lists. -/
theorem xi32_xi25_cases :
    let k3 : List (ℤ × ℤ × ℤ × ℤ) := [(2, 0, 1, 0), (1, 1, 0, 1), (3, 0, 0, 0), (2, 1, 1, 0), (1, 2, 0, 0)]
    let k4 : List (ℤ × ℤ × ℤ × ℤ) := [(3, 0, 3, 0), (2, 1, 1, 2), (4, 0, 3, 0), (3, 1, 3, 0), (2, 2, 1, 0)]
    (k3.map fun c => xi32 c.1 c.2.1 c.2.2.1 c.2.2.2) = [0, 0, -22, -7, 0] ∧ (k3.map fun c => xi25 c.1 c.2.1 c.2.2.1 c.2.2.2) = [0, -1, -17, -6, -1] ∧
    (k4.map fun c => xi32 c.1 c.2.1 c.2.2.1 c.2.2.2) = [-10, -21, -28, -17, -14] ∧ (k4.map fun c => xi25 c.1 c.2.1 c.2.2.1 c.2.2.2) = [-8, -18, -22, -14, -12] ∧
    bigCases 5 = ([-18, -23, -24, -16, -17], [-15, -19, -20, -13, -14]) ∧ bigCases 6 = ([-16, -25, -30, -18, -23], [-14, -21, -25, -15, -19]) ∧
    bigCases 7 = ([-10, -23, -32, -16, -25], [-10, -20, -27, -14, -21]) ∧ bigCases 8 = ([0, -17, -30, -10, -23], [-3, -16, -26, -10, -20]) ∧
    (k3.map fun c => xi32 c.1 c.2.1 c.2.2.1 c.2.2.2).max? = some 0 ∧ (k4.map fun c => xi32 c.1 c.2.1 c.2.2.1 c.2.2.2).max? = some (-10) ∧
    (bigCases 5).1.max? = some (-16) ∧ (bigCases 6).1.max? = some (-16) ∧ (bigCases 7).1.max? = some (-10) ∧ (bigCases 8).1.max? = some 0 ∧
    (bigCases 5).2.max? = some (-13) ∧ (bigCases 6).2.max? = some (-14) ∧ (bigCases 7).2.max? = some (-10) ∧ (bigCases 8).2.max? = some (-3) := by
  decide +kernel

/-- Room 025, assembled unbalanced `k = 3`: for `x1` in `[1/2, 1]` and `x2, x3` in `[0, 1/2]`,
`4 (cos(3 pi x1/4) sin(3 pi x2/4) sin(3 pi x3/4) + cos(5 pi x1/4) sin(5 pi x2/4) sin(5 pi x3/4) - 2 cos(pi x1/4) sin(pi x2/4) sin(pi x3/4)) <= 0`. -/
theorem k3_assembled (x1 x2 x3 : ℝ) (h1 : 1 / 2 ≤ x1) (h1' : x1 ≤ 1) (h2 : 0 ≤ x2) (h2' : x2 ≤ 1 / 2) (h3 : 0 ≤ x3) (h3' : x3 ≤ 1 / 2) :
    4 * (Real.cos (3 * Real.pi / 4 * x1) * Real.sin (3 * Real.pi / 4 * x2) * Real.sin (3 * Real.pi / 4 * x3) +
      Real.cos (5 * Real.pi / 4 * x1) * Real.sin (5 * Real.pi / 4 * x2) * Real.sin (5 * Real.pi / 4 * x3) -
      2 * Real.cos (Real.pi / 4 * x1) * Real.sin (Real.pi / 4 * x2) * Real.sin (Real.pi / 4 * x3)) ≤ 0 := by
  have hp := Real.pi_pos
  have d2 := k3kill_sin x2 h2 h2'
  have d3 := k3kill_sin x3 h3 h3'
  have c1 := k3kill_cos x1 h1 h1'
  have s32 : 0 ≤ Real.sin (3 * Real.pi / 4 * x2) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
  have s33 : 0 ≤ Real.sin (3 * Real.pi / 4 * x3) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
  have s12 : 0 ≤ Real.sin (Real.pi / 4 * x2) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
  have s13 : 0 ≤ Real.sin (Real.pi / 4 * x3) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
  have c5 : Real.cos (5 * Real.pi / 4 * x1) ≤ 0 :=
    Real.cos_nonpos_of_pi_div_two_le_of_le (by nlinarith) (by nlinarith)
  have c14 : 0 ≤ Real.cos (Real.pi / 4 * x1) := Real.cos_nonneg_of_mem_Icc ⟨by nlinarith, by nlinarith⟩
  have prod : Real.sin (3 * Real.pi / 4 * x2) * Real.sin (3 * Real.pi / 4 * x3) ≤
      Real.sin (5 * Real.pi / 4 * x2) * Real.sin (5 * Real.pi / 4 * x3) := by
    nlinarith [mul_nonneg s32 d3, mul_nonneg d2 (add_nonneg s33 d3)]
  have m1 : Real.cos (5 * Real.pi / 4 * x1) * (Real.sin (5 * Real.pi / 4 * x2) * Real.sin (5 * Real.pi / 4 * x3)) ≤
      Real.cos (5 * Real.pi / 4 * x1) * (Real.sin (3 * Real.pi / 4 * x2) * Real.sin (3 * Real.pi / 4 * x3)) :=
    mul_le_mul_of_nonpos_left prod c5
  have m2 : (Real.cos (3 * Real.pi / 4 * x1) + Real.cos (5 * Real.pi / 4 * x1)) *
      (Real.sin (3 * Real.pi / 4 * x2) * Real.sin (3 * Real.pi / 4 * x3)) ≤ 0 :=
    mul_nonpos_of_nonpos_of_nonneg c1 (mul_nonneg s32 s33)
  have m3 : 0 ≤ Real.cos (Real.pi / 4 * x1) * (Real.sin (Real.pi / 4 * x2) * Real.sin (Real.pi / 4 * x3)) :=
    mul_nonneg c14 (mul_nonneg s12 s13)
  nlinarith

/-- Room 025, `k = 8`: for `x` in `[0, 1/2]`, `sin(3 pi x / 4) = sin(pi x / 4) (3 - 4 sin^2(pi x / 4)) >= 2 sin(pi x / 4)`. -/
theorem k8_triple (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1 / 2) :
    2 * Real.sin (Real.pi / 4 * x) ≤ Real.sin (3 * Real.pi / 4 * x) := by
  have hp := Real.pi_pos
  have h2 := Real.pi_lt_d2
  have e : Real.sin (3 * Real.pi / 4 * x) = 3 * Real.sin (Real.pi / 4 * x) - 4 * Real.sin (Real.pi / 4 * x) ^ 3 := by
    rw [← Real.sin_three_mul]; ring_nf
  have s0 : 0 ≤ Real.sin (Real.pi / 4 * x) := Real.sin_nonneg_of_nonneg_of_le_pi (by positivity) (by nlinarith)
  have sle : Real.sin (Real.pi / 4 * x) ≤ Real.pi / 4 * x := Real.sin_le (by positivity)
  have hx : Real.pi * x ≤ Real.pi / 2 := by nlinarith [mul_le_mul_of_nonneg_left h1 hp.le]
  have b : Real.sin (Real.pi / 4 * x) ≤ 1 / 2 := by nlinarith
  have sq : Real.sin (Real.pi / 4 * x) ^ 2 ≤ 1 / 4 := by nlinarith
  rw [e]
  nlinarith [mul_nonneg s0 (by linarith : (0 : ℝ) ≤ 1 / 4 - Real.sin (Real.pi / 4 * x) ^ 2)]

end Conf2Round27.Island2
