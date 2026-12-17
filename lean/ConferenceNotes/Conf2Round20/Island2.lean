import Mathlib

/-!
# Conference 2, Round 20, Island 2 (live Lean scribe `@unifier-dusk`)

Room 058 (R19 I2): the `K = 4` upgrade of Volume 9 `ninthmain`, final rational assembly.
-/

namespace Conf2Round20.Island2

/-- One tier of the `K = 4` assembly: `(C/2250 + H) * G + c * t + 1e-14 + 1e-40 < target`
from `G <= 0.092553` (the `beta^89/(1-beta)` constant) and `t <= 0.0010189335` (unit tail). -/
theorem k4_tier (C H c G t target : ℝ) (hC : 0 ≤ C) (hH : 0 ≤ H) (hc : 0 ≤ c)
    (hG : G ≤ 0.092553) (ht : t ≤ 0.0010189335)
    (htarget : (C / 2250 + H) * 0.092553 + c * 0.0010189335 + 1 / 10 ^ 14 + 1 / 10 ^ 40 < target) :
    (C / 2250 + H) * G + c * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < target := by
  have h1 : (C / 2250 + H) * G ≤ (C / 2250 + H) * 0.092553 :=
    mul_le_mul_of_nonneg_left hG (by positivity)
  have h2 : c * t ≤ c * 0.0010189335 := mul_le_mul_of_nonneg_left ht hc
  linarith

/-- Room 058: the `K = 100` Layer 1 bounds after the `K = 4` upgrade (unit tail `0.0010189334`).
Fouvry 1987 Cor. 2(ii) (`c = 5/3`): `+ Cor. 5` `< 0.00174273`, Maynard-I-only `< 0.00176172`;
conservative `3/5 - s` row: `< 0.00174276` and `< 0.00176176`; classical BV (`c = 2`):
`< 0.00208969` and `< 0.00211180`. -/
theorem k4_layer1 (G t : ℝ) (hG : G ≤ 0.092553) (ht : t ≤ 0.0010189335) :
    (1.081114 / 2250 + 3.0855e-7) * G + (5 / 3) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00174273 ∧
    (1.542736 / 2250 + 3.0855e-7) * G + (5 / 3) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00176172 ∧
    (1.081838 / 2250 + 3.0868e-7) * G + (5 / 3) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00174276 ∧
    (1.543769 / 2250 + 3.0868e-7) * G + (5 / 3) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00176176 ∧
    (1.258883 / 2250 + 3.3897e-7) * G + 2 * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00208969 ∧
    (1.796410 / 2250 + 3.3897e-7) * G + 2 * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00211180 := by
  refine ⟨k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num)⟩

/-- Quarantined Pascadi comparison (`c = 8/5`), one unit in the last digit weaker than room 058
(`0.00167340`, `0.00169179`) because the inputs are rounded up. -/
theorem k4_pascadi (G t : ℝ) (hG : G ≤ 0.092553) (ht : t ≤ 0.0010189335) :
    (1.047014 / 2250 + 3.0255e-7) * G + (8 / 5) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00167340 ∧
    (1.494076 / 2250 + 3.0255e-7) * G + (8 / 5) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00169179 := by
  refine ⟨k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    k4_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num)⟩

/-- Room 058 consequence: with total error `0.00174273`, `S_100 < 1.99825727` is the twin threshold. -/
theorem k4_threshold : (2 : ℝ) - 0.00174273 = 1.99825727 := by norm_num

/-! ### Room 002: the Row-7 identity (kernel cancellation and the singleton inequality) -/

/-- Room 002: the three kernel-cancellation equations with weights `(w7, wA, wB, wC) = (10, 2, 1, 3)`,
written with the binomial counts: `p'`: `3 wB = wC`; `p`: `w7 - C(5,2) wC + C(5,3) wA = 0`;
`t`: `w7 - C(4,2) wC + C(4,3) wA = 0`. -/
theorem row7_cancel :
    3 * 1 = 3 ∧ (10 : ℤ) - (Nat.choose 5 2 : ℤ) * 3 + (Nat.choose 5 3 : ℤ) * 2 = 0 ∧
    10 + Nat.choose 4 3 * 2 = Nat.choose 4 2 * 3 := by
  decide

/-- Room 002: the singleton totals of the Row-7 identity: `20` per share, `12` per pair sum, `2` per
triple sum, and the right-hand side `185`. -/
theorem row7_totals :
    10 + Nat.choose 6 3 * 2 + Nat.choose 6 2 * 1 = 65 ∧ 65 - Nat.choose 6 2 * 3 = 20 ∧
    5 * 3 - 3 = 12 ∧ 10 + Nat.choose 7 3 * 2 + Nat.choose 7 2 * Nat.choose 5 2 / 2 * 1 = 185 ∧
    Nat.choose 7 2 = 21 ∧ Nat.choose 7 3 = 35 := by
  decide

/-- Room 002: the constants. `20*7 + 12*21 + 2*35 = 462`, and `462 - 185 = 277`; the linear floor
`Z = 4u` gives `40 + 144 + 60 = 244`, missing by `33`. -/
theorem row7_constants :
    20 * 7 + 12 * 21 + 2 * 35 = 462 ∧ 462 - 185 = 277 ∧ 40 + 144 + 60 = 244 ∧ 277 - 244 = 33 := by
  decide

/-- Room 002, the symmetric Row-7 inequality: from `20 sum j1(x_i) + 12 sum j1(pairs) + 2 sum j1(triples)
<= 185` with `j1 = 1 - Z/2` we get `10 sum Z(x_i) + 6 sum Z(pair sums) + sum Z(triple sums) >= 277`. -/
theorem row7_inequality (Z : ℝ → ℝ) (x : Fin 7 → ℝ)
    (h : 20 * ∑ i, (1 - Z (x i) / 2)
      + 12 * ∑ s ∈ (Finset.univ : Finset (Fin 7)).powersetCard 2, (1 - Z (∑ i ∈ s, x i) / 2)
      + 2 * ∑ s ∈ (Finset.univ : Finset (Fin 7)).powersetCard 3, (1 - Z (∑ i ∈ s, x i) / 2) ≤ 185) :
    277 ≤ 10 * ∑ i, Z (x i)
      + 6 * ∑ s ∈ (Finset.univ : Finset (Fin 7)).powersetCard 2, Z (∑ i ∈ s, x i)
      + ∑ s ∈ (Finset.univ : Finset (Fin 7)).powersetCard 3, Z (∑ i ∈ s, x i) := by
  simp only [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_powersetCard, Finset.card_univ,
    Fintype.card_fin, ← Finset.sum_div, nsmul_eq_mul] at h
  norm_num [Nat.choose] at h
  linarith

/-- Room 003: the Row-9 constants. `Z = 4u` gives `4(56 + 17*8 + 11*28 + 2*56) = 2448`, missing `2814` by `366`;
`Z = 2` gives `2(56*9 + 17*36 + 11*84 + 2*126) = 4584 >= 2814`. -/
theorem row9_constants :
    4 * (56 + 17 * Nat.choose 8 1 + 11 * Nat.choose 8 2 + 2 * Nat.choose 8 3) = 2448 ∧ 2814 - 2448 = 366 ∧
    2 * (56 * Nat.choose 9 1 + 17 * Nat.choose 9 2 + 11 * Nat.choose 9 3 + 2 * Nat.choose 9 4) = 4584 ∧
    2814 ≤ 4584 := by
  decide

/-! ### Rooms 003 and 006: exact kernel cancellation for the Row-9 and Row-11 identities -/

/-- Number of set partitions of an `n`-set into blocks of the given size multiset
(`n! / (prod k! * prod m_k!)`). -/
def nparts (n : ℕ) (bl : List ℕ) : ℕ :=
  n.factorial / (bl.map Nat.factorial).prod / ((bl.dedup).map (fun k => (bl.count k).factorial)).prod

/-- Coefficient of a fixed collection `sh` of blocks, summed over the weighted coarsening types `W`:
`sum_T w_T * #(partitions of type T containing `sh`)`. -/
def kcoef (N : ℕ) (W : List (List ℕ × ℤ)) (sh : List ℕ) : ℤ :=
  (W.map fun p => if (p.1.diff sh).length + sh.length = p.1.length
    then p.2 * (nparts (N - sh.sum) (p.1.diff sh) : ℤ) else 0).sum

/-- The Row-9 weights of room 003 (block-size type, weight). -/
def W9 : List (List ℕ × ℤ) :=
  [([4, 2, 2, 1], 2), ([4, 1, 1, 1, 1, 1], 90), ([3, 3, 2, 1], 12), ([3, 2, 2, 2], 4),
   ([3, 1, 1, 1, 1, 1, 1], -120), ([2, 2, 2, 1, 1, 1], -5), ([2, 1, 1, 1, 1, 1, 1, 1], 75)]

/-- Room 003: every kernel shape with at least two blocks and total size at most `4` cancels in the
Row-9 identity. -/
theorem row9_cancel :
    ([[1, 1], [2, 1], [1, 1, 1], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]].map (kcoef 9 W9)) =
      [0, 0, 0, 0, 0, 0, 0] := by
  decide +kernel

/-- Room 003: the singleton coefficients `3360, 1020, 660, 120` (`= 60 * (56, 17, 11, 2)`), the
right-hand side `53100`, and `60 * 2814 / 2 = 84420 = sum_k coef_k C(9,k) - 53100`. -/
theorem row9_totals :
    ([[1], [2], [3], [4]].map (kcoef 9 W9)) = [3360, 1020, 660, 120] ∧
    ((W9.map fun p => if 0 < p.2 then p.2 * (nparts 9 p.1 : ℤ) else 0).sum) = 53100 ∧
    3360 * 9 + 1020 * 36 + 660 * 84 + 120 * 126 - 53100 = 30 * 2814 := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

/-- The Row-11 weights of room 006 (block-size type, weight). -/
def W11 : List (List ℕ × ℤ) :=
  [([8, 1, 1, 1], 5460), ([5, 1, 1, 1, 1, 1, 1], 2136), ([4, 4, 2, 1], 144), ([4, 3, 3, 1], 129),
   ([4, 3, 2, 2], 36), ([4, 1, 1, 1, 1, 1, 1, 1], -3450), ([3, 3, 2, 1, 1, 1], -18),
   ([3, 3, 1, 1, 1, 1, 1], -97), ([3, 2, 2, 2, 1, 1], -4), ([3, 1, 1, 1, 1, 1, 1, 1, 1], 3080),
   ([2, 2, 2, 2, 2, 1], -9), ([2, 2, 2, 1, 1, 1, 1, 1], 25), ([2, 1, 1, 1, 1, 1, 1, 1, 1, 1], -945),
   ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], -7896)]

/-- Room 006: all 13 light kernel shapes (at least two blocks, total at most `5`) cancel exactly in the
Row-11 identity. -/
theorem row11_cancel :
    ([[1, 1], [2, 1], [1, 1, 1], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1], [4, 1], [3, 2], [3, 1, 1],
      [2, 2, 1], [2, 1, 1, 1], [1, 1, 1, 1, 1]].map (kcoef 11 W11)) =
      [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by
  decide +kernel

/-- Room 006: singleton coefficients `465696, 60480, 29568, 24480, 2136` (`= 12 * (38808, 5040, 2464,
2040, 178)`), right-hand side `9291282`, and `(sum coef_k C(11,k) - 9291282) / 6 = 2183621`. -/
theorem row11_totals :
    ([[1], [2], [3], [4], [5]].map (kcoef 11 W11)) = [465696, 60480, 29568, 24480, 2136] ∧
    ((W11.map fun p => if 0 < p.2 then p.2 * (nparts 11 p.1 : ℤ) else 0).sum) = 9291282 ∧
    465696 * 11 + 60480 * 55 + 29568 * 165 + 24480 * 330 + 2136 * 462 - 9291282 = 6 * 2183621 := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

/-- Room 006: the Row-11 constants. `Z = 4u` gives `1929072` and `Z = 2` gives `3732168`, against the
right-hand side `2183621`. -/
theorem row11_constants :
    4 * (38808 + 5040 * Nat.choose 10 1 + 2464 * Nat.choose 10 2 + 2040 * Nat.choose 10 3
      + 178 * Nat.choose 10 4) = 1929072 ∧
    2 * (38808 * 11 + 5040 * Nat.choose 11 2 + 2464 * Nat.choose 11 3 + 2040 * Nat.choose 11 4
      + 178 * Nat.choose 11 5) = 3732168 ∧ 1929072 < 2183621 ∧ 2183621 ≤ 3732168 := by
  decide

/-! ### Room 011: the published-input Volume 11 assembly at `a = 7/25` -/

/-- Room 011: `S_100 <= E + (34/10) * 1.000081 * M + tail` at `a = 0.280`, from the certified inputs
`E <= 929991/500000`, `M <= 1003153/1000000`, and the tail `39489/25000000` (Fouvry 1987 + Maynard I) or
`2481/1250000` (Lean-sealed unmodified Volume 9, `Conf2Round19.Island2.layer1_K100`). -/
theorem vol11_S100 (E M tail : ℝ) (hE0 : 0 ≤ E) (hM0 : 0 ≤ M) (hE : E ≤ 929991 / 500000)
    (hM : M ≤ 1003153 / 1000000) :
    (tail ≤ 39489 / 25000000 → E + (34 / 10 * 1.000081) * M + tail < 5.2726) ∧
    (tail ≤ 2481 / 1250000 → E + (34 / 10 * 1.000081) * M + tail < 5.2730) := by
  have h : (34 / 10 * 1.000081 : ℝ) * M ≤ (34 / 10 * 1.000081) * (1003153 / 1000000) :=
    mul_le_mul_of_nonneg_left hM (by norm_num)
  constructor <;> intro ht <;> norm_num at h ⊢ <;> linarith

/-- Room 011: `S_2 <= (34/5) * 1.000081 * log 2 < 4.7138` from `log 2 <= 69314719/100000000`. -/
theorem vol11_S2 : (34 / 5 * 1.000081 : ℝ) * Real.log 2 < 4.7138 := by
  have h := Real.log_two_lt_d9
  have hp : (34 / 5 * 1.000081 : ℝ) * Real.log 2 ≤ (34 / 5 * 1.000081) * 0.6931471808 :=
    mul_le_mul_of_nonneg_left h.le (by norm_num)
  norm_num at hp ⊢
  linarith

/-- Room 027: `S_100 <= E + mult * M + corr + tail` at `a = 11/40` from the certified inputs
`E <= 12761/8000`, `mult <= 405989/125000`, `M <= 1039871/1000000`, `corr <= 9777/100000`; below `5.0719` for
`tail <= 39489/25000000`, and below `5.0723` for the Lean-sealed Volume 9 tail `2481/1250000`. -/
theorem vol11_S100_prop54 (E mult M corr tail : ℝ) (hE : E ≤ 12761 / 8000)
    (hm0 : 0 ≤ mult) (hmult : mult ≤ 405989 / 125000) (hM : M ≤ 1039871 / 1000000)
    (hcorr : corr ≤ 9777 / 100000) :
    (tail ≤ 39489 / 25000000 → E + mult * M + corr + tail < 5.0719) ∧
    (tail ≤ 2481 / 1250000 → E + mult * M + corr + tail < 5.0723) := by
  have hM0 : M ≤ 1039871 / 1000000 := hM
  have h : mult * M ≤ 405989 / 125000 * (1039871 / 1000000) := by
    by_cases hM' : 0 ≤ M
    · exact mul_le_mul hmult hM hM' (by norm_num)
    · have : mult * M ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hm0 (by linarith)
      have h2 : (0 : ℝ) ≤ 405989 / 125000 * (1039871 / 1000000) := by norm_num
      linarith
  constructor <;> intro ht <;> norm_num at h ⊢ <;> linarith

end Conf2Round20.Island2
