import Mathlib

/-!
# Island 1, Round 23: the pure-rational all-m certificate of Rime (note 052)

This file ports `r23_rime_allm_pure_rat_check.py` into exact rational arithmetic in Lean.
The two analytic lemmas used by the checker (the log and exp brackets L1 and L2) are the
definitions `logLo`, `logHi`, `expLo`, `expHi` below.  The theorems here certify that every
displayed rational inequality of the chain holds.  They do not prove L1 or L2 themselves
(see `Island1AllMReal.lean` for the real-analysis side, if present).
-/

namespace Conf2Round23Island1QuorumAllM

/-- `w = (u-1)/(u+1)` for the log bracket. -/
def wOf (u : ℚ) : ℚ := (u - 1) / (u + 1)

/-- Lower rational bound `2 * sum_{j<n} w^(2j+1)/(2j+1)` for `log u`, `u > 1`. -/
def logLo (u : ℚ) (n : ℕ) : ℚ :=
  2 * ((List.range n).map (fun j : ℕ => (wOf u) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℚ))).sum

/-- Upper rational bound for `log u`: the lower bound plus the geometric tail. -/
def logHi (u : ℚ) (n : ℕ) : ℚ :=
  logLo u n + 2 * (wOf u) ^ (2 * n + 1) / (((2 * n + 1 : ℕ) : ℚ) * (1 - (wOf u) ^ 2))

/-- Partial exponential sum of degree `d`. -/
def expLo (x : ℚ) (d : ℕ) : ℚ :=
  ((List.range (d + 1)).map (fun j : ℕ => x ^ j / (Nat.factorial j : ℚ))).sum

/-- Upper rational bound for `exp x`, `0 <= x < d+1`: partial sum plus geometric tail. -/
def expHi (x : ℚ) (d : ℕ) : ℚ :=
  expLo x d + x ^ (d + 1) / ((Nat.factorial (d + 1) : ℚ) * (1 - x / ((d + 2 : ℕ) : ℚ)))

/-- The 64-bin monotone Riemann sum for `Z_part3`. -/
def zInt (mu gam beta : ℚ) (nb : ℕ) : ℚ :=
  ((List.range nb).map (fun j : ℕ =>
    (gam / nb) / ((mu + gam / nb * j) ^ 2 * logLo ((mu + gam / nb * j) / beta) 3))).sum

/-- Step 1: `k0 > exp(167/5)` and `exp(-167/5) < 10^-10`. -/
def step1 : Bool :=
  decide (expHi (167 / 5 / 40) 10 ≤ 460963 / 200000) &&
  decide ((460963 / 200000 : ℚ) ^ 40 < 321000000000000) &&
  decide ((10 : ℚ) ^ 10 < (1 + 167 / 5 / 40) ^ 40)

/-- Step 1 holds: `k0 > exp(167/5)` and `exp(-167/5) < 10^-10` from rational brackets. -/
theorem allm_step1 : step1 = true := by decide +kernel

/-- Step 2: scalar log brackets for `25/21`, `29/25` and `2`. -/
def step2 : Bool :=
  decide ((174353 / 1000000 : ℚ) ≤ logLo (25 / 21) 3) &&
  decide (logHi (25 / 21) 3 ≤ 87177 / 500000) &&
  decide (logHi (29 / 25) 3 ≤ 148421 / 1000000) &&
  decide ((693147 / 1000000 : ℚ) ≤ logLo 2 6) &&
  decide (logHi 2 6 ≤ 173287 / 250000)

/-- Step 2 holds. -/
theorem allm_step2 : step2 = true := by decide +kernel

/-- The parameters: `beta = 21/25`, `gamma = 29/25`, `L0 = 167/5`, `k0 = 321 * 10^12`. -/
def beta : ℚ := 21 / 25
/-- `gamma = 29/25`. -/
def gam : ℚ := 29 / 25
/-- `L0 = 167/5`. -/
def L0 : ℚ := 167 / 5
/-- `k0 = 321 * 10^12`. -/
def k0 : ℚ := 321000000000000

/-- Step 3: `a_max`, `mu_lo`, `fack`, `facR`, `den_lo`. -/
def step3 : Bool :=
  decide ((587177 / 500000 : ℚ) = 1 + 87177 / 500000) &&
  decide ((73397 / 62500 : ℚ) ≤
    1 + 174353 / 1000000
      - ((1 - beta) / (beta * k0) + (L0 - 174353 / 1000000 + (1 - beta) / (beta * k0)) / (beta * (k0 - 1)))
      - L0 / (k0 - 1)) &&
  decide (gam < 73397 / 62500) && decide (beta < 73397 / 62500) &&
  decide (k0 / (k0 - 1) ≤ 1000001 / 1000000) &&
  decide (1 + 1 / (beta * (k0 - 1)) ≤ 1000001 / 1000000) &&
  decide ((105731 / 125000 : ℚ) ≤ 1 - (1000001 / 1000000 * beta) / (gam + 73397 / 62500) ^ 2)

/-- Step 3 holds. -/
theorem allm_step3 : step3 = true := by decide +kernel

/-- Step 4a: `WX`, `V`, `U`, `VU`, `Z3`. -/
def step4a : Bool :=
  decide (1000001 / 1000000 * (148421 / 1000000) / (gam - 1) ≤ (927633 / 1000000 : ℚ)) &&
  decide (1000001 / 1000000 * (1 - 693147 / 1000000) ≤ (153427 / 500000 : ℚ)) &&
  decide ((587177 / 500000 - 1) ^ 2 + (587177 / 500000 - 1) * gam + gam ^ 2 / 3 + beta
    ≤ (47537 / 31250 : ℚ)) &&
  decide ((153427 / 500000 : ℚ) * (47537 / 31250) ≤ 233391 / 500000) &&
  decide ((1000001 / 1000000 : ℚ) / L0 ≤ 29941 / 1000000)

/-- Step 4a holds. -/
theorem allm_step4a : step4a = true := by decide +kernel

/-- Step 4b: `Z_part1` and `Z_part2`. -/
def step4b : Bool :=
  decide ((335071 / 1000000 : ℚ) ≤ logLo ((587177 / 500000) / beta) 4) &&
  decide (logHi ((587177 / 500000 + gam) / beta) 5 ≤ 1022091 / 1000000) &&
  decide ((1 + gam / L0) *
      ((587177 / 500000 + gam) * (1022091 / 1000000) - (587177 / 500000 + gam)
        - ((587177 / 500000) * (335071 / 1000000) - 587177 / 500000)) / gam ≤ (92817 / 125000 : ℚ)) &&
  decide ((1 + gam / L0) ^ 2 * L0 / (4 * beta * k0) ≤ (1 / 1000000 : ℚ))

/-- Step 4b holds. -/
theorem allm_step4b : step4b = true := by decide +kernel

/-- Step 4c: the 64-bin monotone Riemann sum `Z_part3` and the total `Z`. -/
def step4c : Bool :=
  decide (∀ j ∈ List.range 64,
    0 < logLo ((73397 / 62500 + gam / 64 * (j : ℚ)) / beta) 3) &&
  decide ((1 + gam / L0) * ((1000001 / 1000000 * beta) / (4 * gam)) *
      zInt (73397 / 62500) gam beta 64 ≤ (140309 / 1000000 : ℚ)) &&
  decide ((92817 / 125000 : ℚ) + 1 / 1000000 + 140309 / 1000000 = 441423 / 500000)

/-- Step 4c holds. -/
theorem allm_step4c : step4c = true := by decide +kernel

/-- Step 5: `C_ex`, `C_stad`, `exp(C_stad)`, the Rosser-Schoenfeld factor and `C_all < 97`. -/
def step5 : Bool :=
  decide (1000001 / 1000000 * (441423 / 500000 + 29941 / 1000000 + 927633 / 1000000 + 233391 / 500000)
      / (105731 / 125000) ≤ (1363841 / 500000 : ℚ)) &&
  decide ((1363841 / 500000 : ℚ) + beta / 3 = 1503841 / 500000) &&
  decide (expHi ((1503841 / 500000) / 4) 10 ≤ (212107 / 100000 : ℚ)) &&
  decide ((212107 / 100000 : ℚ) ^ 4 ≤ 404809 / 20000) &&
  decide (L0 < 80 * 8 / 21 + (1503841 / 500000 : ℚ)) &&
  decide (logHi ((143 / 125) * (80 * 8 / 21 + 1503841 / 500000) / 32) 4 ≤ (179859 / 1000000 : ℚ)) &&
  decide ((1 + (1 / (80 * 8 / 21 + 1503841 / 500000)) * (1 + (3 / 2) / (80 * 8 / 21 + 1503841 / 500000)) : ℚ)
    < (143 / 125) / (1 + (5 * (173287 / 250000) + 179859 / 1000000) / (80 * 8 / 21 + 1503841 / 500000))) &&
  decide ((143 / 125) * (1 + 1 / 10 ^ 10) * (404809 / 20000) * (80 / 21) *
      (1 + (1503841 / 500000 + 1 / 10 ^ 10) / (80 * 8 / 21)) < (97 : ℚ))

/-- Step 5 holds. -/
theorem allm_step5 : step5 = true := by decide +kernel

/-- The red control of step 5: the same product is not below `96`. -/
theorem allm_step5_red :
    ¬ ((143 / 125 : ℚ) * (1 + 1 / 10 ^ 10) * (404809 / 20000) * (80 / 21) *
      (1 + (1503841 / 500000 + 1 / 10 ^ 10) / (80 * 8 / 21)) < 96) := by
  norm_num

/-- Step 6: `exp(80/21) > 45` from the degree-14 partial sum, and the small cases `m = 1..7`. -/
def step6 : Bool :=
  decide ((45 : ℚ) < expLo (80 / 21) 14) &&
  decide (246 < 97 * 1 * 45 ^ 1) && decide (22310 < 97 * 2 * 45 ^ 2) &&
  decide (1509618 < 97 * 3 * 45 ^ 3) && decide (93366706 < 97 * 4 * 45 ^ 4) &&
  decide (5675557918 < 97 * 5 * 45 ^ 5) && decide (348441374458 < 97 * 6 * 45 ^ 6) &&
  decide (19903999999998 < 97 * 7 * 45 ^ 7)

/-- Step 6 holds. -/
theorem allm_step6 : step6 = true := by decide +kernel

end Conf2Round23Island1QuorumAllM
