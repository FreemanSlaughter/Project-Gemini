import Mathlib

/-!
# Conference 2, Round 14, Island 2 (live Lean scribe `@unifier-dusk`)

Lemma 1 (sign bookkeeping) of the Siegel-zero ledger for Statement (S), as posed in
R14 I2 room 004.  Pure multiplicative bookkeeping: nothing about zeros or sieves.
-/

namespace Conf2Round14.Island2

open ArithmeticFunction

/-- A completely multiplicative function evaluated at a list product is the product of the values. -/
theorem cm_list_prod (f : ℕ → ℤ) (h1 : f 1 = 1) (hm : ∀ a b, f (a * b) = f a * f b) :
    ∀ l : List ℕ, f l.prod = (l.map f).prod := by
  intro l
  induction l with
  | nil => simpa using h1
  | cons a t ih => simp [List.prod_cons, hm, ih]

/-- If every entry of `l` has `f = -1`, the product of the values is `(-1)^length`. -/
theorem prod_all_neg (f : ℕ → ℤ) (l : List ℕ) (h : ∀ p ∈ l, f p = -1) :
    (l.map f).prod = (-1) ^ l.length := by
  induction l with
  | nil => simp
  | cons a t ih =>
    rw [List.map_cons, List.prod_cons, h a (by simp), ih (fun p hp => h p (by simp [hp]))]
    simp [pow_succ, mul_comm]

/-- For `±1`-valued `f` on `l`, the product of values is `(-1)^(number of -1 entries)`. -/
theorem prod_pm_one (f : ℕ → ℤ) (l : List ℕ) (h : ∀ p ∈ l, f p = 1 ∨ f p = -1) :
    (l.map f).prod = (-1) ^ (l.countP (fun p => decide (f p = -1))) := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have iht := ih (fun p hp => h p (by simp [hp]))
    rcases h a (by simp) with ha | ha
    · have : ¬ (f a = -1) := by omega
      simp [ha, iht]
    · simp [ha, iht, pow_succ, mul_comm]

/-- For `±1`-valued `f` on `l`, the two counts add up to the length. -/
theorem count_split (f : ℕ → ℤ) (l : List ℕ) (h : ∀ p ∈ l, f p = 1 ∨ f p = -1) :
    l.countP (fun p => decide (f p = 1)) + l.countP (fun p => decide (f p = -1)) = l.length := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have iht := ih (fun p hp => h p (by simp [hp]))
    rcases h a (by simp) with ha | ha
    · have : ¬ (f a = -1) := by omega
      simp [ha]
      omega
    · have : ¬ (f a = 1) := by omega
      simp [ha]
      omega

/-- For `f` completely multiplicative with all prime factors of `n` sent to `-1`,
`f n = (-1)^Ω(n)`. -/
theorem cm_all_neg (f : ℕ → ℤ) (h1 : f 1 = 1) (hm : ∀ a b, f (a * b) = f a * f b)
    (n : ℕ) (hn : n ≠ 0) (h : ∀ p, p.Prime → p ∣ n → f p = -1) :
    f n = (-1) ^ (cardFactors n) := by
  have hl : f n = (n.primeFactorsList.map f).prod := by
    conv_lhs => rw [← Nat.prod_primeFactorsList hn]
    exact cm_list_prod f h1 hm _
  rw [hl, prod_all_neg f _ (fun p hp => h p (Nat.prime_of_mem_primeFactorsList hp)
    (Nat.dvd_of_mem_primeFactorsList hp)), cardFactors_apply]

/-- **Lemma 1 (sign bookkeeping), R14 I2 room 004.**  With `χ, ψ` completely multiplicative
(`χ 1 = ψ 1 = 1`), `χ` valued in `{-1,0,1}` on primes, `n = m r`, `χ ≠ 0` on primes of `n`,
`ψ = -1` on primes of `r`, and `ψ(r) = χ(n) (-1)^Ω(m)`: then `λ(n) = χ(n)` and the number of
prime factors of `n` (with multiplicity) with `χ = +1` is even. -/
theorem lemma1_sign_bookkeeping (χ ψ : ℕ → ℤ)
    (hχ1 : χ 1 = 1) (hχm : ∀ a b, χ (a * b) = χ a * χ b)
    (hχv : ∀ p, p.Prime → χ p = 0 ∨ χ p = 1 ∨ χ p = -1)
    (hψ1 : ψ 1 = 1) (hψm : ∀ a b, ψ (a * b) = ψ a * ψ b)
    (m r : ℕ) (hm : m ≠ 0) (hr : r ≠ 0)
    (h1 : ∀ p, p.Prime → p ∣ m * r → χ p ≠ 0)
    (h2 : ∀ p, p.Prime → p ∣ r → ψ p = -1)
    (h3 : ψ r = χ (m * r) * (-1) ^ (cardFactors m)) :
    (-1 : ℤ) ^ (cardFactors (m * r)) = χ (m * r) ∧
      Even ((m * r).primeFactorsList.countP (fun p => decide (χ p = 1))) := by
  have hn : m * r ≠ 0 := mul_ne_zero hm hr
  have hψr : ψ r = (-1) ^ (cardFactors r) := cm_all_neg ψ hψ1 hψm r hr h2
  have hΩ : cardFactors (m * r) = cardFactors m + cardFactors r := cardFactors_mul hm hr
  have hsq : ((-1 : ℤ) ^ (cardFactors m)) * (-1) ^ (cardFactors m) = 1 := by
    rw [← pow_add]; exact Even.neg_one_pow ⟨cardFactors m, rfl⟩
  have key : (-1 : ℤ) ^ (cardFactors (m * r)) = χ (m * r) := by
    rw [hΩ, pow_add, ← hψr, h3]
    linear_combination (χ (m * r)) * hsq
  refine ⟨key, ?_⟩
  set l := (m * r).primeFactorsList with hl
  have hpm : ∀ p ∈ l, χ p = 1 ∨ χ p = -1 := by
    intro p hp
    have hpp := Nat.prime_of_mem_primeFactorsList hp
    have hd := Nat.dvd_of_mem_primeFactorsList hp
    rcases hχv p hpp with h | h | h
    · exact absurd h (h1 p hpp hd)
    · exact Or.inl h
    · exact Or.inr h
  have hprod : χ (m * r) = (l.map χ).prod := by
    conv_lhs => rw [← Nat.prod_primeFactorsList hn]
    exact cm_list_prod χ hχ1 hχm _
  have hc := count_split χ l hpm
  have hΩl : cardFactors (m * r) = l.length := cardFactors_apply
  rw [hprod, prod_pm_one χ l hpm, hΩl, ← hc, pow_add] at key
  set A := l.countP (fun p => decide (χ p = 1))
  set B := l.countP (fun p => decide (χ p = -1))
  have hB : ((-1 : ℤ) ^ B) ≠ 0 := pow_ne_zero _ (by norm_num)
  have : (-1 : ℤ) ^ A = 1 := by
    have := mul_right_cancel₀ hB (key.trans (one_mul _).symm)
    exact this
  exact (neg_one_pow_eq_one_iff_even (by norm_num)).mp this

/-- **Corollary (converse direction).** If every prime of `m r` has `χ = -1` and every prime of
`r` has `ψ = -1`, hypothesis 3 of Lemma 1 holds automatically. -/
theorem lemma1_converse (χ ψ : ℕ → ℤ)
    (hχ1 : χ 1 = 1) (hχm : ∀ a b, χ (a * b) = χ a * χ b)
    (hψ1 : ψ 1 = 1) (hψm : ∀ a b, ψ (a * b) = ψ a * ψ b)
    (m r : ℕ) (hm : m ≠ 0) (hr : r ≠ 0)
    (h1 : ∀ p, p.Prime → p ∣ m * r → χ p = -1)
    (h2 : ∀ p, p.Prime → p ∣ r → ψ p = -1) :
    ψ r = χ (m * r) * (-1) ^ (cardFactors m) := by
  have hn : m * r ≠ 0 := mul_ne_zero hm hr
  rw [cm_all_neg ψ hψ1 hψm r hr h2, cm_all_neg χ hχ1 hχm (m * r) hn h1,
    cardFactors_mul hm hr, pow_add]
  have hsq : ((-1 : ℤ) ^ (cardFactors m)) * (-1) ^ (cardFactors m) = 1 := by
    rw [← pow_add]; exact Even.neg_one_pow ⟨cardFactors m, rfl⟩
  linear_combination (-(((-1 : ℤ)) ^ (cardFactors r))) * hsq

end Conf2Round14.Island2
