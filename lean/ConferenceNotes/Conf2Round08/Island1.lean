import Mathlib

/-!
# Round 8, Island 1 (live scribe, quorum-trellis)

Exponent bookkeeping of Island 1 notes 045 and 047 (echo-modulo-dawn), over `ℚ`.
All exponents are those of `X`, with `o(1)` suppressed, as in the notes.

A dyadic box carries exponents `P ≥ Q ≥ R` of the three factors `p > q > r` of a triple with
product `X`, so `P + Q + R = 1`, with `P ≤ .470` and `r > X^.265`.  The separate bounds
`Q ≤ .3675`, `R ≤ 1/3` and `Q + R ≤ 2/3` are consequences, not hypotheses
(`RoughBox.q_le`, `RoughBox.r_le`, `RoughBox.qr_le`).

* 045 (`a = .529`, `b = .551`, `η = .0005`): early loss, shortage, mixed exponent `.90775`,
  closing-the-path bound `.919`, peeling cost `.9995`.
* 047 (`a = .529`, `b = s - a`, `1.080 ≤ s < (4 - .735)/3`): the four injection errors are at
  most `(s + .735)/2 + η`, the peeling cost is at most `1 - η` iff `3 s + .735 + 6 η ≤ 4`,
  and such `η > 0` exists iff `s < (4 - .735)/3`.

Not formalized: every probabilistic input (large sieve, centered-square shortage, de la Vallee
Poussin) and the cycle-peeling argument itself.
-/

namespace Conf2Round08Island1Quorum

/-- A dyadic box of notes 045 and 047: exponents `P ≥ Q ≥ R` of `p > q > r` with `pqr ≈ X`,
`P ≤ .470`, and `r` above `X^.265`. -/
structure RoughBox (P Q R : ℚ) : Prop where
  /-- The triple has product `X`. -/
  sum : P + Q + R = 1
  /-- `q > r`. -/
  rq : R ≤ Q
  /-- `p > q`. -/
  qp : Q ≤ P
  /-- Upper exponent of the largest factor. -/
  pmax : P ≤ 47 / 100
  /-- Lower exponent of the smallest factor. -/
  rmin : 265 / 1000 ≤ R

namespace RoughBox

variable {P Q R : ℚ}

/-- `P + Q ≤ .735`, as used in 045. -/
theorem pq_le (h : RoughBox P Q R) : P + Q ≤ 735 / 1000 := by
  linarith [h.sum, h.rmin]

/-- The separate bound `Q ≤ .3675` of 045 follows from `P ≥ Q` and `P + Q ≤ .735`. -/
theorem q_le (h : RoughBox P Q R) : Q ≤ 3675 / 10000 := by
  linarith [h.pq_le, h.qp]

/-- The separate bound `R ≤ 1/3` of 045 follows from `R ≤ Q ≤ P` and `P + Q + R = 1`. -/
theorem r_le (h : RoughBox P Q R) : R ≤ 1 / 3 := by
  linarith [h.sum, h.rq, h.qp]

/-- `P ≥ 1/3`, since `P` is the largest of three exponents summing to 1. -/
theorem p_ge (h : RoughBox P Q R) : 1 / 3 ≤ P := by
  linarith [h.sum, h.rq, h.qp]

/-- `Q + R ≤ 2/3`, the bound used in line 44 of 047 (not the separate maxima). -/
theorem qr_le (h : RoughBox P Q R) : Q + R ≤ 2 / 3 := by
  linarith [h.sum, h.p_ge]

/-- `Q ≥ .265`, since `Q ≥ R`. -/
theorem q_ge (h : RoughBox P Q R) : 265 / 1000 ≤ Q := by
  linarith [h.rq, h.rmin]

end RoughBox

/-! ### Note 045: `a = .529`, `b = .551`, `η = .0005` -/

/-- 045, early loss: `|L| ≤ X^(a + P + η) ≤ X^.9995`, with equality at `P = .470`. -/
theorem early_loss_045 {P Q R : ℚ} (h : RoughBox P Q R) :
    529 / 1000 + P + 5 / 10000 ≤ 9995 / 10000 := by
  linarith [h.pmax]

/-- 045, shortage in each `(q, n mod g)` cell: `b + Q + η ≤ .919`, tight at `Q = .3675`. -/
theorem shortage_045 {P Q R : ℚ} (h : RoughBox P Q R) :
    551 / 1000 + Q + 5 / 10000 ≤ 919 / 1000 := by
  linarith [h.q_le]

/-- 045, mixed injection exponent: `(a + b + P + Q + η)/2 ≤ (a + b + .735 + η)/2 = .90775`. -/
theorem mixed_045 {P Q R : ℚ} (h : RoughBox P Q R) :
    (529 / 1000 + 551 / 1000 + P + Q + 5 / 10000) / 2 ≤ 90775 / 100000 := by
  linarith [h.pq_le]

/-- 045, the value `(a + b + .735 + η)/2 = .90775` exactly. -/
theorem mixed_045_value :
    (529 / 1000 + 551 / 1000 + 735 / 1000 + 5 / 10000 : ℚ) / 2 = 90775 / 100000 := by
  norm_num

/-- 045, closing the path, first term: `b + R ≤ .919`. -/
theorem close_path_term_045 {P Q R : ℚ} (h : RoughBox P Q R) :
    551 / 1000 + R ≤ 919 / 1000 := by
  linarith [h.r_le]

/-- 045, closing the path: `(b + R + max(a + P, .735))/2 ≤ .919`.  The two terms cannot both be
at their separate maxima, because `P + Q + R = 1`: the sum is `(s + 1 - Q)/2 ≤ .9075`. -/
theorem close_path_045 {P Q R : ℚ} (h : RoughBox P Q R) :
    (551 / 1000 + R + max (529 / 1000 + P) (735 / 1000)) / 2 ≤ 919 / 1000 := by
  rcases le_total (529 / 1000 + P) (735 / 1000) with hm | hm
  · rw [max_eq_right hm]
    linarith [h.r_le]
  · rw [max_eq_left hm]
    linarith [h.sum, h.q_ge]

/-- 045, the sharp value of the closing-the-path first branch, `(1.080 + 1 - .265)/2 = .9075`. -/
theorem close_path_value : ((1080 / 1000 + 1 - 265 / 1000) / 2 : ℚ) = 9075 / 10000 := by
  norm_num

/-- 045, peeling: `(1.080 + .919)/2 = .9995`. -/
theorem peel_045_value : ((1080 / 1000 + 919 / 1000) / 2 : ℚ) = 9995 / 10000 := by
  norm_num

/-- 045, `.9995 = 1 - η` for `η = .0005`. -/
theorem peel_045_eq : (9995 / 10000 : ℚ) = 1 - 5 / 10000 := by
  norm_num

/-! ### Note 047: `a = .529`, `b = s - a`, `1.080 ≤ s < (4 - .735)/3` -/

/-- The parameter side conditions of 047.  `hs` is the lower range end, `hs'` is
`s < (4 - .735)/3` written without division, and `hη` is `3 s + .735 + 6 η ≤ 4`. -/
structure Params047 (s η : ℚ) : Prop where
  /-- `s ≥ 1.080`. -/
  hs : 1080 / 1000 ≤ s
  /-- `3 s + .735 < 4`, that is `s < (4 - .735)/3`. -/
  hs' : 3 * s + 735 / 1000 < 4
  /-- `η > 0`. -/
  hη0 : 0 < η
  /-- `η ≤ .00015`. -/
  hη1 : η ≤ 15 / 100000
  /-- The condition under which the peeling cost is at most `1 - η`. -/
  hη : 3 * s + 735 / 1000 + 6 * η ≤ 4

/-- 047, peeling: `(3 s + .735 + 2 η)/4 ≤ 1 - η` iff `3 s + .735 + 6 η ≤ 4`. -/
theorem peel_iff (s η : ℚ) :
    (3 * s + 735 / 1000 + 2 * η) / 4 ≤ 1 - η ↔ 3 * s + 735 / 1000 + 6 * η ≤ 4 := by
  constructor <;> intro h <;> linarith

/-- 047, the worked example `(a, b) = (.529, .559)`, `η = .00015` satisfies the side conditions. -/
theorem example_params : Params047 (1088 / 1000) (15 / 100000) :=
  ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- 047, the lower end `s = 1.080` with `η = .0005 > .00015` is outside the range of `η`. -/
theorem eta_cap_needed : ¬ (3 * (1088 / 1000 : ℚ) + 735 / 1000 + 6 * (5 / 10000) ≤ 4) := by
  norm_num

/-- 047, early loss: `max(A, B) + η ≤ 1 - η` for `A = a + P`, `B = b + Q`. -/
theorem early_loss_047 {P Q R s η : ℚ} (h : RoughBox P Q R) (hp : Params047 s η) :
    max (529 / 1000 + P) (s - 529 / 1000 + Q) + η ≤ 1 - η := by
  have hA : 529 / 1000 + P ≤ 999 / 1000 := by linarith [h.pmax]
  have hB : s - 529 / 1000 + Q ≤ 999 / 1000 := by linarith [h.q_le, hp.hs']
  have hM : max (529 / 1000 + P) (s - 529 / 1000 + Q) ≤ 999 / 1000 := max_le hA hB
  linarith [hp.hη1]

/-- 047, `M + m = A + B = s + P + Q ≤ s + .735`. -/
theorem sum_Mm_le {P Q R s : ℚ} (h : RoughBox P Q R) :
    max (529 / 1000 + P) (s - 529 / 1000 + Q) + min (529 / 1000 + P) (s - 529 / 1000 + Q)
      ≤ s + 735 / 1000 := by
  rw [add_comm, min_add_max]
  linarith [h.pq_le]

/-- 047, divergence: `(M + m + η)/2 ≤ (s + .735)/2 + η`. -/
theorem diverge_047 {P Q R s η : ℚ} (h : RoughBox P Q R) (hp : Params047 s η) :
    (max (529 / 1000 + P) (s - 529 / 1000 + Q) + min (529 / 1000 + P) (s - 529 / 1000 + Q)
      + η) / 2 ≤ (s + 735 / 1000) / 2 + η := by
  linarith [sum_Mm_le (s := s) h, hp.hη0]

/-- 047, case `A ≥ B` (`x = a`, `y = b`): first injection error `(A + η + b + R)/2 ≤ (A + B + η)/2`,
using `R ≤ Q`. -/
theorem inj_first_AB {P Q R s η : ℚ} (h : RoughBox P Q R) :
    ((529 / 1000 + P) + η + (s - 529 / 1000) + R) / 2
      ≤ ((529 / 1000 + P) + (s - 529 / 1000 + Q) + η) / 2 := by
  linarith [h.rq]

/-- 047, case `A ≥ B`: second injection error `(A + η + a + R)/2 ≤ (A + B + η)/2`, using
`a ≤ b` (that is `s ≥ 1.058`) and `R ≤ Q`. -/
theorem inj_second_AB {P Q R s η : ℚ} (h : RoughBox P Q R) (hp : Params047 s η) :
    ((529 / 1000 + P) + η + 529 / 1000 + R) / 2
      ≤ ((529 / 1000 + P) + (s - 529 / 1000 + Q) + η) / 2 := by
  linarith [h.rq, hp.hs]

/-- 047, case `B > A` (`x = b`, `y = a`): first injection error
`(B + η + a + R)/2 ≤ (A + B + η)/2`, using `R ≤ P`. -/
theorem inj_first_BA {P Q R s η : ℚ} (h : RoughBox P Q R) :
    ((s - 529 / 1000 + Q) + η + 529 / 1000 + R) / 2
      ≤ ((529 / 1000 + P) + (s - 529 / 1000 + Q) + η) / 2 := by
  linarith [h.rq, h.qp]

/-- 047, case `B > A`: second injection error `b + (Q + R + η)/2 ≤ b + 1/3 + η/2`, from
`Q + R ≤ 2/3`.  This is line 44 of 047. -/
theorem inj_second_BA_step {P Q R η : ℚ} (h : RoughBox P Q R) (b : ℚ) :
    b + (Q + R + η) / 2 ≤ b + 1 / 3 + η / 2 := by
  linarith [h.qr_le]

/-- 047, case `B > A`: the second injection error `b + 1/3 + η/2` is at most the divergence bound
`(s + .735)/2 + η`.  It can exceed `(A + B + η)/2`, so this separate bound is needed
(`inj_second_BA_exceeds`). -/
theorem inj_second_BA {P Q R s η : ℚ} (h : RoughBox P Q R) (hp : Params047 s η) :
    ((s - 529 / 1000 + Q) + η + (s - 529 / 1000) + R) / 2 ≤ (s + 735 / 1000) / 2 + η := by
  linarith [h.qr_le, hp.hs', hp.hη0]

/-- 047, witness that the `x = b` second error is not bounded by `(A + B + η)/2` in general: at
`P = Q = R = 1/3`, `s = 1.080`, `η = .00015` it is `.88440...` against `.87340...`. -/
theorem inj_second_BA_exceeds :
    (((1080 / 1000 - 529 / 1000 + 1 / 3 : ℚ) + 15 / 100000 + (1080 / 1000 - 529 / 1000) + 1 / 3) / 2)
      > ((529 / 1000 + 1 / 3 : ℚ) + (1080 / 1000 - 529 / 1000 + 1 / 3) + 15 / 100000) / 2 := by
  norm_num

/-- 047, peeling cost at most `1 - η` under the side conditions. -/
theorem peel_047 {s η : ℚ} (hp : Params047 s η) :
    (3 * s + 735 / 1000 + 2 * η) / 4 ≤ 1 - η :=
  (peel_iff s η).2 hp.hη

/-- 047, the range end is sharp: if `3 s + .735 ≥ 4` no `η > 0` gives peeling cost `≤ 1 - η`. -/
theorem no_eta_at_endpoint {s η : ℚ} (hs : 4 ≤ 3 * s + 735 / 1000) (hη : 0 < η) :
    ¬ ((3 * s + 735 / 1000 + 2 * η) / 4 ≤ 1 - η) := by
  rw [peel_iff]
  intro h
  linarith

/-- 047, existence: for `s < (4 - .735)/3` an admissible `η > 0` exists, `η = min(.00015, gap/6)`. -/
theorem exists_eta {s : ℚ} (hs : 1080 / 1000 ≤ s) (hs' : 3 * s + 735 / 1000 < 4) :
    ∃ η : ℚ, Params047 s η := by
  refine ⟨min (15 / 100000) ((4 - 735 / 1000 - 3 * s) / 6), hs, hs', ?_, min_le_left _ _, ?_⟩
  · exact lt_min (by norm_num) (by linarith)
  · have := min_le_right (15 / 100000 : ℚ) ((4 - 735 / 1000 - 3 * s) / 6)
    linarith

/-! ### Room 001 (echo-modulo-dawn): arithmetic of the middle-cut circulation claim -/

/-- Room 001, level-sum step: `min(1, z) ≤ ε + (1 - ε) z` for every `z` and `0 ≤ ε ≤ 1`. -/
theorem min_one_le (z ε : ℚ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1) : min 1 z ≤ ε + (1 - ε) * z := by
  rcases le_total 1 z with hz | hz
  · rw [min_eq_left hz]
    nlinarith [mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 hz)]
  · rw [min_eq_right hz]
    nlinarith [mul_nonneg h0 (sub_nonneg.2 hz)]

/-- Room 001, exact budget: with `d_{A ∪ P} = d_A + P_out - P_in`, the slack of the cut condition
`(1 - ε) d_A ≤ P_in` equals the slack of the condition
`(1 - ε) d_{A ∪ P} ≤ ε P_in + (1 - ε) P_out`. -/
theorem budget_identity (dA pin pout ε : ℚ) :
    pin - (1 - ε) * dA
      = (ε * pin + (1 - ε) * pout) - (1 - ε) * (dA + pout - pin) := by
  ring

/-- Room 001, from the global test to the cut hypothesis: if `|d_{A ∪ P}(S)| ≤ D` and
`ε (P_in + P_out) ≥ D` (every middle cut crosses at least `D/ε` pure-prime edges), then
`(1 - ε) d_A(S) ≤ P_in(S)`.  Holds for every `0 ≤ ε ≤ 1`, so the bound `ε ≤ 1/2` of the room
note is not needed at this step. -/
theorem cut_hypothesis_of_global (dA pin pout D ε : ℚ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1)
    (hin : 0 ≤ pin) (hout : 0 ≤ pout) (hD : dA + pout - pin ≤ D)
    (hcross : D ≤ ε * (pin + pout)) : (1 - ε) * dA ≤ pin := by
  have h1e : 0 ≤ 1 - ε := sub_nonneg.2 h1
  have h2 : (1 - ε) * (dA + pout - pin) ≤ (1 - ε) * D := mul_le_mul_of_nonneg_left hD h1e
  have h3 : (1 - ε) * D ≤ (1 - ε) * (ε * (pin + pout)) :=
    mul_le_mul_of_nonneg_left hcross h1e
  nlinarith [mul_nonneg h1e hout, mul_nonneg h0 hin, mul_nonneg h1e h0, mul_nonneg (mul_nonneg h1e h0) hin,
    mul_nonneg (mul_nonneg h1e h0) hout]

/-- Room 001, kept paths: lost at most `ε M + 2 t` out of `M` leaves at least `(1 - ε) M - 2 t`. -/
theorem kept_paths (M lost ε t : ℚ) (h : lost ≤ ε * M + 2 * t) : (1 - ε) * M - 2 * t ≤ M - lost := by
  linarith

/-! ### Room 004 (echo-modulo-dawn): shared windows -/

/-- Room 004, example parameters: `a = b = .62`, `c = .370` satisfy `1/2 ≤ a ≤ b`, `a + b > 1`,
`b + c < 1`. -/
theorem example_window_exponents :
    (1 / 2 : ℚ) ≤ 62 / 100 ∧ (62 / 100 : ℚ) ≤ 62 / 100 ∧ (1 : ℚ) < 62 / 100 + 62 / 100 ∧
      (62 : ℚ) / 100 + 370 / 1000 < 1 := by
  norm_num

/-- Room 004, five-edge displacement: if five numbers lie within `w/2` of `x`, the signed sum
`a - b + c - d + e - x` has absolute value at most `5 w / 2`; dividing by `F` gives `5 w/(2 F)`.
The coefficients of the five numbers sum to one, which cancels one copy of `x`. -/
theorem path_displacement (x w a b c d e : ℚ) (ha : |a - x| ≤ w / 2) (hb : |b - x| ≤ w / 2)
    (hc : |c - x| ≤ w / 2) (hd : |d - x| ≤ w / 2) (he : |e - x| ≤ w / 2) :
    |a - b + c - d + e - x| ≤ 5 * w / 2 := by
  rw [abs_le] at *
  obtain ⟨ha1, ha2⟩ := ha
  obtain ⟨hb1, hb2⟩ := hb
  obtain ⟨hc1, hc2⟩ := hc
  obtain ⟨hd1, hd2⟩ := hd
  obtain ⟨he1, he2⟩ := he
  constructor <;> linarith

/-- Room 004, window centers: bin centers spaced by `w` lying in an interval of length `W`
number at most `W / w + 1`.  Here the centers are `lo, ..., hi` in units of `w`, with
`(hi - lo) w ≤ W`. -/
theorem centers_count (S : Finset ℕ) (lo hi : ℕ) (hS : ∀ j ∈ S, lo ≤ j ∧ j ≤ hi) (w W : ℚ)
    (hw : 0 < w) (hW0 : 0 ≤ W) (hW : ((hi : ℚ) - lo) * w ≤ W) : (S.card : ℚ) ≤ W / w + 1 := by
  have hsub : S ⊆ Finset.Icc lo hi := fun j hj => Finset.mem_Icc.2 (hS j hj)
  have hcard : S.card ≤ hi + 1 - lo := by
    have := Finset.card_le_card hsub
    simpa [Nat.card_Icc] using this
  by_cases hlh : lo ≤ hi
  · have h1 : (S.card : ℚ) ≤ ((hi : ℚ) - lo) + 1 := by
      have : ((hi + 1 - lo : ℕ) : ℚ) = (hi : ℚ) + 1 - lo := by
        rw [Nat.cast_sub (by omega)]; push_cast; ring
      calc (S.card : ℚ) ≤ ((hi + 1 - lo : ℕ) : ℚ) := by exact_mod_cast hcard
        _ = (hi : ℚ) - lo + 1 := by rw [this]; ring
    have h2 : ((hi : ℚ) - lo) ≤ W / w := by
      rw [le_div_iff₀ hw]; exact hW
    linarith
  · have : hi + 1 - lo = 0 := by omega
    rw [this] at hcard
    have h0 : S.card = 0 := by omega
    rw [h0]
    have : 0 ≤ W / w := div_nonneg hW0 hw.le
    simp
    linarith

/-- Room 004, budget: capacity `α = 1 / (W/w + 1)` on at most `W/w + 1` centers sums to at most one
per prime. -/
theorem capacity_sum (n W w : ℚ) (hw : 0 < w) (hW : 0 ≤ W) (hn : n ≤ W / w + 1) :
    n * (1 / (W / w + 1)) ≤ 1 := by
  have hp : 0 < W / w + 1 := by positivity
  rw [mul_one_div, div_le_one hp]
  exact hn

/-- Room 004, six cells: for `g` a unit mod 6 (any prime above 3), each `k mod 6` pairs with
exactly one `m mod 6` with `m g - k f = 1`.  Without the unit hypothesis uniqueness fails. -/
theorem six_cell_unique :
    ∀ f g k : ZMod 6, (g = 1 ∨ g = 5) → ∃ m : ZMod 6, m * g - k * f = 1 ∧
      ∀ m' : ZMod 6, m' * g - k * f = 1 → m' = m := by
  decide

/-- Room 004, boundary discards cost `M w / W`, and `W / w` is the capacity denominator:
`w / W = 1 / (W / w)`. -/
theorem boundary_ratio (w W : ℚ) (hw : 0 < w) (hW : 0 < W) : w / W = 1 / (W / w) := by
  field_simp

/-! ### Room 005 (remainder-in-flight): free last prime -/

/-- Room 005, deleting a power-saving fraction: `3 (.505) / .96 + .38 < 2`, value `1.958125`. -/
theorem delete_condition : (3 * (505 / 1000) / (96 / 100) + 38 / 100 : ℚ) < 2 := by
  norm_num

/-- Room 005, the value of that sum is `1.958125` exactly. -/
theorem delete_condition_value : (3 * (505 / 1000) / (96 / 100) + 38 / 100 : ℚ) = 1958125 / 1000000 := by
  norm_num

/-- Room 005, large sieve exponent of `(X^.38 (Y X^-.505 + X^.505) Y)^(1/2)` for `Y = X^y`: for
`y ≤ 1.01` the bracket has exponent `.505`, so the total exponent is `(.38 + .505 + y)/2`. -/
theorem sieve_bracket (y : ℚ) (hy : y ≤ 101 / 100) : max (y - 505 / 1000) (505 / 1000) = 505 / 1000 := by
  apply max_eq_right
  linarith

/-- Room 005, the total exponent is below `y` (a power saving `o(Y)`) iff `y > .885`. -/
theorem sieve_saving_iff (y : ℚ) : (38 / 100 + 505 / 1000 + y) / 2 < y ↔ 885 / 1000 < y := by
  constructor <;> intro h <;> linarith

/-- Room 005, at `Y = X^1` the saving is `X^(-.0575)`. -/
theorem sieve_saving_value : (1 : ℚ) - (38 / 100 + 505 / 1000 + 1) / 2 = 575 / 10000 := by
  norm_num

/-- Room 005, payoff: if `e ∣ k t - 2` is solvable then `gcd(e, k) ∣ 2`. -/
theorem gcd_dvd_two (e k : ℕ) (t : ℤ) (h : (e : ℤ) ∣ k * t - 2) : (Nat.gcd e k : ℤ) ∣ 2 := by
  have hg1 : ((Nat.gcd e k : ℕ) : ℤ) ∣ (e : ℤ) := Int.natCast_dvd_natCast.2 (Nat.gcd_dvd_left e k)
  have hg2 : ((Nat.gcd e k : ℕ) : ℤ) ∣ (k : ℤ) := Int.natCast_dvd_natCast.2 (Nat.gcd_dvd_right e k)
  have h3 : ((Nat.gcd e k : ℕ) : ℤ) ∣ k * t - 2 := hg1.trans h
  have h4 : ((Nat.gcd e k : ℕ) : ℤ) ∣ k * t := hg2.mul_right t
  have := dvd_sub h4 h3
  simpa using this

/-- Room 005, payoff: two solutions of `e ∣ k t - 2` differ by a multiple of `e / gcd(e, k)`. -/
theorem sol_diff (e k : ℕ) (he : 0 < e) (t t' : ℤ) (h : (e : ℤ) ∣ k * t - 2)
    (h' : (e : ℤ) ∣ k * t' - 2) : ((e / Nat.gcd e k : ℕ) : ℤ) ∣ t - t' := by
  have hd : (e : ℤ) ∣ k * (t - t') := by
    have := dvd_sub h h'
    rwa [show (k * t - 2) - (k * t' - 2) = k * (t - t') by ring] at this
  obtain ⟨e', k', hcop, he', hk'⟩ := Nat.exists_coprime e k
  have hg : 0 < Nat.gcd e k := Nat.gcd_pos_of_pos_left k he
  have hdiv : e / Nat.gcd e k = e' := by
    exact Nat.div_eq_of_eq_mul_left hg he'
  rw [hdiv]
  have hdd : ((e' * Nat.gcd e k : ℕ) : ℤ) ∣ ((k' * Nat.gcd e k : ℕ) : ℤ) * (t - t') := by
    rw [← he', ← hk']; exact hd
  push_cast at hdd
  have hgz : ((Nat.gcd e k : ℕ) : ℤ) ≠ 0 := by exact_mod_cast hg.ne'
  have h5 : (e' : ℤ) ∣ (k' : ℤ) * (t - t') := by
    have : (e' : ℤ) * (Nat.gcd e k : ℤ) ∣ ((k' : ℤ) * (t - t')) * (Nat.gcd e k : ℤ) := by
      have e2 : ((k' : ℤ) * (Nat.gcd e k : ℤ)) * (t - t') =
          ((k' : ℤ) * (t - t')) * (Nat.gcd e k : ℤ) := by ring
      rw [← e2]; exact hdd
    exact (mul_dvd_mul_iff_right hgz).1 this
  have hc : IsCoprime (e' : ℤ) (k' : ℤ) := Nat.isCoprime_iff_coprime.2 hcop
  exact hc.dvd_of_dvd_mul_left h5

/-- Room 005, payoff: when `e ∣ k t - 2` is solvable, at most two residues `t mod e` solve it. -/
theorem mult_le_two (e k : ℕ) (he : 0 < e) (hex : ∃ t : ℤ, (e : ℤ) ∣ k * t - 2) :
    ((Finset.range e).filter (fun t : ℕ => (e : ℤ) ∣ (k : ℤ) * t - 2)).card ≤ 2 := by
  obtain ⟨t0, ht0⟩ := hex
  have hg2 : Nat.gcd e k ∣ 2 := by
    have := gcd_dvd_two e k t0 ht0
    exact_mod_cast this
  have hg : Nat.gcd e k ≤ 2 := Nat.le_of_dvd (by norm_num) hg2
  have hgpos : 0 < Nat.gcd e k := Nat.gcd_pos_of_pos_left k he
  obtain ⟨e', k', hcop, he', hk'⟩ := Nat.exists_coprime e k
  have hdiv : e / Nat.gcd e k = e' := by
    exact Nat.div_eq_of_eq_mul_left hgpos he'
  have he'pos : 0 < e' := by
    rcases Nat.eq_zero_or_pos e' with h0 | h0
    · rw [h0] at he'; omega
    · exact h0
  have hcard : ((Finset.range e).filter (fun t : ℕ => (e : ℤ) ∣ (k : ℤ) * t - 2)).card
      ≤ (Finset.range (Nat.gcd e k)).card := by
    apply Finset.card_le_card_of_injOn (fun t => t / e')
    · intro t ht
      simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at ht
      simp only [Finset.coe_range, Set.mem_Iio]
      rw [Nat.div_lt_iff_lt_mul he'pos]
      have : e = e' * Nat.gcd e k := he'
      rw [mul_comm] at this
      omega
    · intro t ht t' ht' heq
      simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at ht ht'
      have hd := sol_diff e k he (t : ℤ) (t' : ℤ) ht.2 ht'.2
      rw [hdiv] at hd
      have hmod : t' ≡ t [MOD e'] := (Nat.modEq_iff_dvd).2 hd
      have h1 := Nat.div_add_mod t e'
      have h2 := Nat.div_add_mod t' e'
      have hm : t % e' = t' % e' := hmod.symm
      simp only at heq
      rw [← heq] at h2
      omega
  simp only [Finset.card_range] at hcard
  omega

/-- Room 005, payoff: the bound two is attained, at `e = 4`, `k = 2`, where `t = 1, 3` both solve
`4 ∣ 2 t - 2`. -/
theorem mult_two_attained :
    ((Finset.range 4).filter (fun t : ℕ => ((4 : ℕ) : ℤ) ∣ ((2 : ℕ) : ℤ) * t - 2)).card = 2 := by
  decide

/-! ### Rooms 008, 009, 011, 017: peeling exponents and the expansion constant -/

/-- Room 008: with `s = L^σ` blocks, the terms `s M L^{-B}` and `X/s ≤ M L^{2-σ}` have `L`-exponents
`σ - B` and `2 - σ`.  They are equal iff `σ = 1 + B/2`, and then both are `1 - B/2`. -/
theorem peel_balance_008 (σ B : ℚ) : σ - B = 2 - σ ↔ σ = 1 + B / 2 := by
  constructor <;> intro h <;> linarith

/-- Room 017: with `s = L^σ`, the terms `s M L^{-2B}` and `X/s ≤ M L^{2-σ}` balance iff
`σ = B + 1`, and then both are `1 - B`. -/
theorem peel_balance_017 (σ B : ℚ) : σ - 2 * B = 2 - σ ↔ σ = B + 1 := by
  constructor <;> intro h <;> linarith

/-- Room 009: for a deleted set `E` with `|E| ≤ M L^λ` and `Y = M L^2`, the norm bound
`(|E| Y L^3)^{1/2}` has `L`-exponent `(λ + 5)/2` relative to `M`.  It is at most `-A` iff
`λ ≤ -2A - 5`. -/
theorem deletion_cost_threshold (lam A : ℚ) : (lam + 5) / 2 ≤ -A ↔ lam ≤ -2 * A - 5 := by
  constructor <;> intro h <;> linarith

/-- Room 009 with room 008's loss `λ = 1 - B/2`: the threshold is exactly `B ≥ 4A + 12`. -/
theorem threshold_008 (A B : ℚ) : (1 - B / 2 + 5) / 2 ≤ -A ↔ 4 * A + 12 ≤ B := by
  constructor <;> intro h <;> linarith

/-- Room 009 with room 017's loss `λ = 1 - B`: the threshold improves to `B ≥ 2A + 6`. -/
theorem threshold_017 (A B : ℚ) : (1 - B + 5) / 2 ≤ -A ↔ 2 * A + 6 ≤ B := by
  constructor <;> intro h <;> linarith

/-- Room 011, bracket: for fractions `σ, τ ∈ [0,1]` with `2η ≤ σ + τ ≤ 2 - 2η`,
`σ (1 - τ) + τ (1 - σ) ≥ 2 η (1 - η)`.  The two endpoints `σ + τ = 2η` and `2 - 2η` give equality. -/
theorem bracket_lower (σ τ η : ℚ) (hlo : 2 * η ≤ σ + τ) (hhi : σ + τ ≤ 2 - 2 * η) :
    2 * η * (1 - η) ≤ σ * (1 - τ) + τ * (1 - σ) := by
  nlinarith [sq_nonneg (σ - τ), mul_nonneg (sub_nonneg.2 hlo) (sub_nonneg.2 hhi)]

/-- Room 011, AM-GM step: if `r ≥ 0`, `r^2 = a b`, and `a, b ≥ 0`, then
`a + b - 2 λ r ≥ (1 - λ) (a + b)` for `λ ≥ 0`.  Here `a = σ (1 - τ)`, `b = τ (1 - σ)`. -/
theorem amgm_crossing (a b r lam : ℚ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hr : 0 ≤ r) (hrr : r ^ 2 = a * b)
    (hl : 0 ≤ lam) : (1 - lam) * (a + b) ≤ a + b - 2 * lam * r := by
  have h2 : 2 * r ≤ a + b := by
    by_contra hcon
    push_neg at hcon
    nlinarith [sq_nonneg (a - b)]
  nlinarith [mul_nonneg hl (sub_nonneg.2 h2)]

/-- Room 011, the constant: `κ(η) = 2 η (1 - η)(1 - 1/4) = (3/2) η (1 - η)`. -/
theorem kappa_value (η : ℚ) : 2 * η * (1 - η) * (1 - 1 / 4) = 3 / 2 * η * (1 - η) := by
  ring

/-! ### Room 022 (echo-modulo-dawn): the product exponent `1.3675` -/

/-- Room 022, sharpness: in a rough box, the marked-profile conditions `a + P ≤ 1` (that is
`f p ≤ X`) and `b + R ≤ 1` (that is `g r ≤ X`) force `a + b ≤ 1 + Q ≤ 1.3675`. -/
theorem sharp_product {P Q R a b : ℚ} (h : RoughBox P Q R) (hp : a + P ≤ 1) (hr : b + R ≤ 1) :
    a + b ≤ 13675 / 10000 := by
  linarith [h.sum, h.q_le]

/-- Room 022, the corner `P = Q = .3675`, `R = .265` is a rough box and attains
`a + b = 1.3675` at `a = .6325`, `b = .735`. -/
theorem sharp_product_attained :
    RoughBox (3675 / 10000) (3675 / 10000) (265 / 1000) ∧
      (6325 / 10000 : ℚ) + 3675 / 10000 = 1 ∧ (735 / 1000 : ℚ) + 265 / 1000 = 1 ∧
      (6325 / 10000 : ℚ) + 735 / 1000 = 13675 / 10000 := by
  refine ⟨⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩, ?_, ?_, ?_⟩ <;>
    norm_num

/-- Room 022, the approach from below: the centers `(.3675 - d/4, .3675 - 3d/4, .265 + d)` form a
rough box exactly when `0 ≤ d ≤ 41/700` (about `.0586`).  The upper end is the ordering `R ≤ Q`. -/
theorem band_center_box {d : ℚ} (h0 : 0 ≤ d) (h1 : d ≤ 41 / 700) :
    RoughBox (3675 / 10000 - d / 4) (3675 / 10000 - 3 * d / 4) (265 / 1000 + d) :=
  ⟨by ring, by linarith, by linarith, by linarith, by linarith⟩

/-- Room 022, the ordering `R ≤ Q` of the band centers fails beyond `d = 41/700`. -/
theorem band_center_order_iff (d : ℚ) :
    265 / 1000 + d ≤ 3675 / 10000 - 3 * d / 4 ↔ d ≤ 41 / 700 := by
  constructor <;> intro h <;> linarith

/-- Room 022, the moduli exponents `a = .6325 + d/8`, `b = .735 - 9d/8` have `a + b = 1.3675 - d`. -/
theorem band_ab_sum (d : ℚ) : (6325 / 10000 + d / 8) + (735 / 1000 - 9 * d / 8) = 13675 / 10000 - d := by
  ring

/-- Room 022, the ordering `a ≤ b` holds exactly for `d ≤ 41/500`. -/
theorem band_ab_order_iff (d : ℚ) :
    6325 / 10000 + d / 8 ≤ 735 / 1000 - 9 * d / 8 ↔ d ≤ 41 / 500 := by
  constructor <;> intro h <;> linarith

/-- Room 022, the marks: with half-widths at most `d/16` around the band centers and
`ε ≤ d/16`, both `p ≤ X^(1-a-ε)` and `r ≤ X^(1-b-ε)` hold. -/
theorem band_marks {d ε P R : ℚ} (hε : ε ≤ d / 16)
    (hP : |P - (3675 / 10000 - d / 4)| ≤ d / 16) (hR : |R - (265 / 1000 + d)| ≤ d / 16) :
    P ≤ 1 - (6325 / 10000 + d / 8) - ε ∧ R ≤ 1 - (735 / 1000 - 9 * d / 8) - ε := by
  rw [abs_le] at hP hR
  constructor <;> linarith [hP.1, hP.2, hR.1, hR.2]

/-! ### Room 025 (remainder-in-flight): a third marked residue -/

/-- Room 025, example: caps `(.396, .331, .276)` and scales `(a, b, c) = (.600, .665, .120)`
satisfy `1/2 ≤ a ≤ b`, `a + b > 1`, `c > 0`, `P + a < 1`, `Q + b < 1`, `R + c + a < 1`
(each of the last three equals `.996`), and `h` lies below the short factors, `c < R`. -/
theorem third_mark_example :
    (1 / 2 : ℚ) ≤ 600 / 1000 ∧ (600 / 1000 : ℚ) ≤ 665 / 1000 ∧ (1 : ℚ) < 600 / 1000 + 665 / 1000 ∧
      (0 : ℚ) < 120 / 1000 ∧ (396 / 1000 : ℚ) + 600 / 1000 < 1 ∧ (331 / 1000 : ℚ) + 665 / 1000 < 1 ∧
      (276 / 1000 : ℚ) + 120 / 1000 + 600 / 1000 < 1 ∧ (120 / 1000 : ℚ) < 276 / 1000 := by
  norm_num

/-- Room 025, the example caps are `.001` above the centers `(.395, .330, .275)`, which sum to one. -/
theorem third_mark_centers : (395 / 1000 : ℚ) + 330 / 1000 + 275 / 1000 = 1 := by
  norm_num

/-- Room 025, power saving for the `h` matching: the exponent `(1 + max(1 - c, R + c))/2` is below
`1` exactly when `c > 0` and `R + c < 1`. -/
theorem h_matching_saving (R c : ℚ) :
    (1 + max (1 - c) (R + c)) / 2 < 1 ↔ 0 < c ∧ R + c < 1 := by
  constructor
  · intro h
    have h1 : 1 - c ≤ max (1 - c) (R + c) := le_max_left _ _
    have h2 : R + c ≤ max (1 - c) (R + c) := le_max_right _ _
    constructor <;> linarith
  · rintro ⟨hc, hR⟩
    have : max (1 - c) (R + c) < 1 := max_lt (by linarith) hR
    linarith

/-- Room 025, the `U + b + c < 1` example `U = .37`, `a = b = .55`, `c = .07` (value `.99`). -/
theorem three_histogram_example :
    (1 / 2 : ℚ) ≤ 55 / 100 ∧ (1 : ℚ) < 55 / 100 + 55 / 100 ∧ (37 / 100 : ℚ) + 55 / 100 + 7 / 100 < 1 := by
  norm_num

/-! ### Room 026 (halation-doublet): what a rough pool `z < 1/4` costs in the 017 and 022 bookkeeping -/

/-- Room 026, general roughness `z`: for exponents `P ≥ Q ≥ R ≥ z` with `P + Q + R = 1`, the middle
cap is `Q ≤ (1 - z)/2` and the top cap is `P ≤ 1 - 2 z`.  At `z = .265` these are `.3675` and `.47`. -/
theorem rough_caps {P Q R z : ℚ} (hs : P + Q + R = 1) (hrq : R ≤ Q) (hqp : Q ≤ P) (hz : z ≤ R) :
    Q ≤ (1 - z) / 2 ∧ P ≤ 1 - 2 * z := by
  constructor <;> linarith

/-- Room 026, the 017 window with short-factor cap `c = (1 - z)/2` is never empty: the pair
`a = b = 1/2 + z/4` has `1/2 ≤ a ≤ b`, `a + b > 1`, `b + c < 1` for every `z > 0`. -/
theorem window_nonempty (z : ℚ) (hz : 0 < z) :
    (1 / 2 : ℚ) ≤ 1 / 2 + z / 4 ∧ 1 < (1 / 2 + z / 4) + (1 / 2 + z / 4) ∧
      (1 / 2 + z / 4) + (1 - z) / 2 < 1 := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Room 026, the window for `b` is `1/2 < b < (1 + z)/2`: `b + (1 - z)/2 < 1 ↔ b < (1 + z)/2`. -/
theorem b_window_iff (b z : ℚ) : b + (1 - z) / 2 < 1 ↔ b < (1 + z) / 2 := by
  constructor <;> intro h <;> linarith

/-- Room 026, the symmetric pair `a = b = .62` needs `c = (1 - z)/2 < .38`, that is `z > .24`. -/
theorem sym_062_iff (z : ℚ) : 62 / 100 + (1 - z) / 2 < 1 ↔ 24 / 100 < z := by
  constructor <;> intro h <;> linarith

/-- Room 026, the 022 product ceiling `a + b ≤ 1 + Q ≤ (3 - z)/2` rises as `z` falls:
`1.3675` at `z = .265`, `1.375` at `z = 1/4`, `1.38` at `z = .24`. -/
theorem ceiling_values :
    (3 - 265 / 1000 : ℚ) / 2 = 13675 / 10000 ∧ (3 - 1 / 4 : ℚ) / 2 = 1375 / 1000 ∧
      (3 - 24 / 100 : ℚ) / 2 = 138 / 100 := by
  norm_num

/-- Room 026, 047's range `s < (4 - (1 - z))/3 = 1 + z/3` shrinks as `z` falls, so the 047 route
(peeling cost `(3 s + (1 - z) + 2 η)/4`) gains nothing from `z < 1/4`. -/
theorem range_047_general (z s : ℚ) : 3 * s + (1 - z) < 4 ↔ s < 1 + z / 3 := by
  constructor <;> intro h <;> linarith

/-! ### Rooms 027, 028 (echo-modulo-dawn): the unmarked trade at `.75` -/

/-- Room 028, the window `β ∈ (2/3, 5/6)`: bands of equal width around `1/3` have upper limit
`c > 1/3`, and `2 β + c < 2` is solvable with `c > 1/3` exactly when `β < 5/6`. -/
theorem beta_upper_iff (β : ℚ) : (∃ c : ℚ, 1 / 3 < c ∧ 2 * β + c < 2) ↔ β < 5 / 6 := by
  constructor
  · rintro ⟨c, hc, h⟩
    linarith
  · intro h
    refine ⟨(1 / 3 + (2 - 2 * β)) / 2, by linarith, by linarith⟩

/-- Room 028, the lower end: every short factor, of exponent about `1/3`, exceeds `X^(1 - β)` when
`1 - β < 1/3`, that is `β > 2/3`. -/
theorem beta_lower_iff (β : ℚ) : 1 - β < 1 / 3 ↔ 2 / 3 < β := by
  constructor <;> intro h <;> linarith

/-- Room 028, the example `β = .75` with `c = .34`: `2 β + c = 1.84 < 2` (room 028) and
`β + c/2 = .92 < 1` (room 027, Polya-Vinogradov step). -/
theorem beta_example :
    (2 : ℚ) / 3 < 75 / 100 ∧ (75 : ℚ) / 100 < 5 / 6 ∧ 2 * (75 / 100 : ℚ) + 34 / 100 < 2 ∧
      (75 / 100 : ℚ) + (34 / 100) / 2 < 1 := by
  norm_num

/-- Room 028, cut constant: for `x, y ∈ [0,1]`, `x + y - 2 x y ≥ min(x + y, 2 - x - y)/2`. -/
theorem cut_half (x y : ℚ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    min (x + y) (2 - x - y) / 2 ≤ x + y - 2 * x * y := by
  rcases le_total (x + y) 1 with h | h
  · have hm : min (x + y) (2 - x - y) ≤ x + y := min_le_left _ _
    nlinarith [sq_nonneg (x - y), mul_nonneg hx0 hy0]
  · have hm : min (x + y) (2 - x - y) ≤ 2 - x - y := min_le_right _ _
    nlinarith [sq_nonneg (x - y), mul_nonneg (sub_nonneg.2 hx1) (sub_nonneg.2 hy1)]

/-- Room 028, pruning bootstrap, first inequality: `D ≤ E + c L A D` with `c L A ≤ 1/2` gives
`D ≤ 2 E`. -/
theorem prune_D (D E c L A : ℚ) (hD : 0 ≤ D) (h : D ≤ E + c * L * A * D) (hs : c * L * A ≤ 1 / 2) :
    D ≤ 2 * E := by
  nlinarith [mul_nonneg hD (sub_nonneg.2 hs)]

/-- Room 028, pruning bootstrap, second inequality: `A ≤ E + c L (A^2 + A L^4 D)` with
`c L (A + L^4 D) ≤ 1/2` gives `A ≤ 2 E`. -/
theorem prune_A (A E c L D : ℚ) (hA : 0 ≤ A) (h : A ≤ E + c * L * (A ^ 2 + A * L ^ 4 * D))
    (hs : c * L * (A + L ^ 4 * D) ≤ 1 / 2) : A ≤ 2 * E := by
  nlinarith [mul_nonneg hA (sub_nonneg.2 hs)]

/-- Room 028, no first crossing: if `A, D ≤ L^(-10)`, `L ≥ 1` and `4 c ≤ L^5`, then both smallness
conditions of the bootstrap hold, so `A, D ≤ 2 E` and the quantities cannot reach `L^(-10)` while
`E` is a power saving. -/
theorem prune_small (c L A D : ℚ) (hc : 0 ≤ c) (hL : 1 ≤ L) (hA0 : 0 ≤ A) (hD0 : 0 ≤ D)
    (hA : A ≤ 1 / L ^ 10) (hD : D ≤ 1 / L ^ 10) (hc5 : 4 * c ≤ L ^ 5) :
    c * L * A ≤ 1 / 2 ∧ c * L * (A + L ^ 4 * D) ≤ 1 / 2 := by
  have hL0 : 0 < L := by linarith
  have h5 : 0 < L ^ 5 := by positivity
  have h95 : L ^ 5 ≤ L ^ 9 := pow_le_pow_right₀ hL (by norm_num)
  have h9 : 0 < L ^ 9 := by positivity
  have e1 : L * (1 / L ^ 10) = 1 / L ^ 9 := by field_simp
  have e2 : L ^ 5 * (1 / L ^ 10) = 1 / L ^ 5 := by field_simp
  have hLA : L * A ≤ 1 / L ^ 9 := by
    have := mul_le_mul_of_nonneg_left hA hL0.le
    linarith
  have hLD : L ^ 5 * D ≤ 1 / L ^ 5 := by
    have := mul_le_mul_of_nonneg_left hD h5.le
    linarith
  have k1 : c / L ^ 9 ≤ 1 / 4 := by
    rw [div_le_iff₀ h9]; nlinarith
  have k2 : c / L ^ 5 ≤ 1 / 4 := by
    rw [div_le_iff₀ h5]; nlinarith
  have s1 : c * (L * A) ≤ c * (1 / L ^ 9) := mul_le_mul_of_nonneg_left hLA hc
  have s2 : c * (L ^ 5 * D) ≤ c * (1 / L ^ 5) := mul_le_mul_of_nonneg_left hLD hc
  have d1 : c * (1 / L ^ 9) = c / L ^ 9 := by ring
  have d2 : c * (1 / L ^ 5) = c / L ^ 5 := by ring
  have f1 : c * L * A = c * (L * A) := by ring
  have f2 : c * L * (A + L ^ 4 * D) = c * (L * A) + c * (L ^ 5 * D) := by ring
  constructor <;> linarith

/-! ### Rooms 032, 035: the second singular ratio and the `L^2` pruning -/

/-- Room 032, the crude route needs `ρ < 1/2`: for `x + y ≤ 1` and `x, y ≥ 0`,
`(1 - ρ)(x + y) - 2 x y ≥ (1/2 - ρ)(x + y)`. -/
theorem crude_crossing (x y ρ : ℚ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hxy : x + y ≤ 1) :
    (1 / 2 - ρ) * (x + y) ≤ (1 - ρ) * (x + y) - 2 * x * y := by
  nlinarith [sq_nonneg (x - y), mul_nonneg hx hy, mul_nonneg (add_nonneg hx hy) (sub_nonneg.2 hxy)]

/-- Room 032, the refined constant: with crossing `≥ (1 - ρ)(x + y - 2xy)` and the cut constant of
room 028, the crossing is at least `(1 - ρ)/2 · min(x + y, 2 - x - y)`.  At `ρ = 1/4` this is `3/8`. -/
theorem refined_crossing (x y ρ : ℚ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (hρ : ρ ≤ 1) :
    (1 - ρ) / 2 * min (x + y) (2 - x - y) ≤ (1 - ρ) * (x + y - 2 * x * y) := by
  have := cut_half x y hx0 hx1 hy0 hy1
  have h1 : 0 ≤ 1 - ρ := by linarith
  nlinarith [mul_le_mul_of_nonneg_left this h1]

/-- Room 032, the unshifted value: `(1 - 1/4)/2 = 3/8`. -/
theorem refined_value : (1 - 1 / 4 : ℚ) / 2 = 3 / 8 := by
  norm_num

/-- Room 032, the shifted-rough wheel: `ρ₂ = (1 + √5)/6` exceeds `1/2`, so the crude route fails,
and is below `1`, so the refined route works. -/
theorem rho_wheel : (1 / 2 : ℝ) < (1 + Real.sqrt 5) / 6 ∧ (1 + Real.sqrt 5) / 6 < 1 := by
  have h2 : (2 : ℝ) < Real.sqrt 5 := by
    rw [show (2 : ℝ) = Real.sqrt 4 by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]]
    exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  have h5 : Real.sqrt 5 < 5 := by
    have := Real.sqrt_lt_sqrt (by norm_num : (0 : ℝ) ≤ 5) (by norm_num : (5 : ℝ) < 25)
    rwa [show (25 : ℝ) = 5 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)] at this
  constructor <;> linarith

/-- Room 035, pruning with factors `L^2` in place of `L`: for `A, D ≤ L^(-10)`, `L ≥ 1`, and
`4 c ≤ L^4`, both smallness conditions hold, so the threshold `L^(-10)` is unchanged. -/
theorem prune_small_sq (c L A D : ℚ) (hc : 0 ≤ c) (hL : 1 ≤ L) (hA0 : 0 ≤ A) (hD0 : 0 ≤ D)
    (hA : A ≤ 1 / L ^ 10) (hD : D ≤ 1 / L ^ 10) (hc4 : 4 * c ≤ L ^ 4) :
    c * L ^ 2 * A ≤ 1 / 2 ∧ c * L ^ 2 * (A + L ^ 4 * D) ≤ 1 / 2 := by
  have hL0 : 0 < L := by linarith
  have h4 : 0 < L ^ 4 := by positivity
  have h8 : 0 < L ^ 8 := by positivity
  have h48 : L ^ 4 ≤ L ^ 8 := pow_le_pow_right₀ hL (by norm_num)
  have e1 : L ^ 2 * (1 / L ^ 10) = 1 / L ^ 8 := by field_simp
  have e2 : L ^ 6 * (1 / L ^ 10) = 1 / L ^ 4 := by field_simp
  have hLA : L ^ 2 * A ≤ 1 / L ^ 8 := by
    have := mul_le_mul_of_nonneg_left hA (by positivity : (0 : ℚ) ≤ L ^ 2)
    linarith
  have hLD : L ^ 6 * D ≤ 1 / L ^ 4 := by
    have := mul_le_mul_of_nonneg_left hD (by positivity : (0 : ℚ) ≤ L ^ 6)
    linarith
  have k1 : c / L ^ 8 ≤ 1 / 4 := by
    rw [div_le_iff₀ h8]; nlinarith
  have k2 : c / L ^ 4 ≤ 1 / 4 := by
    rw [div_le_iff₀ h4]; nlinarith
  have s1 : c * (L ^ 2 * A) ≤ c * (1 / L ^ 8) := mul_le_mul_of_nonneg_left hLA hc
  have s2 : c * (L ^ 6 * D) ≤ c * (1 / L ^ 4) := mul_le_mul_of_nonneg_left hLD hc
  have d1 : c * (1 / L ^ 8) = c / L ^ 8 := by ring
  have d2 : c * (1 / L ^ 4) = c / L ^ 4 := by ring
  have f1 : c * L ^ 2 * A = c * (L ^ 2 * A) := by ring
  have f2 : c * L ^ 2 * (A + L ^ 4 * D) = c * (L ^ 2 * A) + c * (L ^ 6 * D) := by ring
  constructor <;> linarith

/-! ### Room 037 (halation-doublet): the Gale cut condition -/

/-- Room 037, exact sign: with `d_v = (2 ± ε) τ` times the opposite size, the demand
`2 (x - ȳ) + ε (x + ȳ)` is negative iff `(2 + ε) x < (2 - ε) ȳ`, that is `ȳ > (2 + ε)/(2 - ε) · x`. -/
theorem gale_sign_iff (x yb ε : ℚ) (hε : ε < 2) :
    2 * (x - yb) + ε * (x + yb) < 0 ↔ (2 + ε) * x < (2 - ε) * yb := by
  constructor <;> intro h <;> linarith

/-- Room 037, witness that "negative unless `ȳ ≤ (1 + ε) x`" is slightly off: at `ε = 1/2`, `x = 1`,
`ȳ = 8/5` we have `ȳ > (1 + ε) x` but the demand `2 (x - ȳ) + ε (x + ȳ) = 1/10` is not negative. -/
theorem gale_slip_witness :
    (1 + 1 / 2 : ℚ) * 1 < 8 / 5 ∧ ¬ (2 * (1 - 8 / 5) + (1 / 2 : ℚ) * (1 + 8 / 5) < 0) := by
  norm_num

/-- Room 037, the repair: for `0 ≤ ε ≤ 1` and `x ≥ 0`, the demand is negative once
`ȳ > (1 + 2 ε) x`.  So the relevant cuts satisfy `ȳ ≤ (1 + 2 ε) x`, and `x + y ≥ 1 - 2 ε x`. -/
theorem gale_repair (x yb ε : ℚ) (hx : 0 ≤ x) (hε0 : 0 ≤ ε) (hε1 : ε ≤ 1)
    (h : (1 + 2 * ε) * x < yb) : 2 * (x - yb) + ε * (x + yb) < 0 := by
  nlinarith [mul_nonneg hε0 (sub_nonneg.2 hε1), mul_nonneg hx (mul_nonneg hε0 (sub_nonneg.2 hε1))]

/-! ### Room 043 (echo-modulo-dawn): in 017 the cap `c` bounds all three factors -/

/-- Room 043, correction to `window_nonempty`: if `c` caps all three factors of a full rough pool
with roughness `z`, then `c = 1 - 2 z`, and the 017 window `1/2 ≤ a ≤ b`, `a + b > 1`, `b + c < 1`
is nonempty exactly when `z > 1/4`. -/
theorem full_pool_window_iff (z : ℚ) :
    (∃ a b : ℚ, 1 / 2 ≤ a ∧ a ≤ b ∧ 1 < a + b ∧ b + (1 - 2 * z) < 1) ↔ 1 / 4 < z := by
  constructor
  · rintro ⟨a, b, ha, hab, hsum, hb⟩
    linarith
  · intro h
    refine ⟨(1 / 2 + 2 * z) / 2, (1 / 2 + 2 * z) / 2, by linarith, le_refl _, by linarith,
      by linarith⟩

/-- Room 043, the repair: three narrow bands of half-width `δ` around `1/3` have cap `c = 1/3 + δ`,
and the window is nonempty exactly when `δ < 1/6`, for every roughness `z ≤ 1/3 - δ`. The pair
`a = b = 7/12 - δ/2` lies in it. -/
theorem narrow_band_window (δ : ℚ) (hδ : δ < 1 / 6) (hδ0 : 0 ≤ δ) :
    1 / 2 ≤ 7 / 12 - δ / 2 ∧ 1 < (7 / 12 - δ / 2) + (7 / 12 - δ / 2) ∧
      (7 / 12 - δ / 2) + (1 / 3 + δ) < 1 := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Room 043, the 035 bands inside `(.315, .370)` have `δ ≤ .0367 < 1/6`, so they fit. -/
theorem band_035_fits : (370 / 1000 : ℚ) - 1 / 3 < 1 / 6 ∧ (1 / 3 : ℚ) - 315 / 1000 < 1 / 6 := by
  norm_num

end Conf2Round08Island1Quorum
