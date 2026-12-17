import Mathlib

namespace Conf2Round20Island1Ferrite

/-- The six permutations of `{0,1,2}` as lists. -/
def perm3 : List (List Nat) := [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]]

/-- Sign of a list permutation of length 3, by inversion count. -/
def sgn3 (p : List Nat) : ℤ :=
  if ((if p.getD 0 0 > p.getD 1 0 then 1 else 0) + (if p.getD 0 0 > p.getD 2 0 then 1 else 0)
      + (if p.getD 1 0 > p.getD 2 0 then 1 else 0)) % 2 = 0 then 1 else -1

/-- Row permutation `R` of the 3 x 3 grid, cells indexed `3 i + j`: row `i` permutes its columns
by the `ri`-th permutation. -/
def rowMap (r0 r1 r2 x : Nat) : Nat :=
  let r := if x / 3 = 0 then r0 else if x / 3 = 1 then r1 else r2
  3 * (x / 3) + (perm3.getD r []).getD (x % 3) 0

/-- Column permutation `C`: column `j` permutes its rows by the `cj`-th permutation. -/
def colMap (c0 c1 c2 x : Nat) : Nat :=
  let c := if x % 3 = 0 then c0 else if x % 3 = 1 then c1 else c2
  3 * ((perm3.getD c []).getD (x / 3) 0) + x % 3

/-- `k` fold iterations of a map. -/
def iter (f : Nat → Nat) : Nat → Nat → Nat
  | 0, x => x
  | k + 1, x => iter f k (f x)

/-- Number of cycles of a map on `{0..8}`: count the points that are minimal on their orbit. -/
def cyc (f : Nat → Nat) : Nat :=
  ((List.range 9).filter fun x => (List.range 9).all fun k => decide (x ≤ iter f (k + 1) x)).length

/-- Add `s` to coordinate `k` of a vector. -/
def addAt (v : List ℤ) (k : Nat) (s : ℤ) : List ℤ :=
  v.mapIdx fun i x => if i = k then x + s else x

/-- Signed cycle histogram over all `C` for one fixed `R = (r0, r1, r2)`. -/
def histC (r0 r1 r2 : Nat) : List ℤ :=
  (List.range 216).foldl
    (fun v n =>
      let c0 := n / 36
      let c1 := (n / 6) % 6
      let c2 := n % 6
      let s := sgn3 (perm3.getD c0 []) * sgn3 (perm3.getD c1 []) * sgn3 (perm3.getD c2 [])
      addAt v (cyc fun x => rowMap r0 r1 r2 (colMap c0 c1 c2 x)) s)
    (List.replicate 10 0)

/-- Vector sum. -/
def vadd (u v : List ℤ) : List ℤ := List.zipWith (· + ·) u v

/-- Chunk: all `R` with first row index `a`. -/
def chunk (a : Nat) : List ℤ :=
  (List.range 36).foldl (fun v n => vadd v (histC a (n / 6) (n % 6))) (List.replicate 10 0)

/-- Slice of the `m = 3` square identity: for `R` the identity, the signed cycle histogram over
all 216 column permutations is the coefficient list of `(z^3 - 3 z^2 + 2 z)^3`, which is
`z^3 (z-1)^3 (z-2)^3`. -/
theorem slice_identity_R :
    histC 0 0 0 = [0, 0, 0, 8, -36, 66, -63, 33, -9, 1] := by decide +kernel

/-- The polynomial side for `m = 3`: `prod_{i,j in 1..3} (z + j - i) = z^9 - 6 z^7 + 9 z^5 - 4 z^3`. -/
theorem P3_product (z : ℝ) :
    ∏ i : Fin 3, ∏ j : Fin 3, (z + (j : ℝ) - (i : ℝ)) = z ^ 9 - 6 * z ^ 7 + 9 * z ^ 5 - 4 * z ^ 3 := by
  simp [Fin.prod_univ_succ]
  ring

/-- The polynomial side for `m = 4`: `z^4 (z^2-1)^3 (z^2-4)^2 (z^2-9)`. -/
theorem P4_product (z : ℝ) :
    ∏ i : Fin 4, ∏ j : Fin 4, (z + (j : ℝ) - (i : ℝ))
      = z ^ 4 * (z ^ 2 - 1) ^ 3 * (z ^ 2 - 4) ^ 2 * (z ^ 2 - 9) := by
  simp [Fin.prod_univ_succ]
  ring

/-- Slice polynomial: `(z^3 - 3 z^2 + 2 z)^3 = z^3 (z-1)^3 (z-2)^3`, with the expanded coefficients
`8, -36, 66, -63, 33, -9, 1` from `z^3`. -/
theorem slice_poly (z : ℤ) :
    (z ^ 3 - 3 * z ^ 2 + 2 * z) ^ 3
      = 8 * z ^ 3 - 36 * z ^ 4 + 66 * z ^ 5 - 63 * z ^ 6 + 33 * z ^ 7 - 9 * z ^ 8 + z ^ 9 := by
  ring

/-- Room 071 (Rime), exact Abel identity for the `pad_u[k]` half-width sum, in shifted indices
(`i = j - 1`, `k = n + 1`): with `d_hi = hi i - a hi (i+1)` and `d_lo = a^i (hi i - hi (i+1))`,
`sum_{i<n+1} (d_hi - d_lo) = (1-a) sum_{i<n} (1 + a^i) hi (i+1) + (a^n - a) hi (n+1)`. -/
theorem abel_pad_identity (a : ℝ) (hi : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ Finset.range (n + 1),
        ((hi i - a * hi (i + 1)) - a ^ i * (hi i - hi (i + 1)))
      = (1 - a) * ∑ i ∈ Finset.range n, (1 + a ^ i) * hi (i + 1) + (a ^ n - a) * hi (n + 1) := by
  induction n with
  | zero => simp; ring
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, Finset.sum_range_succ]
    ring

/-- Room 071 corollary at `k = 1`: the half-width sum is at most `q / 2`, for `0 <= a <= 1`,
`0 <= hi 1 <= 1`. -/
theorem abel_pad_bound_one (a : ℝ) (hi : ℕ → ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (h1 : 0 ≤ hi 1 ∧ hi 1 ≤ 1) :
    (∑ i ∈ Finset.range 1, ((hi i - a * hi (i + 1)) - a ^ i * (hi i - hi (i + 1)))) / 2
      ≤ (1 - a) / 2 := by
  have := abel_pad_identity a hi 0
  simp at this ⊢
  nlinarith [h1.1, h1.2]

/-- Room 071 corollary for `k = n + 2 >= 2`: the half-width sum is at most `(k - 1) q = (n + 1) q`,
for `0 <= a <= 1` and `0 <= hi j <= 1`. -/
theorem abel_pad_bound_succ (a : ℝ) (hi : ℕ → ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hh : ∀ j, 0 ≤ hi j ∧ hi j ≤ 1) (n : ℕ) :
    (∑ i ∈ Finset.range (n + 2), ((hi i - a * hi (i + 1)) - a ^ i * (hi i - hi (i + 1)))) / 2
      ≤ ((n + 1 : ℕ) : ℝ) * (1 - a) := by
  rw [abel_pad_identity a hi (n + 1)]
  have hq : 0 ≤ 1 - a := by linarith
  have hsum : ∑ i ∈ Finset.range (n + 1), (1 + a ^ i) * hi (i + 1) ≤ ∑ i ∈ Finset.range (n + 1), (2 : ℝ) := by
    apply Finset.sum_le_sum
    intro i _
    have hai : a ^ i ≤ 1 := pow_le_one₀ ha0 ha1
    have := hh (i + 1)
    nlinarith [this.1, this.2, pow_nonneg ha0 i]
  have hcard : ∑ i ∈ Finset.range (n + 1), (2 : ℝ) = 2 * ((n + 1 : ℕ) : ℝ) := by
    simp [mul_comm]
  have hlast : (a ^ (n + 1) - a) * hi (n + 1 + 1) ≤ 0 := by
    have h1 : a ^ (n + 1) ≤ a := pow_le_of_le_one ha0 ha1 (by omega)
    exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (hh _).1
  nlinarith [mul_le_mul_of_nonneg_left hsum hq]

/-- The `PSI2` pointwise value of room 109: `sqrt W * u / sqrt d` when `W d < c`, else
`min (sqrt c) (W u / sqrt c)`. -/
noncomputable def psiPhi (W c d u : ℝ) : ℝ :=
  if W * d < c then Real.sqrt W * u / Real.sqrt d else min (Real.sqrt c) (W * u / Real.sqrt c)

/-- Room 109 target (a), `psi_mono_W`: `psiPhi` is monotone in `W`, for `0 < d`, `0 <= u <= d`,
`0 < c` and `0 < W1 <= W2`. This justifies replacing `W_true` by `W_hi`. -/
theorem psi_mono_W (W1 W2 c d u : ℝ) (hc : 0 < c) (hd : 0 < d) (hu0 : 0 ≤ u) (hud : u ≤ d)
    (hW1 : 0 < W1) (hW : W1 ≤ W2) : psiPhi W1 c d u ≤ psiPhi W2 c d u := by
  unfold psiPhi
  have hr : 0 < Real.sqrt d := Real.sqrt_pos.mpr hd
  have ht : 0 < Real.sqrt c := Real.sqrt_pos.mpr hc
  have ha : 0 < Real.sqrt W1 := Real.sqrt_pos.mpr hW1
  have hb : 0 < Real.sqrt W2 := Real.sqrt_pos.mpr (lt_of_lt_of_le hW1 hW)
  have hr2 : Real.sqrt d * Real.sqrt d = d := Real.mul_self_sqrt hd.le
  have ht2 : Real.sqrt c * Real.sqrt c = c := Real.mul_self_sqrt hc.le
  have ha2 : Real.sqrt W1 * Real.sqrt W1 = W1 := Real.mul_self_sqrt hW1.le
  have hb2 : Real.sqrt W2 * Real.sqrt W2 = W2 := Real.mul_self_sqrt (by linarith)
  by_cases h1 : W1 * d < c
  · by_cases h2 : W2 * d < c
    · rw [if_pos h1, if_pos h2]
      have : Real.sqrt W1 ≤ Real.sqrt W2 := Real.sqrt_le_sqrt hW
      exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right this hu0) hr.le
    · rw [if_pos h1, if_neg h2]
      have hlt : Real.sqrt W1 * Real.sqrt d < Real.sqrt c := by
        nlinarith [mul_pos ha hr, mul_pos ht ht]
      have hge : Real.sqrt c ≤ Real.sqrt W2 * Real.sqrt d := by
        nlinarith [mul_pos hb hr, mul_pos ht ht]
      refine le_min ?_ ?_
      · rw [div_le_iff₀ hr]
        nlinarith [mul_pos ha hr]
      · rw [div_le_div_iff₀ hr ht]
        nlinarith [mul_pos ha hr, mul_pos hb hr, mul_nonneg hu0 ha.le, mul_nonneg hu0 hb.le,
          mul_nonneg hu0 hr.le, mul_nonneg hu0 ht.le]
  · have h2 : ¬ W2 * d < c := by
      intro h; apply h1; nlinarith
    rw [if_neg h1, if_neg h2]
    exact min_le_min le_rfl (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right hW hu0) ht.le)

end Conf2Round20Island1Ferrite
