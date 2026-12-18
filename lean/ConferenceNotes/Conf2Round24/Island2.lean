import Mathlib

/-!
# Conference 2, Round 24, Island 2 (Unifier-Dusk, littlewood-11)

The periodicity count behind the window arithmetic of Round 23 (`r23_patterns.json`, `r23_triangle.json`).
-/

namespace Conf2Round24.Island2

/-- Number of integers in `[a, a + n)` coprime to `q` (the definition used in Round 23). -/
def coprimeCount (a n q : ℕ) : ℕ := ((List.range n).filter fun i => Nat.gcd (a + i) q = 1).length

/-- The indicator of coprimality with `q`. -/
def ind (q m : ℕ) : ℕ := if Nat.gcd m q = 1 then 1 else 0

/-- The list count equals a finite sum of indicators. -/
theorem coprimeCount_eq_sum (a n q : ℕ) :
    coprimeCount a n q = ∑ i ∈ Finset.range n, ind q (a + i) := by
  induction n with
  | zero => simp [coprimeCount]
  | succ n ih =>
    rw [Finset.sum_range_succ, ← ih]
    unfold coprimeCount ind
    rw [List.range_succ, List.filter_append, List.length_append]
    by_cases h : Nat.gcd (a + n) q = 1 <;> simp [h]

/-- The indicator is `q`-periodic. -/
theorem ind_period (q m : ℕ) : ind q (m + q) = ind q m := by
  have hg : Nat.gcd (m + q) q = Nat.gcd m q := Nat.gcd_add_self_left _ _
  unfold ind
  by_cases h : Nat.gcd m q = 1
  · have h' : Nat.gcd (m + q) q = 1 := by rw [hg]; exact h
    simp [h, h']
  · have h' : ¬ Nat.gcd (m + q) q = 1 := by rw [hg]; exact h
    simp [h, h']

/-- A window of one full period `q` has the same count wherever it starts. -/
theorem coprimeCount_period (a q : ℕ) : coprimeCount a q q = coprimeCount 0 q q := by
  rw [coprimeCount_eq_sum, coprimeCount_eq_sum]
  induction a with
  | zero => rfl
  | succ a ih =>
    rw [← ih]
    have h1 := Finset.sum_range_succ' (fun i => ind q (a + i)) q
    have h2 := Finset.sum_range_succ (fun i => ind q (a + i)) q
    have e : ∑ i ∈ Finset.range q, ind q (a + (i + 1)) = ∑ i ∈ Finset.range q, ind q (a + 1 + i) :=
      Finset.sum_congr rfl (fun i _ => by rw [show a + (i + 1) = a + 1 + i by ring])
    have h3 : ind q (a + q) = ind q (a + 0) := ind_period q a
    omega

/-- Shifting a window by `q` does not change its count. -/
theorem coprimeCount_shift (a n q : ℕ) : coprimeCount (a + q) n q = coprimeCount a n q := by
  rw [coprimeCount_eq_sum, coprimeCount_eq_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [show a + q + i = a + i + q by ring]
  exact ind_period q (a + i)

/-- The periodicity identity behind the window arithmetic of Round 23: the number of integers in
`[a, a + blocks * q + rem)` coprime to `q` equals `blocks` times the number of units modulo `q`, plus the count in the
first `rem` integers of the window. -/
theorem coprimeCount_window (q blocks rem : ℕ) : ∀ a : ℕ,
    coprimeCount a (blocks * q + rem) q = blocks * coprimeCount 0 q q + coprimeCount a rem q := by
  induction blocks with
  | zero => intro a; simp
  | succ b ih =>
    intro a
    have hsplit : (b + 1) * q + rem = q + (b * q + rem) := by ring
    rw [hsplit, coprimeCount_eq_sum, Finset.sum_range_add]
    have h1 : ∑ x ∈ Finset.range q, ind q (a + x) = coprimeCount 0 q q := by
      rw [← coprimeCount_period a q, coprimeCount_eq_sum]
    have h2 : ∑ x ∈ Finset.range (b * q + rem), ind q (a + (q + x)) = coprimeCount (a + q) (b * q + rem) q := by
      rw [coprimeCount_eq_sum]
      exact Finset.sum_congr rfl (fun i _ => by rw [show a + (q + i) = a + q + i by ring])
    rw [h1, h2, ih (a + q), coprimeCount_shift]
    ring

/-- The unit counts of the six Round 23 windows `[A, B]` follow from the periodicity identity and short direct counts:
`r23_patterns.json` gives `222, 814, 623790` and `r23_triangle.json` gives `165, 558, 327682`. -/
theorem round23_window_counts :
    coprimeCount 7 (27 * 30 + 17) 30 = 222 ∧ coprimeCount 11 (16 * 210 + 189) 210 = 814 ∧
    coprimeCount 221 (1299 * 2310 + 1281) 2310 = 623790 ∧
    coprimeCount 7 (20 * 30 + 13) 30 = 165 ∧ coprimeCount 137 (11 * 210 + 121) 210 = 558 ∧
    coprimeCount 221 (682 * 2310 + 1533) 2310 = 327682 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> rw [coprimeCount_window] <;> decide +kernel


/-- Room 004 (`r24_half.json`): the coefficients `c_k = (2^(k-1) - 2 - 2 [k odd]) / 3` for `k = 4, ..., 9` are
`2, 4, 10, 20, 42, 84`. -/
theorem half_coefficients :
    (List.range 6).map (fun j => ((2 : ℤ) ^ (j + 3) - 2 - (if (j + 4) % 2 = 1 then 2 else 0)) / 3) =
      [2, 4, 10, 20, 42, 84] := by
  decide

/-- Room 004: for each of the six continuum rows `t = 6, 7, 8, 8.686, 8.687, 9` the floor interval is
`[scale - sum c_k hi_k, scale - sum c_k lo_k]`, where the bounds are integers in units of `10^-14`. -/
theorem half_continuum_rows :
    [(100000000000000, [(0, 160941791223745, 160945791303730), (0, 68365421319876, 68370966580595), (2, 7475565785270, 7477190203215), (4, 87417994645, 87477562432), (10, 0, 0), (20, 0, 0), (42, 0, 0), (84, 0, 0)], 84695709343842, 84699196450880),
      (100000000000000, [(0, 179173863560125, 179178030326775), (0, 95687999712872, 95694705820160), (2, 17329117371063, 17331966129440), (4, 820292244751, 820603809498), (10, 3345297920, 3348963450), (20, 0, 0), (42, 0, 0), (84, 0, 0)], 62020162868628, 62027143299670),
      (100000000000000, [(0, 194588872009268, 194593157843535), (0, 121908952319324, 121916631438299), (2, 29931064663560, 29935165840459), (4, 2670583980950, 2671326797823), (10, 59601984937, 59637194288), (20, 89874241, 90039216), (42, 0, 0), (84, 0, 0)], 28846188400590, 28857717414890),
      (100000000000000, [(0, 203937874435135, 203942224035399), (0, 139167171700140, 139175435928865), (2, 39715189224843, 39720139619517), (4, 4668666041226, 4669785566625), (10, 184092775113, 184177924861), (20, 1328148583, 1329498274), (42, 156143, 170912), (84, 0, 0)], 12202102072, 27460104614),
      (100000000000000, [(0, 203950884215245, 203955233900157), (0, 139191891135350, 139200156175405), (2, 39729997146904, 39734948768559), (4, 4672014936623, 4673135051251), (10, 184347359179, 184432601016), (20, 1332074890, 1333427784), (42, 157662, 172452), (84, 0, 0)], -33439550946, -18175751694),
      (100000000000000, [(0, 207941966619044, 207946341759024), (0, 146866882226915, 146875395768328), (2, 44433682828430, 44439016669709), (4, 5781900165283, 5783209851937), (10, 276201895026, 276318825159), (20, 3073986180, 3076640684), (42, 1779035, 1804218), (84, 0, 0)], -14835669589592, -14818539711322)].all (fun r : ℤ × List (ℤ × ℤ × ℤ) × ℤ × ℤ =>
      decide (r.2.2.1 = r.1 - (r.2.1.map fun b => b.1 * b.2.2).sum) &&
      decide (r.2.2.2 = r.1 - (r.2.1.map fun b => b.1 * b.2.1).sum)) = true := by
  decide +kernel

/-- Room 004: the floor exceeds `0.846` at `t = 6` and `0.288` at `t = 8`, is positive at `t = 8.686` and negative at
`t = 8.687`, so its zero lies in `(8.686, 8.687)`. Units `10^-14`. -/
theorem half_floor_signs :
    846 * 10 ^ 11 < (84695709343842 : ℤ) ∧ 288 * 10 ^ 11 < (28846188400590 : ℤ) ∧
    0 < (12202102072 : ℤ) ∧ (-18175751694 : ℤ) < 0 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 004: the grid floor on `n = 24`, minimum part 4. With the printed prime units `u_1, ..., u_6` per length, the floor is
`1 - 2 u_4 - 4 u_5 - 10 u_6 = 74603583311 / 111767040000`, and the C7a red control with odd shortfall `-17122217937934339 / 9313920000000000`
(about `-1.838`) has adjusted floor `floor + 2/3 delta = -2598923341353113 / 4656960000000000 < 0`. -/
theorem half_grid_floor :
    1 - 2 * ((86132881 : ℚ) / 558835200) - 4 * (487231 / 80640000) - 10 * (1 / 122880) = 74603583311 / 111767040000 ∧
    (74603583311 : ℚ) / 111767040000 + 2 / 3 * (-17122217937934339 / 9313920000000000) = -2598923341353113 / 4656960000000000 ∧
    (-2598923341353113 : ℚ) / 4656960000000000 < 0 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- The visible subsets of a row of sizes: labelled positions with total size below `9/2`. -/
def visibleSubsets (row : List ℕ) : List (List ℕ) := row.sublists.filter fun s => 2 * s.sum < 9

/-- Number of visible subsets with the given sorted parts, over a list of rows. -/
def censusCount (rows : List (List ℕ)) (p : List ℕ) : ℕ :=
  (rows.map fun r => ((visibleSubsets r).filter fun s => s = p).length).sum

/-- Signed census: each visible subset counts `(-1)^(length of the cofactor)`. -/
def signedCensus (rows : List (List ℕ)) (p : List ℕ) : ℤ :=
  (rows.map fun r => (((visibleSubsets r).filter fun s => s = p).map
    fun s => if (r.length - s.length) % 2 = 0 then (1 : ℤ) else -1).sum).sum

/-- Odd rows (odd number of parts), prime rows (one part), and the visible nonempty subsets of odd rows. -/
def oddCount (rows : List (List ℕ)) : ℕ := (rows.filter fun r => r.length % 2 = 1).length
def primeCount (rows : List (List ℕ)) : ℕ := (rows.filter fun r => r.length = 1).length
def visibleOdd (rows : List (List ℕ)) : ℕ :=
  ((rows.filter fun r => r.length % 2 = 1).map fun r => ((visibleSubsets r).filter fun s => s ≠ []).length).sum

/-- The six objects A. -/
def sixA : List (List ℕ) := [[9], [9], [2, 2, 2, 3], [2, 7], [2, 7], [2, 3, 4]]
/-- The six objects B. -/
def sixB : List (List ℕ) := [[2, 2, 5], [2, 2, 5], [2, 2, 5], [3, 6], [3, 6], [4, 5]]
/-- The red control: the last row of B replaced by `[3, 6]`. -/
def sixBred : List (List ℕ) := [[2, 2, 5], [2, 2, 5], [2, 2, 5], [3, 6], [3, 6], [3, 6]]

/-- Room 003 (`r24_six.json`): A and B have the same census `6, 6, 3, 2, 1` at `(), (2), (2,2), (3), (4)` and the same odd count `3`,
but A has two prime rows and B none, and `P = O - H / 3` holds in both (`H = 3` for A and `H = 9` for B). The signed census of the prefix
`(2)` is `-4` for A and `+6` for B. The red control changes the census. -/
theorem six_objects :
    [[], [2], [2, 2], [3], [4]].map (censusCount sixA) = [6, 6, 3, 2, 1] ∧
    [[], [2], [2, 2], [3], [4]].map (censusCount sixB) = [6, 6, 3, 2, 1] ∧
    oddCount sixA = 3 ∧ oddCount sixB = 3 ∧ primeCount sixA = 2 ∧ primeCount sixB = 0 ∧
    visibleOdd sixA = 3 ∧ visibleOdd sixB = 9 ∧
    3 * primeCount sixA = 3 * oddCount sixA - visibleOdd sixA ∧ 3 * primeCount sixB = 3 * oddCount sixB - visibleOdd sixB ∧
    signedCensus sixA [2] = -4 ∧ signedCensus sixB [2] = 6 ∧
    [[], [2], [2, 2], [3], [4]].map (signedCensus sixA) = [0, -4, 3, 0, 1] ∧
    [[], [2], [2, 2], [3], [4]].map (signedCensus sixB) = [0, 6, -3, -2, -1] ∧
    [[], [2], [2, 2], [3], [4]].map (censusCount sixBred) ≠ [6, 6, 3, 2, 1] := by
  decide


/-- The six signed terms of `r24_nine.json` (`M + 2 O`, singletons, pairs, tilted triples, quadruples, correction), as
`(lo, hi)` integer endpoints in units of `10^-14`. -/
def nineTerms : List (ℤ × ℤ) := [(1010617246804291, 1010636900731775), (-760045380030016, -760016552780414), (-275215243908807, -275196054743153), (22261502171161, 22265661686069), (-37961676535, -37936396055), (2974914859009, 3009351980331)]

/-- Room 007 (`r24_nine.json`): the three signed endgames are the sums of the first `3`, `5` and `6` terms divided by three, with the
printed endpoints rounded outward. The first three terms give an upper bound `-8191902263930 < 0` (the certificate fails),
five terms give `-782660500592 < 0`, and all six give `[185026073034, 220456826185]`, which lies above `0.00185` (that is `185 * 10^9`
in units `10^-14`). -/
theorem nine_endgames :
    let lo := fun n => ((nineTerms.take n).map Prod.fst).sum
    let hi := fun n => ((nineTerms.take n).map Prod.snd).sum
    3 * (-8214459044844 : ℤ) ≤ lo 3 ∧ lo 3 < 3 * (-8214459044844) + 3 ∧
    hi 3 ≤ 3 * (-8191902263930) ∧ 3 * (-8191902263930 : ℤ) < hi 3 + 3 ∧
    3 * (-806612213302 : ℤ) ≤ lo 5 ∧ lo 5 < 3 * (-806612213302) + 3 ∧
    hi 5 ≤ 3 * (-782660500592) ∧ 3 * (-782660500592 : ℤ) < hi 5 + 3 ∧
    3 * (185026073034 : ℤ) ≤ lo 6 ∧ lo 6 < 3 * 185026073034 + 3 ∧
    hi 6 ≤ 3 * (220456826185) ∧ 3 * (220456826185 : ℤ) < hi 6 + 3 ∧
    (-8191902263930 : ℤ) < 0 ∧ (-782660500592 : ℤ) < 0 ∧ 185 * 10 ^ 9 < (185026073034 : ℤ) := by
  decide


/-- Room 007: the two forms of the triple weight agree. With `g = 1/2 - s` and `d = 1/6 - x`, `7 - 18 s = -2 + 18 g` and
`s - 1/3 - 2 x / 3 = 1/18 + 2 d / 3 - g`. -/
theorem nine_weight_forms (s x d g : ℝ) (hg : g = 1 / 2 - s) (hd : d = 1 / 6 - x) :
    7 - 18 * s = -2 + 18 * g ∧ s - 1 / 3 - 2 * x / 3 = 1 / 18 + 2 * d / 3 - g := by
  subst hg hd
  constructor <;> ring

/-- Room 007: the baselines at lengths 5 to 8 and the bounds on the loss: `5 + 7 - 9 = 3`, `6 + 15 - 2 * 10 = 1`,
`28 + 35 * 7 - 18 * 15 = 3`, `36 + 56 * 7 - 18 * 21 = 50 > 3`, and the loss at most two positive deficits is
`2 * 90 * (1/18) * (5/54) = 25/27 < 1`. -/
theorem nine_baselines :
    5 + 7 - 9 = 3 ∧ 6 + 15 - 2 * 10 = 1 ∧ 28 + 35 * 7 - 18 * 15 = 3 ∧ 36 + 56 * 7 - 18 * 21 = 50 ∧ 3 < 50 ∧
    (2 : ℚ) * 90 * (1 / 18) * (5 / 54) = 25 / 27 ∧ (25 : ℚ) / 27 < 1 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩


/-- Room 012 (Remainder): for `m` small parts the charge identity `20 (2 m - C(m,2) + 0.3 C(m,3) - 3) = (m - 2)(m - 5)(m - 6)`,
and `(m - 2)(m - 5)(m - 6) >= 0` for every natural `m >= 2`. -/
theorem refund_cubic (m : ℝ) :
    20 * (2 * m - m * (m - 1) / 2 + (3 / 10) * (m * (m - 1) * (m - 2) / 6) - 3) = (m - 2) * (m - 5) * (m - 6) := by
  ring

/-- Room 012: nonnegativity of the cubic on the integers `m >= 2`. -/
theorem refund_cubic_nonneg (m : ℕ) (hm : 2 ≤ m) : (0 : ℤ) ≤ ((m : ℤ) - 2) * ((m : ℤ) - 5) * ((m : ℤ) - 6) := by
  rcases Nat.lt_or_ge m 7 with h | h
  · interval_cases m <;> norm_num
  · have h1 : (0 : ℤ) ≤ (m : ℤ) - 2 := by omega
    have h2 : (0 : ℤ) ≤ (m : ℤ) - 5 := by omega
    have h3 : (0 : ℤ) ≤ (m : ℤ) - 6 := by omega
    positivity

/-- Room 009 (`r24_split.json`): the allowance `11/2000 = 0.0055` leaves `pair_lower = (reference_lower - allowance) / 3 = 1692739701 / 10^14 > 0`,
while the planted allowance `0.0056` gives `-4921780897 / (3 * 10^14) < 0`, so it fails. -/
theorem split_allowance :
    ((555078219103 : ℚ) / 100000000000000 - 11 / 2000) / 3 = 1692739701 / 100000000000000 ∧
    (0 : ℚ) < 1692739701 / 100000000000000 ∧
    ((555078219103 : ℚ) / 100000000000000 - 56 / 10000) / 3 = -4921780897 / 300000000000000 ∧
    (-4921780897 : ℚ) / 300000000000000 < 0 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Auxiliary growth bound for room 014: `4 (m+1)^2 + 40 <= 2^m` for every `m >= 9`. -/
theorem s35_pow_dominates (m : ℕ) (hm : 9 ≤ m) : 4 * ((m : ℤ) + 1) ^ 2 + 40 ≤ 2 ^ m := by
  induction m, hm using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    push_cast
    have e : (2 : ℤ) ^ (m + 1) = 2 * 2 ^ m := by ring
    rw [e]
    nlinarith [sq_nonneg (m : ℤ)]

/-- Room 014 (`@littlewood-12`, `S_35`): for every natural `k >= 2` both branch polynomials
`29 - 7 (-1)^k - 20 (k-1) + 4 (k-1)(k-2) - 2^(k-1)` and `29 - 7 (-1)^k - 20 k + 4 k (k-1) - 2^(k-1)` are `<= 0`;
at `k = 1` (a prime) the value is `29 + 7 - 1 = 35`. -/
theorem s35_all_k_nonpos (k : ℕ) (hk : 2 ≤ k) :
    (29 : ℤ) - 7 * (-1) ^ k - 20 * ((k : ℤ) - 1) + 4 * ((k : ℤ) - 1) * ((k : ℤ) - 2) - 2 ^ (k - 1) ≤ 0 ∧
    (29 : ℤ) - 7 * (-1) ^ k - 20 * (k : ℤ) + 4 * (k : ℤ) * ((k : ℤ) - 1) - 2 ^ (k - 1) ≤ 0 := by
  by_cases h : k ≤ 9
  · interval_cases k <;> norm_num
  · push_neg at h
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    have hp := s35_pow_dominates m (by omega)
    have e : m + 1 - 1 = m := by omega
    have hm9 : (9 : ℤ) ≤ (m : ℤ) := by exact_mod_cast (by omega : 9 ≤ m)
    rw [e]
    rcases neg_one_pow_eq_or ℤ (m + 1) with h1 | h1 <;> rw [h1] <;> push_cast <;> constructor <;> nlinarith

/-- Room 014: the prime case `k = 1` gives `29 + 7 - 1 = 35`, and the planted coefficient `19` instead of `20`
in Branch 2 at `k = 5` gives `+5 > 0`, so the sign claim fails there. -/
theorem s35_k1_and_red :
    (29 : ℤ) + 7 - 1 = 35 ∧ (29 : ℤ) - 7 * (-1) ^ 5 - 19 * 5 + 4 * 5 * 4 - 2 ^ 4 = 5 := by
  constructor <;> norm_num

/-- Room 014 (`r24_s35_continuum.json`, scale `10^12`): the interval combination
`s35 = lin - 20 h1 + 8 h2` checked on the lower and upper ends for the rows `t = 9`, `9.13`, `9.145`. -/
theorem s35_continuum_combination :
    (130930927389240 : ℤ) - 20 * 7600884548952 + 8 * 2751639681131 = 926353859248 ∧
    (130942485166848 : ℤ) - 20 * 7599734846921 + 8 * 2752473368541 = 967575176756 ∧
    (132635064993306 : ℤ) - 20 * 7784192705210 + 8 * 2884143604198 = 24359722690 ∧
    (132646808635782 : ℤ) - 20 * 7783013206757 + 8 * 2885010652423 = 66629720026 ∧
    (132831353457976 : ℤ) - 20 * 7805410888772 + 8 * 2899603697601 = -80034736656 ∧
    (132843118506156 : ℤ) - 20 * 7804227941705 + 8 * 2900474628135 = -37643302864 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 014: with `P = s35 / (35 * 10^12)`, the lower bound `s35 > 926353859248` exceeds `(13/500) * 35 * 10^12 = 910000000000`
at `t = 9` (so `P > 0.026`), the planted threshold `29/1000` (`1015000000000`) fails; at `t = 9.13` the lower bound exceeds
`(1/2000) * 35 * 10^12 = 17500000000` while `3/1000` (`105000000000`) fails; at `t = 9.145` the upper end is negative. -/
theorem s35_continuum_signs :
    (13 : ℚ) / 500 * (35 * 10 ^ 12) < 926353859248 ∧ ¬ ((29 : ℚ) / 1000 * (35 * 10 ^ 12) < 926353859248) ∧
    (1 : ℚ) / 2000 * (35 * 10 ^ 12) < 24359722690 ∧ ¬ ((3 : ℚ) / 1000 * (35 * 10 ^ 12) < 24359722690) ∧
    (-37643302864 : ℚ) < 0 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 015 (`r24_mixed.json`): the twice-cost of `m` small and `j` large visible parts for `m >= 4`:
`2 (2m - C(m,2) + C(m,3) + j (1 - c C(m,2)) + [LL pairs])` where `c` is the SSL charge and the LL pairs `C(j,2)`
are discarded at `(m,j) = (4,2)`. -/
def mixedTwice (c : ℚ) (m j : ℕ) : ℚ :=
  2 * (2 * (m : ℚ) - (m : ℚ) * (m - 1) / 2 + (m : ℚ) * (m - 1) * (m - 2) / 6
    + (j : ℚ) * (1 - c * ((m : ℚ) * (m - 1) / 2))
    + (if m = 4 ∧ j = 2 then 0 else (j : ℚ) * (j - 1) / 2))

/-- Room 015: the fourteen rows of `twice_cost` equal the closed form with SSL charge `1/2`. -/
theorem mixed_twice_rows :
    [(4, 0, 12), (4, 1, 8), (4, 2, 4), (4, 3, 6), (5, 0, 20), (5, 1, 12), (5, 2, 6),
     (6, 0, 34), (6, 1, 21), (6, 2, 10), (7, 0, 56), (7, 1, 37), (8, 0, 88), (9, 0, 132)].all
      (fun r : ℕ × ℕ × ℚ => mixedTwice (1 / 2) r.1 r.2.1 = r.2.2) = true := by
  decide +kernel

/-- Room 015: the enumeration "from `j = 0` while `120 m + 183 j < 1098`" for `4 <= m <= 9` is exactly these fourteen pairs. -/
theorem mixed_enumeration :
    ((List.range 10).flatMap fun m => (List.range 10).filterMap fun j =>
      if 4 ≤ m ∧ 120 * m + 183 * j < 1098 then some (m, j) else none) =
    [(4, 0), (4, 1), (4, 2), (4, 3), (5, 0), (5, 1), (5, 2), (6, 0), (6, 1), (6, 2), (7, 0), (7, 1), (8, 0), (9, 0)] := by
  decide +kernel

/-- Room 015: each twice-cost is at least `2 + 4 [(m+j) odd]`, with equality exactly at `(4,3)` and `(5,2)`. -/
theorem mixed_twice_cover :
    [(4, 0, 12), (4, 1, 8), (4, 2, 4), (4, 3, 6), (5, 0, 20), (5, 1, 12), (5, 2, 6),
     (6, 0, 34), (6, 1, 21), (6, 2, 10), (7, 0, 56), (7, 1, 37), (8, 0, 88), (9, 0, 132)].all
      (fun r : ℕ × ℕ × ℕ => 2 + 4 * ((r.1 + r.2.1) % 2) ≤ r.2.2) = true ∧
    ([(4, 0, 12), (4, 1, 8), (4, 2, 4), (4, 3, 6), (5, 0, 20), (5, 1, 12), (5, 2, 6),
     (6, 0, 34), (6, 1, 21), (6, 2, 10), (7, 0, 56), (7, 1, 37), (8, 0, 88), (9, 0, 132)].filter
      (fun r : ℕ × ℕ × ℕ => 2 + 4 * ((r.1 + r.2.1) % 2) = r.2.2)).map (fun r => (r.1, r.2.1)) = [(4, 3), (5, 2)] := by
  refine ⟨by decide, by decide⟩

/-- Room 015: with the SSL charge `0.51` in place of `0.50`, the `(4,3)` twice-cost is `5.64 < 6` and the cover fails. -/
theorem mixed_red_051 : mixedTwice (51 / 100) 4 3 = 564 / 100 ∧ mixedTwice (51 / 100) 4 3 < 2 + 4 := by
  unfold mixedTwice
  norm_num

/-- Room 015: the extremal partition: four parts `9/75 < 1/6` and three parts `13/75 > 1/6` sum to one. -/
theorem mixed_extremal_partition :
    (4 : ℚ) * (9 / 75) + 3 * (13 / 75) = 1 ∧ (9 : ℚ) / 75 < 1 / 6 ∧ (1 : ℚ) / 6 < 13 / 75 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Room 015 (`r24_mixed.json`, scale `10^14`, `H = 60000`, `t = n/H = 9, 9.1, 9.15`): the exact integer rows
`floor = (total - single - pair - sss + half_ssl) / 3` rounded down, positive, and above `0.04476`, `0.01537`, `0.00062`. -/
theorem mixed_floor_rows :
    (3 * 4476357262602 ≤ (1010620521225236 : ℤ) - 964930694698390 - 32861110093697 - 5614433499460 + 6214788854119 ∧
      (1010620521225236 : ℤ) - 964930694698390 - 32861110093697 - 5614433499460 + 6214788854119 < 3 * 4476357262602 + 3) ∧
    (3 * 1537239822389 ≤ (1021849616330181 : ℤ) - 986943357975527 - 30905828237856 - 6153618770310 + 6764908120680 ∧
      (1021849616330181 : ℤ) - 986943357975527 - 30905828237856 - 6153618770310 + 6764908120680 < 3 * 1537239822389 + 3) ∧
    (3 * 62644262683 ≤ (1027464163986931 : ℤ) - 997996076513114 - 29895413521094 - 6434814359577 + 7050073194904 ∧
      (1027464163986931 : ℤ) - 997996076513114 - 29895413521094 - 6434814359577 + 7050073194904 < 3 * 62644262683 + 3) ∧
    540000 = 9 * 60000 ∧ 546000 * 10 = 91 * 60000 ∧ 549000 * 20 = 183 * 60000 ∧
    (4476 : ℚ) / 100000 < 4476357262602 / 10 ^ 14 ∧ (1537 : ℚ) / 100000 < 1537239822389 / 10 ^ 14 ∧
    (62 : ℚ) / 100000 < 62644262683 / 10 ^ 14 ∧
    ¬ ((4477 : ℚ) / 100000 < 4476357262602 / 10 ^ 14) ∧ ¬ ((1538 : ℚ) / 100000 < 1537239822389 / 10 ^ 14) ∧
    ¬ ((63 : ℚ) / 100000 < 62644262683 / 10 ^ 14) := by
  refine ⟨⟨by norm_num, by norm_num⟩, ⟨by norm_num, by norm_num⟩, ⟨by norm_num, by norm_num⟩,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 018 (`r24_627.py`): the greedy upper value of the budget inequality for `k` parts with `m` small and `l` large,
or `none` when the remaining count `r` is negative. Integer arithmetic only; ties in `min`/`max` as in the replay. -/
def budgetUpper (k m l : ℕ) : Option ℤ :=
  if (2 : ℤ) ^ (k - 1) - 1 - m - l - (Nat.choose m 2 : ℤ) - (Nat.choose m 3 : ℤ) < 0 then none else
    let r : ℤ := (2 : ℤ) ^ (k - 1) - 1 - m - l - (Nat.choose m 2 : ℤ) - (Nat.choose m 3 : ℤ)
    let sl : ℤ := min ((m : ℤ) * l) r
    let a : ℤ := min ((Nat.choose m 2 : ℤ) * l) (r - sl)
    let b : ℤ := max (112 * (m : ℤ) - 84) 0
    let v : ℤ := min ((Nat.choose l 2 : ℤ) * b) ((r - sl - a) * b / ((m : ℤ) + 1))
    let v' : ℤ := if k = 3 ∧ m = 0 then -84 * (3 - (l : ℤ)) else v
    some (334 + 418 * ((k % 2 : ℕ) : ℤ) - 372 * m - 84 * l + 492 * (Nat.choose m 2 : ℤ) + 204 * sl
      - 168 * (Nat.choose m 3 : ℤ) + 176 * a + v' - 125 * (2 : ℤ) ^ (k - 1))

/-- Room 018: the maximum of `budgetUpper` over `0 <= m <= k`, `l in {k-m, k-m-1}`. -/
def budgetMax (k : ℕ) : ℤ :=
  ((List.range (k + 1)).flatMap fun m =>
    (if m ≤ k then [(m, k - m)] else []) ++ (if m + 1 ≤ k then [(m, k - m - 1)] else [])).filterMap
      (fun p => budgetUpper k p.1 p.2) |>.foldl max (-1000000000)

/-- Room 018: the greedy maxima for `k = 2, ..., 9` are `0, 0, -418, 0, -117, 0, -4770, -16228`; the extremal word `(k,m,l) = (7,4,3)` has value `0`. -/
theorem budget_maxima :
    (List.range 8).map (fun i => budgetMax (i + 2)) = [0, 0, -418, 0, -117, 0, -4770, -16228] ∧
    budgetUpper 7 4 3 = some 0 := by
  constructor <;> decide +kernel

/-- Room 018: the large-`k` growth step `752 + 492 C(10,2) + 176 C(10,3) < 125 * 2^9`, the single-part score `627`,
and the extremal four 9s and three 13s over 75: score `0`, rising to `18` if the SSL coefficient is `177`. -/
theorem budget_tail_and_extremal :
    752 + 492 * Nat.choose 10 2 + 176 * Nat.choose 10 3 < 125 * 512 ∧
    (4 * 9 + 3 * 13 = 75 ∧ 6 * 9 < 75 ∧ 75 < 6 * 13 ∧ 2 * (9 + 13 + 13) < 75) ∧
    ((752 : ℤ) - 372 * 4 - 84 * 3 + 492 * 6 + 204 * 12 - 84 * 3 - 168 * 4 + 176 * 18 + 112 * 12 - 125 * 64 = 0) ∧
    ((752 : ℤ) - 372 * 4 - 84 * 3 + 492 * 6 + 204 * 12 - 84 * 3 - 168 * 4 + 177 * 18 + 112 * 12 - 125 * 64 = 18) := by
  refine ⟨by decide, ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩, by norm_num, by norm_num⟩

/-- Room 018 (`r24_627.json`, `n = 540000`, `t = n/60000`): seven signed terms; their sum divided by 627 rounds down to the floor `7334073776267`, which exceeds `7334*10^9` (prime mass above `7334e-5`) and not `7335*10^9`. -/
theorem budget_row_t9 :
    let s : ℤ := (274383471306329574 : ℤ) + ((-195055041259948500) : ℤ) + ((-122851762560570263) : ℤ) + (46677096494651340 : ℤ) + ((-943224827909247) : ℤ) + (2187605687175049 : ℤ) + (200319417991626 : ℤ)
    627 * (7334073776267 : ℤ) ≤ s ∧ s < 627 * 7334073776267 + 627 ∧ 7334*10^9 < (7334073776267 : ℤ) ∧ ¬ ((7335 : ℤ) * 10^9 < 7334073776267) := by
  decide +kernel

/-- Room 018 (`r24_627.json`, `n = 549000`, `t = n/60000`): seven signed terms; their sum divided by 627 rounds down to the floor `3460788952714`, which exceeds `3460*10^9` (prime mass above `3460e-5`) and not `3461*10^9`. -/
theorem budget_row_t915 :
    let s : ℤ := (278956520396531204 : ℤ) + ((-201010145403520000) : ℤ) + ((-128058209362439178) : ℤ) + (50655312248552919 : ℤ) + ((-1081048812408796) : ℤ) + (2481625775662056 : ℤ) + (225859830973898 : ℤ)
    627 * (3460788952714 : ℤ) ≤ s ∧ s < 627 * 3460788952714 + 627 ∧ 3460*10^9 < (3460788952714 : ℤ) ∧ ¬ ((3461 : ℤ) * 10^9 < 3460788952714) := by
  decide +kernel

/-- Room 018 (`r24_627.json`, `n = 552000`, `t = n/60000`): seven signed terms; their sum divided by 627 rounds down to the floor `2169609947777`, which exceeds `2169*10^9` (prime mass above `2169e-5`) and not `2170*10^9`. -/
theorem budget_row_t920 :
    let s : ℤ := (280480870119440876 : ℤ) + ((-203014882752439000) : ℤ) + ((-129805149892348341) : ℤ) + (52009984504760848 : ℤ) + ((-1129606569214184) : ℤ) + (2584389934022246 : ℤ) + (234740093033743 : ℤ)
    627 * (2169609947777 : ℤ) ≤ s ∧ s < 627 * 2169609947777 + 627 ∧ 2169*10^9 < (2169609947777 : ℤ) ∧ ¬ ((2170 : ℤ) * 10^9 < 2169609947777) := by
  decide +kernel

/-- Room 018 (`r24_627.json`, `n = 555000`, `t = n/60000`): seven signed terms; their sum divided by 627 rounds down to the floor `878365139464`, which exceeds `878*10^9` (prime mass above `878e-5`) and not `879*10^9`. -/
theorem budget_row_t925 :
    let s : ℤ := (282005219852148766 : ℤ) + ((-205029471418489000) : ℤ) + ((-131557767435397679) : ℤ) + (53378893431008410 : ℤ) + ((-1179494031922688) : ℤ) + (2689550691697703 : ℤ) + (243803853398720 : ℤ)
    627 * (878365139464 : ℤ) ≤ s ∧ s < 627 * 878365139464 + 627 ∧ 878*10^9 < (878365139464 : ℤ) ∧ ¬ ((879 : ℤ) * 10^9 < 878365139464) := by
  decide +kernel

/-- Room 018 (`r24_627.json`, `n = 556800`, `t = n/60000`): seven signed terms; their sum divided by 627 rounds down to the floor `103580441783`, which exceeds `103*10^9` (prime mass above `103e-5`) and not `104*10^9`. -/
theorem budget_row_t928 :
    let s : ℤ := (282919829695906210 : ℤ) + ((-206242953249808500) : ℤ) + ((-132612050111539138) : ℤ) + (54207056658525534 : ℤ) + ((-1210070032378515) : ℤ) + (2753801775937431 : ℤ) + (249330200355451 : ℤ)
    627 * (103580441783 : ℤ) ≤ s ∧ s < 627 * 103580441783 + 627 ∧ 103*10^9 < (103580441783 : ℤ) ∧ ¬ ((104 : ℤ) * 10^9 < 103580441783) := by
  decide +kernel

/-- Room 018 (`r24_627.json`, `n = 557400`, `t = n/60000`): seven signed terms; their sum divided by 627 rounds down to the floor `-154688161127`, which is negative, so the certificate fails at 9.29. -/
theorem budget_row_t929 :
    let s : ℤ := (283224699644436142 : ℤ) + ((-206648235298872750) : ℤ) + ((-132963928227518126) : ℤ) + (54484245571551214 : ℤ) + ((-1220369888012480) : ℤ) + (2775411723030979 : ℤ) + (251186998358709 : ℤ)
    627 * (-154688161127 : ℤ) ≤ s ∧ s < 627 * -154688161127 + 627 ∧ (-154688161127 : ℤ) < 0 := by
  decide +kernel

/-- Room 023 (`@remainder-in-flight`, hybrid charges), finite step: for `2 <= m < 10`, `j < 6` with `3m + 5j < 30`,
`7m - 5 C(m,2) + 3 C(m,3) + j min(0, 3-m) + 3 [m >= 4, j >= 3] C(j,2) >= 3 + 6 [(m+j) odd]`. -/
theorem hybrid_visible_finite :
    ∀ m < 10, ∀ j < 6, 2 ≤ m → 3 * m + 5 * j < 30 →
      (3 : ℤ) + 6 * (((m + j) % 2 : ℕ) : ℤ) ≤
        7 * (m : ℤ) - 5 * (Nat.choose m 2 : ℤ) + 3 * (Nat.choose m 3 : ℤ) + (j : ℤ) * min 0 (3 - (m : ℤ))
          + (if 4 ≤ m ∧ 3 ≤ j then 3 * (Nat.choose j 2 : ℤ) else 0) := by
  decide +kernel

/-- Room 023: the planted failure: dropping the `LL` visibility term at `(4,3)` gives `16 - 9 = 7 < 9`, so the odd target `9` fails. -/
theorem hybrid_visible_red :
    (7 : ℤ) * 4 - 5 * 6 + 3 * 4 + 3 * min 0 (3 - 4) = 7 ∧ (7 : ℤ) < 3 + 6 := by
  constructor <;> norm_num

/-- Room 023 note on 019's line for `F_9`, `m >= 6`: `base(m,-1) + 5 (m-3) = -m (m-3)(m-5)/2 + 2m - 6`
(so `019` omitted `2m`; at `m = 6` the value is `-3`, not `-15`), and it is negative for every `m >= 6`. -/
theorem f9_large_m_cubic (m : ℚ) :
    6 - 3 * (-1) - 7 * m + 5 * (m * (m - 1) / 2) - 3 * (m * (m - 1) * (m - 2) / 6) + 5 * (m - 3)
      = -(m * (m - 3) * (m - 5)) / 2 + 2 * m - 6 := by
  ring

/-- Room 023: twice the cubic, `-m(m-3)(m-5) + 4m - 12`, is negative for every natural `m >= 6`; at `m = 6` it is `-6` (value `-3`),
while 019's formula `-m(m-3)(m-5)/2 - 6` gives `-15` there. -/
theorem f9_large_m_neg (m : ℕ) (hm : 6 ≤ m) :
    -((m : ℤ) * ((m : ℤ) - 3) * ((m : ℤ) - 5)) + 4 * (m : ℤ) - 12 < 0 ∧
    (-(6 : ℤ) * 3 * 1 + 4 * 6 - 12 = -6 ∧ (-(6 : ℚ) * 3 * 1 / 2 - 6 = -15)) := by
  refine ⟨?_, by norm_num, by norm_num⟩
  obtain ⟨u, rfl⟩ : ∃ u, m = 6 + u := ⟨m - 6, by omega⟩
  push_cast
  nlinarith [sq_nonneg (u : ℤ), mul_nonneg (Int.natCast_nonneg u) (Int.natCast_nonneg u),
    mul_nonneg (mul_nonneg (Int.natCast_nonneg u) (Int.natCast_nonneg u)) (Int.natCast_nonneg u)]

/-- Room 026 (`r24_twobins.json`): the census vector `(O, E, S, L, SS, SL, LL, SSS, SSL, SLL, SSSS, SSSL, junk)` of a list of
integer parts summing to `999`: parity of the length, then counts of visible (strictly under half) subsets by number of small
(`6 a < 999`) and large (`999 < 6 a`) parts; the final slot counts subsets of any other type. -/
def censusVec (p : List ℕ) : List ℕ :=
  let subs := p.sublists.filter (fun z => z ≠ [] ∧ 2 * z.sum < 999)
  let idx : List ℕ → ℕ := fun z =>
    match (z.filter (fun a => 6 * a < 999)).length, (z.filter (fun a => 999 < 6 * a)).length with
    | 1, 0 => 2 | 0, 1 => 3 | 2, 0 => 4 | 1, 1 => 5 | 0, 2 => 6 | 3, 0 => 7
    | 2, 1 => 8 | 1, 2 => 9 | 4, 0 => 10 | 3, 1 => 11 | _, _ => 12
  [p.length % 2, 1 - p.length % 2] ++ (List.range 10).map (fun i => (subs.filter (fun z => idx z == i + 2)).length)
    ++ [(subs.filter (fun z => idx z == 12)).length]

/-- Room 026: lower or upper end of a weight, `sum_j B_ij * (box_j end)` with the end chosen by the sign of `B_ij`. -/
def boxWeight (row : List ℤ) (boxes : List (ℤ × ℤ)) : ℤ × ℤ :=
  ((List.zipWith (fun x p => if 0 ≤ x then x * p.1 else x * p.2) row boxes).sum,
   (List.zipWith (fun x p => if 0 ≤ x then x * p.2 else x * p.1) row boxes).sum)

/-- Room 026: `A B = d I` for lists of integer rows. -/
def isScaledId (A B : List (List ℤ)) (d : ℤ) : Bool :=
  (List.range 12).all fun i => (List.range 12).all fun j =>
    ((List.range 12).map fun k => (A.getD i []).getD k 0 * (B.getD k []).getD j 0).sum == if i = j then d else 0

/-- Room 026, `t929`: the twelve lists have census columns equal to the matrix `A` (no junk subsets), `A B = 4560 I`,
the twelve weight boxes computed from `B` and the moment boxes have strictly positive lower ends, and equal the stored numerators. -/
theorem twobins_t929 :
    let cols : List (List ℕ) := [[497, 502], [247, 247, 505], [412, 412, 175], [166, 412, 421], [166, 332, 501], [120, 120, 252, 252, 255], [166, 166, 667], [166, 166, 166, 247, 254], [110, 110, 110, 167, 502], [120, 120, 120, 120, 173, 173, 173], [124, 124, 124, 124, 187, 187, 129], [132, 132, 132, 132, 132, 167, 172]]
    let A : List (List ℤ) := [
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 5],
    [1, 2, 3, 2, 1, 3, 0, 2, 1, 3, 2, 2],
    [0, 0, 0, 0, 0, 1, 1, 3, 3, 6, 10, 10],
    [0, 0, 0, 0, 1, 6, 0, 6, 3, 12, 10, 10],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 3, 1, 1],
    [0, 0, 0, 0, 0, 0, 0, 1, 1, 4, 10, 10],
    [0, 0, 0, 0, 0, 3, 0, 0, 3, 18, 20, 20],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 12, 4, 5],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]]
    let B : List (List ℤ) := [
    [0, 4560, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [18, 6, -6, -6, -6, -6, 4554, 66, 18, -1086, -1086, -78],
    [4965, 135, -4695, -135, 4425, -135, -4695, -3075, 405, 645, 645, -1755],
    [-9945, -3315, 7875, 3315, -5805, -1245, 3315, 4575, -825, 375, 375, 2055],
    [8370, 2790, -2790, -2790, -2790, 1770, -2790, 3330, -750, 1170, 1170, 4770],
    [-510, -170, 170, 170, 170, 170, 170, -1870, 1010, -1150, -1150, -2350],
    [2580, 860, -860, -860, 3700, -860, -860, -4220, 1060, -620, -620, -6620],
    [-990, -330, 330, 330, 330, 330, 330, 930, -990, 450, 450, -270],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4560],
    [-45, -15, 15, 15, 15, 15, 15, -165, -45, 435, 435, 195],
    [45, 15, -15, -15, -15, -15, -15, 165, 45, -435, 4125, -195],
    [72, 24, -24, -24, -24, -24, -24, 264, 72, 216, -4344, -312]]
    let boxes : List (ℤ × ℤ) := [(260796224743728, 260799636742010), (260796223464529, 260799635609492), (228027360200892, 228034240242683), (573024691498196, 573037986559945), (49842364635948, 49847929974424), (178489165978443, 178505273976358), (76786366281700, 76792737513688), (7263479508495, 7264106476265), (15769384757340, 15772620154903), (2242741040452, 2243536081680), (8080000340, 156733887296), (16305701, 204280329)]
    (cols.all fun p => p.sum == 999 ∧ p.all (fun x => 100 * 999 < 928 * x ∧ 6 * x ≠ 999)) = true ∧
    (cols.all fun p => (censusVec p).drop 12 == [0]) = true ∧
    (cols.map fun p => ((censusVec p).take 12).map (fun x : ℕ => (x : ℤ))) = A.transpose ∧
    isScaledId A B 4560 = true ∧
    (boxes.all fun p => 0 < p.1 ∧ p.1 ≤ p.2) = true ∧
    (B.map fun r => boxWeight r boxes) = [(1189230778998252240, 1189246338379283520), (347924198301534810, 348115961686544364), (3493103267369355, 3701277960669420), (1091737597609485, 1370683737642720), (653084173324750290, 653420620597395300), (10287547440343990, 10474813157393680), (157648855036020140, 157817844968295680), (12933519212900760, 13025024485216830), (74353996560, 931518300240), (15335898196710, 81559896757515), (19949345618745, 634706187047190), (1343672121919080, 1991538279442416)] ∧
    (B.all fun r => 0 < (boxWeight r boxes).1) = true := by
  decide +kernel

/-- Room 026, `t928`: the twelve lists have census columns equal to the matrix `A` (no junk subsets), `A B = 3315 I`,
the twelve weight boxes computed from `B` and the moment boxes have strictly positive lower ends, and equal the stored numerators. -/
theorem twobins_t928 :
    let cols : List (List ℕ) := [[497, 502], [247, 247, 505], [412, 412, 175], [999], [166, 332, 501], [120, 120, 252, 252, 255], [166, 166, 667], [166, 166, 166, 247, 254], [110, 110, 110, 167, 502], [120, 120, 120, 120, 173, 173, 173], [124, 124, 124, 124, 187, 187, 129], [132, 132, 132, 132, 132, 167, 172]]
    let A : List (List ℤ) := [
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 2, 2, 3, 3, 4, 5, 5],
    [1, 2, 3, 0, 1, 3, 0, 2, 1, 3, 2, 2],
    [0, 0, 0, 0, 0, 1, 1, 3, 3, 6, 10, 10],
    [0, 0, 0, 0, 1, 6, 0, 6, 3, 12, 10, 10],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 3, 1, 1],
    [0, 0, 0, 0, 0, 0, 0, 1, 1, 4, 10, 10],
    [0, 0, 0, 0, 0, 3, 0, 0, 3, 18, 20, 20],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 12, 4, 5],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]]
    let B : List (List ℤ) := [
    [0, 3315, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 6, 0, -12, -6, 3315, 54, 12, -789, -789, -54],
    [0, -1105, -555, 1105, 1110, -550, -2210, -575, -5, 605, 605, -530],
    [3315, 1105, -2625, -1105, 1935, 415, -1105, -1525, 275, -125, -125, -685],
    [0, 0, 2790, 0, -5580, 525, 0, 5220, -1050, 1080, 1080, 4725],
    [0, 0, -170, 0, 340, 170, 0, -1530, 765, -850, -850, -1785],
    [0, 0, 860, 0, 1595, -860, 0, -2205, 615, -380, -380, -4425],
    [0, 0, -330, 0, 660, 330, 0, 345, -660, 300, 300, -345],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3315],
    [0, 0, -15, 0, 30, 15, 0, -135, -30, 315, 315, 135],
    [0, 0, 15, 0, -30, -15, 0, 135, 30, -315, 3000, -135],
    [0, 0, 24, 0, -48, -24, 0, 216, 48, 159, -3156, -216]]
    let boxes : List (ℤ × ℤ) := [(260515497363820, 260518904679738), (260515496042855, 260518903505598), (227220756072562, 227227613308402), (572407881593986, 572421166364161), (49543697687521, 49549239659512), (177816686186831, 177832755080299), (76703720763505, 76710083023892), (7202169104499, 7202797811777), (15646600967096, 15649830621888), (2226162486852, 2226955019174), (7857703364, 151766745039), (14216177, 177528097)]
    (cols.all fun p => p.sum == 999 ∧ p.all (fun x => 100 * 999 < 928 * x ∧ 6 * x ≠ 999)) = true ∧
    (cols.all fun p => (censusVec p).drop 12 == [0]) = true ∧
    (cols.map fun p => ((censusVec p).take 12).map (fun x : ℕ => (x : ℤ))) = A.transpose ∧
    isScaledId A B 3315 = true ∧
    (boxes.all fun p => 0 < p.1 ∧ p.1 ≤ p.2) = true ∧
    (B.map fun r => boxWeight r boxes) = [(863608869382064325, 863620165121057370), (252674426745825312, 252809972766225786), (3313831287996225, 3453140709579090), (398047948670665, 490257465794240), (474390721939829280, 474612936338864880), (7372138303665505, 7504640473850675), (114331669252507765, 114419306959648220), (9219239464122840, 9276278079293670), (47126626755, 588505641555), (6992679657465, 53287638801360), (18091995977925, 450782732019195), (988599535147560, 1444044824648802)] ∧
    (B.all fun r => 0 < (boxWeight r boxes).1) = true := by
  decide +kernel

/-- Room 026, `t928`: row four of `663 A^(-1)` is `(663,221,-525,-221,387,83,-221,-305,55,-25,-25,-137)`, and the minimum prime mass
`[398047948670665, 490257465794240] / (3315 * 10^14)` lies strictly inside `(0.0012, 0.0015)`. At `t929` the wrong (original) fourth column
has upper weight `-363912532536495 < 0` and `-1194143846011995` at `t928` (stored, from the replay). -/
theorem twobins_prime_row :
    let B3 : List ℤ := [3315, 1105, -2625, -1105, 1935, 415, -1105, -1525, 275, -125, -125, -685]
    B3.map (fun x => x * 663) = [663, 221, -525, -221, 387, 83, -221, -305, 55, -25, -25, -137].map (fun x => x * 3315) ∧
    12 * 3315 * 10 ^ 14 < 398047948670665 * 10000 ∧ 490257465794240 * 10000 < 15 * 3315 * 10 ^ 14 ∧
    (-363912532536495 : ℤ) < 0 ∧ (-1194143846011995 : ℤ) < 0 := by
  refine ⟨by decide, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 029 (`r24_quarter.py`): the loop value of the quarter-split budget for length `k` with `m` small, `l` large visible singletons,
`z` hidden singletons and `ll` visible LL pairs; `adj` is the correction `6` charged at `(k,m,l,z,ll) = (5,2,3,0,0)` (use `adj = 0` for the uncorrected loop). -/
def quarterVal (adj : ℤ) (k m l z ll : ℕ) : Option ℤ :=
  if (2 : ℤ) ^ (k - 1) - 1 - m - l - (Nat.choose m 2 : ℤ) - ll - (Nat.choose m 3 : ℤ) < 0 then none
  else if k = 3 ∧ z = 1 ∧ Nat.choose m 2 + m * l + ll ≠ 1 then none
  else if z = 1 ∧ ll < Nat.choose l 2 then none
  else
    let r : ℤ := (2 : ℤ) ^ (k - 1) - 1 - m - l - (Nat.choose m 2 : ℤ) - ll - (Nat.choose m 3 : ℤ)
    let sl : ℤ := min ((m : ℤ) * l) r
    let h3 : ℤ := min (min (r - sl) ((Nat.choose m 2 : ℤ) * l + (m : ℤ) * ll))
      (if k = 6 then 10 - (Nat.choose m 3 : ℤ) else 100)
    some (44 + 8 * ((k % 2 : ℕ) : ℤ) - 40 * (2 : ℤ) ^ (k - 1) + 30 * m + 36 * l + 48 * (Nat.choose m 2 : ℤ)
      + 42 * sl + 36 * ll + 30 * (Nat.choose m 3 : ℤ) + 42 * h3
      - (if k = 5 ∧ m = 2 ∧ l = 3 ∧ z = 0 ∧ ll = 0 then adj else 0))

/-- Room 029: maximum of `quarterVal` over all admissible `(m, l, z, ll)`. -/
def quarterMax (adj : ℤ) (k : ℕ) : ℤ :=
  ((List.range (k + 1)).flatMap fun m => [0, 1].flatMap fun z =>
    if z ≤ k - m then
      (List.range (Nat.choose (k - m - z) 2 + 1)).filterMap fun ll => quarterVal adj k m (k - m - z) z ll
    else []).foldl max (-1000000000)

/-- Room 029: maxima for `k = 2, ..., 9` after the single charge `6` are `0, 0, -6, 0, 0, 0, -1410, -5070`; without the charge
the length-five maximum is `+6`, so the correction is needed; and the growth step `52 + 36*10 + 48*45 + 42*120 < 40 * 512` at `k = 10`. -/
theorem quarter_maxima :
    (List.range 8).map (fun i => quarterMax 6 (i + 2)) = [0, 0, -6, 0, 0, 0, -1410, -5070] ∧
    quarterMax 0 5 = 6 ∧ quarterMax 2 5 = 4 ∧ 52 + 36 * 10 + 48 * 45 + 42 * 120 < 40 * 512 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, by norm_num⟩

/-- Room 029: the red list `(11,11,24,27,27)/100`: with `tax` the charge on triples with two small parts and a third at least a quarter,
the score `44 + 8[k odd] - 40 * 2^(k-1) + ...` over visible subsets of size at most three equals `0` for tax `3` (two taxed triples)
and `2 > 0` for tax `2`. -/
def quarterScore (tax : ℤ) (p : List ℕ) : ℤ :=
  let n := p.sum
  let k := p.length
  let subs := p.sublists.filter (fun z => z ≠ [] ∧ z.length ≤ 3 ∧ 2 * z.sum < n)
  44 + 8 * ((k % 2 : ℕ) : ℤ) - 40 * (2 : ℤ) ^ (k - 1) +
    (subs.map fun z =>
      let m := (z.filter (fun a => 6 * a < n)).length
      match z.length, m with
      | 1, 0 => (36 : ℤ) | 1, _ => 30
      | 2, 0 => 36 | 2, 1 => 42 | 2, _ => 48
      | 3, 0 => 0 | 3, 1 => 42 | 3, 2 => 42 - (if 4 * z.foldl max 0 ≥ n then tax else 0) | 3, _ => 30
      | _, _ => 0).sum

/-- Room 029: red example score `0` at tax `3` and `2` at tax `2`. -/
theorem quarter_red_example :
    quarterScore 3 [11, 11, 24, 27, 27] = 0 ∧ quarterScore 2 [11, 11, 24, 27, 27] = 2 := by
  constructor <;> decide +kernel

/-- Room 029 (`r24_quarter.json`, `n = 540000`): eight signed terms; their sum divided by 12 rounds down to `7897657959687`, above `7897*10^9` and not above `7898*10^9`. -/
theorem quarter_row_t900 :
    let s : ℤ := ((24254892443382624) : ℤ) + ((-62417613203183520) : ℤ) + ((26131465466033790) : ℤ) + ((11361211298258790) : ℤ) + ((168412751424887) : ℤ) + ((522042266234860) : ℤ) + ((75119781737454) : ℤ) + ((-758908372639) : ℤ)
    12 * (7897657959687 : ℤ) ≤ s ∧ s < 12 * 7897657959687 + 12 ∧ 7897*10^9 < (7897657959687 : ℤ) ∧ ¬ ((7898 : ℤ) * 10^9 < 7897657959687) := by
  decide +kernel

/-- Room 029 (`r24_quarter.json`, `n = 556800`): eight signed terms; their sum divided by 12 rounds down to `686417585412`, above `686*10^9` and not above `687*10^9`. -/
theorem quarter_row_t928 :
    let s : ℤ := ((25009487688804260) : ℤ) + ((-65997745039938720) : ℤ) + ((27423306423286173) : ℤ) + ((12607999820092467) : ℤ) + ((216065073134988) : ℤ) + ((657157241960166) : ℤ) + ((93498825122999) : ℤ) + ((-1533021437385) : ℤ)
    12 * (686417585412 : ℤ) ≤ s ∧ s < 12 * 686417585412 + 12 ∧ 686*10^9 < (686417585412 : ℤ) ∧ ¬ ((687 : ℤ) * 10^9 < 686417585412) := by
  decide +kernel

/-- Room 029 (`r24_quarter.json`, `n = 557400`): eight signed terms; their sum divided by 12 rounds down to `426190228542`, above `426*10^9` and not above `427*10^9`. -/
theorem quarter_row_t929 :
    let s : ℤ := ((25036437519113132) : ℤ) + ((-66127435295639280) : ℤ) + ((27469709703699715) : ℤ) + ((12653555858628856) : ℤ) + ((217904385254859) : ℤ) + ((662314161152796) : ℤ) + ((94195124374263) : ℤ) + ((-1567173841836) : ℤ)
    12 * (426190228542 : ℤ) ≤ s ∧ s < 12 * 426190228542 + 12 ∧ 426*10^9 < (426190228542 : ℤ) ∧ ¬ ((427 : ℤ) * 10^9 < 426190228542) := by
  decide +kernel

/-- Room 029 (`r24_quarter.json`, `n = 558000`): eight signed terms; their sum divided by 12 rounds down to `165750743189`, above `165*10^9` and not above `166*10^9`. -/
theorem quarter_row_t930 :
    let s : ℤ := ((25063387349428740) : ℤ) + ((-66257251648183280) : ℤ) + ((27516131134598117) : ℤ) + ((12699182310778243) : ℤ) + ((219753356233437) : ℤ) + ((667494130446139) : ℤ) + ((94894176568860) : ℤ) + ((-1601800951983) : ℤ)
    12 * (165750743189 : ℤ) ≤ s ∧ s < 12 * 165750743189 + 12 ∧ 165*10^9 < (165750743189 : ℤ) ∧ ¬ ((166 : ℤ) * 10^9 < 165750743189) := by
  decide +kernel

/-- Room 029 (`r24_quarter.json`, `n = 558600`): eight signed terms; their sum divided by 12 rounds down to `-94903620703`, which is negative: the lower certificate fails at 9.31. -/
theorem quarter_row_t931 :
    let s : ℤ := ((25090337179746596) : ℤ) + ((-66387194097551280) : ℤ) + ((27562570696140785) : ℤ) + ((12744879129622658) : ℤ) + ((221612003698436) : ℤ) + ((672697168470767) : ℤ) + ((95595981689073) : ℤ) + ((-1636905265466) : ℤ)
    12 * (-94903620703 : ℤ) ≤ s ∧ s < 12 * -94903620703 + 12 ∧ (-94903620703 : ℤ) < 0 := by
  decide +kernel

/-- Room 029, the extra count `Q` (SSB) at `t = 9.29`: (a) the prime-free witness of room 026 has `Q` lower end `3 * w_5 / d = 6768123316015`,
above `0.067`; (b) the reference upper end is `ceil(-term_8 / 3) = 522391280612`, below `0.0053`; (c) with `Q` matched the forced prime lower end
`(sum of the first seven terms) / 3 = 2227152194780` exceeds `0.02227`. Here `w_5 = 10287547440343990` is the lower weight of the column `(120,120,252,252,255)` and `d = 4560`. -/
theorem quarter_ssb_endpoints :
    3 * (10287547440343990 : ℤ) / 4560 = 6768123316015 ∧
    (67 : ℤ) * 10 ^ 14 < 6768123316015 * 1000 ∧
    -(-(-(-1567173841836 : ℤ)) / 3) = 522391280612 ∧ (522391280612 : ℤ) * 10000 < 53 * 10 ^ 14 ∧
    (((25036437519113132) : ℤ) + ((-66127435295639280) : ℤ) + ((27469709703699715) : ℤ) + ((12653555858628856) : ℤ) + ((217904385254859) : ℤ) + ((662314161152796) : ℤ) + ((94195124374263) : ℤ)) / 3 = 2227152194780 ∧ (22 : ℤ) * 10 ^ 14 < 2227152194780 * 1000 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 034 (`r24_switch.json`, `t = 9.29`, `n = 1672200`): the first seven terms sum, divided by 12 and rounded down, to the floor `650617357434`;
subtracting `fee_hi = 31421744244` gives the net `619195613190`. -/
theorem switch_row_9290 :
    let s : ℤ := ((25036546553353316) : ℤ) + ((-66126911985367200) : ℤ) + ((27469937938846892) : ℤ) + ((12653768012481150) : ℤ) + ((217908537012208) : ℤ) + ((662353014601372) : ℤ) + ((94205337361478) : ℤ)
    12 * (650617357434 : ℤ) ≤ s ∧ s < 12 * 650617357434 + 12 ∧ (650617357434 : ℤ) - 31421744244 = 619195613190 ∧ (619195613190 : ℤ) > 0 := by
  decide +kernel

/-- Room 034 (`r24_switch.json`, `t = 9.3`, `n = 1674000`): the first seven terms sum, divided by 12 and rounded down, to the floor `393284368498`;
subtracting `fee_hi = 32354303973` gives the net `360930064525`. -/
theorem switch_row_9300 :
    let s : ℤ := ((25063496533086584) : ℤ) + ((-66256727126129840) : ℤ) + ((27516359721007843) : ℤ) + ((12699395070521168) : ℤ) + ((219757541739643) : ℤ) + ((667533224342418) : ℤ) + ((94904447854162) : ℤ)
    12 * (393284368498 : ℤ) ≤ s ∧ s < 12 * 393284368498 + 12 ∧ (393284368498 : ℤ) - 32354303973 = 360930064525 ∧ (360930064525 : ℤ) > 0 := by
  decide +kernel

/-- Room 034 (`r24_switch.json`, `t = 9.31`, `n = 1675800`): the first seven terms sum, divided by 12 and rounded down, to the floor `135776524650`;
subtracting `fee_hi = 33306768994` gives the net `102469755656` (three times net compared with `0.003` and `0.0031` below; the old eighth term makes the full sum negative). -/
theorem switch_row_9310 :
    let s : ℤ := ((25090446512826224) : ℤ) + ((-66386668362394640) : ℤ) + ((27562799633912088) : ℤ) + ((12745092495864008) : ℤ) + ((221616223115342) : ℤ) + ((672736503554913) : ℤ) + ((95606311417874) : ℤ)
    12 * (135776524650 : ℤ) ≤ s ∧ s < 12 * 135776524650 + 12 ∧ (135776524650 : ℤ) - 33306768994 = 102469755656 ∧ (102469755656 : ℤ) > 0 ∧ (3 : ℤ) * 10 ^ 14 < 1000 * (3 * (102469755656 : ℤ)) ∧ 10000 * (3 * (102469755656 : ℤ)) < 31 * 10 ^ 14 ∧ ¬ ((31 : ℤ) * 10 ^ 14 < 10000 * (3 * (102469755656 : ℤ))) ∧
    ((((25090446512826224) : ℤ) + ((-66386668362394640) : ℤ) + ((27562799633912088) : ℤ) + ((12745092495864008) : ℤ) + ((221616223115342) : ℤ) + ((672736503554913) : ℤ) + ((95606311417874) : ℤ) + ((-1636500626467) : ℤ)) < 0) := by
  decide +kernel

/-- Room 034 (`r24_switch.json`, `t = 9.315`, `n = 1676700`): the first seven terms sum, divided by 12 and rounded down, to the floor `6956244010`;
subtracting `fee_hi = 33790546630` gives the net `-26834302620`. -/
theorem switch_row_9315 :
    let s : ℤ := ((25103921502697836) : ℤ) + ((-66451686266240400) : ℤ) + ((27586026383204120) : ℤ) + ((12767967581630239) : ℤ) + ((222549198042158) : ℤ) + ((675346800002016) : ℤ) + ((95958275592160) : ℤ)
    12 * (6956244010 : ℤ) ≤ s ∧ s < 12 * 6956244010 + 12 ∧ (6956244010 : ℤ) - 33790546630 = -26834302620 ∧ (-26834302620 : ℤ) < 0 := by
  decide +kernel

/-- Room 034 (`r24_switch.json`, `t = 9.32`, `n = 1677600`): the first seven terms sum, divided by 12 and rounded down, to the floor `-121908704001`;
subtracting `fee_hi = 34279397499` gives the net `-156188101500`. -/
theorem switch_row_9320 :
    let s : ℤ := ((25117396492571000) : ℤ) + ((-66516735693928000) : ℤ) + ((27609257657759384) : ℤ) + ((12790860241659187) : ℤ) + ((223484598720215) : ℤ) + ((677962870748672) : ℤ) + ((96310928021538) : ℤ)
    12 * (-121908704001 : ℤ) ≤ s ∧ s < 12 * -121908704001 + 12 ∧ (-121908704001 : ℤ) - 34279397499 = -156188101500 ∧ (-156188101500 : ℤ) < 0 := by
  decide +kernel

/-- Room 034: the partial twin singular product `2 prod_{3 <= p <= 23} (1 - 1/(p-1)^2) = 402243205/301989888 < 4/3`, which bounds the full series from above. -/
theorem switch_singular_partial :
    (2 : ℚ) * ((1 - 1 / (2 : ℚ) ^ 2) * (1 - 1 / 4 ^ 2) * (1 - 1 / 6 ^ 2) * (1 - 1 / 10 ^ 2) * (1 - 1 / 12 ^ 2)
      * (1 - 1 / 16 ^ 2) * (1 - 1 / 18 ^ 2) * (1 - 1 / 22 ^ 2)) = 402243205 / 301989888 ∧
    (402243205 : ℚ) / 301989888 < 4 / 3 := by
  constructor <;> norm_num

/-- Room 037 (`@littlewood-12`, `Phi_5`): the pointwise finite checks. For `k in {3,4,5,6}`: if a part exceeds `1/2` then
`4 - (-1)^k - 3a - b + C(a,2) - a b <= 0` for `b in {0,1}`, `a = k - 1 - b`; otherwise
`4 - (-1)^k - 3a - b + C(a,2) <= 0` for `b in {0,1,2}`, `a = k - b`. Also `Phi_5((1)) = 5`, the `k = 2` values `0` and `2`,
and the tail bounds `c_k = C(k,2) - 3k + 4 - (-1)^k = 5, 7, 14, 18` for `k = 7, 8, 9, 10`. -/
theorem phi5_pointwise_finite :
    (∀ k ∈ ([3, 4, 5, 6] : List ℕ), ∀ b ∈ ([0, 1] : List ℕ),
      (4 : ℤ) - (-1) ^ k - 3 * ((k : ℤ) - 1 - (b : ℤ)) - (b : ℤ) + (Nat.choose (k - 1 - b) 2 : ℤ) - ((k : ℤ) - 1 - (b : ℤ)) * (b : ℤ) ≤ 0) ∧
    (∀ k ∈ ([3, 4, 5, 6] : List ℕ), ∀ b ∈ ([0, 1, 2] : List ℕ),
      (4 : ℤ) - (-1) ^ k - 3 * ((k : ℤ) - (b : ℤ)) - (b : ℤ) + (Nat.choose (k - b) 2 : ℤ) ≤ 0) ∧
    (4 : ℤ) - (-1) = 5 ∧ (4 : ℤ) - 1 - 3 = 0 ∧ (4 : ℤ) - 1 - 1 = 2 ∧
    [7, 8, 9, 10].map (fun k : ℕ => (Nat.choose k 2 : ℤ) - 3 * k + 4 - (-1) ^ k) = [5, 7, 14, 18] := by
  refine ⟨by decide, by decide, by norm_num, by norm_num, by norm_num, by decide⟩

/-- Room 044 (`r24_sevencap.json`, `t = 9.3`): seven signed terms summed and divided by 120 give floor `980250009056`; subtracting `fee_hi = 115412302857` gives net `864837706199`. -/
theorem sevencap_row_9300 :
    let s : ℤ := ((67358146969078892) : ℤ) + ((-76195236195049316) : ℤ) + ((-10297762725653517) : ℤ) + ((18086849690167698) : ℤ) + ((21975754173964) : ℤ) + ((1001299836563081) : ℤ) + ((142356671806011) : ℤ)
    120 * (980250009056 : ℤ) ≤ s ∧ s < 120 * 980250009056 + 120 ∧ (980250009056 : ℤ) - 115412302857 = 864837706199 ∧ (864837706199 : ℤ) > 0 := by
  decide +kernel

/-- Room 044 (`r24_sevencap.json`, `t = 9.31`): seven signed terms summed and divided by 120 give floor `747520747449`; subtracting `fee_hi = 117875404960` gives net `629645342489`. -/
theorem sevencap_row_9310 :
    let s : ℤ := ((67430575038617552) : ℤ) + ((-76344668616753836) : ℤ) + ((-10334114960091020) : ℤ) + ((18163235183075760) : ℤ) + ((22161622311534) : ℤ) + ((1009104755382220) : ℤ) + ((143409467151681) : ℤ)
    120 * (747520747449 : ℤ) ≤ s ∧ s < 120 * 747520747449 + 120 ∧ (747520747449 : ℤ) - 117875404960 = 629645342489 ∧ (629645342489 : ℤ) > 0 := by
  decide +kernel

/-- Room 044 (`r24_sevencap.json`, `t = 9.32`): seven signed terms summed and divided by 120 give floor `514827316497`; subtracting `fee_hi = 120377997548` gives net `394449318949`. -/
theorem sevencap_row_9320 :
    let s : ℤ := ((67503003108204350) : ℤ) + ((-76494246048017200) : ℤ) + ((-10370494332828314) : ℤ) + ((18239757392518535) : ℤ) + ((22348459872021) : ℤ) + ((1016944306172939) : ℤ) + ((144466392057350) : ℤ)
    120 * (514827316497 : ℤ) ≤ s ∧ s < 120 * 514827316497 + 120 ∧ (514827316497 : ℤ) - 120377997548 = 394449318949 ∧ (394449318949 : ℤ) > 0 := by
  decide +kernel

/-- Room 044 (`r24_sevencap.json`, `t = 9.33`): seven signed terms summed and divided by 120 give floor `282169530954`; subtracting `fee_hi = 122920486432` gives net `159249044522` (the main endgame net-at-9330 less `37/(120*200)` exceeds `1/20000`, and the planted `0.0052` allowance fails). -/
theorem sevencap_row_9330 :
    let s : ℤ := ((67575431177836312) : ℤ) + ((-76643968489250188) : ℤ) + ((-10406900814746795) : ℤ) + ((18316416238288055) : ℤ) + ((22536268608829) : ℤ) + ((1024818516521798) : ℤ) + ((145527446456544) : ℤ)
    120 * (282169530954 : ℤ) ≤ s ∧ s < 120 * 282169530954 + 120 ∧ (282169530954 : ℤ) - 122920486432 = 159249044522 ∧ (159249044522 : ℤ) > 0 ∧ (((159249044522 : ℤ) * 120 * 200 - 37 * 10 ^ 14) * 20000 > 120 * 200 * 10 ^ 14) ∧ (159249044522 : ℤ) * 120 * 10000 < 37 * 52 * 10 ^ 14 ∧ (159 : ℤ) * 10 ^ 14 < 159249044522 * 100000 := by
  decide +kernel

/-- Room 044 (`r24_sevencap.json`, `t = 9.34`): seven signed terms summed and divided by 120 give floor `49547210500`; subtracting `fee_hi = 125503278904` gives net `-75956068404`. -/
theorem sevencap_row_9340 :
    let s : ℤ := ((67647859247513824) : ℤ) + ((-76793835940111388) : ℤ) + ((-10443334376790160) : ℤ) + ((18393211640277114) : ℤ) + ((22725050270692) : ℤ) + ((1032727413835367) : ℤ) + ((146592630264565) : ℤ)
    120 * (49547210500 : ℤ) ≤ s ∧ s < 120 * 49547210500 + 120 ∧ (49547210500 : ℤ) - 125503278904 = -75956068404 ∧ (-75956068404 : ℤ) < 0 := by
  decide +kernel

/-- Room 044: red raw scores: `(33,33,33,33,56,56,56)/300` has all thirty mixed triples visible and raw score `402`, so the `-402[k=7]` charge is needed. -/
theorem sevencap_seven_triples :
    33 * 4 + 56 * 3 = 300 ∧ 2 * (33 + 33 + 56) < 300 ∧ 2 * (33 + 56 + 56) < 300 ∧ Nat.choose 7 3 = 35 ∧ 35 - 4 - 1 = 30 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by decide, by norm_num⟩

end Conf2Round24.Island2
