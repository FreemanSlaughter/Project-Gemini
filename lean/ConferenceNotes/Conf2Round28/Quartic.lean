import ConferenceNotes.Conf2Round27.Merge

/-!
# Quartic padding on the six-macro patch and its relaxations

One matching already prices the pure quartic at 36. All sign rows
for the pure integer witness hold through 35. The incidence argument
and translation of the averaged tests appear in cb27_four.md.
-/

namespace Coffee27.Four

/-- Evaluate a quartic in the number of tiny parts. -/
def poly (a b c d e t : ℝ) : ℝ := a+b*t+c*t^2+d*t^3+e*t^4

/-- The signed rows need no double merger. The common error is per list. -/
theorem bound (a b c d e f g h u v w z δ : ℝ)
    (h₁ : poly a b c d e 1 ≤ 1+δ) (h₂ : -poly a b c d e 6 ≤ 1+δ)
    (h₃ : poly a b c d e 21 ≤ 1+δ) (h₄ : poly a b c d e 35 ≤ 1+δ)
    (h₅ : f ≤ 3*(1+δ)) (h₆ : -poly f g h (2*d+z) (3*e) 5 ≤ 3*(1+δ))
    (h₇ : poly f g h (2*d+z) (3*e) 18 ≤ 3*(1+δ))
    (h₈ : -poly f g h (2*d+z) (3*e) 31 ≤ 3*(1+δ))
    (h₉ : -poly u v w z e 5 ≤ 1+δ) (h₁₀ : poly u v w z e 18 ≤ 1+δ)
    (h₁₁ : -poly u v w z e 31 ≤ 1+δ) (h₁₂ : poly u v w z e 36 ≤ 1+δ) :
    1+a ≤ 20337104/6836895 + 13500209/6836895*δ := by
  unfold poly at *
  linarith

/-- Evaluate the seventeen distinct signs for one padding count. -/
def signs (k : ℕ) : Bool :=
  let t : ℤ := k
  Conf2Round27.Merge.allRows 10000000 (10000000-7818353*t+1120060*t^2-51481*t^3+736*t^4)
    (-393473-363543*t+37452*t^2-814*t^3) (770388-91886*t+2200*t^2)
    (89335-3307*t) (-3437546+1031180*t-72215*t^2+1403*t^3)
    (56062+7035*t-608*t^2) (3655676-843351*t+49541*t^2-833*t^3) ((-1)^k)

set_option maxRecDepth 4096 in
/-- Every sign holds through 35 and the next test fails. -/
theorem witness : (∀ k : Fin 36, signs k = true) ∧ signs 36 = false := by
  decide

/-- Verify the initial witness density, upper gap and triple merger at count 36. -/
theorem gaps :
    (2*10000000+6*(-393473)+15*770388+10*89335 : ℤ) = 30088332 ∧
    30088332 > 3*10000000 ∧ 20337104 < 3*6836895 ∧
    (let t : ℤ := 36
     10000000 - (10000000-7818353*t+1120060*t^2-51481*t^3+736*t^4)
       - 3*(-3437546+1031180*t-72215*t^2+1403*t^3) = -21094878) := by
  decide

end Coffee27.Four


namespace Conf2Round28.Quartic

open Coffee27.Four

/-- The double-merger polynomial after eliminating the affine difference. -/
def doubleSum (a b c d e f g h j u v x : ℝ) : ℝ :=
  4 * poly f g h j e x - poly a b c d e x + u + v*x

/-- Signed observation bound with a common per-list error through count 38. -/
theorem scalar_38 (a b c d e δ : ℝ)
    (h0_1 : poly a b c d e 1 ≤ 1+δ)
    (h0_6 : -poly a b c d e 6 ≤ 1+δ)
    (h0_19 : poly a b c d e 19 ≤ 1+δ)
    (h0_32 : -poly a b c d e 32 ≤ 1+δ)
    (h0_37 : poly a b c d e 37 ≤ 1+δ)
    : 1+a ≤ 79104/26195 + 52909/26195*δ := by
  unfold poly at *
  linarith

/-- Exact witness for 1 polynomial rows through count 38. -/
def signs0 (m : ℕ) : Bool :=
  let t : ℤ := m
  let s := (-1 : ℤ)^m
  let p := 52909-30248*t+3684*t^2-152*t^3+2*t^4
  decide (-s*p ≤ 26195 ∧ s*p ≤ 4*26195)

set_option maxRecDepth 4096 in
/-- The witness attains the displayed price, with its strict comparison to three. -/
theorem scalar_38_sharp :
    (∀ t : Fin 39, signs0 t = true) ∧
    (26195 + 52909) * 26195 = 26195 * 79104 ∧
    79104 > (3 : ℕ) * 26195 := by
  decide

/-- Signed observation bound with a common per-list error through count 39. -/
theorem scalar_39 (a b c d e δ : ℝ)
    (h0_1 : poly a b c d e 1 ≤ 1+δ)
    (h0_6 : -poly a b c d e 6 ≤ 1+δ)
    (h0_19 : poly a b c d e 19 ≤ 1+δ)
    (h0_34 : -poly a b c d e 34 ≤ 1+δ)
    (h0_39 : poly a b c d e 39 ≤ 1+δ)
    : 1+a ≤ 816/275 + 541/275*δ := by
  unfold poly at *
  linarith

/-- Exact witness for 1 polynomial rows through count 39. -/
def signs1 (m : ℕ) : Bool :=
  let t : ℤ := m
  let s := (-1 : ℤ)^m
  let p := 63297-35040*t+4076*t^2-160*t^3+2*t^4
  decide (-s*p ≤ 32175)

set_option maxRecDepth 4096 in
/-- The witness attains the displayed price, with its strict comparison to three. -/
theorem scalar_39_sharp :
    (∀ t : Fin 40, signs1 t = true) ∧
    (32175 + 63297) * 275 = 32175 * 816 ∧
    816 < (3 : ℕ) * 275 := by
  decide

/-- Signed observation bound with a common per-list error through count 37. -/
theorem leading_37 (a b c d e f g h j δ : ℝ)
    (h0_1 : poly a b c d e 1 ≤ 1+δ)
    (h0_6 : -poly a b c d e 6 ≤ 1+δ)
    (h0_19 : poly a b c d e 19 ≤ 1+δ)
    (h0_32 : -poly a b c d e 32 ≤ 1+δ)
    (h1_0 : poly f g h j e 0 ≤ 1+δ)
    (h1_5 : -poly f g h j e 5 ≤ 1+δ)
    (h1_18 : poly f g h j e 18 ≤ 1+δ)
    (h1_31 : -poly f g h j e 31 ≤ 1+δ)
    (h1_36 : poly f g h j e 36 ≤ 1+δ)
    : 1+a ≤ 79104/26195 + 52909/26195*δ := by
  unfold poly at *
  linarith

/-- Exact witness for 2 polynomial rows through count 37. -/
def signs2 (m : ℕ) : Bool :=
  let t : ℤ := m
  let s := (-1 : ℤ)^m
  let p := 52909-30248*t+3684*t^2-152*t^3+2*t^4
  let q := 26195-23328*t+3240*t^2-144*t^3+2*t^4
  decide (-s*p ≤ 26195 ∧ s*q ≤ 26195)

set_option maxRecDepth 4096 in
/-- The witness attains the displayed price, with its strict comparison to three. -/
theorem leading_37_sharp :
    (∀ t : Fin 38, signs2 t = true) ∧
    (26195 + 52909) * 26195 = 26195 * 79104 ∧
    79104 > (3 : ℕ) * 26195 := by
  decide

/-- Signed observation bound with a common per-list error through count 38. -/
theorem leading_38 (a b c d e f g h j δ : ℝ)
    (h0_1 : poly a b c d e 1 ≤ 1+δ)
    (h0_6 : -poly a b c d e 6 ≤ 1+δ)
    (h0_19 : poly a b c d e 19 ≤ 1+δ)
    (h0_34 : -poly a b c d e 34 ≤ 1+δ)
    (h1_0 : poly f g h j e 0 ≤ 1+δ)
    (h1_5 : -poly f g h j e 5 ≤ 1+δ)
    (h1_18 : poly f g h j e 18 ≤ 1+δ)
    (h1_33 : -poly f g h j e 33 ≤ 1+δ)
    (h1_38 : poly f g h j e 38 ≤ 1+δ)
    : 1+a ≤ 816/275 + 541/275*δ := by
  unfold poly at *
  linarith

/-- Exact witness for 2 polynomial rows through count 38. -/
def signs3 (m : ℕ) : Bool :=
  let t : ℤ := m
  let s := (-1 : ℤ)^m
  let p := 63297-35040*t+4076*t^2-160*t^3+2*t^4
  let q := 32175-27360*t+3608*t^2-152*t^3+2*t^4
  decide (-s*p ≤ 32175 ∧ s*q ≤ 32175)

set_option maxRecDepth 4096 in
/-- The witness attains the displayed price, with its strict comparison to three. -/
theorem leading_38_sharp :
    (∀ t : Fin 39, signs3 t = true) ∧
    (32175 + 63297) * 275 = 32175 * 816 ∧
    816 < (3 : ℕ) * 275 := by
  decide

/-- Signed observation bound with a common per-list error through count 36. -/
theorem affine_36 (a b c d e f g h j u v δ : ℝ)
    (h0_1 : poly a b c d e 1 ≤ 1+δ)
    (h0_6 : -poly a b c d e 6 ≤ 1+δ)
    (h0_19 : poly a b c d e 19 ≤ 1+δ)
    (h0_32 : -poly a b c d e 32 ≤ 1+δ)
    (h1_0 : poly f g h j e 0 ≤ 1+δ)
    (h1_5 : -poly f g h j e 5 ≤ 1+δ)
    (h1_31 : -poly f g h j e 31 ≤ 1+δ)
    (h1_36 : poly f g h j e 36 ≤ 1+δ)
    (h2_4 : -doubleSum a b c d e f g h j u v 4 ≤ 3*(1+δ))
    (h2_17 : doubleSum a b c d e f g h j u v 17 ≤ 3*(1+δ))
    (h2_30 : -doubleSum a b c d e f g h j u v 30 ≤ 3*(1+δ))
    : 1+a ≤ 79104/26195 + 52909/26195*δ := by
  unfold doubleSum at *
  unfold poly at *
  linarith

/-- Exact witness for 3 polynomial rows through count 36. -/
def signs4 (m : ℕ) : Bool :=
  let t : ℤ := m
  let s := (-1 : ℤ)^m
  let p := 52909-30248*t+3684*t^2-152*t^3+2*t^4
  let q := 26195-23328*t+3240*t^2-144*t^3+2*t^4
  let z := 4*q-p+(-1336+80*t)
  decide (-s*p ≤ 26195 ∧ s*q ≤ 26195 ∧ -s*z ≤ 3*26195)

set_option maxRecDepth 4096 in
/-- The witness attains the displayed price, with its strict comparison to three. -/
theorem affine_36_sharp :
    (∀ t : Fin 37, signs4 t = true) ∧
    (26195 + 52909) * 26195 = 26195 * 79104 ∧
    79104 > (3 : ℕ) * 26195 := by
  decide

/-- Signed observation bound with a common per-list error through count 37. -/
theorem affine_37 (a b c d e f g h j u v δ : ℝ)
    (h0_1 : poly a b c d e 1 ≤ 1+δ)
    (h0_6 : -poly a b c d e 6 ≤ 1+δ)
    (h0_19 : poly a b c d e 19 ≤ 1+δ)
    (h0_32 : -poly a b c d e 32 ≤ 1+δ)
    (h1_0 : poly f g h j e 0 ≤ 1+δ)
    (h1_5 : -poly f g h j e 5 ≤ 1+δ)
    (h1_18 : poly f g h j e 18 ≤ 1+δ)
    (h2_6 : -doubleSum a b c d e f g h j u v 6 ≤ 3*(1+δ))
    (h2_19 : doubleSum a b c d e f g h j u v 19 ≤ 3*(1+δ))
    (h2_32 : -doubleSum a b c d e f g h j u v 32 ≤ 3*(1+δ))
    (h2_37 : doubleSum a b c d e f g h j u v 37 ≤ 3*(1+δ))
    : 1+a ≤ 38840448/13018915 + 25821533/13018915*δ := by
  unfold doubleSum at *
  unfold poly at *
  linarith

/-- Exact witness for 3 polynomial rows through count 37. -/
def signs5 (m : ℕ) : Bool :=
  let t : ℤ := m
  let s := (-1 : ℤ)^m
  let p := 25821533-14440196*t+1704718*t^2-68004*t^3+864*t^4
  let q := 13018915-11226456*t+1504648*t^2-64494*t^3+864*t^4
  let z := 4*q-p+(-7448-22400*t)
  decide (-s*p ≤ 13018915 ∧ s*q ≤ 13018915 ∧ -s*z ≤ 3*13018915)

set_option maxRecDepth 4096 in
/-- The witness attains the displayed price, with its strict comparison to three. -/
theorem affine_37_sharp :
    (∀ t : Fin 38, signs5 t = true) ∧
    (13018915 + 25821533) * 13018915 = 13018915 * 38840448 ∧
    38840448 < (3 : ℕ) * 13018915 := by
  decide

end Conf2Round28.Quartic
