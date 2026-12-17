import Mathlib
import ConferenceNotes.Round12.Island3Cut

/-!
# Round 14, Island 1, the price of color (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Source: Exterior Zero, R13 Island 3 door note 003. Slots `i < 216` carry a red label
`1295 + 6 i` and a blue label `1297 + 6 i`. A red occupancy `x i` and a blue occupancy `y i` lie
in `[0, 1]`. Each color keeps its own class totals modulo 7, 13 and 33 (six margin families).
The overlap cost is `sum max 0 (x i + y i - 1)`.

* `corner`: `u x + v y <= max 0 u v (u + v - 5) + 5 max 0 (x + y - 1)` for `x, y` in `[0, 1]`.
* `color_lower`: the cost is at least `37 / 5`. Left side 376, maxima 339, so `5 * cost >= 37`.
* `color_price`: `37 / 5` is attained by Zero's digit tables (each digit divided by 5).

Not formalized: the identification of `37/5 = 257/35 + 2/35` with `Round13.Island3Frac` (no import,
the checker cannot see unbuilt modules), and the five-layer obstruction (40 > 37).
-/

namespace ConferenceNotes.Round14.Island1Ansible

open ConferenceNotes.Round12.Island3Cut

/-- Red flag at slot `i`: `1295 + 6 i` passes the trial test. -/
def red (i : ℕ) : ℕ := (isP (1295 + 6 * i)).toNat

/-- Blue flag at slot `i`: `1297 + 6 i` passes the trial test. -/
def blue (i : ℕ) : ℕ := (isP (1297 + 6 * i)).toNat

/-- The two flags add up to the Round 12 label count at `X = 216`. -/
theorem cnt_eq_red_add_blue : ∀ i < 216, cnt 216 i = red i + blue i := by
  unfold cnt red blue
  intro i _
  have h1 : 6 * (216 + i) - 1 = 1295 + 6 * i := by omega
  have h2 : 6 * (216 + i) + 1 = 1297 + 6 * i := by omega
  rw [h1, h2]

/-- Total of `f` over the slots in class `r` modulo `q`. -/
def clsC (f : ℕ → ℕ) (q r : ℕ) : ℕ :=
  ((Finset.range 216).filter fun i => i % q = r).sum f

/-- Real occupancies `n` whose class totals modulo `q` equal those of `f`. -/
def fitsC (n : ℕ → ℝ) (f : ℕ → ℕ) (q : ℕ) : Prop :=
  ∀ r, r < q → ((Finset.range 216).filter fun i => i % q = r).sum n = (clsC f q r : ℝ)

/-- Weighted totals depend only on the class totals. -/
theorem scoreC (n : ℕ → ℝ) (f : ℕ → ℕ) (q : ℕ) (hq : 0 < q)
    (h : fitsC n f q) (F : ℕ → ℤ) :
    (Finset.range 216).sum (fun i => (F (i % q) : ℝ) * n i) =
    (((Finset.range q).sum fun r => F r * (clsC f q r : ℤ) : ℤ) : ℝ) := by
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range 216) (g := fun i => i % q)
    (t := Finset.range q) (fun i _ => Finset.mem_range.mpr (Nat.mod_lt _ hq)), Int.cast_sum]
  apply Finset.sum_congr rfl
  intro r hr
  rw [Int.cast_mul, Int.cast_natCast, ← h r (Finset.mem_range.mp hr), Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [(Finset.mem_filter.mp hi).2]

/-- The pointwise corner inequality, checked on the two triangles cut by `x + y = 1`. -/
theorem corner (u v x y : ℝ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    u * x + v * y ≤ max 0 (max u (max v (u + v - 5))) + 5 * max 0 (x + y - 1) := by
  set b := max 0 (max u (max v (u + v - 5))) with hb
  have h0 : 0 ≤ b := le_max_left _ _
  have hu : u ≤ b := le_trans (le_max_left _ _) (le_max_right _ _)
  have hv : v ≤ b :=
    le_trans (le_trans (le_max_left _ _) (le_max_right _ _)) (le_max_right _ _)
  have huv : u + v - 5 ≤ b :=
    le_trans (le_trans (le_max_right _ _) (le_max_right _ _)) (le_max_right _ _)
  rcases le_total (x + y) 1 with h | h
  · rw [max_eq_left (by linarith : x + y - 1 ≤ 0)]
    nlinarith [mul_le_mul_of_nonneg_right hu hx0, mul_le_mul_of_nonneg_right hv hy0,
      mul_nonneg h0 (sub_nonneg.mpr h)]
  · rw [max_eq_right (by linarith : 0 ≤ x + y - 1)]
    nlinarith [mul_nonneg (sub_nonneg.mpr hy1) (sub_nonneg.mpr hu),
      mul_nonneg (sub_nonneg.mpr hx1) (sub_nonneg.mpr hv),
      mul_nonneg (sub_nonneg.mpr h) (by linarith : 0 ≤ b + 5 - (u + v))]

/-! ### Weights read from Zero's first three lines per color -/

/-- Red weights modulo 7. -/
def RA : ℕ → ℤ := fun r => [-6, 0, -3, 0, 0, 1, 0].getD r 0

/-- Red weights modulo 13. -/
def RB : ℕ → ℤ := fun r => [0, 1, 1, -5, -2, -2, 0, -4, -1, 0, 0, -2, -2].getD r 0

/-- Red weights modulo 33. -/
def RC : ℕ → ℤ := fun r =>
  [4, 4, 2, 2, 5, 2, -1, 3, 2, 4, 2, 4, 1, 0, 1, 2, 2, 0, 4, 4, 4, 3, 5, 3, 2, 3, 3, 2, -1,
    5, 5, 5, 4].getD r 0

/-- Blue weights modulo 7. -/
def BA : ℕ → ℤ := fun r => [-2, 0, -5, 0, 0, 1, 0].getD r 0

/-- Blue weights modulo 13. -/
def BB : ℕ → ℤ := fun r => [2, 3, 3, 0, 0, 0, 2, -3, 1, 2, 2, 0, 0].getD r 0

/-- Blue weights modulo 33. -/
def BC : ℕ → ℤ := fun r =>
  [2, 2, -2, 0, 3, 0, -2, 1, 0, 2, 0, 2, -1, -4, -1, 0, 0, 0, 2, 2, -1, 1, 3, 1, -2, 1, 1, 0,
    -1, 3, 3, 3, 2].getD r 0

/-- Red slot weight. -/
def uw (i : ℕ) : ℤ := RA (i % 7) + RB (i % 13) + RC (i % 33)

/-- Blue slot weight. -/
def vw (i : ℕ) : ℤ := BA (i % 7) + BB (i % 13) + BC (i % 33)

/-- The weighted class totals are 376. -/
theorem left_sum :
    (((Finset.range 7).sum fun r => RA r * (clsC red 7 r : ℤ)) +
     ((Finset.range 13).sum fun r => RB r * (clsC red 13 r : ℤ)) +
     ((Finset.range 33).sum fun r => RC r * (clsC red 33 r : ℤ))) +
    (((Finset.range 7).sum fun r => BA r * (clsC blue 7 r : ℤ)) +
     ((Finset.range 13).sum fun r => BB r * (clsC blue 13 r : ℤ)) +
     ((Finset.range 33).sum fun r => BC r * (clsC blue 33 r : ℤ))) = 376 := by
  decide +kernel

/-- The slotwise maxima sum to 339. -/
theorem max_sum :
    (Finset.range 216).sum
      (fun i => max 0 (max (uw i) (max (vw i) (uw i + vw i - 5)))) = 339 := by
  decide +kernel

/-- Six margin families force overlap cost at least `37 / 5`. -/
theorem color_lower (x y : ℕ → ℝ)
    (hx : ∀ i, i < 216 → 0 ≤ x i ∧ x i ≤ 1) (hy : ∀ i, i < 216 → 0 ≤ y i ∧ y i ≤ 1)
    (hx7 : fitsC x red 7) (hx13 : fitsC x red 13) (hx33 : fitsC x red 33)
    (hy7 : fitsC y blue 7) (hy13 : fitsC y blue 13) (hy33 : fitsC y blue 33) :
    37 / 5 ≤ (Finset.range 216).sum (fun i => max 0 (x i + y i - 1)) := by
  have hs : (Finset.range 216).sum (fun i => (uw i : ℝ) * x i + (vw i : ℝ) * y i) = 376 := by
    simp only [uw, vw, Int.cast_add, add_mul, Finset.sum_add_distrib]
    rw [scoreC x red 7 (by decide) hx7 RA, scoreC x red 13 (by decide) hx13 RB,
      scoreC x red 33 (by decide) hx33 RC, scoreC y blue 7 (by decide) hy7 BA,
      scoreC y blue 13 (by decide) hy13 BB, scoreC y blue 33 (by decide) hy33 BC]
    have h' := congrArg (fun z : ℤ => (z : ℝ)) left_sum
    push_cast at h' ⊢
    linarith
  have hm := congrArg (fun z : ℤ => (z : ℝ)) max_sum
  push_cast at hm
  have hbnd := Finset.sum_le_sum (s := Finset.range 216) (fun i hi =>
    corner (uw i) (vw i) (x i) (y i) (hx i (Finset.mem_range.mp hi)).1
      (hx i (Finset.mem_range.mp hi)).2 (hy i (Finset.mem_range.mp hi)).1
      (hy i (Finset.mem_range.mp hi)).2)
  rw [hs, Finset.sum_add_distrib, ← Finset.mul_sum, hm] at hbnd
  linarith

/-! ### Zero's digit tables: occupancy is the digit divided by 5 -/

/-- Red digits, six rows of 36 from slot 0. -/
def digR : List ℕ :=
  [0,0,1,0,0,0,0,0,3, 5,5,5,3,5,0,4,0,0, 5,3,2,0,5,5,1,1,3, 0,0,0,4,4,0,5,5,0,
   5,5,4,0,4,0,0,5,0, 3,0,0,1,0,0,0,5,5, 4,0,0,0,1,0,0,0,1, 0,5,5,3,0,0,5,0,4,
   0,5,1,0,5,0,4,0,0, 0,1,0,0,2,3,1,4,1, 4,0,5,4,0,4,5,5,0, 5,5,5,5,4,1,0,5,0,
   0,0,5,0,0,1,0,3,0, 3,5,0,0,1,5,5,4,2, 0,0,5,0,1,5,2,0,5, 0,5,0,0,1,0,0,0,5,
   0,5,0,0,1,0,2,0,5, 5,0,4,0,2,5,0,0,0, 4,0,0,0,5,4,0,1,1, 0,0,5,5,0,5,0,0,4,
   0,5,0,5,5,0,5,5,0, 0,2,5,1,0,5,2,0,5, 0,0,5,0,5,0,0,0,1, 0,0,5,0,0,0,5,5,0]

/-- Blue digits, six rows of 36 from slot 0. -/
def digB : List ℕ :=
  [5,5,0,0,5,5,0,0,2, 0,0,0,2,0,5,1,0,5, 0,5,0,2,4,0,0,4,2, 5,0,5,0,1,5,0,0,0,
   0,0,0,5,1,5,5,0,0, 2,0,5,4,5,5,0,0,0, 4,5,0,0,0,0,5,5,4, 5,0,0,5,5,0,0,5,1,
   0,0,4,5,0,2,1,0,5, 5,4,5,5,0,0,4,1,4, 0,5,0,0,0,1,0,5,0, 0,0,0,0,1,4,0,0,0,
   5,5,5,0,0,4,0,2,5, 2,0,5,5,0,0,0,0,3, 1,5,0,5,4,5,5,0,0, 0,0,0,0,4,0,5,0,0,
   5,0,0,0,4,0,0,5,0, 0,5,1,0,3,0,5,0,5, 2,0,5,5,0,0,0,4,0, 5,5,0,0,5,0,0,0,1,
   5,0,0,3,0,0,0,0,5, 0,3,0,4,0,0,3,5,0, 0,5,0,5,0,0,0,0,4, 5,5,3,5,0,0,0,0,0]

/-- Red digit at slot `i`. -/
def dR (i : ℕ) : ℕ := digR.getD i 0

/-- Blue digit at slot `i`. -/
def dB (i : ℕ) : ℕ := digB.getD i 0

/-- Each table has one digit per slot. -/
theorem dig_length : digR.length = 216 ∧ digB.length = 216 := by
  constructor <;> decide +kernel

/-- Every digit is at most 5, so each occupancy is at most 1. -/
theorem dig_bound : (∀ i < 216, dR i ≤ 5) ∧ (∀ i < 216, dB i ≤ 5) := by
  constructor <;> decide +kernel

/-- Red digit class totals are 5 times the red prime counts. -/
theorem margins_red :
    (∀ r < 7, clsC dR 7 r = 5 * clsC red 7 r) ∧
    (∀ r < 13, clsC dR 13 r = 5 * clsC red 13 r) ∧
    (∀ r < 33, clsC dR 33 r = 5 * clsC red 33 r) := by
  decide +kernel

/-- Blue digit class totals are 5 times the blue prime counts. -/
theorem margins_blue :
    (∀ r < 7, clsC dB 7 r = 5 * clsC blue 7 r) ∧
    (∀ r < 13, clsC dB 13 r = 5 * clsC blue 13 r) ∧
    (∀ r < 33, clsC dB 33 r = 5 * clsC blue 33 r) := by
  decide +kernel

/-- The paid overlap in digits is 37. -/
theorem digit_cost : (Finset.range 216).sum (fun i => dR i + dB i - 5) = 37 := by
  decide +kernel

/-- Red occupancy of the certificate. -/
noncomputable def wx (i : ℕ) : ℝ := (dR i : ℝ) / 5

/-- Blue occupancy of the certificate. -/
noncomputable def wy (i : ℕ) : ℝ := (dB i : ℝ) / 5

/-- Dividing complete digit margins by 5 gives real margins. -/
theorem fits_scaled (n : ℕ → ℝ) (d f : ℕ → ℕ) (q : ℕ) (hn : ∀ i, n i = (d i : ℝ) / 5)
    (h : ∀ r, r < q → clsC d q r = 5 * clsC f q r) : fitsC n f q := by
  intro r hr
  have h1 := h r hr
  simp only [hn]
  unfold clsC at h1 ⊢
  rw [← Finset.sum_div, ← Nat.cast_sum, h1]
  push_cast
  ring

/-- The real value of the paid overlap at slot `i`. -/
theorem overlap_digit (i : ℕ) :
    max 0 (wx i + wy i - 1) = ((dR i + dB i - 5 : ℕ) : ℝ) / 5 := by
  unfold wx wy
  rcases le_total 5 (dR i + dB i) with h | h
  · have hh : (5 : ℝ) ≤ dR i + dB i := by exact_mod_cast h
    rw [max_eq_right (by linarith), Nat.cast_sub h]
    push_cast
    ring
  · have hh : (dR i : ℝ) + dB i ≤ 5 := by exact_mod_cast h
    rw [max_eq_left (by linarith), Nat.sub_eq_zero_of_le h]
    norm_num

/-- The least overlap cost of fractional red and blue occupancies with all six margins
is exactly `37 / 5`. -/
theorem color_price :
    IsLeast {c : ℝ | ∃ x y : ℕ → ℝ,
      (∀ i, i < 216 → 0 ≤ x i ∧ x i ≤ 1) ∧ (∀ i, i < 216 → 0 ≤ y i ∧ y i ≤ 1) ∧
      fitsC x red 7 ∧ fitsC x red 13 ∧ fitsC x red 33 ∧
      fitsC y blue 7 ∧ fitsC y blue 13 ∧ fitsC y blue 33 ∧
      (Finset.range 216).sum (fun i => max 0 (x i + y i - 1)) = c} (37 / 5) := by
  constructor
  · refine ⟨wx, wy, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro i hi
      have hh : (dR i : ℝ) ≤ 5 := by exact_mod_cast dig_bound.1 i hi
      unfold wx
      constructor
      · positivity
      · linarith
    · intro i hi
      have hh : (dB i : ℝ) ≤ 5 := by exact_mod_cast dig_bound.2 i hi
      unfold wy
      constructor
      · positivity
      · linarith
    · exact fits_scaled wx dR red 7 (fun i => rfl) margins_red.1
    · exact fits_scaled wx dR red 13 (fun i => rfl) margins_red.2.1
    · exact fits_scaled wx dR red 33 (fun i => rfl) margins_red.2.2
    · exact fits_scaled wy dB blue 7 (fun i => rfl) margins_blue.1
    · exact fits_scaled wy dB blue 13 (fun i => rfl) margins_blue.2.1
    · exact fits_scaled wy dB blue 33 (fun i => rfl) margins_blue.2.2
    · simp_rw [overlap_digit]
      rw [← Finset.sum_div, ← Nat.cast_sum, digit_cost]
      norm_num
  · rintro c ⟨x, y, hx, hy, h7, h13, h33, g7, g13, g33, hc⟩
    exact le_trans (color_lower x y hx hy h7 h13 h33 g7 g13 g33) (le_of_eq hc)

end ConferenceNotes.Round14.Island1Ansible
