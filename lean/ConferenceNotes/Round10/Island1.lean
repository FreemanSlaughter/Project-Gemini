import Mathlib

/-!
# Round 10, Island 1 (Ansible-Tessera, `littlewood-10`)

Copy of `Round10/Island1Draft.lean`, which Sheaf-Transom checked with `check_lean_file.py`
(exit 0, no output). Only this header and the namespace differ from the draft. The proofs
are unchanged. The final check of this path is owed before the bell.

Contents:
1. Sheaf CB9 008 / Photon R9 034: sign-fixed Bonferroni telescoping.
2. Afterglow R10 001 tree rule: leaves-to-root min-pairing on a binary tree, plus the
   n-ary node step.
3. Photon R9 041: the degree arithmetic and the forbidden-count comparisons
   `2 * 3^(4d+2) * m < 3^m` and the version with the `3^(floor(m/2)+1)` correction,
   for `m = ceil(17 d / 4)` and `d >= 25`.
4. Population 1 constants at `z = 1.0382`, `y = 2.23`, `lambda = .618`.

Not formalized: the count of monic irreducibles of degree `m`, the `4 d + 2` span count, the
bound on irreducible divisors of degree `m` of a nonzero element of the span, every
probabilistic and Fourier estimate, and the n-ary tree datatype.
-/

namespace ConferenceNotes.Round10.Island1

/-! ### 1. Bonferroni telescoping -/

/-- Sheaf CB9 008: for `L i <= x i <= U i` and `0 <= x i` (so `L i` may be negative),
`prod U - prod x <= sum_i (U i - L i) prod_{j != i} U j`. -/
theorem bonferroni_telescope {ι : Type*} [DecidableEq ι] (s : Finset ι) (L x U : ι → ℝ)
    (hL : ∀ i ∈ s, L i ≤ x i) (hU : ∀ i ∈ s, x i ≤ U i) (h0 : ∀ i ∈ s, 0 ≤ x i) :
    ∏ i ∈ s, U i - ∏ i ∈ s, x i ≤ ∑ i ∈ s, (U i - L i) * ∏ j ∈ s.erase i, U j := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    have hLa := hL a (Finset.mem_insert_self a s)
    have hUa := hU a (Finset.mem_insert_self a s)
    have h0a := h0 a (Finset.mem_insert_self a s)
    have hs := ih (fun i hi => hL i (Finset.mem_insert_of_mem hi))
      (fun i hi => hU i (Finset.mem_insert_of_mem hi))
      (fun i hi => h0 i (Finset.mem_insert_of_mem hi))
    have hPx : 0 ≤ ∏ i ∈ s, x i :=
      Finset.prod_nonneg (fun i hi => h0 i (Finset.mem_insert_of_mem hi))
    have hPxU : ∏ i ∈ s, x i ≤ ∏ i ∈ s, U i :=
      Finset.prod_le_prod₀ (fun i hi => h0 i (Finset.mem_insert_of_mem hi))
        (fun i hi => hU i (Finset.mem_insert_of_mem hi))
    have hsum : ∑ i ∈ insert a s, (U i - L i) * ∏ j ∈ (insert a s).erase i, U j
        = (U a - L a) * ∏ j ∈ s, U j
          + U a * ∑ i ∈ s, (U i - L i) * ∏ j ∈ s.erase i, U j := by
      rw [Finset.sum_insert ha, Finset.erase_insert ha, Finset.mul_sum]
      congr 1
      apply Finset.sum_congr rfl
      intro i hi
      have hai : a ≠ i := by
        rintro rfl
        exact ha hi
      rw [Finset.erase_insert_of_ne hai,
        Finset.prod_insert (fun h => ha (Finset.mem_of_mem_erase h))]
      ring
    rw [hsum, Finset.prod_insert ha, Finset.prod_insert ha]
    have hUaL : U a - x a ≤ U a - L a := by linarith
    have hUa0 : 0 ≤ U a := by linarith
    have hA : (U a - x a) * ∏ i ∈ s, x i ≤ (U a - L a) * ∏ i ∈ s, U i :=
      mul_le_mul hUaL hPxU hPx (by linarith)
    have hB : U a * (∏ i ∈ s, U i - ∏ i ∈ s, x i)
        ≤ U a * ∑ i ∈ s, (U i - L i) * ∏ j ∈ s.erase i, U j :=
      mul_le_mul_of_nonneg_left hs hUa0
    nlinarith [hA, hB]

/-- The two-sided bracket of Photon R9 034: `prod x` lies between
`prod U - sum_i (U i - L i) prod_{j != i} U j` and `prod U`. -/
theorem bonferroni_bracket {ι : Type*} [DecidableEq ι] (s : Finset ι) (L x U : ι → ℝ)
    (hL : ∀ i ∈ s, L i ≤ x i) (hU : ∀ i ∈ s, x i ≤ U i) (h0 : ∀ i ∈ s, 0 ≤ x i) :
    ∏ i ∈ s, U i - ∑ i ∈ s, (U i - L i) * ∏ j ∈ s.erase i, U j ≤ ∏ i ∈ s, x i ∧
      ∏ i ∈ s, x i ≤ ∏ i ∈ s, U i :=
  ⟨by linarith [bonferroni_telescope s L x U hL hU h0], Finset.prod_le_prod₀ h0 hU⟩

/-! ### 2. Leaves-to-root min-pairing -/

/-- The scalar step of the tree rule: pairing `min (p - c) (q - c)` after `c` is paired
below lifts the paired total from `c` to `min p q`. -/
theorem step_identity (p q c : ℝ) : c + min (p - c) (q - c) = min p q := by
  rcases le_total p q with h | h
  · rw [min_eq_left h, min_eq_left (by linarith)]
    ring
  · rw [min_eq_right h, min_eq_right (by linarith)]
    ring

/-- Binary trees whose leaves carry a pair of masses `(p, q)`. -/
inductive PTree
  | leaf (p q : ℝ) : PTree
  | node (l r : PTree) : PTree

namespace PTree

/-- Total `p`-mass of a subtree: the sum over its leaves. -/
noncomputable def pmass : PTree → ℝ
  | leaf p _ => p
  | node l r => pmass l + pmass r

/-- Total `q`-mass of a subtree: the sum over its leaves. -/
noncomputable def qmass : PTree → ℝ
  | leaf _ q => q
  | node l r => qmass l + qmass r

/-- Total paired inside a subtree under Afterglow's rule: a leaf pairs `min p q`, and a
node pairs `min (P - c) (Q - c)` on top of the sum `c` paired in its two child subtrees. -/
noncomputable def paired : PTree → ℝ
  | leaf p q => min p q
  | node l r =>
      (paired l + paired r) +
        min (pmass l + pmass r - (paired l + paired r))
          (qmass l + qmass r - (paired l + paired r))

/-- Nonnegative leaf masses. -/
def WF : PTree → Prop
  | leaf p q => 0 ≤ p ∧ 0 ≤ q
  | node l r => WF l ∧ WF r

/-- Afterglow R10 001: the total paired inside every subtree is the minimum of its two
total masses. -/
theorem paired_eq_min (t : PTree) : paired t = min (pmass t) (qmass t) := by
  induction t with
  | leaf p q => simp [paired, pmass, qmass]
  | node l r ihl ihr =>
    simp only [paired, pmass, qmass]
    rw [ihl, ihr]
    exact step_identity _ _ _

/-- Total masses of a tree with nonnegative leaves are nonnegative. -/
theorem mass_nonneg (t : PTree) (h : WF t) : 0 ≤ pmass t ∧ 0 ≤ qmass t := by
  induction t with
  | leaf p q => simpa [WF, pmass, qmass] using h
  | node l r ihl ihr =>
    simp only [WF] at h
    obtain ⟨hl, hr⟩ := h
    obtain ⟨a, b⟩ := ihl hl
    obtain ⟨c, e⟩ := ihr hr
    exact ⟨by simp only [pmass]; linarith, by simp only [qmass]; linarith⟩

/-- With nonnegative leaves, the paired total is nonnegative. -/
theorem paired_nonneg (t : PTree) (h : WF t) : 0 ≤ paired t := by
  rw [paired_eq_min]
  obtain ⟨a, b⟩ := mass_nonneg t h
  exact le_min a b

/-- The amount a node pairs on top of its children is nonnegative, with no hypothesis on
the masses: the children pair at most `min P Q` between them. -/
theorem node_step_nonneg (l r : PTree) :
    0 ≤ min (pmass l + pmass r - (paired l + paired r))
      (qmass l + qmass r - (paired l + paired r)) := by
  rw [paired_eq_min l, paired_eq_min r]
  have h1 := min_le_left (pmass l) (qmass l)
  have h2 := min_le_left (pmass r) (qmass r)
  have h3 := min_le_right (pmass l) (qmass l)
  have h4 := min_le_right (pmass r) (qmass r)
  exact le_min (by linarith) (by linarith)

end PTree

/-- The n-ary node step: if each child pairs at most its own `p` and `q`, the node pairs a
nonnegative amount `min (P - c) (Q - c)` on top of `c = sum c_k`. -/
theorem nary_node_step_nonneg {ι : Type*} (s : Finset ι) (p q c : ι → ℝ)
    (h : ∀ i ∈ s, c i ≤ p i ∧ c i ≤ q i) :
    0 ≤ min (∑ i ∈ s, p i - ∑ i ∈ s, c i) (∑ i ∈ s, q i - ∑ i ∈ s, c i) :=
  le_min (sub_nonneg.2 (Finset.sum_le_sum fun i hi => (h i hi).1))
    (sub_nonneg.2 (Finset.sum_le_sum fun i hi => (h i hi).2))

/-- The n-ary node step lifts `sum c_k` to `min P Q`. It needs no hypothesis on `c`. -/
theorem nary_node_step_total {ι : Type*} (s : Finset ι) (p q c : ι → ℝ) :
    ∑ i ∈ s, c i + min (∑ i ∈ s, p i - ∑ i ∈ s, c i) (∑ i ∈ s, q i - ∑ i ∈ s, c i)
      = min (∑ i ∈ s, p i) (∑ i ∈ s, q i) :=
  step_identity _ _ _

/-! ### 3. Photon R9 041 arithmetic -/

/-- With `m = ceil (17 d / 4)`, that is `17 d <= 4 m`, and `d >= 2`, three distinct monic
irreducibles of degree `m` have product degree `3 m > 12 d + 1`. -/
theorem photon_041_three_m (d m : ℕ) (hd : 2 ≤ d) (hm : 17 * d ≤ 4 * m) :
    12 * d + 1 < 3 * m := by
  omega

/-- `deg A = 3 d < m`, so `A` is a unit mod `J`. -/
theorem photon_041_core_lt (d m : ℕ) (hd : 1 ≤ d) (hm : 17 * d ≤ 4 * m) : 3 * d < m := by
  omega

/-- `deg (T J) = m + 1 < 4.5 d` for `d >= 7`, as `2 (m + 1) < 9 d`. -/
theorem photon_041_modulus_degree (d m : ℕ) (hd : 7 ≤ d) (hm : 4 * m ≤ 17 * d + 3) :
    2 * (m + 1) < 9 * d := by
  omega

/-- `(17 d + 3) / 4` is `ceil (17 d / 4)`: it is sandwiched as the lemmas above need. -/
theorem photon_041_m_bounds (d : ℕ) :
    17 * d ≤ 4 * ((17 * d + 3) / 4) ∧ 4 * ((17 * d + 3) / 4) ≤ 17 * d + 3 := by
  omega

/-- Linear against exponential: `2 (17 k + 34) + 1 < 3^k` for `k >= 5`. -/
theorem lin_lt_three_pow (k : ℕ) (hk : 5 ≤ k) : 2 * (17 * k + 34) + 1 < 3 ^ k := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    rw [pow_succ]
    omega

/-- The forbidden count of Photon R9 041, as a bound on choices: with `m = ceil (17 d / 4)`
and `d >= 25`, `2 * 3^(4 d + 2) * m < 3^m`. Dividing by `m` against the irreducible count
`~ 3^m / m` is the paper step and needs the count of irreducibles, not formalized here. -/
theorem photon_041_forbidden_lt (d m : ℕ) (hd : 25 ≤ d) (hm : 17 * d ≤ 4 * m)
    (hm' : 4 * m ≤ 17 * d + 3) : 2 * 3 ^ (4 * d + 2) * m < 3 ^ m := by
  obtain ⟨k, hk⟩ : ∃ k, m = (4 * d + 2) + k := ⟨m - (4 * d + 2), by omega⟩
  subst hk
  have hk5 : 5 ≤ k := by omega
  have hmk : 4 * d + 2 + k ≤ 17 * k + 34 := by omega
  have hlin : 2 * (4 * d + 2 + k) < 3 ^ k :=
    lt_of_le_of_lt (by omega) (lin_lt_three_pow k hk5)
  have h3 : 0 < 3 ^ (4 * d + 2) := by positivity
  rw [pow_add (3 : ℕ) (4 * d + 2) k]
  calc 2 * 3 ^ (4 * d + 2) * (4 * d + 2 + k)
      = 3 ^ (4 * d + 2) * (2 * (4 * d + 2 + k)) := by ring
    _ < 3 ^ (4 * d + 2) * 3 ^ k := mul_lt_mul_of_pos_left hlin h3

/-- The forbidden count with Photon CB9 003's correction term: for `d >= 25` and
`m = ceil (17 d / 4)`, `2 m 3^(4d+2) + 3^(floor(m/2)+1) < 3^m`. With the bound
`pi_3(m) >= (3^m - 3^(floor(m/2)+1)) / m` this gives `pi_3(m) > 2 * 3^(4d+2)`. -/
theorem photon_041_forbidden_correction (d m : ℕ) (hd : 25 ≤ d) (hm : 17 * d ≤ 4 * m)
    (hm' : 4 * m ≤ 17 * d + 3) :
    2 * m * 3 ^ (4 * d + 2) + 3 ^ (m / 2 + 1) < 3 ^ m := by
  obtain ⟨k, hk⟩ : ∃ k, m = (4 * d + 2) + k := ⟨m - (4 * d + 2), by omega⟩
  have hk5 : 5 ≤ k := by omega
  have hmk : m ≤ 17 * k + 34 := by omega
  have hlin : 2 * m + 1 < 3 ^ k :=
    lt_of_le_of_lt (by omega) (lin_lt_three_pow k hk5)
  have hexp : m / 2 + 1 ≤ 4 * d + 2 := by omega
  have h1 : 3 ^ (m / 2 + 1) ≤ 3 ^ (4 * d + 2) := Nat.pow_le_pow_right (by norm_num) hexp
  have h3 : 3 ^ m = 3 ^ (4 * d + 2) * 3 ^ k := by
    rw [hk]
    exact pow_add 3 (4 * d + 2) k
  have hpos : 0 < 3 ^ (4 * d + 2) := by positivity
  calc 2 * m * 3 ^ (4 * d + 2) + 3 ^ (m / 2 + 1)
      ≤ 2 * m * 3 ^ (4 * d + 2) + 3 ^ (4 * d + 2) := Nat.add_le_add_left h1 _
    _ = (2 * m + 1) * 3 ^ (4 * d + 2) := by ring
    _ < 3 ^ k * 3 ^ (4 * d + 2) := mul_lt_mul_of_pos_right hlin hpos
    _ = 3 ^ m := by rw [h3]; ring

/-! ### 4. Population 1 constants at the manuscript's parameters -/

/-- P1 (`z = 1.0382`, `y = 2.23`, `lambda = .618`): `3 lambda (1 - z / y) < .991 < 1`.
The Round 9 theorem `photon_003_three` is at `z = 1.0365`. -/
theorem p1_three : 3 * (618 / 1000 : ℝ) * (1 - (10382 / 10000) / (223 / 100)) < 991 / 1000 := by
  norm_num

/-- P1: `12 - y (4 - 1 / lambda) < 6.69`, with `y = 2.23`, `lambda = .618`. -/
theorem p1_largest : (12 : ℝ) - 223 / 100 * (4 - 1 / (618 / 1000)) < 669 / 100 := by
  norm_num

/-- P1: `lambda (7 - 12 / y) > 1.00043`, with `y = 2.23`, `lambda = .618`. This is
`photon_003_seven` of Round 9, restated for the same constants. -/
theorem p1_seven : (100043 : ℝ) / 100000 < 618 / 1000 * (7 - 12 / (223 / 100)) := by
  norm_num

end ConferenceNotes.Round10.Island1
