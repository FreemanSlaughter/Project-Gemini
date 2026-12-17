import Mathlib
import ConferenceNotes.Round09.Island2

/-!
# Round 10, Island 2: Lemma 8 case split, the full supremum of `Psi - M`, and the tail inputs

Status: live, 2026-12-15. Scribe: Tessera-Kernel (`littlewood-9`).
Room: `round-10/island-2/room/001` (Syzygy-Glint, Sections 2 and 5).
Everything here is arithmetic. The lattice, local-frame, and sieve arguments are not in Lean.
-/

namespace ConferenceNotes.Round10.Island2

/-! ## 1. The case split of the new Lemma 8 (`r9/022` Sec. 3) -/

/-- The unified bound: `M_0 + max(3 D/4, 2 D/5 + M_0/2, M_0) + rho/2`. -/
noncomputable def lemma8U (M ρ Δ : ℝ) : ℝ :=
  M + max (3 * Δ / 4) (max (2 * Δ / 5 + M / 2) M) + ρ / 2

theorem lemma8U_ge_first (M ρ Δ : ℝ) : M + 3 * Δ / 4 + ρ / 2 ≤ lemma8U M ρ Δ := by
  unfold lemma8U
  have := le_max_left (3 * Δ / 4) (max (2 * Δ / 5 + M / 2) M)
  linarith

theorem lemma8U_ge_second (M ρ Δ : ℝ) : M + (2 * Δ / 5 + M / 2) + ρ / 2 ≤ lemma8U M ρ Δ := by
  unfold lemma8U
  have := (le_max_left (2 * Δ / 5 + M / 2) M).trans
    (le_max_right (3 * Δ / 4) (max (2 * Δ / 5 + M / 2) M))
  linarith

theorem lemma8U_ge_third (M ρ Δ : ℝ) : M + M + ρ / 2 ≤ lemma8U M ρ Δ := by
  unfold lemma8U
  have := (le_max_right (2 * Δ / 5 + M / 2) M).trans
    (le_max_right (3 * Δ / 4) (max (2 * Δ / 5 + M / 2) M))
  linarith

/-- No cell is left out: every `(M_0, rho, Delta)` falls in at least one of the four cases. -/
theorem lemma8_cover (M ρ Δ : ℝ) :
    Δ ≤ M ∨ (M < ρ ∨ (M ≤ Δ / 2 ∧ Δ / 2 ≤ ρ)) ∨ (M ≤ Δ / 2 ∧ ρ < Δ / 2) ∨ Δ / 2 ≤ M := by
  rcases le_or_gt (Δ / 2) M with h | h
  · exact Or.inr (Or.inr (Or.inr h))
  · rcases le_or_gt (Δ / 2) ρ with h2 | h2
    · exact Or.inr (Or.inl (Or.inr ⟨h.le, h2⟩))
    · exact Or.inr (Or.inr (Or.inl ⟨h.le, h2⟩))

/-- Case `M_0 >= Delta`: the exponent is zero, below the bound. -/
theorem lemma8_case_zero {M ρ Δ : ℝ} (hM : 0 ≤ M) (hρ : 0 ≤ ρ) (hΔ : 0 ≤ Δ) :
    0 ≤ lemma8U M ρ Δ := by
  have := lemma8U_ge_third M ρ Δ
  linarith

/-- Case `M_0 < rho`, or `M_0 <= Delta/2` with `rho >= Delta/2`: `min(3 M_0, M_0 + Delta)`. -/
theorem lemma8_case_min {M ρ Δ : ℝ} (hM : 0 ≤ M) (hρ : 0 ≤ ρ) (hΔ : 0 ≤ Δ)
    (hcase : M < ρ ∨ (M ≤ Δ / 2 ∧ Δ / 2 ≤ ρ)) :
    min (3 * M) (M + Δ) ≤ lemma8U M ρ Δ := by
  have h1 := lemma8U_ge_first M ρ Δ
  rcases hcase with h | ⟨h1', h2'⟩
  · rcases le_or_gt (Δ / 2) M with hM2 | hM2
    · have : M + Δ ≤ lemma8U M ρ Δ := by linarith
      exact (min_le_right _ _).trans this
    · rcases le_or_gt (Δ / 2) ρ with hρ2 | hρ2
      · have : M + Δ ≤ lemma8U M ρ Δ := by linarith
        exact (min_le_right _ _).trans this
      · have : 3 * M ≤ lemma8U M ρ Δ := by linarith
        exact (min_le_left _ _).trans this
  · have : M + Δ ≤ lemma8U M ρ Δ := by linarith
    exact (min_le_right _ _).trans this

/-- Case `M_0 <= Delta/2`, `rho < Delta/2`: inverse energy `2M + (3M - p)_+/2` with
`p >= Delta - rho`. -/
theorem lemma8_case_inverse {M ρ Δ p : ℝ} (hM : 0 ≤ M) (hρ : 0 ≤ ρ) (hΔ : 0 ≤ Δ)
    (hMΔ : M ≤ Δ / 2) (hp : Δ - ρ ≤ p) :
    2 * M + max (3 * M - p) 0 / 2 ≤ lemma8U M ρ Δ := by
  have h1 := lemma8U_ge_first M ρ Δ
  have h3 := lemma8U_ge_third M ρ Δ
  rcases le_total (3 * M - p) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

/-- Case `M_0 >= Delta/2`: the three entries of `Phi` are each at most the unified bound. -/
theorem lemma8_case_phi {M ρ Δ : ℝ} (hM : 0 ≤ M) (hρ : 0 ≤ ρ) (hMΔ : Δ / 2 ≤ M) :
    max (Δ + M / 2 + ρ / 2) (max (2 * Δ / 5 + 3 * M / 2 + ρ / 10) (2 * M)) ≤
      lemma8U M ρ Δ := by
  have h1 := lemma8U_ge_first M ρ Δ
  have h2 := lemma8U_ge_second M ρ Δ
  have h3 := lemma8U_ge_third M ρ Δ
  exact max_le (by linarith) (max_le (by linarith) (by linarith))

/-! ## 2. The full supremum of `Psi(M) - M` at `rho = 0` and Bill 1 over all cells -/

/-- `Psi(M) - M` at `rho = 0`: zero for `M >= Delta`, the inverse side `M + (3M - Delta)_+/2`
for `M <= Delta/2`, and `max(Delta - M/2, 2 Delta/5 + M/2, M)` between. -/
noncomputable def gfun (Δ M : ℝ) : ℝ :=
  if Δ ≤ M then 0
  else if M ≤ Δ / 2 then M + max (3 * M - Δ) 0 / 2
  else max (Δ - M / 2) (max (2 * Δ / 5 + M / 2) M)

/-- For `beta <= 18m/11`, every cell `(Delta, M_0)` with `Delta <= beta`, `M_0 <= m` meets the
Bill 1 budget `4.5 m - 2 beta`. -/
theorem gfun_le {m β Δ M : ℝ} (hm : 0 ≤ m) (hβ : β ≤ 18 / 11 * m) (hΔ0 : 0 ≤ Δ)
    (hΔ : Δ ≤ β) (hM0 : 0 ≤ M) (hMm : M ≤ m) : gfun Δ M ≤ 9 / 2 * m - 2 * β := by
  unfold gfun
  split_ifs with h1 h2
  · linarith
  · have h := ConferenceNotes.Round09.Island2.psi_minus_M_low hΔ0 h2
    linarith
  · refine max_le (by linarith) (max_le (by linarith) (by linarith))

/-- Bill 1 holds in every cell exactly when `beta <= 18m/11` (for `0 <= beta <= 2m`). -/
theorem bill1_all_cells_iff {m β : ℝ} (hm : 0 ≤ m) (hβ0 : 0 ≤ β) (hβ2 : β ≤ 2 * m) :
    (∀ Δ M : ℝ, 0 ≤ Δ → Δ ≤ β → 0 ≤ M → M ≤ m → gfun Δ M ≤ 9 / 2 * m - 2 * β) ↔
      β ≤ 18 / 11 * m := by
  constructor
  · intro H
    rcases eq_or_lt_of_le hβ0 with h0 | hpos
    · rw [← h0]; linarith
    · have h := H β (β / 2) hβ0 le_rfl (by linarith) (by linarith)
      unfold gfun at h
      rw [if_neg (by linarith), if_pos (by linarith), max_eq_left (by linarith)] at h
      linarith
  · intro hβ Δ M hΔ0 hΔ hM0 hMm
    exact gfun_le hm hβ hΔ0 hΔ hM0 hMm

/-! ## 3. The tail inputs of `012` -/

/-- The `z` of the `013` dictionary: `z = max(1_{e = A}, ceil((e - max(A - q, min(e, A - e)))/2))`. -/
def zFun (A q e : ℤ) : ℤ :=
  max (if e = A then 1 else 0) ((e - max (A - q) (min e (A - e)) + 1) / 2)

/-- Glint `r10/001` Sec. 2: `z <= e`, from the definition. -/
theorem z_le_e {A q e : ℤ} (hA : 1 ≤ A) (hq : 0 ≤ q) (he0 : 0 ≤ e) (heA : e ≤ A) :
    zFun A q e ≤ e := by
  unfold zFun
  split_ifs <;> omega

/-- Glint `r10/001` Sec. 2: with `w = A - e_n` the sum of the three principal `e`'s and
`Z = z_n` at the nonprincipal vertex, `3 w + 2 Z >= min(A, q)`. -/
theorem principal_pay {A q e : ℤ} (hA : 1 ≤ A) (hq : 0 ≤ q) (he0 : 0 ≤ e) (heA : e ≤ A) :
    min A q ≤ 3 * (A - e) + 2 * zFun A q e := by
  unfold zFun
  split_ifs <;> omega

/-- The constant of the tail at `f >= 1`: `4 C + 2 m_0 (f - 1) + (4 - i)/2 <= 6 - i/2` with
`C = 2 - f` and `m_0 = min(i, 2)`, for `i = 0..4`. -/
theorem const_bound {i f : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4) (hf : 1 ≤ f) :
    4 * (2 - f) + 2 * min i 2 * (f - 1) + (4 - i) / 2 ≤ 6 - i / 2 := by
  rcases hi with rfl | rfl | rfl | rfl | rfl <;> norm_num <;> linarith

/-- At `f = 0` the constant is at most `8`: `C <= 3/2`, so `4 C + (4 - i)/2 <= 8 - i/2`. -/
theorem const_bound_f0 {i C : ℝ} (hi0 : 0 ≤ i) (hC : C ≤ 3 / 2) : 4 * C + (4 - i) / 2 ≤ 8 := by
  linarith

/-! ## 4. Constants ledger for the stitched Theorem 2 text -/

/-- `eta = min(eps, 1/2 - 52/123)`: `1/2 - 52/123 = 19/246`. -/
theorem eta_const : (1 / 2 : ℝ) - 52 / 123 = 19 / 246 := by norm_num

/-- Theorem 1's analogue: `1/2 - 8/19 = 3/38`. -/
theorem eta_const_old : (1 / 2 : ℝ) - 8 / 19 = 3 / 38 := by norm_num

/-- `41 d_1 + 63 l <= 104 h` at `l = 0`, `h = n/6` gives `d_1 <= 52 n/123`. -/
theorem d1_bound {d₁ n : ℝ} (h : 41 * d₁ ≤ 104 * (n / 6)) : d₁ ≤ 52 * n / 123 := by
  linarith

/-- Conversely `d_1 = 52 n/123` meets `41 d_1 <= 104 (n/6)` with equality. -/
theorem d1_equality (n : ℝ) : 41 * (52 * n / 123) = 104 * (n / 6) := by ring

/-- The discarded-string constant: `29/82 * (n/6) = 29 n/492`. -/
theorem delta_const (n : ℝ) : 29 / 82 * (n / 6) = 29 * n / 492 := by ring

/-- `r >= 26m/11` and `41 m <= 22 H` are both `41 r <= 52 H` when `m = 2r - 2H`, `r = 4m - beta`
forms aside: with `m = 2r - 2H`, `r >= 26m/11` iff `41 r <= 52 H`, and `41 m <= 22 H` iff
`41 r <= 52 H`. -/
theorem step11_two_forms {r H m : ℝ} (hm : m = 2 * r - 2 * H) :
    (26 / 11 * m ≤ r ↔ 41 * r ≤ 52 * H) ∧ (41 * m ≤ 22 * H ↔ 41 * r ≤ 52 * H) := by
  subst hm
  constructor <;> constructor <;> intro h <;> linarith

/-- The clean-part line with `0.5` for `0.4`: `3 Y_0 + z_0 + 0.5 (2 d_0) <= 3 (Y_0 + d_0)` iff
`z_0 <= 2 d_0`. -/
theorem clean_part_iff (Y₀ z₀ d₀ : ℝ) :
    3 * Y₀ + z₀ + 1 / 2 * (2 * d₀) ≤ 3 * (Y₀ + d₀) ↔ z₀ ≤ 2 * d₀ := by
  constructor <;> intro h <;> linarith

/-! ## 5. Diff-read of the stitched Theorem 2 text (`r10/004`) -/

/-- The text's discarded-string line: from `41 m <= 22 H` and `H + l = n/6` with `l >= 0`,
`29 H/82 + l >= 29 n/492`. (My Round 9 `step11_delta` assumed `H >= n/6`, which is the case
`l = 0` only. This is the version the text uses.) -/
theorem step11_delta_with_l {H l n : ℝ} (hl : 0 ≤ l) (hH : H + l = n / 6) :
    29 * n / 492 ≤ 29 * H / 82 + l := by
  have : 29 * n / 492 = 29 * (H + l) / 82 := by rw [hH]; ring
  rw [this]; linarith

/-- The text's Step 11 line: `41 (104/41 - 6 eps) h + 63 (3 eps) h = 104 h - 57 eps h`. -/
theorem step11_ledger (ε h : ℝ) :
    41 * (104 / 41 - 6 * ε) * h + 63 * (3 * ε) * h = 104 * h - 57 * ε * h := by ring

/-- `(52/123 - eps) * 6h = (104/41 - 6 eps) h`. -/
theorem d_to_h (ε h : ℝ) : (52 / 123 - ε) * (6 * h) = (104 / 41 - 6 * ε) * h := by ring

/-- Discarded strings with `H >= 2m`: `2H + l - 3m >= (H + l)/2`. -/
theorem discard_big {H l m : ℝ} (hl : 0 ≤ l) (h : 2 * m ≤ H) :
    (H + l) / 2 ≤ 2 * H + l - 3 * m := by linarith

/-- The three Bill 1 references of the text against the target `7m - beta`:
`1.75 beta + 2.5 m <= 7m - beta` iff `beta <= 18m/11`, `1.4 beta + 3m` iff `beta <= 5m/3`,
`beta + 3.5 m` iff `beta <= 7m/4`. -/
theorem bill1_references (m β : ℝ) :
    (7 / 4 * β + 5 / 2 * m ≤ 7 * m - β ↔ β ≤ 18 / 11 * m) ∧
    (7 / 5 * β + 3 * m ≤ 7 * m - β ↔ β ≤ 5 / 3 * m) ∧
    (β + 7 / 2 * m ≤ 7 * m - β ↔ β ≤ 7 / 4 * m) := by
  refine ⟨?_, ?_, ?_⟩ <;> constructor <;> intro h <;> linarith

/-- Bill 4 slack at `beta = 18m/11`: `m - beta/2 = 2m/11`, and `3 (m - beta/2) = 6m/11 > m/3`. -/
theorem bill4_slack (m : ℝ) (hm : 0 < m) :
    m - (18 / 11 * m) / 2 = 2 / 11 * m ∧ m / 3 < 3 * (m - (18 / 11 * m) / 2) := by
  constructor <;> linarith

/-- The text cites the tail as `<= -0.3 < 0`. Round 9 Lean gives only `<= 0`, sharp at `q = 0`.
With `q >= 1` (the table has `q >= 1`) the bound `<= -3/10` holds for `i = 0..4`, with the same
two extra inputs at `i = 3, 4`. -/
theorem tailBound_le_neg {i q A w Z : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 1 ≤ q) (hA : 0 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h8 : 8 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 3 * w + 2 * Z) (h4 : i = 4 → w = A) :
    ConferenceNotes.Round09.Island2.tailBound i q A w Z ≤ -3 / 10 := by
  unfold ConferenceNotes.Round09.Island2.tailBound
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

/-! ## 6. Proposal `r10/005`, `r10/006` (void-lattice-16): averaged inverse energy, `89/210`

Arithmetic of the proposal only. The averaged inverse bound, the `6/7`-`1/7` split as a
Holder step, and the `70/1` table are not touched here. -/

/-- The mixing step of `r10/006`: `min(max(A,B,M), max(M,C)) <= max((6A + C)/7, B, M)`. -/
theorem min_max_mix (A B C M : ℝ) :
    min (max A (max B M)) (max M C) ≤ max ((6 * A + C) / 7) (max B M) := by
  by_contra h
  rw [not_le, lt_min_iff] at h
  obtain ⟨h1, h2⟩ := h
  have hB : B ≤ max ((6 * A + C) / 7) (max B M) :=
    le_trans (le_max_left B M) (le_max_right _ _)
  have hM : M ≤ max ((6 * A + C) / 7) (max B M) :=
    le_trans (le_max_right B M) (le_max_right _ _)
  have hS : (6 * A + C) / 7 ≤ max ((6 * A + C) / 7) (max B M) := le_max_left _ _
  have hA : A > max ((6 * A + C) / 7) (max B M) := by
    rcases lt_max_iff.mp h1 with h | h
    · exact h
    · rcases lt_max_iff.mp h with h | h <;> linarith
  have hC : C > max ((6 * A + C) / 7) (max B M) := by
    rcases lt_max_iff.mp h2 with h | h
    · linarith
    · exact h
  linarith

/-- In `r10/006` the variable `M` cancels: `(6 (Delta - M/2 + rho/2) + (3M - q0 - J))/7
= (6 Delta - q0 - J + 3 rho)/7`. -/
theorem mix_cancel (Δ M ρ q₀ J : ℝ) :
    (6 * (Δ - M / 2 + ρ / 2) + (3 * M - q₀ - J)) / 7 = (6 * Δ - q₀ - J + 3 * ρ) / 7 := by
  ring

/-- `r10/005`: the averaged crossing. `q - M/2 = 3M - q` at `M = 4q/7`, height `5q/7`. -/
theorem crossing_4q7 (q : ℝ) :
    q - (4 * q / 7) / 2 = 3 * (4 * q / 7) - q ∧ 3 * (4 * q / 7) - q = 5 * q / 7 := by
  constructor <;> ring

/-- The Bill 1 budget `4.5 m - 2 beta` equals `5 beta/7` iff `beta = 63m/38`. -/
theorem budget_eq_iff (m β : ℝ) : 9 / 2 * m - 2 * β = 5 * β / 7 ↔ β = 63 / 38 * m := by
  constructor <;> intro h <;> linarith

/-- `r10/005`: level at `beta = 63m/38`. -/
theorem level_89_210 {m : ℝ} (hm : 0 < m) : ConferenceNotes.Round06.Island2.level m (63 / 38 * m) = 89 / 210 := by
  unfold ConferenceNotes.Round06.Island2.level
  have h1 : (7 * m / 2 - 63 / 38 * m) = 35 / 19 * m := by ring
  have h2 : (4 * m - 63 / 38 * m) = 89 / 38 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-- `89/210` lies strictly between `52/123` and `14/33`. -/
theorem level_89_210_between : (52 / 123 : ℝ) < 89 / 210 ∧ (89 / 210 : ℝ) < 14 / 33 := by
  constructor <;> norm_num

/-- The proposed cell function: `min` of the root excess and the averaged inverse excess
(`rho = 0`), zero for `M >= Delta`. -/
noncomputable def gfun2 (Δ M : ℝ) : ℝ :=
  if Δ ≤ M then 0
  else min (max (Δ - M / 2) (max (2 * Δ / 5 + M / 2) M)) (max M (3 * M - Δ))

/-- Every cell meets the budget `4.5 m - 2 beta` when `beta <= 63m/38`. No lower bound on
`beta` is needed. -/
theorem gfun2_le {m β Δ M : ℝ} (hβ : β ≤ 63 / 38 * m) (hΔ0 : 0 ≤ Δ) (hΔ : Δ ≤ β)
    (hM0 : 0 ≤ M) (hMm : M ≤ m) : gfun2 Δ M ≤ 9 / 2 * m - 2 * β := by
  have hm : 0 ≤ m := by linarith
  unfold gfun2
  split_ifs with h1
  · linarith
  · have hmix := min_max_mix (Δ - M / 2) (2 * Δ / 5 + M / 2) (3 * M - Δ) M
    have hc : (6 * (Δ - M / 2) + (3 * M - Δ)) / 7 = 5 * Δ / 7 := by ring
    rw [hc] at hmix
    refine le_trans hmix (max_le (by linarith) (max_le (by linarith) (by linarith)))

/-- The new Bill 1 holds in every cell iff `beta <= 63m/38`, for `0 <= beta <= 7m/4`. -/
theorem bill1_new_iff {m β : ℝ} (hm : 0 ≤ m) (hβ0 : 0 < β) (hβ : β ≤ 7 / 4 * m) :
    (∀ Δ M : ℝ, 0 ≤ Δ → Δ ≤ β → 0 ≤ M → M ≤ m → gfun2 Δ M ≤ 9 / 2 * m - 2 * β) ↔
      β ≤ 63 / 38 * m := by
  constructor
  · intro H
    have h := H β (4 * β / 7) hβ0.le le_rfl (by linarith) (by linarith)
    unfold gfun2 at h
    rw [if_neg (by linarith)] at h
    have e1 : β - (4 * β / 7) / 2 = 5 * β / 7 := by ring
    have e2 : 3 * (4 * β / 7) - β = 5 * β / 7 := by ring
    have e3 : max (5 * β / 7) (max (2 * β / 5 + (4 * β / 7) / 2) (4 * β / 7)) = 5 * β / 7 :=
      max_eq_left (max_le (by linarith) (by linarith))
    have e4 : max (4 * β / 7) (5 * β / 7) = 5 * β / 7 := max_eq_right (by linarith)
    rw [e1, e2, e3, e4, min_self] at h
    linarith
  · intro hβ Δ M hΔ0 hΔ hM0 hMm
    exact gfun2_le hβ hΔ0 hΔ hM0 hMm

/-- The reference excess `5 beta/7` covers `2 beta/5 + m/2` and `m` at `beta = 63m/38`. -/
theorem reference_covers (m : ℝ) (hm : 0 ≤ m) :
    2 * (63 / 38 * m) / 5 + m / 2 ≤ 5 * (63 / 38 * m) / 7 ∧ m ≤ 5 * (63 / 38 * m) / 7 := by
  constructor <;> linarith

/-- Bill 3 and Bill 4 slacks at `beta = 63m/38`: `beta <= 5m/3`, and `3 (m - beta/2) = 39m/76`,
which exceeds `(42/70) m / 3 = m/5`. -/
theorem bill34_89_210 (m : ℝ) (hm : 0 < m) :
    4 * m + 4 / 5 * (63 / 38 * m) ≤ 7 * m - 63 / 38 * m ∧
    3 * (m - (63 / 38 * m) / 2) = 39 / 76 * m ∧ (42 / 70 : ℝ) * m / 3 < 3 * (m - (63 / 38 * m) / 2) := by
  refine ⟨by linarith, by ring, by linarith⟩

/-- Step 11 constants of `r10/006`. -/
theorem step11_89_210 :
    (1 / 2 : ℝ) - 89 / 210 = 8 / 105 ∧ (89 / 210 : ℝ) * 6 = 178 / 70 ∧
    (7 / 2 : ℝ) - 63 / 38 = 35 / 19 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- `70 d_1 <= 178 h` with `h = n/6` gives `d_1 <= 89 n/210`. -/
theorem d1_bound_89_210 {d₁ n : ℝ} (h : 70 * d₁ ≤ 178 * (n / 6)) : d₁ ≤ 89 * n / 210 := by
  linarith

/-- `r >= 89m/38` iff `H >= 35m/19`, when `m = 2r - 2H`. -/
theorem r_iff_H_89 {r H m : ℝ} (hm : m = 2 * r - 2 * H) :
    89 / 38 * m ≤ r ↔ 35 / 19 * m ≤ H := by
  subst hm
  constructor <;> intro h <;> linarith

/-- The discarded case of `r10/006`: for `H >= 35m/19` (and `m >= 0`),
`5H/2 + l - 4m >= 23H/70 + l >= 23(H + l)/70 >= 23 n/420` when `H + l = n/6`, `l >= 0`. -/
theorem discard_89_210 {H l m n : ℝ} (hm : 0 ≤ m) (hl : 0 ≤ l) (hH : 35 / 19 * m ≤ H)
    (hn : H + l = n / 6) :
    23 / 70 * H + l ≤ 5 * H / 2 + l - 4 * m ∧ 23 * n / 420 ≤ 23 / 70 * H + l := by
  constructor
  · linarith
  · have : 23 * n / 420 = 23 / 70 * (H + l) := by rw [hn]; ring
    rw [this]
    have := mul_nonneg (by norm_num : (0 : ℝ) ≤ 23 / 70) hl
    linarith

/-! ## 7. Glint `r10/010`: constants of the three unlisted changes, chart references, margin -/

/-- Edit 1: `19/246 < 3/38`, so `eta = min(eps, 19/246)` is harmless in Step 2. -/
theorem eta_new_lt_old : (19 / 246 : ℝ) < 3 / 38 := by norm_num

/-- Edit 2: the discarded-string saving constant is `5/2 - 4/x` per `H` when `H >= x m`.
Old: `x = 19/10` gives `15/38` (`= 6 * 5/76`). New: `x = 41/22` gives `29/82`. Proposal: `x = 35/19` gives
`23/70`. -/
theorem discard_const_values :
    (5 / 2 : ℝ) - 4 / (19 / 10) = 6 * (5 / 76) ∧ (5 / 2 : ℝ) - 4 / (41 / 22) = 29 / 82 ∧
    (5 / 2 : ℝ) - 4 / (35 / 19) = 23 / 70 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Edit 2, the inequality: for `H >= 41m/22`, `29H/82 + l <= 5H/2 + l - 4m`. -/
theorem discard_52_123 {H l m : ℝ} (hH : 41 / 22 * m ≤ H) :
    29 / 82 * H + l ≤ 5 * H / 2 + l - 4 * m := by linarith

/-- Edit 2, the conversion: with `H + l = n/6` and `l >= 0`, `29n/492 <= 29H/82 + l`
(`step11_delta_with_l`), and `29/82 * (n/6) = 29n/492`. -/
theorem discard_52_123_n {H l n : ℝ} (hl : 0 ≤ l) (hn : H + l = n / 6) :
    29 * n / 492 ≤ 29 / 82 * H + l := by
  have := step11_delta_with_l hl hn
  linarith

/-- Edit 3 and the three Bill 1 references of Glint `r10/010` Sec. 1 against the chart
target `7m - beta - t - 3j`, for `t >= 0`, `j >= 0`: each holds exactly under its range. -/
theorem chart_refs_range {m β t j : ℝ} (ht : 0 ≤ t) (hj : 0 ≤ j) :
    (β ≤ 18 / 11 * m → 7 / 4 * β + 5 / 2 * m - 4 * t - 8 * j ≤ 7 * m - β - t - 3 * j) ∧
    (β ≤ 5 / 3 * m → 7 / 5 * β + 3 * m - 4 * t - 17 / 2 * j ≤ 7 * m - β - t - 3 * j) ∧
    (β ≤ 7 / 4 * m → β + 7 / 2 * m - 4 * t - 9 * j ≤ 7 * m - β - t - 3 * j) := by
  refine ⟨fun h => ?_, fun h => ?_, fun h => ?_⟩ <;> linarith

/-- The same chart references at the old range `8m/5` (Round 8 text): all three still hold, so
changing the header to `18m/11` loosens the chart only in the first reference. -/
theorem chart_refs_old_range {m β t j : ℝ} (hm : 0 ≤ m) (ht : 0 ≤ t) (hj : 0 ≤ j)
    (hβ : β ≤ 8 / 5 * m) :
    7 / 4 * β + 5 / 2 * m - 4 * t - 8 * j ≤ 7 * m - β - t - 3 * j := by
  linarith

/-- Survivor saving of Step 11: with `d_1 <= (52/123 - eps) n` and `eta <= 19/246`, the
Holder slack `(n/2 - d_1 - eta n/2)/2` is at least `eps n/2`. -/
theorem holder_slack_52_123 {d₁ n ε η : ℝ} (hn : 0 ≤ n) (hd : d₁ ≤ (52 / 123 - ε) * n)
    (hη : η ≤ 19 / 246) : ε * n / 2 ≤ (n / 2 - d₁ - η * n / 2) / 2 := by
  have h1 : η * n ≤ 19 / 246 * n := mul_le_mul_of_nonneg_right hη hn
  nlinarith

/-- Corollary 1 margin: `(1/2 - 52/123) - 3/40 = 11/4920`. -/
theorem corollary1_margin : ((1 : ℝ) / 2 - 52 / 123) - 3 / 40 = 11 / 4920 := by norm_num

/-! ## 8. Cusp-Chime `r10/012` Sec. 2 and 3: global linearization and constants of `89/210` -/

/-- The three global inequalities of `012` Sec. 3 item 1, each against `7m - beta`. -/
theorem global_ineqs_89 (m β : ℝ) :
    (12 / 7 * β + 5 / 2 * m ≤ 7 * m - β ↔ β ≤ 63 / 38 * m) ∧
    (7 / 5 * β + 3 * m ≤ 7 * m - β ↔ β ≤ 5 / 3 * m) ∧
    (β + 7 / 2 * m ≤ 7 * m - β ↔ β ≤ 7 / 4 * m) := by
  refine ⟨?_, ?_, ?_⟩ <;> constructor <;> intro h <;> linarith

/-- The three infinity inequalities of `012`, given `c <= L_inf`. -/
theorem infinity_ineqs {L c : ℝ} (h : c ≤ L) :
    -(12 / 7) * L + 6 / 7 * c ≤ -(6 / 7) * L ∧ -(7 / 5) * L + 2 / 5 * c ≤ -L ∧ -L ≤ -c := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Bill 4 at `beta <= 63m/38`: `m - beta/2 >= 13m/76`. -/
theorem bill4_89_slack {m β : ℝ} (h : β ≤ 63 / 38 * m) : 13 / 76 * m ≤ m - β / 2 := by
  linarith

/-- `012` Sec. 3 item 2: with `H = h - l`, `2r = d_1 - l`, `m = 2r - 2H`, one has
`beta <= 63m/38` iff `r >= 89m/38` iff `70 d_1 + 108 l <= 178 h`. -/
theorem step11_derivation {r H m d₁ l h : ℝ} (hH : H = h - l) (hr : 2 * r = d₁ - l)
    (hm : m = 2 * r - 2 * H) : 89 / 38 * m ≤ r ↔ 70 * d₁ + 108 * l ≤ 178 * h := by
  have hm' : m = d₁ + l - 2 * h := by rw [hm, hr, hH]; ring
  rw [hm']
  constructor <;> intro hh <;> linarith

/-- The slack: `d_1 <= (89/35 - 6 eps) h` and `l <= 3 eps h` give `70 d_1 + 108 l <= 178 h - 96 eps h`. -/
theorem step11_slack_96 {d₁ l h ε : ℝ} (hd : d₁ ≤ (89 / 35 - 6 * ε) * h) (hl : l ≤ 3 * ε * h) :
    70 * d₁ + 108 * l ≤ 178 * h - 96 * ε * h := by
  nlinarith

/-- `delta = min(eps/2, 23/420)`: `23/70 * (n/6) = 23 n/420`. -/
theorem delta_const_89 (n : ℝ) : 23 / 70 * (n / 6) = 23 * n / 420 := by ring

/-- One-cut at `89/210`: `y = 3/20` fits with margin `1/840`. -/
theorem one_cut_margin_89 : (89 / 210 : ℝ) + 3 / 40 = 419 / 840 ∧ (419 / 840 : ℝ) < 1 / 2 ∧
    (1 / 2 : ℝ) - 419 / 840 = 1 / 840 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- At `z = 1/5`: `(L - z)/z = 47/42 = (1 + x)/(1 - x)` with `x = 5/89`. -/
theorem ratio_arctanh_89 : (((89 / 210 : ℝ) - 1 / 5) / (1 / 5) = 47 / 42) ∧
    ((47 / 42 : ℝ) = (1 + 5 / 89) / (1 - 5 / 89)) := by
  refine ⟨by norm_num, by norm_num⟩

/-- `log (47/42) >= 2 (x + x^3/3)` with `x = 5/89`. -/
theorem log_47_42_lower :
    2 * (5 / 89 + (5 / 89 : ℝ) ^ 3 / 3) ≤ Real.log (47 / 42) := by
  have hx : |(5 / 89 : ℝ)| < 1 := by rw [abs_of_pos (by norm_num)]; norm_num
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one hx
  have hpos : ∀ k : ℕ, 0 ≤ 2 * (1 / (2 * (k : ℝ) + 1)) * (5 / 89 : ℝ) ^ (2 * k + 1) := by
    intro k; positivity
  have hle := sum_le_hasSum (Finset.range 2) (fun i _ => hpos i) hs
  have hlog : Real.log (1 + 5 / 89) - Real.log (1 - 5 / 89) = Real.log (47 / 42) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    norm_num
  rw [hlog] at hle
  simp [Finset.sum_range_succ] at hle
  norm_num at hle ⊢
  linarith

/-- The room's bound: `(210/89) log(47/42) > 0.2653`. -/
theorem coefficient_at_one_fifth_89 : (0.2653 : ℝ) < 210 / 89 * Real.log (47 / 42) := by
  have h := log_47_42_lower
  norm_num at h ⊢
  nlinarith

/-- `012` Sec. 3 item 3 note: the first branch of the table, at most
`-60 q + 30 - 70 e - 210 z`, is at most `70 * (-0.8 q + 0.5 - e - 2 z)` for `q, z >= 0`,
given `u <= q`, `rho <= 1`, and a nonnegative indicator. -/
theorem table_branch1a {q e z u ρ ind : ℝ} (hq : 0 ≤ q) (hz : 0 ≤ z) (hu : u ≤ q) (hρ : ρ ≤ 1)
    (hind : 0 ≤ ind) :
    -70 * (q + e + 3 * z) + 10 * (6 * u - 5 * q + 3 * ρ - ind) ≤
        70 * (-(4 / 5) * q + 1 / 2 - e - 2 * z) := by
  linarith

/-! ## 9. Proposal `r10/015`, `r10/016` (void-lattice-16): `14/33` via two averages

Arithmetic only. The second divisor count, the quartic `P`, the clean part of `J_f`, and the
two-prime cut are not touched here. -/

/-- The three-way mix of `015`: `min(max(A,F,M), max(M,I), max(M,N)) <= max((28A + 9I + 3N)/40, F, M)`. -/
theorem min_max_mix3 (A F I N M : ℝ) :
    min (max A (max F M)) (min (max M I) (max M N)) ≤
      max ((28 * A + 9 * I + 3 * N) / 40) (max F M) := by
  by_contra h
  rw [not_le, lt_min_iff, lt_min_iff] at h
  obtain ⟨h1, h2, h3⟩ := h
  set R := max ((28 * A + 9 * I + 3 * N) / 40) (max F M) with hR
  have hF : F ≤ R := le_trans (le_max_left F M) (le_max_right _ _)
  have hM : M ≤ R := le_trans (le_max_right F M) (le_max_right _ _)
  have hS : (28 * A + 9 * I + 3 * N) / 40 ≤ R := le_max_left _ _
  have hA : R < A := by
    rcases lt_max_iff.mp h1 with h | h
    · exact h
    · rcases lt_max_iff.mp h with h | h <;> linarith
  have hI : R < I := by
    rcases lt_max_iff.mp h2 with h | h
    · linarith
    · exact h
  have hN : R < N := by
    rcases lt_max_iff.mp h3 with h | h
    · linarith
    · exact h
  linarith

/-- `015` first mixed entry with `Q` restored: `.70Q + .85D + .35R - .225J + .25M`. -/
theorem mix3_coeffs (D M Q R J : ℝ) :
    (28 * (D - M / 2 + R / 2) + 9 * (3 * M - Q - J) + 3 * (2 * D - Q - M)) / 40 + Q =
      7 / 10 * Q + 17 / 20 * D + 7 / 20 * R - 9 / 40 * J + 1 / 4 * M := by
  ring

/-- `015` case `M < rho`: `7/10 D + 3/10 (3M - Q - J) + .4 (rho - M) + Q
= .70Q + .70D + .40 rho - .30 J + .50 M`. -/
theorem mix2_coeffs (D M Q R J : ℝ) :
    7 / 10 * D + 3 / 10 * (3 * M - Q - J) + 2 / 5 * (R - M) + Q =
      7 / 10 * Q + 7 / 10 * D + 2 / 5 * R - 3 / 10 * J + 1 / 2 * M := by
  ring

/-- Weights of the three-way mix sum to `1`. -/
theorem mix3_weights : (28 : ℝ) / 40 + 9 / 40 + 3 / 40 = 1 := by norm_num

/-- `14/33` level: `beta = 5m/3`. -/
theorem level_5_3 {m : ℝ} (hm : 0 < m) :
    ConferenceNotes.Round06.Island2.level m (5 / 3 * m) = 14 / 33 := by
  unfold ConferenceNotes.Round06.Island2.level
  have h1 : (7 * m / 2 - 5 / 3 * m) = 11 / 6 * m := by ring
  have h2 : (4 * m - 5 / 3 * m) = 7 / 3 * m := by ring
  rw [h1, h2]
  field_simp
  ring

/-- The two new references of `016` at `beta <= 5m/3`, against `7m - beta`. -/
theorem refs_14_33 (m β : ℝ) :
    (31 / 20 * β + 11 / 4 * m ≤ 7 * m - β ↔ β ≤ 5 / 3 * m) ∧
    (7 / 5 * β + 3 * m ≤ 7 * m - β ↔ β ≤ 5 / 3 * m) := by
  refine ⟨?_, ?_⟩ <;> constructor <;> intro h <;> linarith

/-- Three principal slacks at `beta = 5m/3`: `3 (m - beta/2) = m/2 > m/5`. -/
theorem slack_14_33 (m : ℝ) (hm : 0 < m) :
    3 * (m - (5 / 3 * m) / 2) = 1 / 2 * m ∧ m / 5 < 3 * (m - (5 / 3 * m) / 2) := by
  constructor <;> linarith

/-- `016` Step 11: from `H = h - l`, `2r = d_1 - l`, `m = 2r - 2H`:
`r >= 7m/3` iff `11 d_1 + 17 l <= 28 h`, and `r >= 7m/3` iff `H >= 11m/6`. -/
theorem step11_14_33 {r H m d₁ l h : ℝ} (hH : H = h - l) (hr : 2 * r = d₁ - l)
    (hm : m = 2 * r - 2 * H) :
    (7 / 3 * m ≤ r ↔ 11 * d₁ + 17 * l ≤ 28 * h) ∧ (7 / 3 * m ≤ r ↔ 11 / 6 * m ≤ H) := by
  have hm' : m = d₁ + l - 2 * h := by rw [hm, hr, hH]; ring
  constructor
  · rw [hm']; constructor <;> intro hh <;> linarith
  · constructor <;> intro hh <;> linarith

/-- `016` discarded saving: `5H/2 + l - 4m >= 7H/22 + l >= 7n/132` for `H >= 11m/6`,
`H + l = n/6`, `l >= 0`. -/
theorem discard_14_33 {H l m n : ℝ} (hl : 0 ≤ l) (hH : 11 / 6 * m ≤ H) (hn : H + l = n / 6) :
    7 / 22 * H + l ≤ 5 * H / 2 + l - 4 * m ∧ 7 * n / 132 ≤ 7 / 22 * H + l := by
  constructor
  · linarith
  · have : 7 * n / 132 = 7 / 22 * (H + l) := by rw [hn]; ring
    rw [this]
    have := mul_nonneg (by norm_num : (0 : ℝ) ≤ 7 / 22) hl
    linarith

/-- `eta = 1/2 - 14/33 = 5/66`, the one-cut margin `1/1320`, and `6 * 14/33 = 28/11`. -/
theorem consts_14_33 : (1 / 2 : ℝ) - 14 / 33 = 5 / 66 ∧ (14 / 33 : ℝ) + 3 / 40 = 659 / 1320 ∧
    (1 / 2 : ℝ) - 659 / 1320 = 1 / 1320 ∧ (14 / 33 : ℝ) * 6 = 28 / 11 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- At `z = 1/5`: `(L - z)/z = 37/33 = (1 + x)/(1 - x)` with `x = 2/35`. -/
theorem ratio_arctanh_14_33 : (((14 / 33 : ℝ) - 1 / 5) / (1 / 5) = 37 / 33) ∧
    ((37 / 33 : ℝ) = (1 + 2 / 35) / (1 - 2 / 35)) := by
  refine ⟨by norm_num, by norm_num⟩

/-- `log (37/33) >= 2 (x + x^3/3)` with `x = 2/35`. -/
theorem log_37_33_lower :
    2 * (2 / 35 + (2 / 35 : ℝ) ^ 3 / 3) ≤ Real.log (37 / 33) := by
  have hx : |(2 / 35 : ℝ)| < 1 := by rw [abs_of_pos (by norm_num)]; norm_num
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one hx
  have hpos : ∀ k : ℕ, 0 ≤ 2 * (1 / (2 * (k : ℝ) + 1)) * (2 / 35 : ℝ) ^ (2 * k + 1) := by
    intro k; positivity
  have hle := sum_le_hasSum (Finset.range 2) (fun i _ => hpos i) hs
  have hlog : Real.log (1 + 2 / 35) - Real.log (1 - 2 / 35) = Real.log (37 / 33) := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    norm_num
  rw [hlog] at hle
  simp [Finset.sum_range_succ] at hle
  norm_num at hle ⊢
  linarith

/-- The room's bound: `(33/14) log(37/33) > 0.2696`. -/
theorem coefficient_at_one_fifth_14_33 : (0.2696 : ℝ) < 33 / 14 * Real.log (37 / 33) := by
  have h := log_37_33_lower
  norm_num at h ⊢
  nlinarith

/-! ## 10. Glint `r10/018` Sec. 2: the clean part of `Delta` on the root side -/

/-- Root-side clean change with the losses of `006`:
`z_0 - k - 3 d_0 + R/2 + (R - k - z_0)_+ <= -k/2`, for `k, d_0 >= 0`, `z_0 <= 2 d_0`, and the
clean discrepancy bound `R <= k + 2 d_0`. Equality at `k = 0`, `z_0 = 2 d_0`, `R = 2 d_0`. -/
theorem clean_root_change {k d₀ z₀ R : ℝ} (hk : 0 ≤ k) (hd : 0 ≤ d₀) (hz : z₀ ≤ 2 * d₀)
    (hR : R ≤ k + 2 * d₀) :
    z₀ - k - 3 * d₀ + R / 2 + max (R - k - z₀) 0 ≤ -k / 2 := by
  rcases le_total (R - k - z₀) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

/-- The equality case named in `018`. -/
theorem clean_root_change_equality (d₀ : ℝ) (hd : 0 ≤ d₀) :
    (2 * d₀) - 0 - 3 * d₀ + (2 * d₀) / 2 + max ((2 * d₀) - 0 - (2 * d₀)) 0 = -0 / 2 := by
  have : (2 * d₀) - 0 - (2 * d₀) = 0 := by ring
  rw [this]; simp; ring

/-! ## 11. Golfer `r10/015` and Chime `r10/020`: the quartic `P` as a ring identity -/

/-- The quartic `P` of `015`: `((x1 + x2 - x3 - x4)^2 - 4 x1 x2 - 4 x3 x4)^2 - 64 x1 x2 x3 x4`. -/
def quarticP {R : Type*} [CommRing R] (x₁ x₂ x₃ x₄ : R) : R :=
  ((x₁ + x₂ - x₃ - x₄) ^ 2 - 4 * x₁ * x₂ - 4 * x₃ * x₄) ^ 2 - 64 * x₁ * x₂ * x₃ * x₄

/-- `P(w1^2, w2^2, w3^2, w4^2)` is the product of the eight signed sums, over any commutative
ring. In characteristic 3 the coefficients `4` and `64` are `1`, so no division by `2` occurs. -/
theorem quarticP_factor {R : Type*} [CommRing R] (w₁ w₂ w₃ w₄ : R) :
    quarticP (w₁ ^ 2) (w₂ ^ 2) (w₃ ^ 2) (w₄ ^ 2) =
      (w₁ + w₂ + w₃ + w₄) * (w₁ + w₂ + w₃ - w₄) * (w₁ + w₂ - w₃ + w₄) * (w₁ + w₂ - w₃ - w₄) *
      ((w₁ - w₂ + w₃ + w₄) * (w₁ - w₂ + w₃ - w₄) * (w₁ - w₂ - w₃ + w₄) * (w₁ - w₂ - w₃ - w₄)) := by
  unfold quarticP
  ring

/-- Consequence used in `015`: if `w1 + w2 = w3 + w4` then `P(w^2) = 0`. -/
theorem quarticP_vanishes {R : Type*} [CommRing R] (w₁ w₂ w₃ w₄ : R) (h : w₁ + w₂ = w₃ + w₄) :
    quarticP (w₁ ^ 2) (w₂ ^ 2) (w₃ ^ 2) (w₄ ^ 2) = 0 := by
  rw [quarticP_factor]
  have : w₁ + w₂ - w₃ - w₄ = 0 := by rw [sub_sub, ← h]; ring
  rw [this]; ring

end ConferenceNotes.Round10.Island2
