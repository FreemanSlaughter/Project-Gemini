import Mathlib

/-! Audit scratch: each `example` drops ONE hypothesis. An error at an example means that
hypothesis is needed. No error means it is not needed for the stated conclusion. -/

-- root_2Dstar_reject, conjunction, drop one at a time
example (m beta Cp X Delta : ℝ) (hb1 : beta ≤ 21001 * m / 12000)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith -- drop hm (expect ERROR)
example (m beta Cp X Delta : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith -- drop hb1 (expect ERROR)
example (m beta Cp X Delta : ℝ) (hm : 0 < m) (hb1 : beta ≤ 21001 * m / 12000)
    (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith -- drop hCp (expect ERROR)
example (m beta Cp X Delta : ℝ) (hm : 0 < m) (hb1 : beta ≤ 21001 * m / 12000)
    (hCp : Cp ≤ 36 * (m / 6000)) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith -- drop hX
example (m beta Cp X Delta : ℝ) (hm : 0 < m) (hb1 : beta ≤ 21001 * m / 12000)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith -- drop hD
example (m beta Cp X Delta : ℝ) (hm : 0 < m) (hb1 : beta ≤ 21001 * m / 12000)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith -- drop hT (expect ERROR)

-- branch_bulk_close
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hm
example (m beta Cp X Delta c d e p : ℝ)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hb (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hCp (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hX (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hD
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hT (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hc (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (he : e ≤ Delta)
    (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hd (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta)
    (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop he (expect ERROR)
example (m beta Cp X Delta c d e p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith -- drop hp (expect ERROR)

-- branch_P0_close
example (m Cp X Delta c d e d0 : ℝ)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hm
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hCp (expect ERROR)
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hX
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hD
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hT (expect ERROR)
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hc (expect ERROR)
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hd (expect ERROR)
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop he (expect ERROR)
example (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith -- drop hd0 (expect ERROR)

-- branch_Pne_close
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hm
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hb (expect ERROR)
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hd0 (expect ERROR)
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hd0 : 0 ≤ d0) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hp (expect ERROR)
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hc0
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hd0' and he0
example (m beta Cp X Delta c d e d0 p : ℝ)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith -- drop hD
