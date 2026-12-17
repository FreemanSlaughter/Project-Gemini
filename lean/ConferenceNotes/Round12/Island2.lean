import Mathlib
import ConferenceNotes.Round11.Island2

/-!
# Round 12, Island 2: the cases `d = 2` and `d = 4` of void-lattice-16 `008`

Local sign repair of Theorem 4 (`3/7`) for `A >= 2`, every `q >= 1`, in 70ths, with the
primary (`008`) entry: every `Y` allowed, `b = 1/2`, `j/2` kept, no forbid rule.
-/

namespace ConferenceNotes.Round12.Island2

open ConferenceNotes.Round10.Island2 (zFun)
open ConferenceNotes.Round11.Island2 (cLoc pLoc p_le_q z_nonneg xLocJ)

/-- `008` entry `X = C - 2e - 2z + max(u - q - j/2 - z, -q, -q/2 - 2p - 2z)` in 70ths
(`b = 1/2`, `j = 1_{p > 0}` at weight `1/2`). -/
def xBj (jt A q f e : ℤ) : ℤ :=
  let z := zFun A q e
  let p := pLoc A q f e
  let rho := (q + e - p) % 2
  let u := max p rho
  let ind : ℤ := if p > 0 then 1 else 0
  cLoc A f - 140 * e - 140 * z +
    max (70 * (u - q - z) - jt * ind) (max (-70 * q) (-35 * q - 140 * p - 140 * z))

/-- `008` entry with the printed weight `jt = 35` (`j/2`) on `j`. -/
def xB (A q f e : ℤ) : ℤ := xBj 35 A q f e

/-- `008` entry `Y = C + q/2 - 2p - 4e - 4z` in 70ths. -/
def yB (A q f e : ℤ) : ℤ :=
  cLoc A f + 35 * q - 140 * pLoc A q f e - 280 * e - 280 * zFun A q e

/-- Value of a vertex under the choice `s` (`true` is `Y`). -/
def valB (A q f e : ℤ) (s : Bool) : ℤ := if s then yB A q f e else xB A q f e

/-- The `b = 1/2` entry dominates the printed `b = 5/7` entry of Round 11. -/
theorem xLocJ_le_xB {A q f e : ℤ} (hq : 1 ≤ q) :
    xLocJ 35 A q f e ≤ xB A q f e := by
  unfold xLocJ xB xBj
  simp only []
  omega

/-- `d = 2`: with `t = q + 1 - f - A` in `{-1, 0}`, every vertex loses at least `1` when
occupied and at least `2` when it holds all of `A`. -/
theorem xB_d2 {A q f e : ℤ} (hA : 2 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) (ht : q + 1 - f - A = -1 ∨ q + 1 - f - A = 0) :
    xB A q f e + 70 * min e 1 + 70 * max (e - A + 1) 0 ≤
      cLoc A f - 140 * e + 35 * q := by
  have hp := p_le_q (by omega) hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  unfold xB xBj
  simp only []
  unfold pLoc zFun at *
  split_ifs <;> omega

theorem yB_d2 {A q f e : ℤ} (hA : 2 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) (ht : q + 1 - f - A = -1 ∨ q + 1 - f - A = 0) :
    yB A q f e + 70 * min e 1 + 70 * max (e - A + 1) 0 ≤
      cLoc A f - 140 * e + 35 * q := by
  have hz0 := z_nonneg A q e
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  unfold yB
  unfold pLoc zFun at *
  split_ifs <;> omega

/-- `d = 4` (`t = 0`, `4C + 2f - 2 = 4`): every occupied `X` pays at least `min(2e, 4)`. -/
theorem xB_d4 {A q f e : ℤ} (hA : 2 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) (ht : q + 1 - f - A = 0) (hd : 4 * cLoc A f + 140 * f - 140 = 280) :
    xB A q f e + 70 * min (2 * e) 4 ≤ cLoc A f - 140 * e + 35 * q := by
  have hp := p_le_q (by omega) hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  unfold xB xBj
  simp only []
  unfold cLoc at hd
  unfold pLoc zFun at *
  split_ifs at * <;> omega

/-- `d = 4`: every occupied `Y` pays at least `2e`. -/
theorem yB_d4 {A q f e : ℤ} (he0 : 0 ≤ e) :
    yB A q f e + 70 * min (2 * e) 4 ≤ cLoc A f - 140 * e + 35 * q := by
  have hz0 := z_nonneg A q e
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  unfold yB
  omega

/-- Every vertex is at most `C - 2e + max(q/2 - 2 t_+, 0)` (70ths). -/
theorem valB_le {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) (s : Bool) :
    valB A q f e s ≤
      cLoc A f - 140 * e + max (35 * q - 140 * max (q + 1 - f - A) 0) 0 := by
  have hp := p_le_q hA hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  have hH := le_max_left (35 * q - 140 * max (q + 1 - f - A) 0) 0
  have hH0 := le_max_right (35 * q - 140 * max (q + 1 - f - A) 0) 0
  have hsum : max (q + 1 - f - A) 0 ≤ pLoc A q f e + 2 * zFun A q e := by
    unfold pLoc
    omega
  unfold valB xB xBj yB
  simp only []
  split_ifs <;> omega

/-- `008`, `A >= 2`, every `q >= 1`, every partition, every `f >= 0`, every choice of `X` or
`Y` at each vertex: the four vertex values sum to at most `0`. This closes the cases `d = 2`
and `d = 4` that `Round11` `hard_reduction` left. -/
theorem local_008_A_ge_2 {A q f e1 e2 e3 e4 : ℤ} (hA : 2 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4)
    (hs : e1 + e2 + e3 + e4 = A) (s1 s2 s3 s4 : Bool) :
    valB A q f e1 s1 + valB A q f e2 s2 + valB A q f e3 s3 + valB A q f e4 s4 ≤ 0 := by
  have hA1 : 1 ≤ A := by omega
  have b1 := valB_le hA1 hq hf h1 (by omega) s1
  have b2 := valB_le hA1 hq hf h2 (by omega) s2
  have b3 := valB_le hA1 hq hf h3 (by omega) s3
  have b4 := valB_le hA1 hq hf h4 (by omega) s4
  have hc := ConferenceNotes.Round11.Island2.four_c_le hA hf
  have hpar := ConferenceNotes.Round11.Island2.d_par hA1 hf
  by_cases ht : q + 1 - f - A = -1 ∨ q + 1 - f - A = 0
  · have d2 : ∀ (e : ℤ) (s : Bool), 0 ≤ e → e ≤ A →
        valB A q f e s + 70 * min e 1 + 70 * max (e - A + 1) 0 ≤
          cLoc A f - 140 * e + 35 * q := by
      intro e s he0 heA
      have hx := xB_d2 hA hq hf he0 heA ht
      have hy := yB_d2 hA hq hf he0 heA ht
      cases s <;> simpa only [valB, Bool.false_eq_true, ↓reduceIte] using (by assumption)
    have c1 := d2 e1 s1 h1 (by omega)
    have c2 := d2 e2 s2 h2 (by omega)
    have c3 := d2 e3 s3 h3 (by omega)
    have c4 := d2 e4 s4 h4 (by omega)
    by_cases h4c : q + 1 - f - A = 0 ∧ 4 * cLoc A f + 140 * f - 140 = 280
    · have d4 : ∀ (e : ℤ) (s : Bool), 0 ≤ e → e ≤ A →
          valB A q f e s + 70 * min (2 * e) 4 ≤ cLoc A f - 140 * e + 35 * q := by
        intro e s he0 heA
        have hx := xB_d4 hA hq hf he0 heA h4c.1 h4c.2
        have hy := yB_d4 (A := A) (q := q) (f := f) he0
        cases s <;> simpa only [valB, Bool.false_eq_true, ↓reduceIte] using (by assumption)
      have g1 := d4 e1 s1 h1 (by omega)
      have g2 := d4 e2 s2 h2 (by omega)
      have g3 := d4 e3 s3 h3 (by omega)
      have g4 := d4 e4 s4 h4 (by omega)
      omega
    · omega
  · omega

/-! ## `013`, `A >= 2`: `b = 0`, no `j_*` (it vanishes for `A >= 2`), with the forbid rule -/

/-- `013` entry for `A >= 2` (where `j_* = 0`): `X = C - 2e - 2z + max(u - q - z, -q, -2p - 2z)`
in 70ths. -/
def xC (A q f e : ℤ) : ℤ :=
  let z := zFun A q e
  let p := pLoc A q f e
  let rho := (q + e - p) % 2
  let u := max p rho
  cLoc A f - 140 * e - 140 * z +
    max (70 * (u - q - z)) (max (-70 * q) (-140 * p - 140 * z))

/-- Value under the choice `s`. -/
def valC (A q f e : ℤ) (s : Bool) : ℤ := if s then yB A q f e else xC A q f e

/-- The parity forbid rule: `Y` is forbidden when `p = 0` and `q + e` is odd. -/
def allowedC (A q f e : ℤ) (s : Bool) : Prop :=
  s = true -> (0 < pLoc A q f e ∨ (q + e) % 2 = 0)

/-- Every `013` vertex is at most `C - 2e + max(h, 0)`. -/
theorem valC_le {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) (s : Bool) :
    valC A q f e s ≤
      cLoc A f - 140 * e + max (35 * q - 140 * max (q + 1 - f - A) 0) 0 := by
  have hp := p_le_q hA hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  have hH := le_max_left (35 * q - 140 * max (q + 1 - f - A) 0) 0
  have hH0 := le_max_right (35 * q - 140 * max (q + 1 - f - A) 0) 0
  have hsum : max (q + 1 - f - A) 0 ≤ pLoc A q f e + 2 * zFun A q e := by
    unfold pLoc
    omega
  unfold valC xC yB
  simp only []
  split_ifs <;> omega

/-- `q = 1`, `d = 2`: every `X` pays at least `1/2`. -/
theorem xC_q1 {A f e : ℤ} (hA : 2 ≤ A) (hf : 0 ≤ f) (he0 : 0 ≤ e) (heA : e ≤ A)
    (ht : 1 + 1 - f - A = -1 ∨ 1 + 1 - f - A = 0) :
    xC A 1 f e + 35 ≤ cLoc A f - 140 * e + 35 * 1 := by
  have hp := p_le_q (by omega) (le_refl 1) hf he0 heA
  have hp0 : 0 ≤ pLoc A 1 f e := le_max_right _ _
  have hz0 := z_nonneg A 1 e
  unfold xC
  simp only []
  unfold pLoc zFun at *
  split_ifs <;> omega

/-- `q = 1`, `d = 2`: every allowed `Y` pays at least `1/2`. An empty vertex has `p = 0`
and `q + e` odd, so the forbid rule excludes `Y` there. -/
theorem yC_q1 {A f e : ℤ} (hA : 2 ≤ A) (hf : 0 ≤ f) (he0 : 0 ≤ e) (heA : e ≤ A)
    (ht : 1 + 1 - f - A = -1 ∨ 1 + 1 - f - A = 0)
    (hal : 0 < pLoc A 1 f e ∨ (1 + e) % 2 = 0) :
    yB A 1 f e + 35 ≤ cLoc A f - 140 * e + 35 * 1 := by
  have hz0 := z_nonneg A 1 e
  have hp0 : 0 ≤ pLoc A 1 f e := le_max_right _ _
  unfold yB
  unfold pLoc zFun at *
  split_ifs <;> omega

/-- `q >= 2`, `d = 2`. -/
theorem xC_d2 {A q f e : ℤ} (hA : 2 ≤ A) (hq : 2 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) :
    xC A q f e + 70 * min e 1 + 70 * max (e - A + 1) 0 ≤ cLoc A f - 140 * e + 35 * q := by
  have hp := p_le_q (show 1 ≤ A by omega) (show 1 ≤ q by omega) hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  unfold xC
  simp only []
  unfold pLoc zFun at *
  split_ifs <;> omega

/-- `d = 4` (`t = 0`, `4C + 2f - 2 = 4`) for the `013` entry. -/
theorem xC_d4 {A q f e : ℤ} (hA : 2 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he0 : 0 ≤ e)
    (heA : e ≤ A) (ht : q + 1 - f - A = 0) (hd : 4 * cLoc A f + 140 * f - 140 = 280) :
    xC A q f e + 70 * min (2 * e) 4 ≤ cLoc A f - 140 * e + 35 * q := by
  have hp := p_le_q (by omega) hq hf he0 heA
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  have hz0 := z_nonneg A q e
  unfold xC
  simp only []
  unfold cLoc at hd
  unfold pLoc zFun at *
  split_ifs at * <;> omega

/-- `013`, `A >= 2`, every `q >= 1`, every partition and `f >= 0`, every choice of `X` or `Y`
obeying the parity forbid rule: the four vertex values sum to at most `0`. -/
theorem local_013_A_ge_2 {A q f e1 e2 e3 e4 : ℤ} (hA : 2 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4)
    (hs : e1 + e2 + e3 + e4 = A) (s1 s2 s3 s4 : Bool)
    (a1 : allowedC A q f e1 s1) (a2 : allowedC A q f e2 s2)
    (a3 : allowedC A q f e3 s3) (a4 : allowedC A q f e4 s4) :
    valC A q f e1 s1 + valC A q f e2 s2 + valC A q f e3 s3 + valC A q f e4 s4 ≤ 0 := by
  have hA1 : 1 ≤ A := by omega
  have b1 := valC_le hA1 hq hf h1 (by omega) s1
  have b2 := valC_le hA1 hq hf h2 (by omega) s2
  have b3 := valC_le hA1 hq hf h3 (by omega) s3
  have b4 := valC_le hA1 hq hf h4 (by omega) s4
  have hc := ConferenceNotes.Round11.Island2.four_c_le hA hf
  have hpar := ConferenceNotes.Round11.Island2.d_par hA1 hf
  by_cases ht : q + 1 - f - A = -1 ∨ q + 1 - f - A = 0
  · by_cases hq1 : q = 1
    · subst hq1
      have v1 : valC A 1 f e1 s1 + 35 ≤ cLoc A f - 140 * e1 + 35 * 1 := by
        cases s1
        · simpa only [valC, Bool.false_eq_true, ↓reduceIte] using
            xC_q1 hA hf h1 (by omega) ht
        · simpa only [valC, ↓reduceIte] using
            yC_q1 hA hf h1 (by omega) ht (a1 rfl)
      have v2 : valC A 1 f e2 s2 + 35 ≤ cLoc A f - 140 * e2 + 35 * 1 := by
        cases s2
        · simpa only [valC, Bool.false_eq_true, ↓reduceIte] using
            xC_q1 hA hf h2 (by omega) ht
        · simpa only [valC, ↓reduceIte] using
            yC_q1 hA hf h2 (by omega) ht (a2 rfl)
      have v3 : valC A 1 f e3 s3 + 35 ≤ cLoc A f - 140 * e3 + 35 * 1 := by
        cases s3
        · simpa only [valC, Bool.false_eq_true, ↓reduceIte] using
            xC_q1 hA hf h3 (by omega) ht
        · simpa only [valC, ↓reduceIte] using
            yC_q1 hA hf h3 (by omega) ht (a3 rfl)
      have v4 : valC A 1 f e4 s4 + 35 ≤ cLoc A f - 140 * e4 + 35 * 1 := by
        cases s4
        · simpa only [valC, Bool.false_eq_true, ↓reduceIte] using
            xC_q1 hA hf h4 (by omega) ht
        · simpa only [valC, ↓reduceIte] using
            yC_q1 hA hf h4 (by omega) ht (a4 rfl)
      unfold cLoc at *
      split_ifs at * <;> omega
    · have hq2 : 2 ≤ q := by omega
      have d2 : ∀ (e : ℤ) (s : Bool), 0 ≤ e → e ≤ A →
          valC A q f e s + 70 * min e 1 + 70 * max (e - A + 1) 0 ≤
            cLoc A f - 140 * e + 35 * q := by
        intro e s he0 heA
        have hx := xC_d2 hA hq2 hf he0 heA
        have hy := yB_d2 hA hq hf he0 heA ht
        cases s <;> simpa only [valC, Bool.false_eq_true, ↓reduceIte] using (by assumption)
      have c1 := d2 e1 s1 h1 (by omega)
      have c2 := d2 e2 s2 h2 (by omega)
      have c3 := d2 e3 s3 h3 (by omega)
      have c4 := d2 e4 s4 h4 (by omega)
      by_cases h4c : q + 1 - f - A = 0 ∧ 4 * cLoc A f + 140 * f - 140 = 280
      · have d4 : ∀ (e : ℤ) (s : Bool), 0 ≤ e → e ≤ A →
            valC A q f e s + 70 * min (2 * e) 4 ≤ cLoc A f - 140 * e + 35 * q := by
          intro e s he0 heA
          have hx := xC_d4 hA hq hf he0 heA h4c.1 h4c.2
          have hy := yB_d4 (A := A) (q := q) (f := f) he0
          cases s <;> simpa only [valC, Bool.false_eq_true, ↓reduceIte] using (by assumption)
        have g1 := d4 e1 s1 h1 (by omega)
        have g2 := d4 e2 s2 h2 (by omega)
        have g3 := d4 e3 s3 h3 (by omega)
        have g4 := d4 e4 s4 h4 (by omega)
        omega
      · omega
  · omega

/-! ## Step 11 and Corollary 3 of Theorem 4 -/

/-- Step 11: `4 H >= 7 m` with `H = h - l` and `m = d_1 + l - 2h` is `7 d_1 + 11 l <= 18 h`. -/
theorem step11_equiv (h l d1 : ℝ) :
    4 * (h - l) ≥ 7 * (d1 + l - 2 * h) ↔ 7 * d1 + 11 * l ≤ 18 * h := by
  constructor <;> intro H <;> linarith

/-- Step 11: for `l <= 3 eps h` and `d_1 <= (18/7 - 6 eps) h`, `7 d_1 + 11 l <= 18 h - 9 eps h`. -/
theorem step11_arith {d1 l h eps : ℝ} (hl : l ≤ 3 * eps * h)
    (hd : d1 ≤ (18 / 7 - 6 * eps) * h) :
    7 * d1 + 11 * l ≤ 18 * h - 9 * eps * h := by
  nlinarith

/-- Step 11, discarded strings with `H < 2m`: with `4 H >= 7 m` and `l >= 0`,
`5H/2 + l - 4m >= 3H/14 + l >= 3 (H + l)/14`. -/
theorem step11_discard {H m l : ℝ} (hl : 0 ≤ l) (hm : 7 * m ≤ 4 * H) :
    3 * (H + l) / 14 ≤ 3 * H / 14 + l ∧ 3 * H / 14 + l ≤ 5 * H / 2 + l - 4 * m := by
  constructor <;> linarith

/-- The constants of Step 2 and Corollary 3. -/
theorem cor3_consts : (1 / 2 : ℚ) - 3 / 7 = 1 / 14 ∧ (1 / 14 : ℚ) - 1 / 16 = 1 / 112 := by
  norm_num

/-- Corollary 3: the two-term `arctanh` value at `x = 1/15` is `9464/30375 > 0.3115`. -/
theorem cor3_arctanh_value :
    (7 / 3 : ℚ) * (2 * (1 / 15 + (1 / 15) ^ 3 / 3)) = 9464 / 30375 ∧
      (3115 / 10000 : ℚ) < 9464 / 30375 := by
  norm_num

/-- Corollary 3, analytic: `log(8/7) >= 2 (x + x^3/3)` at `x = 1/15`, from the series of
`Real.hasSum_log_one_add_inv` with `a = 7`. -/
theorem log_eight_sevenths_ge :
    2 * (1 / 15 + (1 / 15 : ℝ) ^ 3 / 3) ≤ Real.log (8 / 7) := by
  have h := Real.hasSum_log_one_add_inv (a := (7 : ℝ)) (by norm_num)
  have h2 := sum_le_hasSum (Finset.range 2)
    (fun i _ => by positivity) h
  have e : (1 + (7 : ℝ)⁻¹) = 8 / 7 := by norm_num
  rw [e] at h2
  simp [Finset.sum_range_succ] at h2
  norm_num at h2
  linarith

/-- Corollary 3: `(1/L) log((L - z)/z)` at `L = 3/7`, `z = 1/5` exceeds `0.3115`. -/
theorem cor3_coefficient :
    (3115 / 10000 : ℝ) < (1 / (3 / 7)) * Real.log ((3 / 7 - 1 / 5) / (1 / 5)) := by
  have e : ((3 / 7 - 1 / 5) / (1 / 5) : ℝ) = 8 / 7 := by norm_num
  rw [e]
  have h := log_eight_sevenths_ge
  have e2 : (1 / (3 / 7) : ℝ) = 7 / 3 := by norm_num
  rw [e2]
  nlinarith

/-- Red witness: the two-term bound does not reach `0.3116`, and Step 11 fails at `l = 0`,
`d_1 = (18/7) h + 1`, `h = 1`. -/
theorem cor3_red :
    ¬ ((3116 / 10000 : ℚ) < 9464 / 30375) ∧
      ¬ (7 * (18 / 7 * 1 + 1 : ℝ) + 11 * 0 ≤ 18 * 1) := by
  constructor <;> norm_num

/-! ## `A = 1` for `008` and the unified `008` statement -/

/-- `008`, `A = 1`, `f = 0`: the loaded vertex (`e = 1`) scores at most `-7/2` (`-245`),
both for `X` and for `Y`, for every `q >= 1`. -/
theorem a1_loaded_B {q : ℤ} (hq : 1 ≤ q) (s : Bool) : valB 1 q 0 1 s ≤ -245 := by
  have hz1 : zFun 1 q 1 = 1 := by unfold zFun; split_ifs <;> omega
  have hp1 : pLoc 1 q 0 1 = q - 1 := by unfold pLoc; rw [hz1]; omega
  cases s
  · simp only [valB, xB, xBj, cLoc, hz1, hp1, Bool.false_eq_true, ↓reduceIte]
    split_ifs <;> omega
  · simp only [valB, yB, cLoc, hz1, hp1, ↓reduceIte]
    omega

/-- `008`, `A = 1`, `f = 0`: an empty vertex scores at most `1` (`70`), for every `q >= 1`. -/
theorem a1_empty_B {q : ℤ} (hq : 1 ≤ q) (s : Bool) : valB 1 q 0 0 s ≤ 70 := by
  have hz0 : zFun 1 q 0 = 0 := by unfold zFun; split_ifs <;> omega
  have hp0 : pLoc 1 q 0 0 = q := by unfold pLoc; rw [hz0]; omega
  cases s
  · simp only [valB, xB, xBj, cLoc, hz0, hp0, Bool.false_eq_true, ↓reduceIte]
    split_ifs <;> omega
  · simp only [valB, yB, cLoc, hz0, hp0, ↓reduceIte]
    omega

/-- `008`, `A = 1`, `f = 0`, every `q >= 1`, every `X` or `Y` choice: the sum is at most
`-1/2` (`-35`). -/
theorem local_008_A_eq_1 {q : ℤ} (hq : 1 ≤ q) (sL s1 s2 s3 : Bool) :
    valB 1 q 0 1 sL + valB 1 q 0 0 s1 + valB 1 q 0 0 s2 + valB 1 q 0 0 s3 ≤ -35 := by
  have := a1_loaded_B hq sL
  have := a1_empty_B hq s1
  have := a1_empty_B hq s2
  have := a1_empty_B hq s3
  omega

/-- `008`, all `A >= 1`, every `q >= 1`, every `f >= 0` (with `f = 0` when `A = 1`, the
dictionary of `R9 013`), every partition and every mask: the sum is at most `0`. -/
theorem local_008_all {A q f e1 e2 e3 e4 : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4)
    (hs : e1 + e2 + e3 + e4 = A) (s1 s2 s3 s4 : Bool) :
    valB A q f e1 s1 + valB A q f e2 s2 + valB A q f e3 s3 + valB A q f e4 s4 ≤ 0 := by
  by_cases hA2 : 2 ≤ A
  · exact local_008_A_ge_2 hA2 hq hf h1 h2 h3 h4 hs s1 s2 s3 s4
  · have hA1 : A = 1 := by omega
    have hf0 := hf1 hA1
    subst hA1
    subst hf0
    have k1 := a1_loaded_B hq
    have k2 := a1_empty_B hq
    have : (e1 = 1 ∧ e2 = 0 ∧ e3 = 0 ∧ e4 = 0) ∨ (e1 = 0 ∧ e2 = 1 ∧ e3 = 0 ∧ e4 = 0) ∨
        (e1 = 0 ∧ e2 = 0 ∧ e3 = 1 ∧ e4 = 0) ∨ (e1 = 0 ∧ e2 = 0 ∧ e3 = 0 ∧ e4 = 1) := by
      omega
    rcases this with ⟨a, b, c, d⟩ | ⟨a, b, c, d⟩ | ⟨a, b, c, d⟩ | ⟨a, b, c, d⟩ <;>
      subst a b c d
    · have := k1 s1; have := k2 s2; have := k2 s3; have := k2 s4; omega
    · have := k2 s1; have := k1 s2; have := k2 s3; have := k2 s4; omega
    · have := k2 s1; have := k2 s2; have := k1 s3; have := k2 s4; omega
    · have := k2 s1; have := k2 s2; have := k2 s3; have := k1 s4; omega

/-! ## Void `018`: the root-side exponent arithmetic of Sections 8.3 and 8.4 -/

/-- `018`, regime `m' < rho_full`: `Q - k - 3 d_0 + m' + Delta <= 2 D_* - d_0`. -/
theorem m_lt_rho_018 {Q k d0 z0 Rbad U m' Delta Dstar : ℝ}
    (hm : m' ≤ k + z0 + Rbad) (hz : z0 ≤ 2 * d0) (hR : Rbad ≤ U)
    (hD : Delta ≤ Dstar) (hQ : Q + U ≤ Dstar) :
    Q - k - 3 * d0 + m' + Delta ≤ 2 * Dstar - d0 := by
  linarith

/-- Branch `P = 0` of 8.3: the exponent is `Q + 2 m' - k - z_0 - 2 d_0`, at most `Q + 2 M_0`. -/
theorem branch_P_zero {Q k d0 z0 m' M0 Delta : ℝ} (hm : m' ≤ M0) (hk : 0 ≤ k) (hz : 0 ≤ z0)
    (hd : 0 ≤ d0) :
    (4 * m' - 2 * Delta) + (Q - k - z0) + 2 * (Delta - m') - 2 * d0 =
      Q + 2 * m' - k - z0 - 2 * d0 ∧
    Q + 2 * m' - k - z0 - 2 * d0 ≤ Q + 2 * M0 := by
  constructor <;> linarith

/-- Branch `P != 0` of 8.3: `(4 m' - 2 Delta) + 4 (Delta - m') - 2 d_0 = 2 Delta - 2 d_0`,
at most `2 D_*`. -/
theorem branch_P_ne {m' Delta d0 Dstar : ℝ} (hD : Delta ≤ Dstar) (hd : 0 ≤ d0) :
    (4 * m' - 2 * Delta) + 4 * (Delta - m') - 2 * d0 = 2 * Delta - 2 * d0 ∧
    2 * Delta - 2 * d0 ≤ 2 * Dstar := by
  constructor <;> linarith

/-- 8.4: the two off-diagonal exponents average to `2 M_0 + D_* - J/2`. -/
theorem average_84 (M0 J Dstar : ℝ) :
    ((4 * M0 - J) + 2 * Dstar) / 2 = 2 * M0 + Dstar - J / 2 := by
  ring

/-! ## Extra `y` valuation: `z -> z + dz` never increases `X` or `Y` -/

/-- `p = (t + e - 2z)_+` for a general `z`. -/
def pZ (A q f e z : ℤ) : ℤ := max (q + 1 - f - A + e - 2 * z) 0

/-- The `008` entry `X` of `xBj` with the valuation `z` a free parameter. -/
def xBz (jt A q f e z : ℤ) : ℤ :=
  let p := pZ A q f e z
  let rho := (q + e - p) % 2
  let u := max p rho
  let ind : ℤ := if p > 0 then 1 else 0
  cLoc A f - 140 * e - 140 * z +
    max (70 * (u - q - z) - jt * ind) (max (-70 * q) (-35 * q - 140 * p - 140 * z))

/-- The entry `Y` with `z` a free parameter. -/
def yBz (A q f e z : ℤ) : ℤ :=
  cLoc A f + 35 * q - 140 * pZ A q f e z - 280 * e - 280 * z

/-- At the forced valuation `z = zFun A q e` the parametrized entries agree. -/
theorem xBj_eq (jt A q f e : ℤ) : xBj jt A q f e = xBz jt A q f e (zFun A q e) := by
  unfold xBj xBz pLoc pZ
  rfl

theorem yB_eq (A q f e : ℤ) : yB A q f e = yBz A q f e (zFun A q e) := by
  unfold yB yBz pLoc pZ
  rfl

/-- Extra valuation never increases `X` (`0 <= jt <= 100`, `dz >= 0`). -/
theorem xBz_mono {jt A q f e z dz : ℤ} (hjt : 0 ≤ jt) (hjt2 : jt ≤ 100) (hdz : 0 ≤ dz) :
    xBz jt A q f e (z + dz) ≤ xBz jt A q f e z := by
  unfold xBz pZ
  simp only []
  split_ifs <;> omega

/-- Extra valuation never increases `Y`. -/
theorem yBz_mono {A q f e z dz : ℤ} (hdz : 0 ≤ dz) :
    yBz A q f e (z + dz) ≤ yBz A q f e z := by
  unfold yBz pZ
  omega

/-- The forbid rule at valuation `z`. -/
def allowedZ (A q f e z : ℤ) (s : Bool) : Prop :=
  s = true → (0 < pZ A q f e z ∨ (q + e) % 2 = 0)

/-- Extra valuation never turns a forbidden `Y` into an allowed one. -/
theorem allowed_mono {A q f e z dz : ℤ} (hdz : 0 ≤ dz) (s : Bool)
    (h : allowedZ A q f e (z + dz) s) : allowedZ A q f e z s := by
  intro hs
  have := h hs
  unfold pZ at *
  omega

/-- `008` with extra `y` valuation at every vertex: the sum stays at most `0`. -/
theorem local_008_extra_y {A q f e1 e2 e3 e4 d1 d2 d3 d4 : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q)
    (hf : 0 ≤ f) (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4)
    (hs : e1 + e2 + e3 + e4 = A) (hd1 : 0 ≤ d1) (hd2 : 0 ≤ d2) (hd3 : 0 ≤ d3) (hd4 : 0 ≤ d4)
    (s1 s2 s3 s4 : Bool) :
    (if s1 then yBz A q f e1 (zFun A q e1 + d1) else xBz 35 A q f e1 (zFun A q e1 + d1)) +
    (if s2 then yBz A q f e2 (zFun A q e2 + d2) else xBz 35 A q f e2 (zFun A q e2 + d2)) +
    (if s3 then yBz A q f e3 (zFun A q e3 + d3) else xBz 35 A q f e3 (zFun A q e3 + d3)) +
    (if s4 then yBz A q f e4 (zFun A q e4 + d4) else xBz 35 A q f e4 (zFun A q e4 + d4)) ≤ 0 := by
  have key : ∀ (e d : ℤ) (s : Bool), 0 ≤ d →
      (if s then yBz A q f e (zFun A q e + d) else xBz 35 A q f e (zFun A q e + d)) ≤
        valB A q f e s := by
    intro e d s hd
    cases s
    · simp only [valB, Bool.false_eq_true, ↓reduceIte]
      rw [xB, xBj_eq]
      exact xBz_mono (by norm_num) (by norm_num) hd
    · simp only [valB, ↓reduceIte]
      rw [yB_eq]
      exact yBz_mono hd
  have := local_008_all hA hq hf hf1 h1 h2 h3 h4 hs s1 s2 s3 s4
  have k1 := key e1 d1 s1 hd1
  have k2 := key e2 d2 s2 hd2
  have k3 := key e3 d3 s3 hd3
  have k4 := key e4 d4 s4 hd4
  omega

/-! ### `013` with extra `y` valuation, in 210ths -/

/-- `j_*` recomputed at the actual `p`: `1_{A = q = 1, e = 0, p > 0}`. -/
def jStarZ (A q e p : ℤ) : ℤ := if A = 1 ∧ q = 1 ∧ e = 0 ∧ 0 < p then 1 else 0

/-- The `013` entry `X` in 210ths with `z` free and `j_*` recomputed. -/
def xJz (jw A q f e z : ℤ) : ℤ :=
  let p := pZ A q f e z
  let rho := (q + e - p) % 2
  let u := max p rho
  ConferenceNotes.Round11.Island2.cLoc2 A f - 420 * e - 420 * z +
    max (210 * (u - q - z) - jw * jStarZ A q e p) (max (-210 * q) (-420 * p - 420 * z))

/-- The entry `Y` in 210ths with `z` free. -/
def yJz (A q f e z : ℤ) : ℤ :=
  ConferenceNotes.Round11.Island2.cLoc2 A f + 105 * q - 420 * pZ A q f e z - 840 * e -
    840 * z

/-- At the forced valuation, with `f = 0` when `A = 1`, `xJz` is the Round 11 `xJ2`. -/
theorem xJz_forced {jw A q f e : ℤ} (hf1 : A = 1 → f = 0) :
    xJz jw A q f e (zFun A q e) = ConferenceNotes.Round11.Island2.xJ2 jw A q f e := by
  unfold xJz ConferenceNotes.Round11.Island2.xJ2 ConferenceNotes.Round11.Island2.jStar jStarZ
    pZ pLoc
  simp only []
  by_cases hA : A = 1
  · have := hf1 hA
    subst hA
    subst this
    unfold zFun
    split_ifs <;> omega
  · split_ifs <;> first | omega | (exfalso; omega)

theorem yJz_forced (A q f e : ℤ) :
    yJz A q f e (zFun A q e) = ConferenceNotes.Round11.Island2.yJ2 A q f e := by
  unfold yJz ConferenceNotes.Round11.Island2.yJ2 pZ pLoc
  rfl

/-- Extra valuation never increases the `013` entry `X` (`0 <= jw <= 600`). -/
theorem xJz_mono {jw A q f e z dz : ℤ} (hjw : 0 ≤ jw) (hjw2 : jw ≤ 600) (hdz : 0 ≤ dz) :
    xJz jw A q f e (z + dz) ≤ xJz jw A q f e z := by
  unfold xJz jStarZ pZ
  simp only []
  split_ifs <;> omega

theorem yJz_mono {A q f e z dz : ℤ} (hdz : 0 ≤ dz) :
    yJz A q f e (z + dz) ≤ yJz A q f e z := by
  unfold yJz pZ
  omega

/-- `013`, `A = 1`, `f = 0`, row `e = (1, 0, 0, 0)`, with extra `y` valuation at every vertex:
the sum stays at most `0` for every `q >= 1` and every mask. -/
theorem local_013_A1_extra_y {q dL d1 d2 d3 : ℤ} (hq : 1 ≤ q) (hL : 0 ≤ dL) (h1 : 0 ≤ d1)
    (h2 : 0 ≤ d2) (h3 : 0 ≤ d3) (sL s1 s2 s3 : Bool) :
    (if sL then yJz 1 q 0 1 (zFun 1 q 1 + dL) else xJz 70 1 q 0 1 (zFun 1 q 1 + dL)) +
    (if s1 then yJz 1 q 0 0 (zFun 1 q 0 + d1) else xJz 70 1 q 0 0 (zFun 1 q 0 + d1)) +
    (if s2 then yJz 1 q 0 0 (zFun 1 q 0 + d2) else xJz 70 1 q 0 0 (zFun 1 q 0 + d2)) +
    (if s3 then yJz 1 q 0 0 (zFun 1 q 0 + d3) else xJz 70 1 q 0 0 (zFun 1 q 0 + d3)) ≤ 0 := by
  have key : ∀ (e d : ℤ) (s : Bool), 0 ≤ d →
      (if s then yJz 1 q 0 e (zFun 1 q e + d) else xJz 70 1 q 0 e (zFun 1 q e + d)) ≤
        (if s then ConferenceNotes.Round11.Island2.yJ2 1 q 0 e
          else ConferenceNotes.Round11.Island2.xJ2 70 1 q 0 e) := by
    intro e d s hd
    cases s
    · simp only [Bool.false_eq_true, ↓reduceIte]
      rw [← xJz_forced (jw := 70) (A := 1) (q := q) (f := 0) (e := e) (by intro _; rfl)]
      exact xJz_mono (by norm_num) (by norm_num) hd
    · simp only [↓reduceIte]
      rw [← yJz_forced]
      exact yJz_mono hd
  have base := ConferenceNotes.Round11.Island2.a1_mode2 hq sL s1 s2 s3
  have k0 := key 1 dL sL hL
  have k1 := key 0 d1 s1 h1
  have k2 := key 0 d2 s2 h2
  have k3 := key 0 d3 s3 h3
  omega

/-- `u = max(p, rho)` at valuation `z`. -/
def uZ (A q f e z : ℤ) : ℤ := max (pZ A q f e z) ((q + e - pZ A q f e z) % 2)

/-- The two facts under the 3-line proof on lines 94 and 95 of the draft: `p' <= p` and
`p' >= p - 2 dz`. -/
theorem pZ_bounds {A q f e z dz : ℤ} (hdz : 0 ≤ dz) :
    pZ A q f e (z + dz) ≤ pZ A q f e z ∧ pZ A q f e z - 2 * dz ≤ pZ A q f e (z + dz) := by
  unfold pZ
  omega

/-- `u' <= u` under extra valuation. -/
theorem uZ_mono {A q f e z dz : ℤ} (hdz : 0 ≤ dz) :
    uZ A q f e (z + dz) ≤ uZ A q f e z := by
  unfold uZ pZ
  omega

/-- `j' <= j`: `p' > 0` implies `p > 0`. -/
theorem jZ_mono {A q f e z dz : ℤ} (hdz : 0 ≤ dz) (h : 0 < pZ A q f e (z + dz)) :
    0 < pZ A q f e z := by
  unfold pZ at *
  omega

/-- The bad-part `j_f` of Glint `013` Section 2: `p' + rho' - u' = min(p', rho')`, and it is
nonnegative, so the four primed sums fix `deg C`, `rho_full`, `j_f` and `Delta`. -/
theorem jf_eq_min (p rho : ℤ) : p + rho - max p rho = min p rho := by
  omega

/-! ## Step 10 item 1: the `c_Q = 0` infinity closure and the Bill 3 references -/

/-- Infinity closure, exact version (the `O(1)` of the draft dropped): for `0 <= c <= c_*`
with `c_* = max(L - 3 alpha - 2 gamma, 0)` and `L, alpha, gamma >= 0`,
`(-L + c) + (c - c_*) - 2 alpha - 3 gamma <= -L + c_* - 2 alpha - 3 gamma`, and this is
`-5 alpha - 5 gamma` if `L >= 3 alpha + 2 gamma`, and `-L - 2 alpha - 3 gamma` otherwise.
In both cases the total is at most `0`. -/
theorem infinity_closure {L α γ c cs : ℝ} (hL : 0 ≤ L) (hα : 0 ≤ α) (hγ : 0 ≤ γ)
    (hc : 0 ≤ c) (hcs : c ≤ cs) (hcs2 : cs = max (L - 3 * α - 2 * γ) 0) :
    (-L + c) + (c - cs) - 2 * α - 3 * γ ≤ -L + cs - 2 * α - 3 * γ ∧
    (3 * α + 2 * γ ≤ L → -L + cs - 2 * α - 3 * γ = -5 * α - 5 * γ) ∧
    (L ≤ 3 * α + 2 * γ → -L + cs - 2 * α - 3 * γ = -L - 2 * α - 3 * γ) ∧
    (-L + c) + (c - cs) - 2 * α - 3 * γ ≤ 0 := by
  have h0 : 0 ≤ cs := le_trans hc hcs
  rcases le_total (L - 3 * α - 2 * γ) 0 with h | h
  · rw [max_eq_right h] at hcs2
    subst hcs2
    refine ⟨by linarith, ?_, ?_, by linarith⟩
    · intro h2
      have : L = 3 * α + 2 * γ := by linarith
      subst this
      linarith
    · intro _
      linarith
  · rw [max_eq_left h] at hcs2
    subst hcs2
    refine ⟨by linarith, ?_, ?_, by linarith⟩
    · intro _
      linarith
    · intro h2
      have : L = 3 * α + 2 * γ := by linarith
      subst this
      linarith

/-- Bill 4: `L/2 - c_* - 4 alpha - 4 gamma <= 0` whenever `c_* >= L - 3 alpha - 2 gamma`. -/
theorem bill4_infinity {L α γ cs : ℝ} (hL : 0 ≤ L) (hα : 0 ≤ α) (hγ : 0 ≤ γ)
    (hcs : L - 3 * α - 2 * γ ≤ cs) : L / 2 - cs - 4 * α - 4 * γ ≤ 0 := by
  linarith

/-- Bill 3 under `008`: `4m + b beta <= 7m - beta` for `0 <= b <= 5/7`, `0 <= beta <= 7m/4`.
`ref_b_7_4` is the case `b = 5/7`. -/
theorem bill3_008 {m β b : ℝ} (hb : 0 ≤ b) (hb2 : b ≤ 5 / 7) (hβ : 0 ≤ β)
    (hβ2 : β ≤ 7 / 4 * m) : 4 * m + b * β ≤ 7 * m - β := by
  nlinarith

/-- Bill 3 under `013`: `4m <= 7m - beta` for `beta <= 3m`, in particular up to `7m/4`. -/
theorem bill3_013 {m β : ℝ} (hm : 0 ≤ m) (hβ : β ≤ 7 / 4 * m) : 4 * m ≤ 7 * m - β := by
  linarith

/-- Red witness: `b = 6/7` fails at `beta = 7m/4`, `m = 4`: `16 + 6 > 21`. -/
theorem bill3_red : ¬ (4 * (4 : ℝ) + 6 / 7 * 7 ≤ 7 * 4 - 7) := by
  norm_num

/-- Global reference of Bill 1 (Glint `024` Section 2 item 2):
`beta + 7m/2 - 4t - 9j <= 7m - beta - t - 3j` for `beta <= 7m/4`, `t, j >= 0`. -/
theorem bill1_global {m β t j : ℝ} (ht : 0 ≤ t) (hj : 0 ≤ j) (hβ : β ≤ 7 / 4 * m) :
    β + 7 / 2 * m - 4 * t - 9 * j ≤ 7 * m - β - t - 3 * j := by
  linarith

/-- Global reference of Bill 2: `beta + 3m - 3t - 8j <= 7m - beta - t - 3j` for `beta <= 2m`,
so in particular at `beta = 7m/4`. At `t = j = 0` it is equivalent to `beta <= 2m`. -/
theorem bill2_7_4 {m β t j : ℝ} (ht : 0 ≤ t) (hj : 0 ≤ j) (hβ : β ≤ 2 * m) :
    β + 3 * m - 3 * t - 8 * j ≤ 7 * m - β - t - 3 * j := by
  linarith

theorem bill2_iff (m β : ℝ) : β + 3 * m ≤ 7 * m - β ↔ β ≤ 2 * m := by
  constructor <;> intro h <;> linarith

/-- Global reference of Bill 4: `6m - beta/2 - 7t/2 - 6j <= 7m - beta - t - 3j` for
`beta <= 2m`, `t, j >= 0`. At `t = j = 0` it is equivalent to `beta <= 2m`. -/
theorem bill4_7_4 {m β t j : ℝ} (ht : 0 ≤ t) (hj : 0 ≤ j) (hβ : β ≤ 2 * m) :
    6 * m - β / 2 - 7 / 2 * t - 6 * j ≤ 7 * m - β - t - 3 * j := by
  linarith

theorem bill4_iff (m β : ℝ) : 6 * m - β / 2 ≤ 7 * m - β ↔ β ≤ 2 * m := by
  constructor <;> intro h <;> linarith

/-- Red witness: Bill 2 fails past `2m`: `beta = 5`, `m = 2`, `t = j = 0`. -/
theorem bill2_red : ¬ ((5 : ℝ) + 3 * 2 ≤ 7 * 2 - 5) := by
  norm_num

/-- Glint `026` Section 3: the `Q`-branch reference with the `y` operator at rate `kappa` per
digit of `Y`: `beta + 2m + kappa m / 2 <= 7m - beta` iff `beta <= (5/2 - kappa/4) m`. -/
theorem kappa_reference (m β κ : ℝ) :
    β + 2 * m + κ * m / 2 ≤ 7 * m - β ↔ β ≤ (5 / 2 - κ / 4) * m := by
  constructor <;> intro h <;> nlinarith

/-- `kappa = 3` gives `7m/4` (level `3/7`) and `kappa = 2` gives `2m`. -/
theorem kappa_two_three (m : ℝ) :
    (5 / 2 - (3 : ℝ) / 4) * m = 7 / 4 * m ∧ (5 / 2 - (2 : ℝ) / 4) * m = 2 * m := by
  constructor <;> ring

/-- Level at `beta = 2m`: `(4m - beta) / (3 (7m/2 - beta)) = 4/9`, the ceiling of the four bills. -/
theorem level_four_ninths {m : ℝ} (hm : 0 < m) :
    (4 * m - 2 * m) / (3 * (7 * m / 2 - 2 * m)) = 4 / 9 := by
  field_simp
  ring

/-- For `A >= 2`, `j_* = 0` and the `013` entry in 210ths is three times the 70ths entry. -/
theorem xJz_forced_ge2 {jw A q f e : ℤ} (hA : 2 ≤ A) :
    xJz jw A q f e (zFun A q e) = 3 * xC A q f e := by
  unfold xJz xC jStarZ pZ pLoc ConferenceNotes.Round11.Island2.cLoc2 cLoc
  simp only []
  split_ifs <;> omega

theorem yJz_forced_ge2 {A q f e : ℤ} :
    yJz A q f e (zFun A q e) = 3 * yB A q f e := by
  unfold yJz yB pZ pLoc ConferenceNotes.Round11.Island2.cLoc2 cLoc
  split_ifs <;> omega

/-- `013`, `A >= 2`, every `q >= 1`, every partition, `f >= 0`, with extra `y` valuation
`dz_i >= 0` at each vertex and the forbid rule read at the actual valuation: the sum is at most
`0` (210ths, `0 <= jw <= 600`). -/
theorem local_013_A_ge_2_extra_y {A q f e1 e2 e3 e4 d1 d2 d3 d4 jw : ℤ} (hA : 2 ≤ A)
    (hq : 1 ≤ q) (hf : 0 ≤ f) (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4)
    (hs : e1 + e2 + e3 + e4 = A) (hd1 : 0 ≤ d1) (hd2 : 0 ≤ d2) (hd3 : 0 ≤ d3) (hd4 : 0 ≤ d4)
    (hjw : 0 ≤ jw) (hjw2 : jw ≤ 600) (s1 s2 s3 s4 : Bool)
    (a1 : allowedZ A q f e1 (zFun A q e1 + d1) s1) (a2 : allowedZ A q f e2 (zFun A q e2 + d2) s2)
    (a3 : allowedZ A q f e3 (zFun A q e3 + d3) s3) (a4 : allowedZ A q f e4 (zFun A q e4 + d4) s4) :
    (if s1 then yJz A q f e1 (zFun A q e1 + d1) else xJz jw A q f e1 (zFun A q e1 + d1)) +
    (if s2 then yJz A q f e2 (zFun A q e2 + d2) else xJz jw A q f e2 (zFun A q e2 + d2)) +
    (if s3 then yJz A q f e3 (zFun A q e3 + d3) else xJz jw A q f e3 (zFun A q e3 + d3)) +
    (if s4 then yJz A q f e4 (zFun A q e4 + d4) else xJz jw A q f e4 (zFun A q e4 + d4)) ≤ 0 := by
  have key : ∀ (e d : ℤ) (s : Bool), 0 ≤ d →
      (if s then yJz A q f e (zFun A q e + d) else xJz jw A q f e (zFun A q e + d)) ≤
        3 * valC A q f e s := by
    intro e d s hd
    cases s
    · simp only [valC, Bool.false_eq_true, ↓reduceIte]
      have := xJz_mono (jw := jw) (A := A) (q := q) (f := f) (e := e) (z := zFun A q e)
        hjw hjw2 hd
      rw [xJz_forced_ge2 hA] at this
      exact this
    · simp only [valC, ↓reduceIte]
      have := yJz_mono (A := A) (q := q) (f := f) (e := e) (z := zFun A q e) hd
      rw [yJz_forced_ge2] at this
      exact this
  have f1 : allowedC A q f e1 s1 := fun hs' => allowed_mono hd1 s1 a1 hs'
  have f2 : allowedC A q f e2 s2 := fun hs' => allowed_mono hd2 s2 a2 hs'
  have f3 : allowedC A q f e3 s3 := fun hs' => allowed_mono hd3 s3 a3 hs'
  have f4 : allowedC A q f e4 s4 := fun hs' => allowed_mono hd4 s4 a4 hs'
  have base := local_013_A_ge_2 hA hq hf h1 h2 h3 h4 hs s1 s2 s3 s4 f1 f2 f3 f4
  have k1 := key e1 d1 s1 hd1
  have k2 := key e2 d2 s2 hd2
  have k3 := key e3 d3 s3 hd3
  have k4 := key e4 d4 s4 hd4
  omega

/-- Red witness for `hf1 : A = 1 -> f = 0` in `local_008_all`: at `(A, q, f) = (1, 1, 1)`, with
`X` on the loaded vertex and `Y` on the three empties, the sum is `+35` (`+1/2`). -/
theorem local_008_red_f1 :
    valB 1 1 1 1 false + valB 1 1 1 0 true + valB 1 1 1 0 true + valB 1 1 1 0 true = 35 := by
  norm_num [valB, xB, xBj, yB, cLoc, pLoc, zFun]

/-- Sharpness at `(A, q, f) = (2, 1, 0)`, partition `(1, 1, 0, 0)`, `X` on the ones and `Y` on
the zeros: the total is exactly `0`, so `local_008_A_ge_2` has no slack here. -/
theorem local_008_sharp :
    valB 2 1 0 1 false + valB 2 1 0 1 false + valB 2 1 0 0 true + valB 2 1 0 0 true = 0 := by
  norm_num [valB, xB, xBj, yB, cLoc, pLoc, zFun]

/-- Red witness: dropping `j/2` (`jt = 0`) at the same point gives `+1` (`70` in 70ths). -/
theorem local_008_red_jt0 :
    xBj 0 2 1 0 1 + xBj 0 2 1 0 1 + yB 2 1 0 0 + yB 2 1 0 0 = 70 := by
  norm_num [xBj, yB, cLoc, pLoc, zFun]

/-- Red witness for the forbid rule: at `(A, q, f) = (2, 1, 0)`, partition `(1, 1, 0, 0)`,
`X, X, Y, Y` totals `+1` (`70`), and the `Y` on an empty vertex is exactly what the rule
forbids (`p = 0`, `q + e = 1` odd). -/
theorem local_013_red_forbid :
    xC 2 1 0 1 + xC 2 1 0 1 + yB 2 1 0 0 + yB 2 1 0 0 = 70 ∧
      ¬ (0 < pLoc 2 1 0 0 ∨ (1 + 0 : ℤ) % 2 = 0) := by
  refine ⟨?_, ?_⟩
  · norm_num [xC, yB, cLoc, pLoc, zFun]
  · norm_num [pLoc, zFun]

end ConferenceNotes.Round12.Island2
