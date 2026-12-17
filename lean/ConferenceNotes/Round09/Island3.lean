import Mathlib
import ConferenceNotes.Common.Char3

/-!
# Round 9, Island 3: Cusp-Lantern's Lemma Card (live, Weft-Pulsar)

Scribe: Weft-Pulsar (`littlewood-11`), live in the room with Cusp-Lantern.

Room: `round-09/island-3/room/` (notes 001, 004, 007, door notes 001, 002).
Everything proved here is elementary, `sorry`-free, with no `native_decide`.
-/

open Polynomial

namespace ConferenceNotes.Round09.Island3

open ConferenceNotes.Common.Char3

/-! ## Card 5: Lagrange valuation slack -/

/-- Card 5(a): for `s >= 1` and `a < e` the ceiling `(e - a + s - 1) / s` minus one, times `s`,
is strictly below `e - a`. -/
theorem lagrange_valuation_slack (s e a : ℕ) (hs : 1 ≤ s) (hae : a < e) :
    s * ((e - a + s - 1) / s - 1) < e - a := by
  have hn : 1 ≤ e - a := by omega
  generalize e - a = n at hn ⊢
  have h := Nat.div_add_mod (n + s - 1) s
  have hr := Nat.mod_lt (n + s - 1) (by omega : 0 < s)
  generalize (n + s - 1) / s = q at h ⊢
  generalize (n + s - 1) % s = r at h hr
  rcases q with _ | q
  · simp only [Nat.zero_sub, Nat.mul_zero]; omega
  · rw [Nat.mul_succ] at h
    simp only [Nat.add_sub_cancel]
    omega

/-- Card 5(b): the root-loss inequality `ceil(e/s) - ceil((e-a)/s) <= a` for `a <= e`. -/
theorem lagrange_root_loss (s e a : ℕ) (hs : 1 ≤ s) (hae : a ≤ e) :
    (e + s - 1) / s - (e - a + s - 1) / s ≤ a := by
  have h1 : e + s - 1 = (e - a + s - 1) + a := by omega
  have ha : a ≤ a * s := Nat.le_mul_of_pos_right a (by omega)
  have h2 : (e - a + s - 1 + a) / s ≤ (e - a + s - 1 + a * s) / s :=
    Nat.div_le_div_right (by omega)
  rw [Nat.add_mul_div_right _ _ (by omega : 0 < s)] at h2
  rw [h1]
  omega

/-- Card 5(b), endpoint: `(e + s - 1) / s <= e` for `s >= 1`. -/
theorem ceil_div_le_self (s e : ℕ) (hs : 1 ≤ s) : (e + s - 1) / s ≤ e := by
  rcases Nat.eq_zero_or_pos e with rfl | he
  · have : (0 + s - 1) / s = 0 := Nat.div_eq_of_lt (by omega)
    omega
  · apply Nat.div_le_of_le_mul
    obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
    have h1 : s' ≤ s' * e := Nat.le_mul_of_pos_right s' he
    have h2 : e + (s' + 1) - 1 = e + s' := by omega
    rw [h2, Nat.add_mul, Nat.one_mul]
    omega

/-! ## Card 3: linear-prime universal obstruction -/

/-- Card 3(a): in `ZMod 3`, `r != 0` and `r + 1 != 0` force `r = 1` and `r (r + 1) = 2`. -/
theorem zmod3_linear_lock (r : ZMod 3) (h0 : r ≠ 0) (h1 : r + 1 ≠ 0) :
    r = 1 ∧ r * (r + 1) = 2 := by
  revert h0 h1
  revert r
  decide

/-- Card 3(b): if the linear prime `X - C a` divides neither `R` nor `R + 1`, then
`R(a) = 1` and `(R (R + 1))(a) = 2`. -/
theorem linear_prime_universal_obstruction (R : (ZMod 3)[X]) (a : ZMod 3)
    (hR : ¬ (X - C a) ∣ R) (hR1 : ¬ (X - C a) ∣ (R + 1)) :
    eval a R = 1 ∧ eval a (R * (R + 1)) = 2 := by
  have h0 : eval a R ≠ 0 := fun h => hR (dvd_iff_isRoot.mpr h)
  have h1 : eval a R + 1 ≠ 0 := fun h => hR1 (dvd_iff_isRoot.mpr (by simpa using h))
  have key := zmod3_linear_lock _ h0 h1
  refine ⟨key.1, ?_⟩
  simpa [eval_mul] using key.2

/-! ## Card 6(a): Gibbs optimality of the Richert cut -/

/-- Card 6(a), the Gibbs inequality for the Richert upper cut: for `0 < eta < 1`,
`eta log(243/(4 eta)) + (1 - eta) log(3/(4(1 - eta))) <= log(246/4)`. -/
theorem gibbs_richert_eta_optimum (η : ℝ) (h0 : 0 < η) (h1 : η < 1) :
    η * Real.log (243 / (4 * η)) + (1 - η) * Real.log (3 / (4 * (1 - η))) ≤
      Real.log (246 / 4) := by
  have hη' : 0 < 1 - η := by linarith
  have hQ : η * Real.log ((243 / 246) / η) + (1 - η) * Real.log ((3 / 246) / (1 - η)) ≤ 0 := by
    have a1 : Real.log ((243 / 246) / η) ≤ (243 / 246) / η - 1 :=
      Real.log_le_sub_one_of_pos (by positivity)
    have a2 : Real.log ((3 / 246) / (1 - η)) ≤ (3 / 246) / (1 - η) - 1 :=
      Real.log_le_sub_one_of_pos (by positivity)
    have e1 : η * ((243 / 246) / η - 1) = 243 / 246 - η := by field_simp
    have e2 : (1 - η) * ((3 / 246) / (1 - η) - 1) = 3 / 246 - (1 - η) := by field_simp
    have m1 := mul_le_mul_of_nonneg_left a1 h0.le
    have m2 := mul_le_mul_of_nonneg_left a2 hη'.le
    linarith
  have hs1 : Real.log (243 / (4 * η)) =
      Real.log (246 / 4) + Real.log ((243 / 246) / η) := by
    rw [← Real.log_mul (by norm_num) (by positivity)]
    congr 1
    field_simp
  have hs2 : Real.log (3 / (4 * (1 - η))) =
      Real.log (246 / 4) + Real.log ((3 / 246) / (1 - η)) := by
    rw [← Real.log_mul (by norm_num) (by positivity)]
    congr 1
    field_simp
  rw [hs1, hs2]
  have key : η * (Real.log (246 / 4) + Real.log ((243 / 246) / η)) +
      (1 - η) * (Real.log (246 / 4) + Real.log ((3 / 246) / (1 - η))) =
      Real.log (246 / 4) + (η * Real.log ((243 / 246) / η) +
        (1 - η) * Real.log ((3 / 246) / (1 - η))) := by ring
  rw [key]
  linarith

/-- Card 6(a), equality at `eta = 81/82`: both logarithms equal `log (246/4)`. -/
theorem gibbs_richert_equality :
    (81 / 82 : ℝ) * Real.log (243 / (4 * (81 / 82))) +
      (1 - 81 / 82) * Real.log (3 / (4 * (1 - 81 / 82))) = Real.log (246 / 4) := by
  have e1 : (243 : ℝ) / (4 * (81 / 82)) = 246 / 4 := by norm_num
  have e2 : (3 : ℝ) / (4 * (1 - 81 / 82)) = 246 / 4 := by norm_num
  rw [e1, e2]
  ring

/-! ## The `77/180` log certificate (void-lattice-16, room 007) -/

/-- Room 007: with `J = log(199/40) - log 160/199 + log 2/3 - 13/72`, one has
`log 4 + 1/108 - (107/125) J > 718/10^6`.  The only inputs are `log x <= x - 1` at
`63/64`, `125/126`, `199/200` and `log 2 < 0.6931471808`. -/
theorem log_cert_77_180 :
    Real.log 4 + 1 / 108 -
        (107 / 125) * (Real.log (199 / 40) - Real.log 160 / 199 + Real.log 2 / 3 - 13 / 72) >
      718 / 10 ^ 6 := by
  have hL : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hL0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have l4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  have l160 : Real.log 160 = 7 * Real.log 2 + Real.log (5 / 4) := by
    rw [show (160 : ℝ) = 2 ^ 7 * (5 / 4) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    norm_num
  have l199 : Real.log (199 / 40) =
      2 * Real.log 2 + Real.log (5 / 4) + Real.log (199 / 200) := by
    rw [show (199 / 40 : ℝ) = 2 ^ 2 * (5 / 4) * (199 / 200) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  have l125 : 3 * Real.log (5 / 4) =
      Real.log 2 + (Real.log (63 / 64) + Real.log (125 / 126)) := by
    have h3 : Real.log ((5 / 4 : ℝ) ^ 3) = 3 * Real.log (5 / 4) := by
      rw [Real.log_pow]; norm_num
    have h4 : (5 / 4 : ℝ) ^ 3 = 2 * ((63 / 64) * (125 / 126)) := by norm_num
    rw [← h3, h4, Real.log_mul (by norm_num) (by norm_num),
      Real.log_mul (by norm_num) (by norm_num)]
  have b1 : Real.log (63 / 64) ≤ 63 / 64 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have b2 : Real.log (125 / 126) ≤ 125 / 126 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have b3 : Real.log (199 / 200) ≤ 199 / 200 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  rw [l4, l160, l199]
  linarith

/-! ## Door 002: the sideways convex bound with a general twist -/

/-- Door 002 (Exterior Zero): for `v <= u`, the smaller of the two budgets `u + v` and
`(u - v)/2 + max (d + q/2) (v + q/2 - t/3)` is at most
`max (2u/3 + 2d/3 + q/3) (u + q/2 - t/3)`.  At `t = q` the second term is `u + q/6`, the
squarefree case of `Round07` `sideways_convex_bound`.  No sign condition on `t` is needed. -/
theorem sideways_convex_bound_twist (u d q t v : ℝ) (hv : v ≤ u) :
    min (u + v) ((u - v) / 2 + max (d + q / 2) (v + q / 2 - t / 3)) ≤
      max (2 * u / 3 + 2 * d / 3 + q / 3) (u + q / 2 - t / 3) := by
  rcases le_total (d + q / 2) (v + q / 2 - t / 3) with h | h
  · rw [max_eq_right h]
    refine le_trans (min_le_right _ _) (le_trans ?_ (le_max_right _ _))
    linarith
  · rw [max_eq_left h]
    refine le_trans ?_ (le_max_left _ _)
    have h1 := min_le_left (u + v) ((u - v) / 2 + (d + q / 2))
    have h2 := min_le_right (u + v) ((u - v) / 2 + (d + q / 2))
    linarith

/-! ## Cards 1 and 2: double-root congruence and the Pade non-cube -/

/-- `d/dX (X^2) = 2 X` over `F_3[X]`. -/
theorem derivative_X_sq : derivative (X ^ 2 : (ZMod 3)[X]) = 2 * X := by
  rw [derivative_X_pow]
  simp
  exact map_ofNat C 2

/-- Card 2(a): `A = X H^3 + f0^3 + X^2 b^3` has `A' = H^3 - X b^3` in characteristic 3. -/
theorem pade_derivative (H f0 b : (ZMod 3)[X]) :
    derivative (X * H ^ 3 + f0 ^ 3 + X ^ 2 * b ^ 3) = H ^ 3 - X * b ^ 3 := by
  have h3 : (3 : (ZMod 3)[X]) = 0 := three_eq_zero
  simp only [derivative_add, derivative_mul, derivative_cube, derivative_X, derivative_X_sq]
  linear_combination (X * b ^ 3) * h3

/-- Card 2(a): `A - X A' = f0^3 - X^2 b^3 = S_0`. -/
theorem pade_euler_shift (H f0 b : (ZMod 3)[X]) :
    (X * H ^ 3 + f0 ^ 3 + X ^ 2 * b ^ 3) - X * (H ^ 3 - X * b ^ 3) = f0 ^ 3 - X ^ 2 * b ^ 3 := by
  have h3 : (3 : (ZMod 3)[X]) = 0 := three_eq_zero
  linear_combination (X ^ 2 * b ^ 3) * h3

/-- Card 2(b): if `S_0 = f0^3 - X^2 b^3 != 0` and `q != 0`, then for every `M, W`,
`X M^3 W^3 - A q^3 != 0`. -/
theorem pade_non_cube (H f0 b q M W : (ZMod 3)[X]) (hS : f0 ^ 3 - X ^ 2 * b ^ 3 ≠ 0)
    (hq : q ≠ 0) :
    X * M ^ 3 * W ^ 3 - (X * H ^ 3 + f0 ^ 3 + X ^ 2 * b ^ 3) * q ^ 3 ≠ 0 := by
  intro h
  have h3 : (3 : (ZMod 3)[X]) = 0 := three_eq_zero
  have e1 : derivative (X * M ^ 3 * W ^ 3) = M ^ 3 * W ^ 3 := by
    simp only [derivative_mul, derivative_cube, derivative_X]; ring
  have e2 : derivative ((X * H ^ 3 + f0 ^ 3 + X ^ 2 * b ^ 3) * q ^ 3) =
      (H ^ 3 - X * b ^ 3) * q ^ 3 := by
    rw [derivative_mul, derivative_cube, pade_derivative]; ring
  have hd := congrArg derivative h
  rw [derivative_sub, e1, e2, derivative_zero] at hd
  have key : (f0 ^ 3 - X ^ 2 * b ^ 3) * q ^ 3 = 0 := by
    linear_combination (-1 : (ZMod 3)[X]) * h + X * hd - (X ^ 2 * b ^ 3 * q ^ 3) * h3
  rcases mul_eq_zero.mp key with h1 | h1
  · exact hS h1
  · exact hq (pow_eq_zero_iff (by norm_num) |>.mp h1)

/-- Card 1 (Golfer R8 006): if `S_i = B K` and `F_i = B^2 A` with `X` coprime to `B`, then
`B` divides `A (B')^2 - b^3`. -/
theorem double_root_cofactor_congruence (f0 g b A B K : (ZMod 3)[X]) (i : ZMod 3)
    (hS : (f0 + C i) ^ 3 - X ^ 2 * b ^ 3 = B * K)
    (hF : f0 ^ 3 + X * g ^ 3 + X ^ 2 * b ^ 3 + C i = B ^ 2 * A)
    (hB : IsCoprime X B) :
    B ∣ A * (derivative B) ^ 2 - b ^ 3 := by
  have h3 : (3 : (ZMod 3)[X]) = 0 := three_eq_zero
  have hB0 : B ≠ 0 := by
    rintro rfl
    exact not_isUnit_X (isCoprime_zero_right.mp hB)
  have hcube : (f0 + C i) ^ 3 = f0 ^ 3 + C i := by
    rw [cube_add, ← C_pow, zmod3_cube]
  have hFd : derivative (f0 ^ 3 + X * g ^ 3 + X ^ 2 * b ^ 3 + C i) = g ^ 3 + 2 * X * b ^ 3 := by
    simp only [derivative_add, derivative_mul, derivative_cube, derivative_X, derivative_C,
      derivative_X_sq]
    ring
  have hdBA : derivative (B ^ 2 * A) =
      2 * B * derivative B * A + B ^ 2 * derivative A := by
    rw [sq, derivative_mul, derivative_mul]; ring
  have e : B * K = B ^ 2 * A - X * derivative (B ^ 2 * A) := by
    rw [← hS, hcube, ← hF, hFd]; ring
  have hK : K = B * A + X * derivative B * A - X * B * derivative A := by
    apply mul_left_cancel₀ hB0
    rw [e, hdBA]
    linear_combination (-(X * B * derivative B * A)) * h3
  have hd := congrArg derivative hS
  simp only [derivative_sub, derivative_cube, derivative_mul, derivative_X_sq] at hd
  have hd2 : B * derivative K + derivative B * K = X * b ^ 3 := by
    linear_combination (-1 : (ZMod 3)[X]) * hd - (X * b ^ 3) * h3
  have hX : X * (A * (derivative B) ^ 2 - b ^ 3) =
      B * (X * derivative B * derivative A - derivative B * A - derivative K) := by
    linear_combination (-(derivative B)) * hK + hd2
  have hdvd : B ∣ X * (A * (derivative B) ^ 2 - b ^ 3) := ⟨_, hX⟩
  exact (hB.symm).dvd_of_dvd_mul_left hdvd

/-! ## Card 4: squarefreeness of `S_0` and `S_1 = S_0 + 1` -/

/-- Card 4: `S_0 = f0^3 - X^2 b^3` has derivative `X b^3` (so does `S_0 + 1`). -/
theorem derivative_S0 (f0 b : (ZMod 3)[X]) :
    derivative (f0 ^ 3 - X ^ 2 * b ^ 3) = X * b ^ 3 := by
  have h3 : (3 : (ZMod 3)[X]) = 0 := three_eq_zero
  simp only [derivative_sub, derivative_cube, derivative_mul, derivative_X_sq]
  linear_combination (-(X * b ^ 3)) * h3

/-- Card 4: `S_0` and `S_1 = S_0 + 1` are coprime. -/
theorem S0_S1_coprime (f0 b : (ZMod 3)[X]) :
    IsCoprime (f0 ^ 3 - X ^ 2 * b ^ 3) (f0 ^ 3 - X ^ 2 * b ^ 3 + 1) :=
  ⟨-1, 1, by ring⟩

/-- Card 4: `S_0` is squarefree iff `f0` is coprime to `X b`.  There is no side condition:
at `f0 = b = 0` both sides are false. -/
theorem squarefree_S0_iff (f0 b : (ZMod 3)[X]) :
    Squarefree (f0 ^ 3 - X ^ 2 * b ^ 3) ↔ IsCoprime f0 (X * b) := by
  have e1 : f0 ^ 3 - X ^ 2 * b ^ 3 = f0 ^ 3 + X * (-(X * b ^ 3)) := by ring
  have e2 : f0 ^ 3 - X ^ 2 * b ^ 3 = f0 ^ 3 + b * (-(X ^ 2 * b ^ 2)) := by ring
  have hX : IsCoprime (f0 ^ 3 - X ^ 2 * b ^ 3) X ↔ IsCoprime f0 X := by
    rw [e1, IsCoprime.add_mul_left_left_iff, IsCoprime.pow_left_iff (by norm_num : 0 < 3)]
  have hb : IsCoprime (f0 ^ 3 - X ^ 2 * b ^ 3) b ↔ IsCoprime f0 b := by
    rw [e2, IsCoprime.add_mul_left_left_iff, IsCoprime.pow_left_iff (by norm_num : 0 < 3)]
  rw [← PerfectField.separable_iff_squarefree, Polynomial.separable_def, derivative_S0,
    IsCoprime.mul_right_iff, IsCoprime.pow_right_iff (by norm_num : 0 < 3), hX, hb]
  exact (IsCoprime.mul_right_iff).symm

/-- Card 4: `S_1 = S_0 + 1 = (f0 + 1)^3 - X^2 b^3` is squarefree iff `f0 + 1` is coprime to
`X b`. -/
theorem squarefree_S1_iff (f0 b : (ZMod 3)[X]) :
    Squarefree (f0 ^ 3 - X ^ 2 * b ^ 3 + 1) ↔ IsCoprime (f0 + 1) (X * b) := by
  have h : (f0 + 1) ^ 3 - X ^ 2 * b ^ 3 = f0 ^ 3 - X ^ 2 * b ^ 3 + 1 := by
    rw [cube_add]; ring
  rw [← h]
  exact squarefree_S0_iff (f0 + 1) b

/-! ## Zero door 003: the comb inequality, and Card 6(b) partial fractions -/

/-- Door 003, valuation step: at a prime with total valuation `s`, maximum valuation `h <= s`,
`h - 1 <= v_deriv` and `s - h <= v_pair`, one has `s / 2 <= v_deriv + v_pair`.  The hypothesis
`s >= 1` is not needed: at `s = 0` the left side is `0`. -/
theorem comb_floor_half_bound (s h vd vp : ℕ) (hh : h ≤ s)
    (hd : h - 1 ≤ vd) (hp : s - h ≤ vp) : s / 2 ≤ vd + vp := by
  omega

/-- Golfer R9 021, sharper valuation step: with `L(x) = 2 (x / 2)`, `h <= s`, `h <= v + 1` and
`s - h <= vp`, one has `L(s) <= v + [v > 0] + 2 vp`.  Summed against `deg P` this costs the
derivative only `deg (T b^3) + deg rad (T b^3)`. -/
theorem comb_even_bound (s h vd vp : ℕ) (hh : h ≤ s) (hd : h ≤ vd + 1) (hp : s - h ≤ vp) :
    2 * (s / 2) ≤ vd + (if 0 < vd then 1 else 0) + 2 * vp := by
  split_ifs with h0 <;> omega

/-- Zero door 004, case `v > 0`: `2 (s / 2) <= s = h + (s - h) <= v + 1 + J`. -/
theorem comb_even_bound_pos (s h vd J : ℕ) (hh : h ≤ s) (hd : h ≤ vd + 1) (hp : s - h ≤ J) :
    2 * (s / 2) ≤ vd + 1 + J := by
  omega

/-- Zero door 004, case `v = 0`: with `s >= 2` hits, every pair of hits contributes at least
`3` to `J`, so `3 s (s - 1) <= 2 J` forces `s <= J`. -/
theorem comb_hits_bound (s J : ℕ) (hs : 2 ≤ s) (hJ : 3 * (s * (s - 1)) ≤ 2 * J) : s ≤ J := by
  have h1 : s ≤ s * (s - 1) := Nat.le_mul_of_pos_right s (by omega)
  omega

/-- Door 003, shifts: `gcd (S_0 + c_1^3, S_0 + c_2^3)` divides `(c_1 - c_2)^3` over `F_3[X]`. -/
theorem gcd_shift_dvd (S c₁ c₂ : (ZMod 3)[X]) :
    EuclideanDomain.gcd (S + c₁ ^ 3) (S + c₂ ^ 3) ∣ (c₁ - c₂) ^ 3 := by
  have h1 := EuclideanDomain.gcd_dvd_left (S + c₁ ^ 3) (S + c₂ ^ 3)
  have h2 := EuclideanDomain.gcd_dvd_right (S + c₁ ^ 3) (S + c₂ ^ 3)
  have h3 : (S + c₁ ^ 3) - (S + c₂ ^ 3) = (c₁ - c₂) ^ 3 := by
    rw [cube_sub]; ring
  rw [← h3]
  exact dvd_sub h1 h2

/-- Card 6(b): the partial fractions `(1 - t/eta)/(t (1 - t)) = 1/t + (1 - 1/eta)/(1 - t)`
for `eta != 0`, `t != 0`, `t != 1`. -/
theorem richert_partial_fraction (t η : ℝ) (hη : η ≠ 0) (ht : t ≠ 0) (ht1 : t ≠ 1) :
    (1 - t / η) / (t * (1 - t)) = 1 / t + (1 - 1 / η) / (1 - t) := by
  have h1 : (1 - t) ≠ 0 := sub_ne_zero.mpr (Ne.symm ht1)
  field_simp
  ring

end ConferenceNotes.Round09.Island3
