import Mathlib
import ConferenceNotes.Round06.Island2
import ConferenceNotes.Round10.Island2

/-!
# Round 11, Island 2 (Paper D tightening): live file of Tessera-Kernel (`littlewood-9`)

Status: live, 2026-12-15. Folds in the three Symposium 2 drafts (`Symposium02/QaBTail.lean`,
`QaBMix.lean`) and adds the `N = 0` count, the `3/7` tail, and the level arithmetic of the
`23/54` and `3/7` routes. Table programs are not in this file (no `#eval`).
Lean proves inequalities and identities between exponents. It proves no sieve estimate.
-/

namespace ConferenceNotes.Round11.Island2

/-! ## 1. Tails, for every real `q` -/

/-- The `-0.7 q` tail of `round-10/island-2/room/015`. -/
noncomputable def tail07 (i q A w Z : ℝ) : ℝ :=
  8 + (6 / 5 * i - 14 / 5) * q - A - 3 * w - 2 * Z - min (2 * i) 4 * max (q - A) 0

/-- The `-0.7 q` tail is at most `-1/5` for every real `q >= 1`, `A >= 1`, `max(A,q) >= 8`. -/
theorem tail07_le {i q A w Z : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 1 ≤ q) (hA : 1 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h8 : 8 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 3 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tail07 i q A w Z ≤ -1 / 5 := by
  unfold tail07
  have h8' : 8 ≤ A ∨ 8 ≤ q := by
    rcases le_max_iff.mp h8 with h | h
    · exact Or.inl h
    · exact Or.inr h
  rcases hi with rfl | rfl | rfl | rfl | rfl
  · norm_num; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · have hm := h3 rfl
    norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]
      rw [min_eq_right (by linarith)] at hm
      rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]
      rw [min_eq_left (by linarith)] at hm
      rcases h8' with h | h <;> linarith
  · have hm := h4 rfl
    subst hm
    norm_num
    rcases le_total (q - w) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith

/-- The `alpha = 1/2` tail of Chime `034`. -/
noncomputable def tailHalf (i q A w Z : ℝ) : ℝ :=
  8 + (i - 2) * q - A - 3 * w - 2 * Z - min (2 * i) 4 * max (q - A) 0

/-- The `alpha = 1/2` tail is at most `0` for every real `q >= 0`, `A >= 0`, `max(A,q) >= 8`. -/
theorem tailHalf_le {i q A w Z : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 0 ≤ q) (hA : 0 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h8 : 8 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 3 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tailHalf i q A w Z ≤ 0 := by
  unfold tailHalf
  have h8' : 8 ≤ A ∨ 8 ≤ q := by
    rcases le_max_iff.mp h8 with h | h
    · exact Or.inl h
    · exact Or.inr h
  rcases hi with rfl | rfl | rfl | rfl | rfl
  · norm_num; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · have hm := h3 rfl
    norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]
      rw [min_eq_right (by linarith)] at hm
      rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]
      rw [min_eq_left (by linarith)] at hm
      rcases h8' with h | h <;> linarith
  · have hm := h4 rfl
    subst hm
    norm_num
    rcases le_total (q - w) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith

/-- The tail of Void-Lattice-16 `039` at equal `(I + N)/2` weights, principal vertices `i > 0`:
`6 + i q/2 - 2A - 2w - 2Z - 2 min(i, 2)(q - A)_+`. -/
noncomputable def tail37 (i q A w Z : ℝ) : ℝ :=
  6 + i * q / 2 - 2 * A - 2 * w - 2 * Z - 2 * min i 2 * max (q - A) 0

/-- For `i = 1, 2, 3, 4` the `039` tail is at most `6 - max(A, q)`, with the extra inputs
`min(A,q) <= 2w + 2Z` at `i = 3` and `w = A` at `i = 4`. -/
theorem tail37_le {i q A w Z : ℝ} (hi : i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 0 ≤ q) (hA : 0 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z)
    (h3 : i = 3 → min A q ≤ 2 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tail37 i q A w Z ≤ 6 - max A q := by
  unfold tail37
  rcases hi with rfl | rfl | rfl | rfl
  · norm_num
    rcases le_total q A with hc | hc
    · rw [max_eq_right (by linarith : q - A ≤ 0), max_eq_left hc]; linarith
    · rw [max_eq_left (by linarith : 0 ≤ q - A), max_eq_right hc]; linarith
  · norm_num
    rcases le_total q A with hc | hc
    · rw [max_eq_right (by linarith : q - A ≤ 0), max_eq_left hc]; linarith
    · rw [max_eq_left (by linarith : 0 ≤ q - A), max_eq_right hc]; linarith
  · have hm := h3 rfl
    norm_num
    rcases le_total q A with hc | hc
    · rw [max_eq_right (by linarith : q - A ≤ 0), max_eq_left hc]
      rw [min_eq_right hc] at hm
      linarith
    · rw [max_eq_left (by linarith : 0 ≤ q - A), max_eq_right hc]
      rw [min_eq_left hc] at hm
      linarith
  · have hm := h4 rfl
    norm_num
    rcases le_total q A with hc | hc
    · rw [max_eq_right (by linarith : q - A ≤ 0), max_eq_left hc]; linarith
    · rw [max_eq_left (by linarith : 0 ≤ q - A), max_eq_right hc]; linarith

/-- Hence the `039` tail is nonpositive once `max(A, q) >= 6`. -/
theorem tail37_nonpos {i q A w Z : ℝ} (hi : i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 0 ≤ q) (hA : 0 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h6 : 6 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 2 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tail37 i q A w Z ≤ 0 := by
  have := tail37_le hi hq hA hw hZ h3 h4
  linarith

/-- Red witness: the bound `6 - max(A, q)` is attained at `i = 1`, `q = A = 0`, so `5 - max(A, q)`
fails, and the tail is positive below the threshold `max(A, q) >= 6`. -/
theorem tail37_sharp : tail37 1 0 0 0 0 = 6 - max 0 0 := by
  unfold tail37
  norm_num

/-! ## 2. The `F`-mix of Chime `034` for arbitrary convex weights -/

/-- A convex combination of three values above `R` stays above `R`. -/
theorem convex_gt {a b c x y z R : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hs : a + b + c = 1) (hx : R < x) (hy : R < y) (hz : R < z) :
    R < a * x + b * y + c * z := by
  have ht : R < min x (min y z) := lt_min hx (lt_min hy hz)
  have h1 : a * min x (min y z) ≤ a * x :=
    mul_le_mul_of_nonneg_left (min_le_left _ _) ha
  have h2 : b * min x (min y z) ≤ b * y :=
    mul_le_mul_of_nonneg_left (le_trans (min_le_right _ _) (min_le_left _ _)) hb
  have h3 : c * min x (min y z) ≤ c * z :=
    mul_le_mul_of_nonneg_left (le_trans (min_le_right _ _) (min_le_right _ _)) hc
  have h4 : a * min x (min y z) + b * min x (min y z) + c * min x (min y z) = min x (min y z) := by
    rw [← add_mul, ← add_mul, hs, one_mul]
  linarith

/-- For any convex weights, `min(max(A,F,M), max(M,I), max(M,N))` is at most
`max(a.(A,I,N), b.(F,I,N), M)`. -/
theorem min_max_mix_F (A F I N M a1 a2 a3 b1 b2 b3 : ℝ)
    (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (ha3 : 0 ≤ a3) (has : a1 + a2 + a3 = 1)
    (hb1 : 0 ≤ b1) (hb2 : 0 ≤ b2) (hb3 : 0 ≤ b3) (hbs : b1 + b2 + b3 = 1) :
    min (max A (max F M)) (min (max M I) (max M N)) ≤
      max (a1 * A + a2 * I + a3 * N) (max (b1 * F + b2 * I + b3 * N) M) := by
  by_contra h
  rw [not_le, lt_min_iff, lt_min_iff] at h
  obtain ⟨h1, h2, h3⟩ := h
  set R := max (a1 * A + a2 * I + a3 * N) (max (b1 * F + b2 * I + b3 * N) M) with hR
  have hM : M ≤ R := le_trans (le_max_right _ _) (le_max_right _ _)
  have hAc : a1 * A + a2 * I + a3 * N ≤ R := le_max_left _ _
  have hBc : b1 * F + b2 * I + b3 * N ≤ R :=
    le_trans (le_max_left _ _) (le_max_right _ _)
  have hI : R < I := by
    rcases lt_max_iff.mp h2 with h | h
    · exact absurd h (not_lt.mpr hM)
    · exact h
  have hN : R < N := by
    rcases lt_max_iff.mp h3 with h | h
    · exact absurd h (not_lt.mpr hM)
    · exact h
  rcases lt_max_iff.mp h1 with h | h
  · have := convex_gt ha1 ha2 ha3 has h hI hN
    linarith
  · rcases lt_max_iff.mp h with h' | h'
    · have := convex_gt hb1 hb2 hb3 hbs h' hI hN
      linarith
    · exact absurd h' (not_lt.mpr hM)

/-! ## 3. The `N = 0` step and its count (Glint `038`, Golfer `052`) -/

/-- `A x y = B (x + y)` gives `(A x - B)(A y - B) = B^2`, in any commutative ring. -/
theorem n_zero_square {R : Type*} [CommRing R] {A B x y : R}
    (h : A * x * y = B * (x + y)) :
    (A * x - B) * (A * y - B) = B ^ 2 := by
  linear_combination A * h

/-- The converse over a domain when `A != 0`. -/
theorem n_zero_square_iff {R : Type*} [CommRing R] [IsDomain R] {A B x y : R} (hA : A ≠ 0) :
    A * x * y = B * (x + y) ↔ (A * x - B) * (A * y - B) = B ^ 2 := by
  constructor
  · intro h; exact n_zero_square h
  · intro h
    have h1 : A * (A * x * y - B * (x + y)) = 0 := by linear_combination h
    rcases mul_eq_zero.mp h1 with h0 | h0
    · exact absurd h0 hA
    · linear_combination h0

/-- A solution determines a divisor of `B^2`: `A x - B` divides `B^2`. -/
theorem n_zero_dvd {R : Type*} [CommRing R] {A B x y : R}
    (h : A * x * y = B * (x + y)) : (A * x - B) ∣ B ^ 2 :=
  Dvd.intro (A * y - B) (n_zero_square h)

/-- The map `(x, y) -> A x - B` is injective on the solutions, for `A, B != 0` in a domain.
No coprimality or reduction of `A / B` is needed. -/
theorem n_zero_inj {R : Type*} [CommRing R] [IsDomain R] {A B : R} (hA : A ≠ 0) (hB : B ≠ 0) :
    Set.InjOn (fun p : R × R => A * p.1 - B) {p | A * p.1 * p.2 = B * (p.1 + p.2)} := by
  intro p hp q hq h
  have hp' := n_zero_square hp
  have hq' := n_zero_square hq
  have h' : A * p.1 - B = A * q.1 - B := h
  have hx : p.1 = q.1 := by
    have h0 : A * (p.1 - q.1) = 0 := by linear_combination h'
    rcases mul_eq_zero.mp h0 with h1 | h1
    · exact absurd h1 hA
    · exact sub_eq_zero.mp h1
  have hd : A * q.1 - B ≠ 0 := by
    intro h0
    rw [hx, h0, zero_mul] at hp'
    exact hB ((pow_eq_zero_iff (by norm_num : (2 : ℕ) ≠ 0)).mp hp'.symm)
  have hy : p.2 = q.2 := by
    rw [hx] at hp'
    have h0 : (A * q.1 - B) * (A * (p.2 - q.2)) = 0 := by linear_combination hp' - hq'
    rcases mul_eq_zero.mp h0 with h1 | h1
    · exact absurd h1 hd
    · rcases mul_eq_zero.mp h1 with h2 | h2
      · exact absurd h2 hA
      · exact sub_eq_zero.mp h2
  exact Prod.ext hx hy

/-- Count: if `D` is a finite set containing every divisor of `B^2`, then any finite set of
solutions has at most `|D|` elements. In `F_3[T]` the divisors of `B^2` are two unit multiples
of each monic divisor, so `|D| = 2 tau(B^2)`. That last count is not in Lean. -/
theorem n_zero_card {R : Type*} [CommRing R] [IsDomain R] [DecidableEq R] {A B : R}
    (hA : A ≠ 0) (hB : B ≠ 0) (T : Finset (R × R))
    (hT : ∀ p ∈ T, A * p.1 * p.2 = B * (p.1 + p.2))
    (D : Finset R) (hD : ∀ d, d ∣ B ^ 2 → d ∈ D) : T.card ≤ D.card := by
  apply Finset.card_le_card_of_injOn (fun p : R × R => A * p.1 - B)
  · intro p hp
    exact hD _ (n_zero_dvd (hT p hp))
  · exact Set.InjOn.mono (fun p hp => hT p hp) (n_zero_inj hA hB)

/-- Over `F_3[T]`, any finite set `Dm` of monic polynomials containing the monic divisors of
`B^2` gives at most `2 |Dm|` solutions. This is the `2 tau(B^2)` of Golfer `052` with `tau`
any upper bound for the number of monic divisors: the two units `1, -1` of `F_3` account for
the factor `2`. -/
theorem n_zero_card_F3 {A B : Polynomial (ZMod 3)} (hA : A ≠ 0) (hB : B ≠ 0)
    (T : Finset (Polynomial (ZMod 3) × Polynomial (ZMod 3)))
    (hT : ∀ p ∈ T, A * p.1 * p.2 = B * (p.1 + p.2))
    (Dm : Finset (Polynomial (ZMod 3)))
    (hDm : ∀ m, m.Monic → m ∣ B ^ 2 → m ∈ Dm) : T.card ≤ 2 * Dm.card := by
  classical
  have hB2 : B ^ 2 ≠ 0 := pow_ne_zero 2 hB
  have key : T.card ≤ (Dm ∪ Dm.image (fun m : Polynomial (ZMod 3) => -m)).card := by
    apply n_zero_card hA hB T hT
    intro d hd
    have hd0 : d ≠ 0 := by
      rintro rfl
      exact hB2 (zero_dvd_iff.mp hd)
    have hc0 : d.leadingCoeff ≠ 0 := Polynomial.leadingCoeff_ne_zero.mpr hd0
    have h12 : ∀ c : ZMod 3, c ≠ 0 → c = 1 ∨ c = -1 := by decide
    rcases h12 _ hc0 with hc | hc
    · exact Finset.mem_union_left _ (hDm d hc hd)
    · have hm : (-d).Monic := by
        show (-d).leadingCoeff = 1
        rw [Polynomial.leadingCoeff_neg, hc]; norm_num
      have hmem : -d ∈ Dm := hDm (-d) hm ((neg_dvd).mpr hd)
      exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨-d, hmem, neg_neg d⟩)
  calc T.card ≤ (Dm ∪ Dm.image (fun m : Polynomial (ZMod 3) => -m)).card := key
    _ ≤ Dm.card + (Dm.image (fun m : Polynomial (ZMod 3) => -m)).card :=
        Finset.card_union_le _ _
    _ ≤ Dm.card + Dm.card :=
        Nat.add_le_add_left
          (Finset.card_image_le (s := Dm) (f := fun m : Polynomial (ZMod 3) => -m)) _
    _ = 2 * Dm.card := by ring

/-- The case `A = 0`: solutions are `(x, -x)`, so a finite solution set with first coordinates
in `V` has at most `|V|` elements. This is the zero-sum case of Golfer `052`. -/
theorem n_zero_A_zero {R : Type*} [CommRing R] [IsDomain R] {B : R} (hB : B ≠ 0)
    (T : Finset (R × R)) (V : Finset R)
    (hT : ∀ p ∈ T, (0 : R) * p.1 * p.2 = B * (p.1 + p.2))
    (hV : ∀ p ∈ T, p.1 ∈ V) : T.card ≤ V.card := by
  classical
  have hsum : ∀ p ∈ T, p.2 = -p.1 := by
    intro p hp
    have h := hT p hp
    have h0 : B * (p.1 + p.2) = 0 := by rw [← h]; ring
    rcases mul_eq_zero.mp h0 with h1 | h1
    · exact absurd h1 hB
    · linear_combination h1
  apply Finset.card_le_card_of_injOn (fun p : R × R => p.1)
  · intro p hp
    exact hV p hp
  · intro p hp q hq h
    have h' : p.1 = q.1 := h
    exact Prod.ext h' (by rw [hsum p hp, hsum q hq, h'])

/-- All cases together: for `B != 0`, any finite solution set over `F_3[T]` with first
coordinates in `V` has at most `2 |Dm| + |V|` elements, whether or not `A = 0`. -/
theorem n_zero_card_all {A B : Polynomial (ZMod 3)} (hB : B ≠ 0)
    (T : Finset (Polynomial (ZMod 3) × Polynomial (ZMod 3)))
    (hT : ∀ p ∈ T, A * p.1 * p.2 = B * (p.1 + p.2))
    (V : Finset (Polynomial (ZMod 3))) (hV : ∀ p ∈ T, p.1 ∈ V)
    (Dm : Finset (Polynomial (ZMod 3)))
    (hDm : ∀ m, m.Monic → m ∣ B ^ 2 → m ∈ Dm) : T.card ≤ 2 * Dm.card + V.card := by
  by_cases hA : A = 0
  · subst hA
    have := n_zero_A_zero hB T V hT hV
    omega
  · have := n_zero_card_F3 hA hB T hT Dm hDm
    omega

/-! ## 4. Level arithmetic of the `23/54` and `3/7` routes -/

/-- `beta = 17m/10` gives `23/54` (Chime `034`). -/
theorem level_17_10 {m : ℝ} (hm : 0 < m) :
    ConferenceNotes.Round06.Island2.level m (17 / 10 * m) = 23 / 54 := by
  unfold ConferenceNotes.Round06.Island2.level
  have h1 : (7 * m / 2 - 17 / 10 * m) = 9 / 5 * m := by ring
  have h2 : (4 * m - 17 / 10 * m) = 23 / 10 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-- `beta = 7m/4` gives `3/7` (Void-Lattice-16 `039`). -/
theorem level_7_4 {m : ℝ} (hm : 0 < m) :
    ConferenceNotes.Round06.Island2.level m (7 / 4 * m) = 3 / 7 := by
  unfold ConferenceNotes.Round06.Island2.level
  have h1 : (7 * m / 2 - 7 / 4 * m) = 7 / 4 * m := by ring
  have h2 : (4 * m - 7 / 4 * m) = 9 / 4 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-- The diagonal cap (Glint `053`): `beta + m <= 9m/2 - beta` iff `beta <= 7m/4`. -/
theorem diagonal_cap (m β : ℝ) : β + m ≤ 9 / 2 * m - β ↔ β ≤ 7 / 4 * m := by
  constructor <;> intro h <;> linarith

/-- Void-Lattice-16 `039`: the reference `beta + 7m/2` meets `7m - beta` exactly at `7m/4`. -/
theorem ref_a_7_4 (m β : ℝ) : β + 7 / 2 * m ≤ 7 * m - β ↔ β ≤ 7 / 4 * m := by
  constructor <;> intro h <;> linarith

/-- Void-Lattice-16 `039`: the reference `4m + 5 beta/7` meets `7m - beta` exactly at `7m/4`. -/
theorem ref_b_7_4 (m β : ℝ) : 4 * m + 5 * β / 7 ≤ 7 * m - β ↔ β ≤ 7 / 4 * m := by
  constructor <;> intro h <;> linarith

/-- Chime `034`, branch 1a: `1.5 beta + 2.75 m <= 7m - beta` iff `beta <= 17m/10`. -/
theorem global_1a_17_10 (m β : ℝ) : 3 / 2 * β + 11 / 4 * m ≤ 7 * m - β ↔ β ≤ 17 / 10 * m := by
  constructor <;> intro h <;> linarith

/-- Bill 3 allowance of Chime `034`: `3m/beta - 1 = 13/17` at `beta = 17m/10`. -/
theorem bill3_allow_13_17 {m : ℝ} (hm : 0 < m) : 3 * m / (17 / 10 * m) - 1 = 13 / 17 := by
  field_simp
  ring

/-! ## 5. The local entry of `039`, for all `q` -/

open ConferenceNotes.Round10.Island2 (zFun)

/-- The `i = 3` input of `039` (Chime `003`, Part 3(b)): `min(A, q) <= 2(A - e) + 2 z`.
Round 10 proved the weaker form with `3(A - e)` (`principal_pay`). -/
theorem principal_pay2 {A q e : ℤ} (hA : 1 ≤ A) (hq : 0 ≤ q) (he0 : 0 ≤ e) (heA : e ≤ A) :
    min A q ≤ 2 * (A - e) + 2 * zFun A q e := by
  unfold zFun
  split_ifs <;> omega

/-- `z >= 0`: the first entry of the maximum is `0` or `1`. -/
theorem z_nonneg (A q e : ℤ) : 0 ≤ zFun A q e := by
  unfold zFun
  split_ifs <;> omega

/-- The bad-prime exponent `p = max(q + 1 - f - A + e - 2z, 0)` of the dictionary. -/
def pLoc (A q f e : ℤ) : ℤ := max (q + 1 - f - A + e - 2 * zFun A q e) 0

/-- The constant `C` in 70ths: `70 + 35 (A mod 2)` at `f = 0`, and `70 (2 - f)` otherwise. -/
def cLoc (A f : ℤ) : ℤ := if f = 0 then 70 + 35 * (A % 2) else 70 * (2 - f)

/-- `p <= q` at every vertex, for `q >= 1`. -/
theorem p_le_q {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) : pLoc A q f e ≤ q := by
  unfold pLoc zFun
  split_ifs <;> omega

/-- The local entry `X` of `039` in 70ths, with the weight `jt` on `j = 1_{p > 0}`
(`jt = 35` is the printed `j/2`, `jt = 0` drops it). -/
def xLocJ (jt A q f e : ℤ) : ℤ :=
  let z := zFun A q e
  let p := pLoc A q f e
  let rho := (q + e - p) % 2
  let u := max p rho
  let ind : ℤ := if p > 0 then 1 else 0
  cLoc A f - 140 * e - 140 * z +
    max (70 * (u - q - z) - jt * ind) (max (-70 * q) (-50 * q - 140 * p - 140 * z))

/-- Chime `003`, Part 3(b), first bullet, for every `q >= 1`: every branch of `X` is at most
`C - 2e - 2z`, with no `+0.5` constant loss. It holds even with `j/2` dropped. -/
theorem xLocJ_le {jt A q f e : ℤ} (hjt : 0 ≤ jt) (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (he0 : 0 ≤ e) (heA : e ≤ A) :
    xLocJ jt A q f e ≤ cLoc A f - 140 * e - 140 * zFun A q e := by
  have hp := p_le_q hA hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  unfold xLocJ
  simp only []
  split_ifs <;> omega

/-- With `j/2` kept (`jt = 35`), a vertex with `p >= 1` gains `1/2`: `X <= C - 2e - 2z - 1/2`. -/
theorem xLocJ_le_neg {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (he0 : 0 ≤ e) (heA : e ≤ A) (hpos : 0 < pLoc A q f e) :
    xLocJ 35 A q f e ≤ cLoc A f - 140 * e - 140 * zFun A q e - 35 := by
  have hp := p_le_q hA hq hf he0 heA
  have hz0 := z_nonneg A q e
  unfold xLocJ
  simp only []
  split_ifs <;> omega

/-- The `A = 1`, `f = 0`, `e = (1,0,0,0)` row with all `X` (`l = 0`), for every `q >= 1`:
the sum of the four `X` entries is at most `-1/2` (`-35` in 70ths). Chime `003` Part 3(b),
last bullet. -/
theorem a1_sum_le {q : ℤ} (hq : 1 ≤ q) :
    xLocJ 35 1 q 0 1 + 3 * xLocJ 35 1 q 0 0 ≤ -35 := by
  have hz1 : zFun 1 q 1 = 1 := by unfold zFun; split_ifs <;> omega
  have hz0 : zFun 1 q 0 = 0 := by unfold zFun; split_ifs <;> omega
  have hp1 : pLoc 1 q 0 1 = q - 1 := by unfold pLoc; rw [hz1]; omega
  have hp0 : pLoc 1 q 0 0 = q := by unfold pLoc; rw [hz0]; omega
  have hx1 : xLocJ 35 1 q 0 1 ≤ -245 := by
    simp only [xLocJ, cLoc, hz1, hp1]
    split_ifs <;> omega
  have hx0 : xLocJ 35 1 q 0 0 ≤ 70 := by
    simp only [xLocJ, cLoc, hz0, hp0]
    split_ifs <;> omega
  omega

/-! ### The `A = 1` row of void-lattice-16 `013`, in 210ths, for every `q` -/

/-- `C` in 210ths. -/
def cLoc2 (A f : ℤ) : ℤ := if f = 0 then 210 + 105 * (A % 2) else 210 * (2 - f)

/-- `j_* = 1_{A = q = 1, e = 0}` of `013`. -/
def jStar (A q e : ℤ) : ℤ := if A = 1 ∧ q = 1 ∧ e = 0 then 1 else 0

/-- `X = C - 2e - 2z + max{u - q - j_* a - z, -q, -2p - 2z}` in 210ths, with weight `jw`
on `j_*` (`jw = 70` is `a = 1/3`). -/
def xJ2 (jw A q f e : ℤ) : ℤ :=
  let z := zFun A q e
  let p := pLoc A q f e
  let rho := (q + e - p) % 2
  let u := max p rho
  cLoc2 A f - 420 * e - 420 * z +
    max (210 * (u - q - z) - jw * jStar A q e) (max (-210 * q) (-420 * p - 420 * z))

/-- `Y = C + q/2 - 2p - 4e - 4z` in 210ths. -/
def yJ2 (A q f e : ℤ) : ℤ :=
  cLoc2 A f + 105 * q - 420 * pLoc A q f e - 840 * e - 840 * zFun A q e

/-- `013`, `A = 1`, `f = 0`, `e = (1,0,0,0)`: for every `q >= 1` and every choice of `X` or
`Y` at each of the four vertices, the total is at most `0`. The forbid rule does not enter,
since no vertex of this row is forbidden. -/
theorem a1_mode2 {q : ℤ} (hq : 1 ≤ q) (sL s1 s2 s3 : Bool) :
    (if sL then yJ2 1 q 0 1 else xJ2 70 1 q 0 1) +
    (if s1 then yJ2 1 q 0 0 else xJ2 70 1 q 0 0) +
    (if s2 then yJ2 1 q 0 0 else xJ2 70 1 q 0 0) +
    (if s3 then yJ2 1 q 0 0 else xJ2 70 1 q 0 0) ≤ 0 := by
  have hz1 : zFun 1 q 1 = 1 := by unfold zFun; split_ifs <;> omega
  have hz0 : zFun 1 q 0 = 0 := by unfold zFun; split_ifs <;> omega
  have hp1 : pLoc 1 q 0 1 = q - 1 := by unfold pLoc; rw [hz1]; omega
  have hp0 : pLoc 1 q 0 0 = q := by unfold pLoc; rw [hz0]; omega
  have hxL : xJ2 70 1 q 0 1 ≤ -735 ∧ (2 ≤ q → xJ2 70 1 q 0 1 ≤ -945) := by
    simp only [xJ2, cLoc2, jStar, hz1, hp1]
    split_ifs <;> omega
  have hyL : yJ2 1 q 0 1 ≤ -735 ∧ (2 ≤ q → yJ2 1 q 0 1 ≤ -945) := by
    simp only [yJ2, cLoc2, hz1, hp1]
    split_ifs <;> omega
  have hxE2 : xJ2 70 1 q 0 0 ≤ 315 := by
    simp only [xJ2, cLoc2, jStar, hz0, hp0]
    split_ifs <;> omega
  have hxE1 : q = 1 → xJ2 70 1 q 0 0 ≤ 245 := by
    intro hq1
    subst hq1
    norm_num [xJ2, cLoc2, jStar, pLoc, zFun]
  have hxE : (q = 1 → xJ2 70 1 q 0 0 ≤ 245) ∧ xJ2 70 1 q 0 0 ≤ 315 := ⟨hxE1, hxE2⟩
  have hyE : yJ2 1 q 0 0 ≤ 0 := by
    simp only [yJ2, cLoc2, hz0, hp0]
    split_ifs <;> omega
  obtain ⟨hxL1, hxL2⟩ := hxL
  obtain ⟨hyL1, hyL2⟩ := hyL
  obtain ⟨hxE1, hxE2⟩ := hxE
  rcases le_or_gt q 1 with h1 | h1
  · have hq1 : q = 1 := by omega
    have e1 := hxE1 hq1
    cases sL <;> cases s1 <;> cases s2 <;> cases s3 <;>
      simp only [Bool.false_eq_true, ↓reduceIte] <;> omega
  · have h2 : 2 ≤ q := by omega
    have a1 := hxL2 h2
    have a2 := hyL2 h2
    cases sL <;> cases s1 <;> cases s2 <;> cases s3 <;>
      simp only [Bool.false_eq_true, ↓reduceIte] <;> omega

/-- Red witness: with `1/3` replaced by `2/7` (`jw = 60`), the all-`X` row at `A = q = 1` is
`+30/210 = 1 - 3a` with `a = 2/7`. -/
theorem a1_mode2_red :
    xJ2 60 1 1 0 1 + 3 * xJ2 60 1 1 0 0 = 30 := by
  norm_num [xJ2, cLoc2, jStar, pLoc, zFun]

/-! ### Reduction of `013` for `A >= 2` to the cases `d = 2, 4`, every `q`, in 210ths -/

/-- Every `X` is at most `C - 2e` (`K >= 0`), for every `q >= 1`, any weight `jw >= 0`. -/
theorem xJ2_le_C {jw A q f e : ℤ} (hjw : 0 ≤ jw) (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (he0 : 0 ≤ e) (heA : e ≤ A) : xJ2 jw A q f e ≤ cLoc2 A f - 420 * e := by
  have hp := p_le_q hA hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  unfold xJ2 jStar
  simp only []
  split_ifs <;> omega

/-- Every `Y` is at most `C - 4e + h` with `h = q/2 - 2 t_+`, `t = q + 1 - f - A`. -/
theorem yJ2_le {A q f e : ℤ} (he0 : 0 ≤ e) :
    yJ2 A q f e ≤ cLoc2 A f - 840 * e + 105 * q - 420 * max (q + 1 - f - A) 0 := by
  have hz0 := z_nonneg A q e
  have : max (q + 1 - f - A) 0 ≤ pLoc A q f e + 2 * zFun A q e := by
    unfold pLoc
    omega
  unfold yJ2
  omega

/-- The value of a vertex under the choice `s` (`true` is `Y`). -/
def valJ2 (jw A q f e : ℤ) (s : Bool) : ℤ := if s then yJ2 A q f e else xJ2 jw A q f e

/-- Each vertex is at most `C - 2e + H`, `H = max(h, 0)` in 210ths. -/
theorem valJ2_le {jw A q f e : ℤ} (hjw : 0 ≤ jw) (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (he0 : 0 ≤ e) (heA : e ≤ A) (s : Bool) :
    valJ2 jw A q f e s ≤
      cLoc2 A f - 420 * e + max (105 * q - 420 * max (q + 1 - f - A) 0) 0 := by
  have hx := xJ2_le_C hjw hA hq hf he0 heA
  have hy := yJ2_le (A := A) (q := q) (f := f) he0
  have hH := le_max_left (105 * q - 420 * max (q + 1 - f - A) 0) 0
  have hH0 := le_max_right (105 * q - 420 * max (q + 1 - f - A) 0) 0
  unfold valJ2
  split_ifs <;> omega

/-- For `A >= 2`, `4C <= 2A` in 210ths. -/
theorem four_c2_le {A f : ℤ} (hA : 2 ≤ A) (hf : 0 ≤ f) : 4 * cLoc2 A f ≤ 420 * A := by
  unfold cLoc2
  split_ifs <;> omega

/-- `013` for `A >= 2`, every `q >= 1`, every partition `e_1 + ... + e_4 = A`, every `f >= 0`
and every choice of `X` or `Y` per vertex: if the total is positive, then `t = q + 1 - f - A`
is `-1` or `0` and the excess `d = (4C + 2f - 2) + 2t` is `2` or `4` (`420` or `840` in
210ths). All other cases, `h <= 0` or `d <= 0`, give a total at most `0`. -/
theorem hard_reduction {jw A q f e1 e2 e3 e4 : ℤ} (hjw : 0 ≤ jw) (hA : 2 ≤ A) (hq : 1 ≤ q)
    (hf : 0 ≤ f) (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4)
    (hs : e1 + e2 + e3 + e4 = A) (s1 s2 s3 s4 : Bool)
    (htot : 0 < valJ2 jw A q f e1 s1 + valJ2 jw A q f e2 s2 + valJ2 jw A q f e3 s3 +
      valJ2 jw A q f e4 s4) :
    (q + 1 - f - A = -1 ∨ q + 1 - f - A = 0) ∧
      (4 * cLoc2 A f + 420 * f - 420 + 420 * (q + 1 - f - A) = 420 ∨
       4 * cLoc2 A f + 420 * f - 420 + 420 * (q + 1 - f - A) = 840) := by
  have hA1 : 1 ≤ A := by omega
  have v1 := valJ2_le hjw hA1 hq hf h1 (by omega) s1
  have v2 := valJ2_le hjw hA1 hq hf h2 (by omega) s2
  have v3 := valJ2_le hjw hA1 hq hf h3 (by omega) s3
  have v4 := valJ2_le hjw hA1 hq hf h4 (by omega) s4
  have hc := four_c2_le hA hf
  unfold cLoc2 at *
  split_ifs at * <;> omega

/-! ### The excess `d` of void-lattice-16 `008`, in 70ths -/

/-- `008`: `p + 2z >= t_+` with `t = q + 1 - f - A`, for `e >= 0`. This gives
`Y <= C - 4e + h` with `h = q/2 - 2 t_+`. -/
theorem p_add_two_z_ge {A q f e : ℤ} (he0 : 0 ≤ e) :
    max (q + 1 - f - A) 0 ≤ pLoc A q f e + 2 * zFun A q e := by
  have hz0 := z_nonneg A q e
  unfold pLoc
  omega

/-- `008`: for `A >= 2`, `4C <= 2A` (in 70ths `4 C <= 140 A`). -/
theorem four_c_le {A f : ℤ} (hA : 2 ≤ A) (hf : 0 ≤ f) : 4 * cLoc A f ≤ 140 * A := by
  unfold cLoc
  split_ifs <;> omega

/-- The excess `d = 4C + 4h - 2A` of `008` in 70ths, as a function of `t = q + 1 - f - A`:
`(4C + 2f - 2) + 2t - 8 t_+`. -/
def dLoc (A f t : ℤ) : ℤ := 4 * cLoc A f + 140 * f - 140 + 140 * t - 560 * max t 0

/-- The identity `4C + 4h - 2A = d` in 70ths, with `h = q/2 - 2 t_+` (`35 q - 140 t_+`). -/
theorem dLoc_eq {A q f : ℤ} :
    4 * cLoc A f + 4 * (35 * q - 140 * max (q + 1 - f - A) 0) - 140 * A =
      dLoc A f (q + 1 - f - A) := by
  unfold dLoc
  omega

/-- `008`: the parenthesis `4C + 2f - 2` is even and at most `4` (here `70` times that),
for `A >= 1`, `f >= 0`. -/
theorem d_par {A f : ℤ} (hA : 1 ≤ A) (hf : 0 ≤ f) :
    4 * cLoc A f + 140 * f - 140 ≤ 280 ∧ (4 * cLoc A f + 140 * f - 140) % 140 = 0 := by
  unfold cLoc
  split_ifs <;> omega

/-- `008`: `d > 0` forces `t` in `{-1, 0}` and `d` in `{2, 4}` (`140` or `280` in 70ths). -/
theorem d_pos_cases {A f t : ℤ} (hA : 1 ≤ A) (hf : 0 ≤ f) (hd : 0 < dLoc A f t) :
    (t = -1 ∨ t = 0) ∧ (dLoc A f t = 140 ∨ dLoc A f t = 280) := by
  obtain ⟨h1, h2⟩ := d_par hA hf
  unfold dLoc at *
  omega

/-- Red witness: dropping `j/2` (`jt = 0`) gives `+1` (`70` in 70ths) at `q = 1`, the
`+1` of `039` at `(A, q, f, e) = (1, 1, 0, (1, 0, 0, 0))` with all `X`. -/
theorem a1_sum_red :
    xLocJ 0 1 1 0 1 + 3 * xLocJ 0 1 1 0 0 = 70 := by
  norm_num [xLocJ, pLoc, zFun, cLoc]

end ConferenceNotes.Round11.Island2
