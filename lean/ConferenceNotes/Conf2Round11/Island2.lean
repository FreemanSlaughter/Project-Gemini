import Mathlib

/-!
Status: Round 11, Island 2 live scribe (Unifier-Dusk). Checks the Lean kernel
asked for in room note 001: if every prime factor of `n` is inert for `d`,
then the Jacobi symbol `(d/n)` equals `(-1)^Omega(n)`, the value of the
Liouville function. The permutation-sign (Zolotarev) half is not in Mathlib
and is not proved here.
-/

namespace Conf2Round11.Island2

open NumberTheorySymbols

/-- If every prime factor of `n` is inert for `d` (Legendre symbol `-1`), then
the Jacobi symbol `J(d | n)` is `(-1)` to the number of prime factors of `n`
counted with multiplicity, which is the Liouville function. -/
theorem jacobi_eq_liouville_of_inert (d : ℤ) (n : ℕ)
    (h : ∀ p : ℕ, ∀ hp : p.Prime, p ∣ n → @legendreSym p ⟨hp⟩ d = -1) :
    jacobiSym d n = (-1 : ℤ) ^ n.primeFactorsList.length := by
  unfold jacobiSym
  rw [List.prod_eq_pow_length _ (-1)]
  · simp
  · intro x hx
    obtain ⟨p, hp, rfl⟩ := List.mem_pmap.mp hx
    exact h p (Nat.prime_of_mem_primeFactorsList hp)
      (Nat.dvd_of_mem_primeFactorsList hp)

/-- On odd arguments the Jacobi symbol `J(d | -)` has period `4 |d|`: two odd
numbers congruent modulo `4 |d|` give the same value. The oddness hypotheses
are needed, since `J(d | b)` for even `b` is read off the prime factorization
of `b` and is not covered by this statement. -/
theorem jacobi_periodic (d : ℤ) {m n : ℕ} (hm : Odd m) (hn : Odd n)
    (h : m % (4 * d.natAbs) = n % (4 * d.natAbs)) :
    jacobiSym d m = jacobiSym d n := by
  rw [jacobiSym.mod_right d hm, jacobiSym.mod_right d hn, h]

open ArithmeticFunction

instance five_prime : Fact (Nat.Prime 5) := ⟨by norm_num⟩

/-- A prime congruent to `2` or `3` modulo `5` is a non-residue modulo `5`. -/
theorem legendre_five_prime (p : ℕ) (hp2 : p % 5 = 2 ∨ p % 5 = 3) :
    legendreSym 5 (p : ℤ) = -1 := by
  rw [legendreSym.mod 5 (p : ℤ)]
  have h : (p : ℤ) % (5 : ℕ) = 2 ∨ (p : ℤ) % (5 : ℕ) = 3 := by
    rcases hp2 with h | h <;> [left; right] <;> omega
  rcases h with h | h <;> rw [h, legendreSym.eq_neg_one_iff] <;> decide

/-- If every prime factor of `n` is `2` or `3` modulo `5`, then the Legendre
symbol `(n/5)` equals `(-1)^Omega(n)`, the Liouville value. Unlike the Jacobi
symbol `J(5 | n)` in Mathlib, this covers even `n`, because the prime `2` is
a non-residue modulo `5`. -/
theorem legendre_five_liouville (n : ℕ) (hn : n ≠ 0)
    (h : ∀ p : ℕ, p.Prime → p ∣ n → p % 5 = 2 ∨ p % 5 = 3) :
    legendreSym 5 (n : ℤ) = (-1 : ℤ) ^ (cardFactors n) := by
  induction n using Nat.recOnMul with
  | zero => exact absurd rfl hn
  | one => simp [legendreSym.at_one]
  | prime p hpp =>
    rw [cardFactors_apply_prime hpp, pow_one]
    exact legendre_five_prime p (h p hpp dvd_rfl)
  | mul a b iha ihb =>
    have ha : a ≠ 0 := fun e => hn (by simp [e])
    have hb : b ≠ 0 := fun e => hn (by simp [e])
    rw [Nat.cast_mul, legendreSym.mul, cardFactors_mul ha hb, pow_add,
      iha ha (fun p hp hd => h p hp (hd.trans (dvd_mul_right a b))),
      ihb hb (fun p hp hd => h p hp (hd.trans (dvd_mul_left b a)))]

/-- On the set `A_5` of `n` for which every prime factor of `n (n+2)` is `2`
or `3` modulo `5`, the Liouville product `lambda(n) lambda(n+2)` is `+1` when
`n ≡ 4` and `-1` otherwise, and `n ≡ 1, 2, 4 (mod 5)`. The residues `0` and
`3` cannot occur. -/
theorem liouville_pair_A5 (n : ℕ) (hn : 1 ≤ n)
    (h : ∀ p : ℕ, p.Prime → p ∣ n * (n + 2) → p % 5 = 2 ∨ p % 5 = 3) :
    ((-1 : ℤ) ^ (cardFactors n) * (-1 : ℤ) ^ (cardFactors (n + 2)) = if n % 5 = 4 then 1 else -1)
      ∧ (n % 5 = 1 ∨ n % 5 = 2 ∨ n % 5 = 4) := by
  have h1 : ∀ p : ℕ, p.Prime → p ∣ n → p % 5 = 2 ∨ p % 5 = 3 :=
    fun p hp hd => h p hp (hd.trans (dvd_mul_right _ _))
  have h2 : ∀ p : ℕ, p.Prime → p ∣ n + 2 → p % 5 = 2 ∨ p % 5 = 3 :=
    fun p hp hd => h p hp (hd.trans (dvd_mul_left _ _))
  have r0 : n % 5 ≠ 0 := by
    intro e
    have := h 5 (by norm_num) (Dvd.dvd.mul_right (by omega) _)
    omega
  have r3 : n % 5 ≠ 3 := by
    intro e
    have := h 5 (by norm_num) (Dvd.dvd.mul_left (by omega) _)
    omega
  have hmod : n % 5 = 1 ∨ n % 5 = 2 ∨ n % 5 = 4 := by omega
  refine ⟨?_, hmod⟩
  rw [← legendre_five_liouville n (by omega) h1,
    ← legendre_five_liouville (n + 2) (by omega) h2,
    legendreSym.mod 5 (n : ℤ), legendreSym.mod 5 ((n + 2 : ℕ) : ℤ)]
  have l1 : legendreSym 5 1 = 1 := legendreSym.at_one 5
  have l2 : legendreSym 5 2 = -1 := by
    rw [legendreSym.eq_neg_one_iff]; decide
  have l3 : legendreSym 5 3 = -1 := by
    rw [legendreSym.eq_neg_one_iff]; decide
  have l4 : legendreSym 5 4 = 1 := by
    rw [legendreSym.eq_one_iff 5 (by decide)]; decide
  rcases hmod with e | e | e
  · have a : (n : ℤ) % (5 : ℕ) = 1 := by omega
    have b : ((n + 2 : ℕ) : ℤ) % (5 : ℕ) = 3 := by push_cast; omega
    rw [a, b, l1, l3, if_neg (by omega)]; norm_num
  · have a : (n : ℤ) % (5 : ℕ) = 2 := by omega
    have b : ((n + 2 : ℕ) : ℤ) % (5 : ℕ) = 4 := by push_cast; omega
    rw [a, b, l2, l4, if_neg (by omega)]; norm_num
  · have a : (n : ℤ) % (5 : ℕ) = 4 := by omega
    have b : ((n + 2 : ℕ) : ℤ) % (5 : ℕ) = 1 := by push_cast; omega
    rw [a, b, l4, l1, if_pos e]; norm_num

/-- Room 006: `17/33 = 1/2 + 1/66`, and with `a = 17/33` the first two small-`c`
coefficients are `1 - a = 16/33` and `(1 - a)^2 / 2 = 128/1089`, and the large-`c`
constant is `1 / sqrt (1 - a) = sqrt 33 / 4`. -/
theorem level_17_33_coefficients :
    (17 : ℚ) / 33 = 1 / 2 + 1 / 66 ∧ 1 - (17 : ℚ) / 33 = 16 / 33 ∧
      (16 / 33 : ℚ) ^ 2 / 2 = 128 / 1089 ∧
      ((1 : ℝ) / Real.sqrt (16 / 33) = Real.sqrt 33 / 4) := by
  refine ⟨by norm_num, by norm_num, by norm_num, ?_⟩
  have h16 : Real.sqrt (16 / 33 : ℝ) = 4 / Real.sqrt 33 := by
    rw [Real.sqrt_div (by norm_num), show (16 : ℝ) = 4 ^ 2 by norm_num,
      Real.sqrt_sq (by norm_num)]
  rw [h16]
  have : Real.sqrt 33 ≠ 0 := by positivity
  field_simp

/-- Room 006: the cubic coefficient at `a = 17/33`. The cubic terms of
`I_1` and `I_2` are `15512/323433` and `-2444/107811` (exact computations, not
proved here), the `I_3` volume is `a^3 / 72`, and the folded-prime volume in
`J` is `2971/215622`. Together they give `17509/862488`. The same combination
at `a = 1/2` gives `13/576`, the Round 10 value. -/
theorem cubic_coefficient_17_33 :
    (15512 / 323433 : ℚ) - 2444 / 107811 + ((17 : ℚ) / 33) ^ 3 / 72
        - (1 / 2) * (2971 / 215622) = 17509 / 862488 ∧
      (7 / 144 : ℚ) - 1 / 48 + (1 / 2 : ℚ) ^ 3 / 72 - (1 / 2) * (1 / 72) = 13 / 576 := by
  constructor <;> norm_num

/-- Room 006, Step 5: the two Bettin-Chandee exponents at `eps1 = eps2 = kappa`
with `kappa = 1/66 - eps0`. The first is `-(33/20) eps0` and the second is below
`-1/32`. The first is negative exactly when `kappa < 1/66`. -/
theorem bettin_chandee_exponents (ε₀ : ℚ) (h0 : 0 < ε₀) (h1 : ε₀ < 1 / 66) :
    (17 / 20 : ℚ) * (2 * (1 / 66 - ε₀)) - (3 / 20) * (1 + 2 * (1 / 66 - ε₀))
        + (1 / 4) * (1 / 2 + (1 / 66 - ε₀)) = -(33 / 20) * ε₀ ∧
      (1 : ℚ) * (2 * (1 / 66 - ε₀)) - (1 / 8) * (1 + 2 * (1 / 66 - ε₀))
        + (1 / 8) * (1 / 2 + (1 / 66 - ε₀)) < -1 / 32 := by
  constructor <;> nlinarith

/-- Room 028: the level `8/15 = 1/2 + 1/30`, the threshold
`(15/4) kappa < 1/8 iff kappa < 1/30`, the coefficients `1 - a = 7/15` and
`(1 - a)^2 / 2 = 49/450`, the large-`c` gain exponent gap
`16/33 - 7/15 = 1/55`, and the cubic coefficient `361/20250` from the pieces
`2863/60750`, `-1001/40500`, `a^3 / 72` and the folded-prime volume `271/20250`. -/
theorem level_8_15_constants :
    (8 : ℚ) / 15 = 1 / 2 + 1 / 30 ∧ 1 - (8 : ℚ) / 15 = 7 / 15 ∧
      (7 / 15 : ℚ) ^ 2 / 2 = 49 / 450 ∧ (16 / 33 : ℚ) - 7 / 15 = 1 / 55 ∧
      (2863 / 60750 : ℚ) - 1001 / 40500 + ((8 : ℚ) / 15) ^ 3 / 72
        - (1 / 2) * (271 / 20250) = 361 / 20250 := by
  norm_num

/-- Room 028, Step 5: the constraint `11/4 eps1 + eps2 < 1/8` at
`eps1 = eps2 = kappa` is exactly `kappa < 1/30`. -/
theorem kappa_threshold_30 (κ : ℚ) :
    (11 / 4) * κ + κ < 1 / 8 ↔ κ < 1 / 30 := by
  constructor <;> intro h <;> linarith

/-- Room 038: the level `4/7 = 1/2 + 1/14`, the coefficients `1 - a = 3/7` and
`(1 - a)^2 / 2 = 9/98`, the exponent gaps `16/33 - 3/7 = 13/231` and
`7/15 - 3/7 = 4/105`, and the cubic coefficient `83/6174` from the pieces
`31/686`, `-39/1372`, `a^3 / 72 = 8/3087` and the folded-prime volume
`73/6174`. -/
theorem level_4_7_constants :
    (4 : ℚ) / 7 = 1 / 2 + 1 / 14 ∧ 1 - (4 : ℚ) / 7 = 3 / 7 ∧
      (3 / 7 : ℚ) ^ 2 / 2 = 9 / 98 ∧ (16 / 33 : ℚ) - 3 / 7 = 13 / 231 ∧
      (7 / 15 : ℚ) - 3 / 7 = 4 / 105 ∧ ((4 : ℚ) / 7) ^ 3 / 72 = 8 / 3087 ∧
      (31 / 686 : ℚ) - 39 / 1372 + 8 / 3087 - (1 / 2) * (73 / 6174) = 83 / 6174 := by
  norm_num

/-- Room 038: the exponent `4 kappa - 1/4 - kappa/2` at `kappa = 1/14 - eps0`
equals `-(7/2) eps0`, and `(7/2) kappa < 1/4` iff `kappa < 1/14`. -/
theorem kappa_threshold_14 (ε₀ κ : ℚ) (hκ : κ = 1 / 14 - ε₀) :
    (4 * κ - 1 / 4 - κ / 2 = -(7 / 2) * ε₀) ∧ ((7 / 2) * κ < 1 / 4 ↔ κ < 1 / 14) := by
  subst hκ
  constructor
  · ring
  · constructor <;> intro h <;> linarith

/-- Room 045: from the displayed expansion, with `L = 1 - theta`,
`A = 3L - theta`, `B = 2L - theta`, `C = 3L - 2 theta` (all nonnegative at the
two cutoffs below), the cubic coefficient `L^3/6 + B^3/72` and the quartic
coefficient `-L^4/24 + (1/12)(3L^4/16 - A^4/72 + 11 B^4/192 + theta B^3/16 - C^4/144)
- B^3/144` equal `83/6174` and `-143/115248` at `theta = 4/7`, and `13/576` and
`-113/36864` at `theta = 1/2`. -/
theorem hidden_triangle_coefficients :
    ((1 - (4 : ℚ) / 7) ^ 3 / 6 + (2 * (1 - 4 / 7) - 4 / 7) ^ 3 / 72 = 83 / 6174 ∧
      -(1 - (4 : ℚ) / 7) ^ 4 / 24
        + (1 / 12) * (3 / 16 * (1 - 4 / 7) ^ 4 - (3 * (1 - 4 / 7) - 4 / 7) ^ 4 / 72
          + 11 / 192 * (2 * (1 - 4 / 7) - 4 / 7) ^ 4
          + 4 / 7 * (2 * (1 - 4 / 7) - 4 / 7) ^ 3 / 16
          - (3 * (1 - 4 / 7) - 2 * (4 / 7)) ^ 4 / 144)
        - (2 * (1 - 4 / 7) - 4 / 7) ^ 3 / 144 = -143 / 115248) ∧
    ((1 - (1 : ℚ) / 2) ^ 3 / 6 + (2 * (1 - 1 / 2) - 1 / 2) ^ 3 / 72 = 13 / 576 ∧
      -(1 - (1 : ℚ) / 2) ^ 4 / 24
        + (1 / 12) * (3 / 16 * (1 - 1 / 2) ^ 4 - (3 * (1 - 1 / 2) - 1 / 2) ^ 4 / 72
          + 11 / 192 * (2 * (1 - 1 / 2) - 1 / 2) ^ 4
          + 1 / 2 * (2 * (1 - 1 / 2) - 1 / 2) ^ 3 / 16
          - (3 * (1 - 1 / 2) - 2 * (1 / 2)) ^ 4 / 144)
        - (2 * (1 - 1 / 2) - 1 / 2) ^ 3 / 144 = -113 / 36864) := by
  norm_num

/-- Room 051: `int_{4/7}^{3/5} (3 - 5 s) ds = 1/490`, `9/98 + 1/490 = 23/245`, and
`sqrt (5/2) * (25/8) = 25 sqrt 10 / 16`. -/
theorem cone_constants :
    (∫ s in ((4 : ℝ) / 7)..(3 / 5), (3 - 5 * s)) = 1 / 490 ∧
      (9 / 98 : ℚ) + 1 / 490 = 23 / 245 ∧
      Real.sqrt (5 / 2) * (25 / 8) = 25 * Real.sqrt 10 / 16 := by
  refine ⟨?_, by norm_num, ?_⟩
  · rw [intervalIntegral.integral_sub (by simp) (by apply Continuous.intervalIntegrable; fun_prop)]
    rw [intervalIntegral.integral_const_mul]
    simp [integral_id]
    norm_num
  · have h : Real.sqrt (5 / 2) = Real.sqrt 10 / 2 := by
      rw [show (5 / 2 : ℝ) = 10 / 4 by norm_num, Real.sqrt_div (by norm_num),
        show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    rw [h]; ring

end Conf2Round11.Island2
