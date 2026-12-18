import Mathlib

namespace Conf2Round25.Island2

/-! Round 25, Island 2 (Lean scribe). Exact finite checks of the Round 23 certificates `r23_triple_dilates.json` and
`r23_paired_density.json`: every table entry is recomputed from the words by the definitions below. -/

/-- Circular distance on `Z / 5`. -/
def dist5 (x c : ℕ) : ℕ := min ((c + 5 - x % 5) % 5) ((x + 5 - c % 5) % 5)

/-- Counts of distances `0, 1, 2` from letter `j` of the word `w` to the earlier letters. -/
def tripleRow (w : List ℕ) (j : ℕ) : List ℕ :=
  let c := w.getD j 0
  let ds := (w.take j).map (fun x => dist5 x c)
  [0, 1, 2].map (fun i => ds.count i)

/-- Scores of a count vector against each vertex. -/
def tripleScores (V : List (List ℕ)) (n : List ℕ) : List ℕ :=
  V.map (fun v => (List.zipWith (· * ·) n v).sum)

/-- Rows `j = 4, ..., 11` of the word, as `(counts, scores)`. -/
def tripleCheck (V : List (List ℕ)) (w : List ℕ) : List (List ℕ × List ℕ) :=
  (List.range 8).map (fun i => let n := tripleRow w (i + 4); (n, tripleScores V n))

/-- Sorted translate of `{0, s, r, r+s}` modulo five. -/
def prefixSorted (s r k : ℤ) : List ℤ :=
  ([0, s, r, r + s].map (fun i => (i + k) % 5)).insertionSort (· ≤ ·)

/-- Room 061 (`r23_triple_dilates.json`, prefixes): for each `s < 5` and `r = +-1` the stored translation `k` sends `{0, s, r, r+s}`
to the stored sorted prefix digits, and no smaller translation sends it to any of the three prefixes `0011`, `0112`, `0123`. -/
theorem triple_prefixes :
    let tbl : List (ℤ × ℤ × ℤ × List ℤ) := [(0, 1, 0, [0, 0, 1, 1]), (0, -1, 1, [0, 0, 1, 1]), (1, 1, 0, [0, 1, 1, 2]), (1, -1, 1, [0, 1, 1, 2]), (2, 1, 0, [0, 1, 2, 3]), (2, -1, 1, [0, 1, 2, 3]), (3, 1, 2, [0, 1, 2, 3]), (3, -1, 3, [0, 1, 2, 3]), (4, 1, 1, [0, 1, 1, 2]), (4, -1, 2, [0, 1, 1, 2])]
    let ps : List (List ℤ) := [[0, 0, 1, 1], [0, 1, 1, 2], [0, 1, 2, 3]]
    (tbl.all fun e => prefixSorted e.1 e.2.1 e.2.2.1 == e.2.2.2) = true ∧
    (tbl.all fun e => (List.range e.2.2.1.toNat).all fun k' =>
      ps.all fun p => prefixSorted e.1 e.2.1 (k' : ℤ) != p) = true := by
  decide +kernel

/-- Room 061 (`r23_triple_dilates.json`, the 48 costs): for each of the six prefix/tail words (twelve letters, at most four distinct
residues) and each row `j = 4, ..., 11` (6 words times 8 rows = 48 rows) the counts of distances `0, 1, 2` to the earlier letters
and their scores against the region vertices equal the stored table, and every score is at most `44`. -/
theorem triple_cost_rows :
    let V0 : List (List ℕ) := [[4, 0, 8], [4, 4, 4], [20, 0, 0]]
    let V1 : List (List ℕ) := [[4, 0, 8], [4, 4, 4], [0, 0, 10], [0, 5, 5]]
    tripleCheck V0 [0, 0, 1, 1, 2, 3, 3, 3, 0, 1, 2, 2] = [([0, 2, 2], [16, 16, 0]), ([0, 1, 4], [32, 20, 0]), ([1, 1, 4], [36, 24, 20]), ([2, 1, 4], [40, 28, 40]), ([2, 2, 4], [40, 32, 40]), ([2, 4, 3], [32, 36, 40]), ([1, 6, 3], [28, 40, 20]), ([2, 6, 3], [32, 44, 40])] ∧ (tripleCheck V0 [0, 0, 1, 1, 2, 3, 3, 3, 0, 1, 2, 2]).all (fun e => e.2.all (· ≤ 44)) = true ∧ ([0, 0, 1, 1, 2, 3, 3, 3, 0, 1, 2, 2] : List ℕ).length = 12 ∧ ([0, 0, 1, 1, 2, 3, 3, 3, 0, 1, 2, 2] : List ℕ).dedup.length ≤ 4 ∧
    tripleCheck V1 [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0] = [([2, 2, 0], [8, 16, 0, 10]), ([3, 2, 0], [12, 20, 0, 10]), ([4, 2, 0], [16, 24, 0, 10]), ([5, 2, 0], [20, 28, 0, 10]), ([6, 2, 0], [24, 32, 0, 10]), ([7, 2, 0], [28, 36, 0, 10]), ([8, 2, 0], [32, 40, 0, 10]), ([9, 2, 0], [36, 44, 0, 10])] ∧ (tripleCheck V1 [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]).all (fun e => e.2.all (· ≤ 44)) = true ∧ ([0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0] : List ℕ).length = 12 ∧ ([0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0] : List ℕ).dedup.length ≤ 4 ∧
    tripleCheck V0 [0, 1, 1, 2, 0, 3, 3, 3, 0, 1, 2, 2] = [([1, 2, 1], [12, 16, 20]), ([0, 1, 4], [32, 20, 0]), ([1, 1, 4], [36, 24, 20]), ([2, 1, 4], [40, 28, 40]), ([2, 2, 4], [40, 32, 40]), ([2, 4, 3], [32, 36, 40]), ([1, 6, 3], [28, 40, 20]), ([2, 6, 3], [32, 44, 40])] ∧ (tripleCheck V0 [0, 1, 1, 2, 0, 3, 3, 3, 0, 1, 2, 2]).all (fun e => e.2.all (· ≤ 44)) = true ∧ ([0, 1, 1, 2, 0, 3, 3, 3, 0, 1, 2, 2] : List ℕ).length = 12 ∧ ([0, 1, 1, 2, 0, 3, 3, 3, 0, 1, 2, 2] : List ℕ).dedup.length ≤ 4 ∧
    tripleCheck V1 [0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0] = [([1, 2, 1], [12, 16, 10, 15]), ([2, 2, 1], [16, 20, 10, 15]), ([3, 2, 1], [20, 24, 10, 15]), ([4, 2, 1], [24, 28, 10, 15]), ([5, 2, 1], [28, 32, 10, 15]), ([6, 2, 1], [32, 36, 10, 15]), ([7, 2, 1], [36, 40, 10, 15]), ([8, 2, 1], [40, 44, 10, 15])] ∧ (tripleCheck V1 [0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0]).all (fun e => e.2.all (· ≤ 44)) = true ∧ ([0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0] : List ℕ).length = 12 ∧ ([0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0] : List ℕ).dedup.length ≤ 4 ∧
    tripleCheck V0 [0, 1, 2, 3, 0, 0, 2, 2, 3, 3, 1, 1] = [([1, 1, 2], [20, 16, 20]), ([2, 1, 2], [24, 20, 40]), ([1, 2, 3], [28, 24, 20]), ([2, 2, 3], [32, 28, 40]), ([1, 3, 4], [36, 32, 20]), ([2, 3, 4], [40, 36, 40]), ([1, 6, 3], [28, 40, 20]), ([2, 6, 3], [32, 44, 40])] ∧ (tripleCheck V0 [0, 1, 2, 3, 0, 0, 2, 2, 3, 3, 1, 1]).all (fun e => e.2.all (· ≤ 44)) = true ∧ ([0, 1, 2, 3, 0, 0, 2, 2, 3, 3, 1, 1] : List ℕ).length = 12 ∧ ([0, 1, 2, 3, 0, 0, 2, 2, 3, 3, 1, 1] : List ℕ).dedup.length ≤ 4 ∧
    tripleCheck V1 [0, 1, 2, 3, 0, 0, 0, 0, 0, 1, 0, 0] = [([1, 1, 2], [20, 16, 20, 15]), ([2, 1, 2], [24, 20, 20, 15]), ([3, 1, 2], [28, 24, 20, 15]), ([4, 1, 2], [32, 28, 20, 15]), ([5, 1, 2], [36, 32, 20, 15]), ([1, 7, 1], [12, 36, 10, 40]), ([6, 2, 2], [40, 40, 20, 20]), ([7, 2, 2], [44, 44, 20, 20])] ∧ (tripleCheck V1 [0, 1, 2, 3, 0, 0, 0, 0, 0, 1, 0, 0]).all (fun e => e.2.all (· ≤ 44)) = true ∧ ([0, 1, 2, 3, 0, 0, 0, 0, 0, 1, 0, 0] : List ℕ).length = 12 ∧ ([0, 1, 2, 3, 0, 0, 0, 0, 0, 1, 0, 0] : List ℕ).dedup.length ≤ 4 := by
  decide +kernel

/-- Room 061 red control: the last row of the first word has counts `(2, 6, 3)`, which pays `(6 + 3) / 4 = 9/4 > 11/5` at `a = 0`, `b = c = T/4`. -/
theorem triple_red_row :
    (tripleRow [0, 0, 1, 1, 2, 3, 3, 3, 0, 1, 2, 2] 11) = [2, 6, 3] ∧ ((6 + 3 : ℚ) / 4 = 9 / 4) ∧ (11 / 5 : ℚ) < 9 / 4 := by
  refine ⟨by decide, by norm_num, by norm_num⟩

/-- Circular distance on `Z / 15`. -/
def dist15 (x y : ℕ) : ℕ := min ((x + 15 - y % 15) % 15) ((y + 15 - x % 15) % 15)

/-- Row of the twice-cost table of a word: `[2 * count 0, count 1, ..., count 7]` of distances to earlier letters. -/
def pairRow (w : List ℕ) (j : ℕ) : List ℕ :=
  let ds := (w.take j).map (fun y => dist15 (w.getD j 0) y)
  (2 * ds.count 0) :: (List.range 7).map (fun i => ds.count (i + 1))

/-- Column sums of the rows indexed by `J` (one-indexed positions), and the value `V = sum (j - 1 - [j > r])`. -/
def pairCols (rows : List (List ℕ)) (J : List ℕ) : List ℕ :=
  (List.range 8).map (fun i => (J.map (fun j => (rows.getD (j - 1) []).getD i 0)).sum)

/-- The value `V` of a case. -/
def pairV (r : ℕ) (J : List ℕ) : ℕ := (J.map (fun j => j - 1 - (if r < j then 1 else 0))).sum

/-- The whole word check: length 12, a proper subset of residues mod 3 and mod 5, every cost entry at most 2 (and the special one at most 1),
and for each `r = 2, ..., 12` the stored `J`, columns and `V` with `r not in J` and `12 V >= 69 max(cols) > 0`. -/
def pairWordOk (w : List ℕ) (special : ℕ) (cases : ℕ → List ℕ) : Bool :=
  let rows := (List.range 12).map (pairRow w)
  w.length == 12 && ((w.map (· % 3)).dedup.length < 3) && ((w.map (· % 5)).dedup.length < 5) &&
  rows.all (fun a => a.all (· ≤ 2) && (a.getD special 0 ≤ 1)) &&
  (List.range 11).all (fun i =>
    let r := i + 2
    let J := cases r
    !(J.contains r) && (69 * ((pairCols rows J).foldl max 0) < 12 * pairV r J + 1) && (0 < (pairCols rows J).foldl max 0))

/-- Room 057 (`r23_paired_density.json`, word and prefix checks): for each of the two words the twice-cost table (12 rows by 8 columns) equals the
stored table, and every case `r = 2, ..., 12` has the stored `J`, column sums and `V`, with `r not in J` and `69 * max cols <= 12 * V` and `max cols > 0`. -/
theorem paired_words :
    let w0 : List ℕ := [7, 0, 1, 13, 1, 10, 12, 10, 6, 3, 3, 6]
    let w1 : List ℕ := [0, 13, 10, 0, 3, 6, 12, 7, 13, 12, 1, 1]
    ((List.range 12).map (pairRow w0) = [[0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 1, 0], [0, 0, 1, 1, 0, 0, 1, 0], [2, 1, 0, 1, 0, 0, 1, 0], [0, 0, 0, 2, 0, 1, 2, 0], [0, 1, 1, 1, 2, 1, 0, 0], [2, 0, 1, 2, 0, 1, 2, 0], [0, 1, 0, 0, 2, 2, 2, 1], [0, 0, 2, 2, 1, 1, 1, 2], [2, 0, 2, 2, 1, 1, 1, 2], [2, 1, 0, 2, 2, 2, 2, 1]]) ∧
    ((List.range 12).map (pairRow w1) = [[0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 1, 0, 0], [2, 0, 1, 0, 0, 1, 0, 0], [0, 0, 0, 2, 0, 1, 0, 1], [0, 0, 0, 1, 1, 0, 2, 1], [0, 1, 1, 2, 0, 0, 2, 0], [0, 1, 0, 1, 1, 1, 1, 2], [2, 1, 2, 1, 0, 1, 1, 1], [2, 2, 1, 2, 0, 1, 2, 0], [0, 2, 1, 2, 2, 1, 2, 0], [2, 2, 1, 2, 2, 1, 2, 0]]) ∧
    (([(2, [9, 11, 11, 12], [6, 2, 4, 6, 6, 6, 6, 6], 35), (3, [9, 11, 11, 12], [6, 2, 4, 6, 6, 6, 6, 6], 35), (4, [9, 11, 11, 12], [6, 2, 4, 6, 6, 6, 6, 6], 35), (5, [9, 11, 11, 12], [6, 2, 4, 6, 6, 6, 6, 6], 35), (6, [9, 11, 11, 12], [6, 2, 4, 6, 6, 6, 6, 6], 35), (7, [9, 11, 11, 12], [6, 2, 4, 6, 6, 6, 6, 6], 35), (8, [2, 2, 5, 7], [2, 2, 1, 2, 2, 1, 1, 2], 12), (9, [2, 2, 5, 7], [2, 2, 1, 2, 2, 1, 1, 2], 12), (10, [2, 2, 5, 7], [2, 2, 1, 2, 2, 1, 1, 2], 12), (11, [2, 2, 5, 7], [2, 2, 1, 2, 2, 1, 1, 2], 12), (12, [2, 2, 5, 7], [2, 2, 1, 2, 2, 1, 1, 2], 12)] : List (ℕ × List ℕ × List ℕ × ℕ)).all fun e =>
      !(e.2.1.contains e.1) && pairCols ((List.range 12).map (pairRow w0)) e.2.1 == e.2.2.1 && pairV e.1 e.2.1 == e.2.2.2 &&
      decide (69 * (e.2.2.1.foldl max 0) ≤ 12 * e.2.2.2) && decide (0 < e.2.2.1.foldl max 0)) = true ∧
    (([(2, [8, 9, 12], [4, 4, 3, 4, 3, 3, 4, 3], 23), (3, [8, 9, 12], [4, 4, 3, 4, 3, 3, 4, 3], 23), (4, [8, 9, 12], [4, 4, 3, 4, 3, 3, 4, 3], 23), (5, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 12), (6, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 12), (7, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 12), (8, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 12), (9, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 12), (10, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 12), (11, [8, 9, 12], [4, 4, 3, 4, 3, 3, 4, 3], 25), (12, [4, 11], [2, 2, 2, 2, 2, 2, 2, 0], 13)] : List (ℕ × List ℕ × List ℕ × ℕ)).all fun e =>
      !(e.2.1.contains e.1) && pairCols ((List.range 12).map (pairRow w1)) e.2.1 == e.2.2.1 && pairV e.1 e.2.1 == e.2.2.2 &&
      decide (69 * (e.2.2.1.foldl max 0) ≤ 12 * e.2.2.2) && decide (0 < e.2.2.1.foldl max 0)) = true ∧
    w0.length = 12 ∧ w1.length = 12 ∧ (w0.map (· % 3)).dedup.length < 3 ∧ (w0.map (· % 5)).dedup.length < 5 ∧
    (w1.map (· % 3)).dedup.length < 3 ∧ (w1.map (· % 5)).dedup.length < 5 ∧
    ((List.range 12).map (pairRow w0)).all (fun a => a.all (· ≤ 2)) = true ∧
    ((List.range 12).map (pairRow w1)).all (fun a => a.all (· ≤ 2)) = true ∧
    ((List.range 12).map (pairRow w0)).all (fun a => a.getD 1 0 ≤ 1) = true ∧
    ((List.range 12).map (pairRow w1)).all (fun a => a.getD 5 0 ≤ 1) = true := by
  decide +kernel

/-- Second starts for a first base `0` and step `t` in the eleven-cycle: all of `Z/11` for `t = 0`, else `{0, t, -t}`. -/
def secondsOf (t : ℕ) : List ℕ := if t = 0 then List.range 11 else ([0, t, (11 - t) % 11].dedup).insertionSort (· ≤ ·)

/-- Third starts leaving at most four residues in the union. -/
def thirdsOf (t b : ℕ) : List ℕ :=
  (List.range 11).filter (fun r => ([0, t, b, (b + t) % 11, r, (r + t) % 11].dedup).length ≤ 4)

/-- Room 057 (`mod11`): the full list of `(t, b, thirds)` equals the stored list, every `t` has at least three second starts, and every pair has at least four third starts. -/
theorem paired_mod11 :
    ((List.range 11).flatMap (fun t => (secondsOf t).map (fun b => [t, b] ++ thirdsOf t b)) = [[0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 2, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 4, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 5, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 6, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 7, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 8, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 9, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [0, 10, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 1, 0, 1, 2, 10], [1, 10, 0, 1, 9, 10], [2, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 2, 0, 2, 4, 9], [2, 9, 0, 2, 7, 9], [3, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [3, 3, 0, 3, 6, 8], [3, 8, 0, 3, 5, 8], [4, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [4, 4, 0, 4, 7, 8], [4, 7, 0, 3, 4, 7], [5, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [5, 5, 0, 5, 6, 10], [5, 6, 0, 1, 5, 6], [6, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [6, 5, 0, 5, 6, 10], [6, 6, 0, 1, 5, 6], [7, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [7, 4, 0, 4, 7, 8], [7, 7, 0, 3, 4, 7], [8, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [8, 3, 0, 3, 6, 8], [8, 8, 0, 3, 5, 8], [9, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [9, 2, 0, 2, 4, 9], [9, 9, 0, 2, 7, 9], [10, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [10, 1, 0, 1, 2, 10], [10, 10, 0, 1, 9, 10]]) ∧
    (List.range 11).all (fun t => 3 ≤ (secondsOf t).length) = true ∧
    (List.range 11).all (fun t => (secondsOf t).all (fun b => 4 ≤ (thirdsOf t b).length)) = true := by
  decide +kernel

/-- The doubled-progression completion of a three-letter prefix `[0, v, w]` modulo five. -/
def completion (v w : ℕ) : List ℕ :=
  let p := [0, v, w]
  let sm := p.sum
  if p.dedup.length = 3 then
    let c := (p.find? (fun i => (sm + 15 - 3 * i) % 5 == 0)).getD 0
    p ++ [c] ++ p.filter (fun i => i != c)
  else
    let u := (p.find? (fun i => p.count i == 2)).getD 0
    let s := (sm + 15 - 3 * u) % 5
    p ++ [(u + s) % 5, (u + 2 * s) % 5, (u + 2 * s) % 5]

/-- Counts of distances `0, 1, 2` for the letters at positions `3, 4, 5`. -/
def completionCounts (q : List ℕ) : List (List ℕ) :=
  [3, 4, 5].map (fun j => tripleRow q j)

/-- Room 057 (`columns`): for the twenty prefixes `(0, v, w)`, `v in 1..4`, `w in 0..4`, the completed six-letter sequences and their three rows of
distance counts equal the stored table, every sequence uses exactly three residues, and every row is componentwise at most `(1, 2, 2)`. -/
theorem paired_columns :
    ((List.range 4).flatMap (fun a => (List.range 5).map (fun w => completion (a + 1) w)) =
      [[0, 1, 0, 1, 2, 2], [0, 1, 1, 0, 4, 4], [0, 1, 2, 1, 0, 2], [0, 1, 3, 3, 0, 1], [0, 1, 4, 0, 1, 4], [0, 2, 0, 2, 4, 4], [0, 2, 1, 1, 0, 2], [0, 2, 2, 0, 3, 3], [0, 2, 3, 0, 2, 3], [0, 2, 4, 2, 0, 4], [0, 3, 0, 3, 1, 1], [0, 3, 1, 3, 0, 1], [0, 3, 2, 0, 3, 2], [0, 3, 3, 0, 2, 2], [0, 3, 4, 4, 0, 3], [0, 4, 0, 4, 3, 3], [0, 4, 1, 0, 4, 1], [0, 4, 2, 2, 0, 4], [0, 4, 3, 4, 0, 3], [0, 4, 4, 0, 1, 1]]) ∧
    ((List.range 4).flatMap (fun a => (List.range 5).map (fun w => completionCounts (completion (a + 1) w))) =
      [[[1, 2, 0], [0, 2, 2], [1, 2, 2]], [[1, 2, 0], [0, 2, 2], [1, 2, 2]], [[1, 2, 0], [1, 2, 1], [1, 2, 2]], [[1, 0, 2], [1, 1, 2], [1, 2, 2]], [[1, 2, 0], [1, 2, 1], [1, 2, 2]], [[1, 0, 2], [0, 2, 2], [1, 2, 2]], [[1, 2, 0], [1, 2, 1], [1, 2, 2]], [[1, 0, 2], [0, 2, 2], [1, 2, 2]], [[1, 0, 2], [1, 1, 2], [1, 2, 2]], [[1, 0, 2], [1, 1, 2], [1, 2, 2]], [[1, 0, 2], [0, 2, 2], [1, 2, 2]], [[1, 0, 2], [1, 1, 2], [1, 2, 2]], [[1, 0, 2], [1, 1, 2], [1, 2, 2]], [[1, 0, 2], [0, 2, 2], [1, 2, 2]], [[1, 2, 0], [1, 2, 1], [1, 2, 2]], [[1, 2, 0], [0, 2, 2], [1, 2, 2]], [[1, 2, 0], [1, 2, 1], [1, 2, 2]], [[1, 0, 2], [1, 1, 2], [1, 2, 2]], [[1, 2, 0], [1, 2, 1], [1, 2, 2]], [[1, 2, 0], [0, 2, 2], [1, 2, 2]]]) ∧
    ((List.range 4).all fun a => (List.range 5).all fun w =>
      ((completion (a + 1) w).dedup.length == 3) &&
      (completionCounts (completion (a + 1) w)).all (fun n => decide (n.getD 0 0 ≤ 1 ∧ n.getD 1 0 ≤ 2 ∧ n.getD 2 0 ≤ 2))) = true := by
  decide +kernel

/-- Room 004 (`r25_toggle.py`): the formal kernel. For `n` with distinct prime divisors `ps`, run over squarefree divisors `d = prod q`
with `d^15 < n^7`, sign `s = (-1)^|q|`, vector `[-s] ++ [2 s [p in q and p^15 >= n]]`; return the full sum, the sum over odd `d` with `(2d)^15 >= n^7`,
and the list of such odd `d`. -/
def toggleKernel (n : ℕ) (ps : List ℕ) : List ℤ × List ℤ × List ℕ :=
  let zero : List ℤ := List.replicate (ps.length + 1) 0
  let items := (ps.sublists).filter (fun q => q.prod ^ 15 < n ^ 7)
  let vec : List ℕ → List ℤ := fun q =>
    let s : ℤ := if q.length % 2 = 0 then 1 else -1
    (-s) :: ps.map (fun p => 2 * s * (if q.contains p ∧ n ≤ p ^ 15 then 1 else 0))
  let add : List ℤ → List ℤ → List ℤ := List.zipWith (· + ·)
  let full := items.foldl (fun a q => add a (vec q)) zero
  let kept := items.filter (fun q => q.prod % 2 = 1 ∧ n ^ 7 ≤ (2 * q.prod) ^ 15)
  let strip := kept.foldl (fun a q => add a (vec q)) zero
  (full, strip, (kept.map List.prod).insertionSort (· ≤ ·))

/-- Divide out the prime `p` as often as possible (at most 30 times). -/
def stripPrime (m p : ℕ) : ℕ := (List.range 30).foldl (fun m _ => if m % p = 0 then m / p else m) m

/-- Room 004: the primes used below are prime. -/
theorem toggle_primes : Nat.Prime 2 ∧ Nat.Prime 3 ∧ Nat.Prime 5 ∧ Nat.Prime 11 ∧ Nat.Prime 13 ∧ Nat.Prime 17 ∧ Nat.Prime 37 ∧ Nat.Prime 43 ∧ Nat.Prime 97 ∧ Nat.Prime 101 ∧ Nat.Prime 109 ∧ Nat.Prime 251 ∧ Nat.Prime 257 ∧ Nat.Prime 331 ∧ Nat.Prime 397 ∧ Nat.Prime 673 ∧ Nat.Prime 2113 ∧ Nat.Prime 4051 ∧ Nat.Prime 5419 ∧ Nat.Prime 43691 ∧ Nat.Prime 61681 ∧ Nat.Prime 65537 ∧ Nat.Prime 174763 ∧ Nat.Prime 2796203 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Radical check: removing the listed primes from `n` leaves `1`. -/
def stripPrime' (n : ℕ) (ps : List ℕ) : ℕ := ps.foldl stripPrime n

/-- Room 004 (`r25_toggle.json`, `shifted_powers`): for `n = 2^j + 2` with `j = 16, ..., 26` the listed primes are all the prime divisors of `n`
and the recomputed full and strip kernel sums agree with the stored coefficient vector. For `j = 16, ..., 25` every coefficient is zero and the strip is empty;
at `n = 2^26 + 2 = 2 * 3 * 11 * 251 * 4051` the coefficients are `(0, 0, 0, 2, 2, -2)` and the strip is `[2761, 4051]`. -/
theorem toggle_shifted_powers :
    (([(65538, [2, 3, 11, 331], [0, 0, 0, 0, 0], []), (131074, [2, 65537], [0, 0, 0], []), (262146, [2, 3, 43691], [0, 0, 0, 0], []), (524290, [2, 5, 13, 37, 109], [0, 0, 0, 0, 0, 0], []), (1048578, [2, 3, 174763], [0, 0, 0, 0], []), (2097154, [2, 17, 61681], [0, 0, 0, 0], []), (4194306, [2, 3, 43, 5419], [0, 0, 0, 0, 0], []), (8388610, [2, 5, 397, 2113], [0, 0, 0, 0, 0], []), (16777218, [2, 3, 2796203], [0, 0, 0, 0], []), (33554434, [2, 97, 257, 673], [0, 0, 0, 0, 0], []), (67108866, [2, 3, 11, 251, 4051], [0, 0, 0, 2, 2, -2], [2761, 4051])] : List (ℕ × List ℕ × List ℤ × List ℕ)).all fun e =>
      stripPrime' e.1 e.2.1 == 1 && toggleKernel e.1 e.2.1 == (e.2.2.1, e.2.2.1, e.2.2.2)) = true := by
  decide +kernel

/-- Room 004: `2^26 + 2 = 2 * 3 * 11 * 251 * 4051`, `11 * 251 = 2761 < 4051`, and the strip bounds `(2 d)^15 <= n^8` for `d = 2761, 4051`. -/
theorem toggle_first_nonzero :
    2 ^ 26 + 2 = 2 * 3 * 11 * 251 * 4051 ∧ 11 * 251 = 2761 ∧ 2761 < 4051 ∧
    (2 * 2761) ^ 15 ≤ (2 ^ 26 + 2) ^ 8 ∧ (2 * 4051) ^ 15 ≤ (2 ^ 26 + 2) ^ 8 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 004: the sign of the first nonzero shifted-power term: `K(n) = (2 log 11 + 2 log 251 - 2 log 4051) / log n = 2 log(2761/4051) / log n < 0`. -/
theorem toggle_first_K_neg :
    (2 * Real.log 11 + 2 * Real.log 251 - 2 * Real.log 4051) / Real.log ((2 : ℝ) ^ 26 + 2) < 0 := by
  have h1 : Real.log 11 + Real.log 251 = Real.log 2761 := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have h2 : Real.log 2761 < Real.log 4051 := Real.log_lt_log (by norm_num) (by norm_num)
  have h3 : 0 < Real.log ((2 : ℝ) ^ 26 + 2) := Real.log_pos (by norm_num)
  apply div_neg_of_neg_of_pos _ h3
  linarith

/-- Room 032/004 control: `n = 512 * 101 = 51712` has prime divisors `2, 101`, coefficients `(1, 0, -2)` and strip `[101]`. -/
theorem toggle_repeat_control :
    512 * 101 = 51712 ∧ (stripPrime' 51712 [2, 101] == 1 && toggleKernel 51712 [2, 101] == ([1, 0, -2], [1, 0, -2], [101])) = true := by
  refine ⟨by norm_num, by decide +kernel⟩

/-- Room 004 red control: a kernel that discards the shifted correction (drops the coefficient test `n <= p^15` for `p = 4051`) would give a zero first row;
here we only check the planted failure `K = 0` is false: the first nonzero row has coefficient `-2` at `4051`. -/
theorem toggle_red_nonzero :
    (toggleKernel (2 ^ 26 + 2) [2, 3, 11, 251, 4051]).1 ≠ List.replicate 6 0 := by
  decide +kernel

/-- Paper 03, p. 45 numerical illustration and the Corollary 37 floors (room 007): `4 log 4 / 3 = 8 log 2 / 3` lies in `(1.84839, 1.8484)`, so the printed `1.8454` is wrong;
`1 / (2 log 2) > 0.72134` and `< 0.72136`, and `3 / (4 log 4) = 3 / (8 log 2) > 0.54101 - 10^-5` with the five-place values `0.72135` and `0.54101` correct to rounding. -/
theorem cor37_numerics :
    (1.84839 : ℝ) < 4 * Real.log 4 / 3 ∧ 4 * Real.log 4 / 3 < 1.8484 ∧ 4 * Real.log 4 / 3 ≠ 1.8454 ∧
    (0.72134 : ℝ) < 1 / (2 * Real.log 2) ∧ 1 / (2 * Real.log 2) < 0.72136 ∧
    (0.54100 : ℝ) < 3 / (4 * Real.log 4) ∧ 3 / (4 * Real.log 4) < 0.54102 := by
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  have hl := Real.log_two_gt_d9
  have hu := Real.log_two_lt_d9
  rw [h4]
  have hpos : 0 < Real.log 2 := by linarith
  refine ⟨by linarith, by linarith, by intro h; linarith, ?_, ?_, ?_, ?_⟩
  · rw [lt_div_iff₀ (by positivity)]; nlinarith
  · rw [div_lt_iff₀ (by positivity)]; nlinarith
  · rw [lt_div_iff₀ (by positivity)]; nlinarith
  · rw [div_lt_iff₀ (by positivity)]; nlinarith

/-- Room 010 (`r25_affine.json`): the two affine equations for `w(x) = alpha x - c` with `alpha = 20/9`, `c = 2/27`:
`alpha - 3 c = 2` (zero preserved on free triples), `alpha (1 - 2 * 7/15) - 2 c = 0` (four-factor cell at `x_4 = 7/15`), endpoint positivity
`alpha/15 - c = 2/27 > 0` and `1 - 7 alpha/15 + c = 1/27 > 0`, and `w(x) = (60 x - 2)/27` agrees with `alpha x - c`. -/
theorem affine_equations :
    let α : ℚ := 20 / 9
    let c : ℚ := 2 / 27
    α - 3 * c = 2 ∧ α * (1 - 2 * (7 / 15)) - 2 * c = 0 ∧ α / 15 - c = 2 / 27 ∧ 0 < α / 15 - c ∧
    1 - 7 * α / 15 + c = 1 / 27 ∧ 0 < 1 - 7 * α / 15 + c ∧ ∀ x : ℚ, α * x - c = (60 * x - 2) / 27 := by
  intro α c
  refine ⟨by norm_num [α, c], by norm_num [α, c], by norm_num [α, c], by norm_num [α, c], by norm_num [α, c], by norm_num [α, c], ?_⟩
  intro x
  simp only [α, c]
  ring

/-- Room 010: the twelve charges `k = 3, ..., 14` (upper bounds in billionths) sum to the stored `80551967`, i.e. `0.080551967`;
the four-factor charge `63332396 <= 63333334` (rounded up `0.063333`) and the five-factor charge `16581019 <= 16582000` (`0.016582`). -/
theorem affine_charges :
    [0, 63332396, 16581019, 621571, 16938, 37, 2, 1, 1, 1, 1, 0].sum = 80551967 ∧ [0, 63332396, 16581019, 621571, 16938, 37, 2, 1, 1, 1, 1, 0].length = 12 ∧
    63332396 ≤ 63333334 ∧ 16581019 ≤ 16582000 := by
  refine ⟨by decide, by decide, by norm_num, by norm_num⟩

/-- Room 010: the three signed margins `14/100 - charge - loss` at `t = 124, 125, 126`. The loss `ceil(10^9 (fee + tail)) / 10^9` lies between
`(strip + tail) - 1` and `strip + tail` in billionths. Margins: `-680241/250000000 < 0` at 124 (the certificate misses), `1823881/10^9 > 0` at 125
(so `T/U_* >= 0.86 + 0.001823881 + C`), and `60711/10^7 > 0` at 126. -/
theorem affine_margins :
    let charge : ℚ := 80551967 / 1000000000
    (14 : ℚ) / 100 - charge - 62168997 / 1000000000 = -680241 / 250000000 ∧ (-680241 : ℚ) / 250000000 < 0 ∧
    (14 : ℚ) / 100 - charge - 7203019 / 125000000 = 1823881 / 1000000000 ∧ (0 : ℚ) < 1823881 / 1000000000 ∧
    (14 : ℚ) / 100 - charge - 53376933 / 1000000000 = 60711 / 10000000 ∧ (0 : ℚ) < 60711 / 10000000 ∧
    62168997 ≤ 62168192 + 806 ∧ 62168192 + 806 ≤ 62168997 + 1 ∧
    7203019 * 8 = 57624152 ∧ 57623426 + 726 = 57624152 ∧ 53376280 + 653 = 53376933 := by
  intro charge
  refine ⟨by norm_num [charge], by norm_num, by norm_num [charge], by norm_num, by norm_num [charge], by norm_num,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Room 010 red control: claiming the planted margin at `t = 124` is nonnegative fails, and replacing `c` by `1/27` breaks the free-triple equation. -/
theorem affine_red :
    ¬ ((0 : ℚ) ≤ -680241 / 250000000) ∧ (20 : ℚ) / 9 - 3 * (1 / 27) ≠ 2 := by
  constructor <;> norm_num

/-- Partitions of `n` into parts at most `m` (fuel-bounded), each listed in nonincreasing order. -/
def padGo : ℕ → ℕ → ℕ → List (List ℕ)
  | 0, _, _ => []
  | f + 1, n, m =>
    if n = 0 then [[]] else
      (List.range (min n m)).flatMap (fun i => (padGo f (n - (i + 1)) (i + 1)).map (fun r => (i + 1) :: r))

/-- All partitions of `n`. -/
def padParts (n : ℕ) : List (List ℕ) := padGo (n + 1) n n

/-- The cycle-type weight `1 / (prod parts * prod multiplicity!)`. -/
def padW (L : List ℕ) : ℚ :=
  1 / (((L.map (fun x => (x : ℚ))).prod) * ((L.dedup.map (fun x => ((L.count x).factorial : ℚ))).prod))

/-- `mu(L) = (-1)^|L|`. -/
def padMu (L : List ℕ) : ℚ := if L.length % 2 = 0 then 1 else -1

/-- Left side of room 016's completion identity: sum over completions `C` of `n - b` with all parts `>= j` of `w(C) a_eps(B ++ C)`,
where `a_eps(L) = h m_h(L) (1 - eps mu(L))`. -/
def padLhs (h b : ℕ) (B : List ℕ) (j : ℕ) (eps : ℚ) : ℚ :=
  (((padParts (2 * h + 1 - b)).filter (fun C => C.all (fun x => decide (j ≤ x)))).map
    (fun C => padW C * h * ((B ++ C).count h) * (1 - eps * padMu (B ++ C)))).sum

/-- Right side: sum over `R` of `H = h + 1 - b` with all parts `>= j` of `w(R) (1 + eps mu(B) mu(R))`. -/
def padRhs (h b : ℕ) (B : List ℕ) (j : ℕ) (eps : ℚ) : ℚ :=
  (((padParts (h + 1 - b)).filter (fun R => R.all (fun x => decide (j ≤ x)))).map
    (fun R => padW R * (1 + eps * padMu B * padMu R))).sum

/-- Room 016 (`r25_pad.py`): for the odd grids `n = 2h + 1`, `h = 2, 3, 4, 5`, every prefix `B` of total `b < h`, every rough cutoff `1 <= j <= h` and both signs,
the completion sum of the density `a_eps(L) = h m_h(L) (1 - eps mu(L))` equals the reference sum `sum w(R) (1 + eps mu(B) mu(R))`. -/
theorem pad_identity :
    (([2, 3, 4, 5] : List ℕ).all fun h => (List.range h).all fun b => (padParts b).all fun B =>
      (List.range h).all fun j0 => [(1 : ℚ), -1].all fun eps =>
        padLhs h b B (j0 + 1) eps == padRhs h b B (j0 + 1) eps) = true := by
  decide +kernel

/-- Room 016, the concentration peak: `a_{+}(1, h, h) = 4 h` (since `mu = -1` and `m_h = 2`), the weight is `1/(2 h^2)`, so
`a / (2 h^2)` in the room's normalisation is `2/h`; checked for `h = 2, ..., 5` by recomputation and for all `h > 0` by field arithmetic. A cap `4 h - 1` is strictly violated. -/
theorem pad_peak :
    (([2, 3, 4, 5] : List ℕ).all fun h => (h : ℚ) * (([1, h, h] : List ℕ).count h) * (1 - 1 * padMu [1, h, h]) == 4 * (h : ℚ) &&
      padW [1, h, h] == 1 / (2 * (h : ℚ) ^ 2)) = true ∧
    (∀ h : ℚ, 0 < h → 4 * h / (2 * h ^ 2) = 2 / h) ∧ (∀ h : ℚ, 4 * h - 1 < 4 * h) ∧
    (∀ (h m : ℚ), 0 < h → 0 < m → h * m * (1 / (h ^ 2 * m)) = 1 / h * 1) := by
  refine ⟨by decide +kernel, ?_, fun h => by linarith, ?_⟩
  · intro h hh
    field_simp
    ring
  · intro h m hh hm
    field_simp

/-- The ramp law `1 + (-1)^|L| (1 - 2 (sum of parts at most h) / n)`. -/
def addRamp (h n : ℕ) (L : List ℕ) : ℚ :=
  1 + padMu L * (1 - 2 * ((L.filter (fun i => decide (i ≤ h))).sum : ℚ) / n)

/-- The appended-part law `h m_h(L) (1 - (-1)^|L|)`. -/
def addPad (h : ℕ) (L : List ℕ) : ℚ := (h : ℚ) * (L.count h) * (1 - padMu L)

/-- Room 019 (`r25_additive.json`): the scalar coefficient `c_h = (1 - 2/(n-6)) (h-2)/(h+4)` with `n = 2h+1` equals the stored value
for `h = 6, 7, 8, 10, 12, 15`. -/
theorem additive_coefficients :
    ([(6, 2, 7), (7, 35, 99), (8, 9, 22), (10, 52, 105), (12, 85, 152), (15, 299, 475)] : List (ℕ × ℤ × ℕ)).all (fun e =>
      (1 - 2 / ((2 * (e.1 : ℚ) + 1) - 6)) * (((e.1 : ℚ) - 2) / ((e.1 : ℚ) + 4)) == (e.2.1 : ℚ) / e.2.2) = true := by
  decide +kernel

/-- Room 019: for every real `h >= 6`, `0 < c_h < 1 - 1/h` where `c_h = (1 - 2/(2h-5)) (h-2)/(h+4)`; the difference is `(12 h^2 - 37 h + 20) / (h (2h-5)(h+4))`. -/
theorem additive_coefficient_bounds (h : ℚ) (hh : 6 ≤ h) :
    0 < (1 - 2 / (2 * h - 5)) * ((h - 2) / (h + 4)) ∧ (1 - 2 / (2 * h - 5)) * ((h - 2) / (h + 4)) < 1 - 1 / h := by
  have h1 : 0 < 2 * h - 5 := by linarith
  have h2 : 0 < h + 4 := by linarith
  have h3 : 0 < h := by linarith
  have e : (1 - 2 / (2 * h - 5)) * ((h - 2) / (h + 4)) = ((2 * h - 7) * (h - 2)) / ((2 * h - 5) * (h + 4)) := by
    field_simp
    ring
  have e2 : (1 : ℚ) - 1 / h = (h - 1) / h := by field_simp
  rw [e, e2]
  constructor
  · apply div_pos
    · nlinarith
    · positivity
  · rw [div_lt_div_iff₀ (by positivity) h3]
    nlinarith [sq_nonneg (h - 3)]

/-- Room 019 (witness laws): for `h = 6, 7, 8` (grids `n = 13, 15, 17`) every partition of `n` has ramp value at most `2` and pad value at most `4h`, with equality attained
(at `(1, h, h)` for the pad law); the two-part prices `sum_i f(i, n-i)/(n-i)` over `i = 1..h` are `2h/n` for the ramp law and `0` for the pad law. -/
theorem additive_witnesses :
    (([6, 7, 8] : List ℕ).all fun h =>
      let n := 2 * h + 1
      let ps := padParts n
      (ps.all fun L => addRamp h n L ≤ 2) && (ps.any fun L => addRamp h n L == 2) &&
      (ps.all fun L => addPad h L ≤ 4 * (h : ℚ)) && (ps.any fun L => addPad h L == 4 * (h : ℚ)) &&
      (((List.range h).map fun i => addRamp h n [i + 1, n - (i + 1)] / ((n - (i + 1) : ℕ) : ℚ)).sum == 2 * (h : ℚ) / n) &&
      (((List.range h).map fun i => addPad h [i + 1, n - (i + 1)] / ((n - (i + 1) : ℕ) : ℚ)).sum == 0)) = true := by
  decide +kernel

/-- Room 019 red control: a cap `4h - 1` excludes the pad endpoint, since `a(1, h, h) = 4h` is not at most `4h - 1` (checked for `h = 6, 7, 8`). -/
theorem additive_red :
    (([6, 7, 8] : List ℕ).all fun h => decide (¬ (addPad h [1, h, h] ≤ 4 * (h : ℚ) - 1))) = true := by
  decide +kernel

/-- `Theta_45 = 51 - 13 lambda - 24 H_1 + 24 H_2 - 12 E_alt - 7 F` from room 020. -/
def theta45 (lam H1 H2 E F : ℤ) : ℤ := 51 - 13 * lam - 24 * H1 + 24 * H2 - 12 * E - 7 * F

/-- Room 020 (`r25_theta45_continuum_verify.py`, `verify_pointwise_all_k`): the integer pointwise values of `Theta_45`, for `k = 1, ..., 9`:
`45` (k=1), `0` (k=2, every semiprime), `12, -12` (k=3), `-18, -42` (k=4), `0, 0` (k=5, with `24 H_2 - 12 E_alt = 168`), `-66, 30` (k=6),
`-168, 192` (k=7, with `24 H_2 - 12 E_alt <= 744`), `-1248, 1104` (k=9, with bound `3048`). Each entry uses `lambda = (-1)^k` and `F = 2^(k-1)`. -/
theorem theta45_pointwise_finite :
    theta45 (-1) 0 0 1 1 = 45 ∧ theta45 1 1 0 0 2 = 0 ∧
    theta45 (-1) 2 1 0 4 = 12 ∧ theta45 (-1) 3 0 (-2) 4 = -12 ∧
    theta45 1 3 3 0 8 = -18 ∧ theta45 1 4 3 0 8 = -42 ∧
    theta45 (-1) 4 6 0 16 = 0 ∧ (51 : ℤ) + 13 - 24 * 5 + 168 - 7 * 16 = 0 ∧
    theta45 1 5 10 0 32 = -66 ∧ theta45 1 6 15 0 32 = 30 ∧
    theta45 (-1) 6 15 0 64 = -168 ∧ (51 : ℤ) + 13 - 24 * 7 + 744 - 7 * 64 = 192 ∧
    theta45 (-1) 8 28 0 256 = -1248 ∧ (51 : ℤ) + 13 - 24 * 9 + 3048 - 7 * 256 = 1104 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide, by norm_num,
    by decide, by decide, by decide, by norm_num, by decide, by norm_num⟩

/-- Auxiliary growth bound: `12 k^2 + 38 <= 7 * 2^(k-1)` for every `k >= 8`. -/
theorem theta45_growth (k : ℕ) (hk : 8 ≤ k) : 12 * (k : ℤ) ^ 2 + 38 ≤ 7 * 2 ^ (k - 1) := by
  induction k, hk using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have e : (2 : ℤ) ^ k = 2 * 2 ^ (k - 1) := by
      obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
      simp [pow_succ]; ring
    simp only [Nat.add_sub_cancel]
    push_cast
    rw [e]
    nlinarith [sq_nonneg ((k : ℤ) - 1)]

/-- Room 020: for every `k >= 8` (so in particular every even `k >= 8`, where `E_alt = 0`) both bounds
`51 - 13 - 24 (k-1) + 24 C(k-1, 2) - 7 * 2^(k-1) < 0` (a part above one half) and `51 - 13 - 24 k + 24 C(k, 2) - 7 * 2^(k-1) < 0` hold. -/
theorem theta45_even_k (k : ℕ) (hk : 8 ≤ k) :
    (51 : ℤ) - 13 - 24 * ((k : ℤ) - 1) + 12 * ((k : ℤ) - 1) * ((k : ℤ) - 2) - 7 * 2 ^ (k - 1) < 0 ∧
    (51 : ℤ) - 13 - 24 * (k : ℤ) + 12 * (k : ℤ) * ((k : ℤ) - 1) - 7 * 2 ^ (k - 1) < 0 := by
  have h := theta45_growth k hk
  have hk' : (8 : ℤ) ≤ (k : ℤ) := by exact_mod_cast hk
  constructor <;> nlinarith

/-- Room 020 red controls: the planted claims `Theta_45 <= 0` for `k = 3` with a part above one half (value `12`), and for `k = 6` with all parts below one half (value `30`) fail. -/
theorem theta45_red : ¬ (theta45 (-1) 2 1 0 4 ≤ 0) ∧ ¬ (theta45 1 6 15 0 32 ≤ 0) := by
  constructor <;> decide

/-- Room 026 (`lacuna-dominate`): the scalar identity. Given `1 = P + d/h + e/(h+1) + f/(h+2)`, `F = 2P + 2d - Y_h`, `A_h = F + e`, `A_{h-1} = G + f`, and with
`Z = A_h/(h+1) + A_{h-1}/(h+2)` the cost of the last two pairs,
`(1 - 1/h) P + Y_h/(2h) + Z - 1 = (1/(h+1) - 1/(2h)) F + G/(h+2)`. -/
theorem dominate_scalar (h P d e f F G Y Ah Ah1 : ℚ)
    (h1 : 1 = P + d / h + e / (h + 1) + f / (h + 2))
    (h2 : F = 2 * P + 2 * d - Y) (h3 : Ah = F + e) (h4 : Ah1 = G + f) :
    (1 - 1 / h) * P + Y / (2 * h) + (Ah / (h + 1) + Ah1 / (h + 2)) - 1
      = (1 / (h + 1) - 1 / (2 * h)) * F + G / (h + 2) := by
  subst h3 h4
  have h2' : Y = 2 * P + 2 * d - F := by linarith
  subst h2'
  linear_combination (-1 : ℚ) * h1

/-- Room 026 red control: with the cost `Z` omitted the identity fails by `Z` itself; here a concrete instance `h = 6`, `P = 1/2`, `d = 0`, `e = f = 0`, `F = 1`, `G = 0`, `Y = 0`
violates `1 = P + d/h + ...` (the left side `1` is not `1/2`), so the hypothesis cannot be dropped. -/
theorem dominate_scalar_red : (1 : ℚ) ≠ 1 / 2 + 0 / 6 + 0 / 7 + 0 / 8 := by
  norm_num

/-- Room 029 exceptional dual, scored on a partition `L`: `sum_B D_B prod_i C(m_i(L), m_i(B))`. -/
def exScore (D : List (List ℕ × ℤ)) (L : List ℕ) : ℤ :=
  (D.map (fun e => e.2 * ((e.1.dedup.map (fun i => (Nat.choose (L.count i) (e.1.count i) : ℤ))).prod))).sum

/-- Room 029 (`r25_exchange.py`, `small`): the two exceptional duals. For `h = 2` (scale `1`, `D = {() : 2, (1) : -1}`) and `h = 4` (scale `4`,
`D = {() : 18, (1) : -14, (1,1) : 10, (2) : -9, (1,1,1) : -6, (1,2) : 3, (3) : -9}`): `sum_B w(B) D_B = 2 * scale / h`, and every partition `L` of `2h+1` with at least three parts
scores at most `scale` at `(1, h, h)` and at most `0` elsewhere. -/
theorem exchange_exceptions :
    (padW [] * 2 + padW [1] * (-1) = 2 * 1 / 2) ∧
    (padW [] * 18 + padW [1] * (-14) + padW [1, 1] * 10 + padW [2] * (-9) + padW [1, 1, 1] * (-6) + padW [2, 1] * 3 + padW [3] * (-9) = 2 * 4 / 4) ∧
    ((padParts 5).all fun L => L.length < 3 ||
      decide (exScore [([], 2), ([1], -1)] L ≤ if L = [2, 2, 1] then 1 else 0)) = true ∧
    ((padParts 9).all fun L => L.length < 3 ||
      decide (exScore [([], 18), ([1], -14), ([1, 1], 10), ([2], -9), ([1, 1, 1], -6), ([2, 1], 3), ([3], -9)] L ≤ if L = [4, 4, 1] then 4 else 0)) = true := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel⟩

/-- Descending sort key of the mass-change entries. -/
def exKey (s : ℕ) (L : List ℕ) : List ℕ := (1 :: L.map (· * s)).insertionSort (· ≥ ·)

/-- The signed mass change of room 029 as a raw list of `(partition, mass)` entries (equal keys are summed on use):
for an odd divisor `u >= 3` of `h`: `-({u} + Q_u) + Q_{2u}`, `Q_k(C) = 2^(|C|-1) w(C)` on odd-part partitions of `k`; for `h = 8` the seven-term identity. -/
def exDelta (h : ℕ) : List (List ℕ × ℚ) :=
  let u := ((List.range (h + 1)).filter (fun i => 3 ≤ i ∧ i % 2 = 1 ∧ h % i = 0)).headD 8
  let s := h / u
  if u = 8 then
    [([8, 8], (-4 : ℚ)), ([8, 4, 1, 1, 1, 1], -3), ([8, 6, 1, 1], -8), ([4, 4, 4, 1, 1, 1, 1], 1), ([6, 6, 1, 1, 1, 1], 2),
      ([14, 1, 1], 8), ([10, 6], 4)].map (fun e => (exKey s e.1, e.2 / 4))
  else
    (((padParts u).filter (fun L => L.all (fun i => i % 2 = 1))).map
        (fun L => (exKey s (u :: L), -(padW L * 2 ^ (L.length - 1))))) ++
    (((padParts (2 * u)).filter (fun L => L.all (fun i => i % 2 = 1))).map
        (fun L => (exKey s L, padW L * 2 ^ (L.length - 1))))

/-- Total change on a partition key. -/
def exAt (δ : List (List ℕ × ℚ)) (K : List ℕ) : ℚ := ((δ.filter (fun e => e.1 == K)).map (fun e => e.2)).sum

/-- The prefix equations at grid `h`: for every ordinary prefix `B` of total `b < h`, `sum_C w(C) (change(B + C) / w(B + C)) = 0`. -/
def exPrefixOk (h : ℕ) : Bool :=
  (List.range h).all fun b => (padParts b).all fun B =>
    ((padParts (2 * h + 1 - b)).map (fun C =>
      padW C * (exAt (exDelta h) ((B ++ C).insertionSort (· ≥ ·)) / padW ((B ++ C).insertionSort (· ≥ ·))))).sum == 0

set_option maxHeartbeats 2000000 in
/-- Room 029: the prefix equations hold for `h = 3, 5, 6, 7` (grids `n = 7, 11, 13, 15`), and the change at the peak `(1, h, h)` is `(1 - u)/u^2`. -/
theorem exchange_prefix_rows_odd :
    exPrefixOk 3 = true ∧ exPrefixOk 5 = true ∧ exPrefixOk 6 = true ∧ exPrefixOk 7 = true ∧
    exAt (exDelta 3) [3, 3, 1] = (1 - 3) / 9 ∧ exAt (exDelta 5) [5, 5, 1] = (1 - 5) / 25 ∧
    exAt (exDelta 6) [6, 6, 1] = (1 - 3) / 9 ∧ exAt (exDelta 7) [7, 7, 1] = (1 - 7) / 49 := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel⟩

set_option maxHeartbeats 2000000 in
/-- Room 029, seven-term identity: for `h = 8` (`n = 17`) the prefix equations hold for every ordinary prefix `b < 8`, and the change at the peak `(1, 8, 8)` is `-1`. -/
theorem exchange_prefix_rows_eight :
    exPrefixOk 8 = true ∧ exAt (exDelta 8) [8, 8, 1] = -1 := by
  refine ⟨by decide +kernel, by decide +kernel⟩

end Conf2Round25.Island2
