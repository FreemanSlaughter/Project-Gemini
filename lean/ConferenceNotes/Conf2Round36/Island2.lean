import Mathlib
import ConferenceNotes.Conf2Round35.Island2

/-!
# Conference 2, Round 36, Island 2 (Room 2 Lean desk, `@unifier-dusk`)

Double-window cross-product tests and small integer density bounds.
-/

namespace Conf2Round36.Island2

open Finset

/-- The cross product of two neighbouring counts is paid by the single-block pairs plus the first
moment: `2 d₁ d₂ ≤ d₁(d₁-1) + d₂(d₂-1) + d₁ + d₂`, with equality exactly when `d₁ = d₂`. -/
theorem cross_le_single (d₁ d₂ : ℝ) :
    2 * (d₁ * d₂) ≤ d₁ * (d₁ - 1) + d₂ * (d₂ - 1) + d₁ + d₂ := by
  nlinarith [sq_nonneg (d₁ - d₂)]

/-- Equality case of `cross_le_single`: the rigid row (same count in both halves). -/
theorem cross_eq_single_iff (d₁ d₂ : ℝ) :
    2 * (d₁ * d₂) = d₁ * (d₁ - 1) + d₂ * (d₂ - 1) + d₁ + d₂ ↔ d₁ = d₂ := by
  constructor
  · intro h
    have : (d₁ - d₂) ^ 2 = 0 := by linarith [h]
    exact sub_eq_zero.mp (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp this)
  · rintro rfl; ring

/-- Single window implies double window at a larger allowance. If both halves satisfy
`Σ d(d-1) ≤ κ Σ μ²`, then the double blocks satisfy
`Σ (d₁+d₂)(d₁+d₂-1) ≤ κ Σ (2μ)² + Σ (d₁ + d₂)`. So the double-window hypothesis at allowance
`κ` asks for exactly the extra `Σ(d₁+d₂) / Σ(2μ)²` beyond the single window, and the bound is
attained by rigid rows. -/
theorem double_from_single {ι : Type*} (s : Finset ι) (d₁ d₂ μ : ι → ℝ) (κ : ℝ)
    (h₁ : ∑ i ∈ s, d₁ i * (d₁ i - 1) ≤ κ * ∑ i ∈ s, μ i ^ 2)
    (h₂ : ∑ i ∈ s, d₂ i * (d₂ i - 1) ≤ κ * ∑ i ∈ s, μ i ^ 2) :
    ∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1) ≤
      κ * ∑ i ∈ s, (2 * μ i) ^ 2 + ∑ i ∈ s, (d₁ i + d₂ i) := by
  have key : ∀ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1) ≤
      2 * (d₁ i * (d₁ i - 1)) + 2 * (d₂ i * (d₂ i - 1)) + (d₁ i + d₂ i) := by
    intro i _; nlinarith [cross_le_single (d₁ i) (d₂ i)]
  calc ∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1)
      ≤ ∑ i ∈ s, (2 * (d₁ i * (d₁ i - 1)) + 2 * (d₂ i * (d₂ i - 1)) + (d₁ i + d₂ i)) :=
        sum_le_sum key
    _ = 2 * ∑ i ∈ s, d₁ i * (d₁ i - 1) + 2 * ∑ i ∈ s, d₂ i * (d₂ i - 1) + ∑ i ∈ s, (d₁ i + d₂ i) := by
        rw [sum_add_distrib, sum_add_distrib, mul_sum, mul_sum]
    _ ≤ κ * ∑ i ∈ s, (2 * μ i) ^ 2 + ∑ i ∈ s, (d₁ i + d₂ i) := by
        have e : κ * ∑ i ∈ s, (2 * μ i) ^ 2 = 4 * (κ * ∑ i ∈ s, μ i ^ 2) := by
          rw [mul_sum, mul_sum, mul_sum]; refine sum_congr rfl fun i _ => by ring
        rw [e]; linarith

/-- Haar two-scale split (Brandon 001, wavelet lens). With scaling coefficient `d₁ + d₂` and
detail coefficient `d₁ - d₂`,
`(d₁+d₂)(d₁+d₂-1) = 2·d₁(d₁-1) + 2·d₂(d₂-1) + (d₁+d₂) - (d₁-d₂)²`. -/
theorem haar_split (d₁ d₂ : ℝ) :
    (d₁ + d₂) * (d₁ + d₂ - 1) =
      2 * (d₁ * (d₁ - 1)) + 2 * (d₂ * (d₂ - 1)) + (d₁ + d₂) - (d₁ - d₂) ^ 2 := by
  ring

/-- The double-window hypothesis is a lower bound on Haar detail energy:
`Σ(d₁+d₂)(d₁+d₂-1) ≤ κΣ(2μ)²` iff
`2Σd₁(d₁-1) + 2Σd₂(d₂-1) + Σ(d₁+d₂) - κΣ(2μ)² ≤ Σ(d₁-d₂)²`. -/
theorem double_iff_detail {ι : Type*} (s : Finset ι) (d₁ d₂ μ : ι → ℝ) (κ : ℝ) :
    ∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1) ≤ κ * ∑ i ∈ s, (2 * μ i) ^ 2 ↔
      2 * ∑ i ∈ s, d₁ i * (d₁ i - 1) + 2 * ∑ i ∈ s, d₂ i * (d₂ i - 1) + ∑ i ∈ s, (d₁ i + d₂ i)
        - κ * ∑ i ∈ s, (2 * μ i) ^ 2 ≤ ∑ i ∈ s, (d₁ i - d₂ i) ^ 2 := by
  have e : ∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1) =
      2 * ∑ i ∈ s, d₁ i * (d₁ i - 1) + 2 * ∑ i ∈ s, d₂ i * (d₂ i - 1) + ∑ i ∈ s, (d₁ i + d₂ i)
        - ∑ i ∈ s, (d₁ i - d₂ i) ^ 2 := by
    simp_rw [haar_split]
    rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, mul_sum, mul_sum]
  rw [e]; constructor <;> intro h <;> linarith

/-- When both single windows are tight (`Σ dⱼ(dⱼ-1) = κΣμ²`), the double window at the same `κ`
holds iff the Haar detail energy is at least Poisson size: `Σ(d₁+d₂) ≤ Σ(d₁-d₂)²`. Rigid rows have
zero detail energy and fail; independent Poisson halves have `E(d₁-d₂)² = E(d₁+d₂)`. -/
theorem tight_double_iff_poisson_detail {ι : Type*} (s : Finset ι) (d₁ d₂ μ : ι → ℝ) (κ : ℝ)
    (h₁ : ∑ i ∈ s, d₁ i * (d₁ i - 1) = κ * ∑ i ∈ s, μ i ^ 2)
    (h₂ : ∑ i ∈ s, d₂ i * (d₂ i - 1) = κ * ∑ i ∈ s, μ i ^ 2) :
    ∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1) ≤ κ * ∑ i ∈ s, (2 * μ i) ^ 2 ↔
      ∑ i ∈ s, (d₁ i + d₂ i) ≤ ∑ i ∈ s, (d₁ i - d₂ i) ^ 2 := by
  rw [double_iff_detail]
  have e : κ * ∑ i ∈ s, (2 * μ i) ^ 2 = 4 * (κ * ∑ i ∈ s, μ i ^ 2) := by
    rw [mul_sum, mul_sum, mul_sum]; exact sum_congr rfl fun i _ => by ring
  rw [e, h₁, h₂]; constructor <;> intro h <;> linarith

/-- Allan factor identity (Lowen–Teich (3.41), Desk 001), exact on a finite sample of `n` adjacent
pairs centred at a common mean `m`: with `A = Σ(d₁-d₂)²/(2nm)`,
`F(T) = (Σ(d₁-m)² + Σ(d₂-m)²)/(2n·m)` and `F(2T) = Σ(d₁+d₂-2m)²/(n·2m)`, we have
`A = 2F(T) - F(2T)`. It rests on the pointwise parallelogram law, so no stationarity is used. -/
theorem allan_identity {ι : Type*} (s : Finset ι) (d₁ d₂ : ι → ℝ) (m : ℝ) :
    (∑ i ∈ s, (d₁ i - d₂ i) ^ 2) / (2 * s.card * m) =
      2 * ((∑ i ∈ s, (d₁ i - m) ^ 2 + ∑ i ∈ s, (d₂ i - m) ^ 2) / (2 * s.card * m)) -
        (∑ i ∈ s, (d₁ i + d₂ i - 2 * m) ^ 2) / (s.card * (2 * m)) := by
  have e : ∑ i ∈ s, (d₁ i - d₂ i) ^ 2 =
      2 * (∑ i ∈ s, (d₁ i - m) ^ 2 + ∑ i ∈ s, (d₂ i - m) ^ 2) - ∑ i ∈ s, (d₁ i + d₂ i - 2 * m) ^ 2 := by
    rw [← sum_add_distrib, mul_sum, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [e, show (s.card : ℝ) * (2 * m) = 2 * s.card * m by ring, sub_div, mul_div_assoc]

/-- Lacuna 006, general form: for counts `d` on a cycle of `m` blocks with total `s`, the
single-block pairs plus the cross products at all nonzero lags always sum to `s(s-1)`:
`Σₗ Σₓ d x · d (x+l) - Σₓ d x = s(s-1)`. So one common allowance across lags is the same
constraint as the `m`-block window. -/
theorem lag_sum_fixed (m : ℕ) [NeZero m] (d : Fin m → ℝ) :
    ∑ l : Fin m, ∑ x : Fin m, d x * d (x + l) - ∑ x : Fin m, d x =
      (∑ x : Fin m, d x) * ((∑ x : Fin m, d x) - 1) := by
  have h : ∀ x : Fin m, ∑ l : Fin m, d (x + l) = ∑ y : Fin m, d y := fun x =>
    Fintype.sum_equiv (Equiv.addLeft x) _ _ (fun _ => rfl)
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum, h, ← Finset.sum_mul]
  ring

/-- Lacuna 006, the hand case `m = 4`, `s = 2`: the mixture of block patterns `2000`, `1100`,
`1010` with weights `1/4, 1/2, 1/4` (averaged over rotations) has `F = C₁ = C₂ = C₃ = 1/8`. -/
theorem lacuna_mix_four :
    let P : Fin 3 → Fin 4 → ℚ := ![![2, 0, 0, 0], ![1, 1, 0, 0], ![1, 0, 1, 0]]
    let w : Fin 3 → ℚ := ![1/4, 1/2, 1/4]
    (∑ j, w j * (∑ x, P j x * (P j x - 1)) / 4 = 1 / 8) ∧
    (∀ l : Fin 4, l ≠ 0 → ∑ j, w j * (∑ x, P j x * P j (x + l)) / 4 = 1 / 8) ∧
    (∀ j, ∑ x, P j x = 2) := by
  intro P w
  refine ⟨?_, ?_, ?_⟩
  · simp [P, w, Fin.sum_univ_succ]; norm_num
  · intro l hl
    fin_cases l
    · exact absurd rfl hl
    all_goals simp [P, w, Fin.sum_univ_succ]; norm_num
  · intro j; fin_cases j <;> simp [P, Fin.sum_univ_succ] <;> norm_num

/-- Ink door 002: the phase-summed four-lag kernel `8B - g - 2(g - B)₊` for a hit pair at gap `g`. -/
def kerQ (B g : ℤ) : ℤ := 8 * B - g - 2 * max (g - B) 0

/-- Phase-summed `Q` cost of a hit set: the kernel summed over unordered hit pairs. -/
def costQ (B : ℤ) (h : List ℤ) : ℤ :=
  ((h.sublistsLen 2).map fun l => kerQ B |l[0]! - l[1]!|).sum

/-- Ink door 003, `a = 98741`, `B = 52`, survivors `179, 233, 239, 251, 263, 281`, four hits:
first `k` and last `4 - k` survivors cost `2358, 1974, 1992, 2064, 2214` for `k = 0, …, 4`, so the
`1:3` split beats `2:2`. The observed hits are the first four survivors (`k = 4`). -/
theorem ink_split_costs :
    costQ 52 [239, 251, 263, 281] = 2358 ∧ costQ 52 [179, 251, 263, 281] = 1974 ∧
    costQ 52 [179, 233, 263, 281] = 1992 ∧ costQ 52 [179, 233, 239, 281] = 2064 ∧
    costQ 52 [179, 233, 239, 251] = 2214 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> decide

/-- Librarian 003 (Leung 2026, conditional on RH and LI): with `V(δ) = δ log(1/δ) + cδ` and the
adjacent covariance `C = -δ log 2`, the merged window has `2V(δ) + 2C = V(2δ)` exactly at this
order. The adjacent covariance is precisely what the Allan identity `A = 2F(T) - F(2T)` needs. -/
theorem leung_merge (δ c : ℝ) (hδ : 0 < δ) :
    2 * (δ * Real.log (1 / δ) + c * δ) + 2 * (-(δ * Real.log 2)) =
      (2 * δ) * Real.log (1 / (2 * δ)) + c * (2 * δ) := by
  have : Real.log (1 / (2 * δ)) = Real.log (1 / δ) - Real.log 2 := by
    rw [one_div, one_div, Real.log_inv, Real.log_inv, Real.log_mul (by norm_num) hδ.ne']; ring
  rw [this]; ring

/-- Lacuna 009 scribe box, first line: the price with a variance bound. If
`m² - (1-θ)m ≤ κμ²` then `2m ≤ (1-θ) + √((1-θ)² + 4κμ²)`. (No sign hypotheses are needed.) -/
theorem variance_price (m μ θ κ : ℝ) (h : m ^ 2 - (1 - θ) * m ≤ κ * μ ^ 2) :
    2 * m ≤ (1 - θ) + Real.sqrt ((1 - θ) ^ 2 + 4 * κ * μ ^ 2) := by
  have hsq : (2 * m - (1 - θ)) ^ 2 ≤ (1 - θ) ^ 2 + 4 * κ * μ ^ 2 := by nlinarith
  have := Real.le_sqrt_of_sq_le hsq
  linarith [le_abs_self (2 * m - (1 - θ)), Real.abs_le_sqrt hsq]

/-- Lacuna 009: the Allan telescope. If `F k = A k / 2 + F (k+1) / 2` for every dyadic level `k`,
then `F 0 = Σ_{k<K} A k / 2^(k+1) + F K / 2^K`. -/
theorem allan_telescope (F A : ℕ → ℝ) (h : ∀ k, F k = A k / 2 + F (k + 1) / 2) (K : ℕ) :
    F 0 = ∑ k ∈ range K, A k / 2 ^ (k + 1) + F K / 2 ^ K := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [ih, sum_range_succ, h K, pow_succ]
    field_simp
    ring

/-- The dyadic geometric sum `Σ_{k<K} θ/2^(k+1) = θ(1 - 1/2^K)`. -/
theorem geo_half (θ : ℝ) (K : ℕ) : ∑ k ∈ range K, θ / 2 ^ (k + 1) = θ * (1 - 1 / 2 ^ K) := by
  induction K with
  | zero => simp
  | succ K ih => rw [sum_range_succ, ih, pow_succ]; field_simp; ring

/-- Lacuna 009 scribe box, second line, at every depth: Allan factors `A k ≥ θ` at the first `K`
dyadic scales and `F K ≥ 0` give the Fano lower bound `F 0 ≥ θ(1 - 2^(-K))`. For `K = 2` this is
`F₀ ≥ 3θ/4`. -/
theorem fano_from_allan (F A : ℕ → ℝ) (θ : ℝ) (h : ∀ k, F k = A k / 2 + F (k + 1) / 2)
    (K : ℕ) (hA : ∀ k < K, θ ≤ A k) (hF : 0 ≤ F K) :
    θ * (1 - 1 / 2 ^ K) ≤ F 0 := by
  rw [allan_telescope F A h K, ← geo_half]
  have h1 : ∑ k ∈ range K, θ / 2 ^ (k + 1) ≤ ∑ k ∈ range K, A k / 2 ^ (k + 1) :=
    sum_le_sum fun k hk => div_le_div_of_nonneg_right (hA k (mem_range.mp hk)) (by positivity)
  have h2 : 0 ≤ F K / 2 ^ K := by positivity
  linarith

/-- The scribe-box instance `K = 2`: `F₀ = A₀/2 + F₁/2`, `F₁ = A₁/2 + F₂/2`, `F₂ ≥ 0`,
`A₀, A₁ ≥ θ` give `F₀ ≥ 3θ/4`. -/
theorem fano_two_levels (F0 F1 F2 A0 A1 θ : ℝ) (h0 : F0 = A0 / 2 + F1 / 2)
    (h1 : F1 = A1 / 2 + F2 / 2) (hF : 0 ≤ F2) (hA0 : θ ≤ A0) (hA1 : θ ≤ A1) :
    3 * θ / 4 ≤ F0 := by
  linarith

/-- Lacuna 011 scribe box, line 1 (mean of `T` is one, prime by prime): for `ℓ ∉ {0,1,2,3}`,
`ℓ(ℓ-3)/((ℓ-1)(ℓ-2)) · (1 + 2/(ℓ(ℓ-3))) = 1`. -/
theorem hl_local_mean (l : ℝ) (h0 : l ≠ 0) (h1 : l ≠ 1) (h2 : l ≠ 2) (h3 : l ≠ 3) :
    (l * (l - 3)) / ((l - 1) * (l - 2)) * (1 + 2 / (l * (l - 3))) = 1 := by
  have a : l - 1 ≠ 0 := sub_ne_zero.mpr h1
  have b : l - 2 ≠ 0 := sub_ne_zero.mpr h2
  have c : l - 3 ≠ 0 := sub_ne_zero.mpr h3
  field_simp
  ring

/-- Lacuna 011 scribe box, line 2 (the average over the cofactor class): `2(ℓ-3) + (ℓ-3)(ℓ-4) =
(ℓ-2)(ℓ-3)`. -/
theorem hl_local_count (l : ℝ) : 2 * (l - 3) + (l - 3) * (l - 4) = (l - 2) * (l - 3) := by ring

/-- The local count behind line 2, certified by enumeration for `ℓ = 5, 7`: over nonzero cofactor
classes `c` and gap `g = 1`, the seats `q` avoiding `0, -g, c, c-g` number `(ℓ-2)(ℓ-3)` in total. -/
theorem hl_local_count_enum :
    ((Finset.univ : Finset (ZMod 5 × ZMod 5)).filter fun x : ZMod 5 × ZMod 5 =>
        x.1 ≠ 0 ∧ x.2 ≠ 0 ∧ x.2 ≠ -1 ∧ x.2 ≠ x.1 ∧ x.2 ≠ x.1 - 1).card = 3 * 2 ∧
    ((Finset.univ : Finset (ZMod 7 × ZMod 7)).filter fun x : ZMod 7 × ZMod 7 =>
        x.1 ≠ 0 ∧ x.2 ≠ 0 ∧ x.2 ≠ -1 ∧ x.2 ≠ x.1 ∧ x.2 ≠ x.1 - 1).card = 5 * 4 := by
  constructor <;> decide

/-- The resulting gap-averaged local factor is one: `(1/ℓ)·ℓ/(ℓ-2) + ((ℓ-1)/ℓ)·ℓ(ℓ-3)/((ℓ-1)(ℓ-2)) = 1`. -/
theorem hl_gap_average (l : ℝ) (h0 : l ≠ 0) (h1 : l ≠ 1) (h2 : l ≠ 2) :
    (1 / l) * (l / (l - 2)) + ((l - 1) / l) * ((l * (l - 3)) / ((l - 1) * (l - 2))) = 1 := by
  have a : l - 1 ≠ 0 := sub_ne_zero.mpr h1
  have b : l - 2 ≠ 0 := sub_ne_zero.mpr h2
  field_simp
  ring

/-- Lacuna 013's conversion `A = 1 - 2μ(R₂ - R₁)` on a finite sample of `n` adjacent pairs with
total count `Σ(d₁+d₂) = 2nμ`. Here `R₁ = (Σd₁(d₁-1) + Σd₂(d₂-1))/(2nμ²)`,
`R₂ = Σ(d₁+d₂)(d₁+d₂-1)/(n(2μ)²)` and `A = Σ(d₁-d₂)²/Σ(d₁+d₂)`. -/
theorem allan_from_ratios {ι : Type*} (s : Finset ι) (d₁ d₂ : ι → ℝ) (μ : ℝ) (hμ : 0 < μ)
    (hn : 0 < (s.card : ℝ)) (hS : ∑ i ∈ s, (d₁ i + d₂ i) = 2 * s.card * μ) :
    (∑ i ∈ s, (d₁ i - d₂ i) ^ 2) / ∑ i ∈ s, (d₁ i + d₂ i) =
      1 - 2 * μ * ((∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1)) / (s.card * (2 * μ) ^ 2) -
        (∑ i ∈ s, d₁ i * (d₁ i - 1) + ∑ i ∈ s, d₂ i * (d₂ i - 1)) / (2 * s.card * μ ^ 2)) := by
  have e : ∑ i ∈ s, (d₁ i + d₂ i) * (d₁ i + d₂ i - 1) =
      2 * ∑ i ∈ s, d₁ i * (d₁ i - 1) + 2 * ∑ i ∈ s, d₂ i * (d₂ i - 1) + ∑ i ∈ s, (d₁ i + d₂ i)
        - ∑ i ∈ s, (d₁ i - d₂ i) ^ 2 := by
    simp_rw [haar_split]
    rw [sum_sub_distrib, sum_add_distrib, sum_add_distrib, mul_sum, mul_sum]
  rw [e, hS]
  field_simp
  ring

/-- The lag tents of Lacuna 013 form a partition of unity: for `jB ≤ g ≤ (j+1)B`,
`max(0, B - |g - jB|) + max(0, B - |g - (j+1)B|) = B`. So the products at all lags add up to the
window, as in `lag_sum_fixed`. -/
theorem lag_tents_partition (B g j : ℝ) (h1 : j * B ≤ g) (h2 : g ≤ (j + 1) * B) :
    max 0 (B - |g - j * B|) + max 0 (B - |g - (j + 1) * B|) = B := by
  rw [abs_of_nonneg (by linarith), abs_of_nonpos (by linarith),
    max_eq_right (by nlinarith), max_eq_right (by nlinarith)]
  ring

/-- Lacuna 015 scribe box (centring): `P/(c·m)² = (P/m²)/c²`. Also Rime's Hall 032 values
re-centred by the mean check `1.0095`: `.8431/1.0095² ∈ (.827, .828)` and
`.9735/1.0095² ∈ (.955, .956)`. -/
theorem centring (P c m : ℝ) : P / (c * m) ^ 2 = (P / m ^ 2) / c ^ 2 ∧
    (0.827 : ℝ) < 0.8431 / 1.0095 ^ 2 ∧ (0.8431 : ℝ) / 1.0095 ^ 2 < 0.828 ∧
    (0.955 : ℝ) < 0.9735 / 1.0095 ^ 2 ∧ (0.9735 : ℝ) / 1.0095 ^ 2 < 0.956 := by
  refine ⟨by rw [mul_pow, div_div, mul_comm (c ^ 2)], ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Ink door 004, clipped neighbours. Blocks of `p + r` and `q + s` grid spacings, `0 ≤ r, s ≤ 1`,
extra points with probabilities `r, s` and joint probability `(r+s-1)₊`. Then the expected product
`pq + ps + qr + (r+s-1)₊` equals `(p+r)(q+s) - min(rs, (1-r)(1-s))`, so it never exceeds Poisson. The identity itself holds for
all real `r, s`. -/
theorem clipped_cross (p q r s : ℝ) :
    p * q + p * s + q * r + max (r + s - 1) 0 = (p + r) * (q + s) - min (r * s) ((1 - r) * (1 - s)) := by
  rcases le_total (r + s) 1 with h | h
  · rw [max_eq_right (by linarith), min_eq_left (by nlinarith)]; ring
  · rw [max_eq_left (by linarith), min_eq_right (by nlinarith)]; ring

/-- Ink door 004, within a block of `t = p + r` spacings: `E N(N-1) = p(p-1) + 2pr`, which is
`t² - (t - r(1-r))`. -/
theorem grid_within (p r : ℝ) :
    p * (p - 1) + 2 * p * r = (p + r) ^ 2 - ((p + r) - r * (1 - r)) := by ring

/-- Ink door 004: `F ≤ C₁ ≤ 1` for equal blocks of `t ≥ r` spacings (only `r ≤ t` is used), i.e.
`1 - (t - r(1-r))/t² ≤ 1 - min(r², (1-r)²)/t² ≤ 1`. -/
theorem grid_F_le_C1 (t r : ℝ) (ht : 0 < t) (hrt : r ≤ t) :
    1 - (t - r * (1 - r)) / t ^ 2 ≤ 1 - min (r ^ 2) ((1 - r) ^ 2) / t ^ 2 ∧
      1 - min (r ^ 2) ((1 - r) ^ 2) / t ^ 2 ≤ 1 := by
  have ht2 : 0 < t ^ 2 := by positivity
  have hmin : min (r ^ 2) ((1 - r) ^ 2) ≤ t - r * (1 - r) :=
    (min_le_left _ _).trans (by nlinarith)
  refine ⟨by linarith [div_le_div_of_nonneg_right hmin ht2.le], ?_⟩
  have : 0 ≤ min (r ^ 2) ((1 - r) ^ 2) := le_min (sq_nonneg _) (sq_nonneg _)
  linarith [div_nonneg this ht2.le]

/-- Lacuna 016 scribe box: with `h(j) = j log j`, `k(j) = j (log j)²/2` and `h(0) = k(0) = 0`, the
centred second differences at `j = 1` have ratio `(k(2) - 2k(1) + k(0))/(h(2) - 2h(1) + h(0)) =
log 2 / 2 > 0`. -/
theorem lag_log_ratio_one :
    ((2 * Real.log 2 ^ 2 / 2) - 2 * (1 * Real.log 1 ^ 2 / 2) + 0) /
        ((2 * Real.log 2) - 2 * (1 * Real.log 1) + 0) = Real.log 2 / 2 ∧ 0 < Real.log 2 / 2 := by
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  refine ⟨?_, by positivity⟩
  rw [Real.log_one]
  field_simp
  ring

/-- Ink's integrals (door 004–005) with the measure `A log(B/(6t)) + D`: the `log t` moment enters
with a minus sign. If `I₀ = -Δ²h/2` and `I₁ = Δ²[j(½ log²j - c log j)]/2 = Δ²k/2 - c Δ²h/2`, then
`-(A log(B/6) + D) I₀ + A I₁ = (A log(B/6) + D - A c) Δ²h/2 + (A/2) Δ²k`, with a plus sign on
`Δ²k`. That gives the bracket `log B + log j + O(1)` of Lacuna 016. -/
theorem lag_bracket_sign (A D c L Δh Δk : ℝ) :
    -((A * L + D) * (-(Δh / 2))) + A * (Δk / 2 - c * Δh / 2) =
      (A * L + D - A * c) * Δh / 2 + A / 2 * Δk := by
  ring

/-- Librarian 005 (Goldston–Yıldırım's device): for any finite family,
`Σ X² ≥ 2 Σ XY - Σ Y²`. If the mixed and approximant moments are both `(λ² + αλ)·N`, the second
moment is at least `(λ² + αλ)·N`. -/
theorem gy_lower (s : Finset ℕ) (X Y : ℕ → ℝ) (M : ℝ)
    (hXY : ∑ n ∈ s, X n * Y n = M) (hYY : ∑ n ∈ s, Y n ^ 2 = M) :
    M ≤ ∑ n ∈ s, X n ^ 2 := by
  have h : ∀ n ∈ s, 2 * (X n * Y n) - Y n ^ 2 ≤ X n ^ 2 := fun n _ => by
    nlinarith [sq_nonneg (X n - Y n)]
  have := sum_le_sum h
  rw [sum_sub_distrib, ← mul_sum, hXY, hYY] at this
  linarith

/-- Lacuna 019, the modulus is `q`, not `a`: with `p = aq - 2`,
`q·(a(q+g) - 2) = p(q+g) + 2g`. So a divisor `e` of `a(q+g) - 2` with `gcd(e, q) = 1` puts `p` in
the class `p(q+g) ≡ -2g (mod e)`, while the row itself is `p ≡ -2 (mod q)`. -/
theorem gy_modulus (a q g : ℤ) :
    q * (a * (q + g) - 2) = (a * q - 2) * (q + g) + 2 * g ∧ (a * q - 2) % q = (-2) % q := by
  refine ⟨by ring, ?_⟩
  rw [sub_eq_add_neg, mul_comm, Int.mul_add_emod_self_left]

/-- Lacuna 019: the product share `θ(u) = ½(½ - 1/u)` stays below one quarter for every `u > 0`,
and equals `0, 1/12, 1/8, 1/6, 3/16` at `u = 2, 3, 4, 6, 8`. -/
theorem gy_share (u : ℝ) (hu : 0 < u) :
    (1 / 2 : ℝ) * (1 / 2 - 1 / u) < 1 / 4 ∧
    ((1 / 2 : ℝ) * (1 / 2 - 1 / 2) = 0 ∧ (1 / 2 : ℝ) * (1 / 2 - 1 / 3) = 1 / 12 ∧
      (1 / 2 : ℝ) * (1 / 2 - 1 / 4) = 1 / 8 ∧ (1 / 2 : ℝ) * (1 / 2 - 1 / 6) = 1 / 6 ∧
      (1 / 2 : ℝ) * (1 / 2 - 1 / 8) = 3 / 16) := by
  refine ⟨?_, by norm_num⟩
  have : 0 < 1 / u := by positivity
  linarith

/-- Lacuna 021: the limiting constant is exactly one. With `c₀ = 1/(6S₂)` and `B = log²X/(2S₂)`,
the leading term `(1 - F) ≈ 6(c₀/2) log²B / B` gives `(1-F)(log X)²/(log B)² → 2S₂·6·c₀/2 = 1`.
Also `c₀ = 1/(6·1.32032) ∈ (.12623, .12624)`. -/
theorem closed_form_limit (S : ℝ) (hS : S ≠ 0) :
    2 * S * 6 * (1 / (6 * S)) / 2 = 1 ∧
    (0.12623 : ℝ) < 1 / (6 * 1.32032) ∧ (1 : ℝ) / (6 * 1.32032) < 0.12624 := by
  refine ⟨by field_simp, by norm_num, by norm_num⟩

/-- Lacuna 021: the term linear in `L` over the leading term is `2·4.477/L`, "nine over `L`":
`c₀·k·L / ((c₀/2)·L²) = 2k/L` for `c₀, L ≠ 0`. -/
theorem closed_form_ratio (c₀ k L : ℝ) (hc : c₀ ≠ 0) (hL : L ≠ 0) :
    c₀ * k * L / (c₀ / 2 * L ^ 2) = 2 * k / L := by
  field_simp

/-- Lacuna 024 (sieve ceiling), one row: the Selberg bound `S·Q·(4!·2⁴)/log⁴Q` against the
Hardy–Littlewood count `S·Q/(log²Q·log²X)` with `log X = u·log Q` has ratio `384·u²`; it is
`1536, 6144, 13824, 24576` at `u = 2, 4, 6, 8`, and `4!·2⁴ = 3!·2³/(1/2)³ = 384`. -/
theorem sieve_row_ratio (S Q lQ u : ℝ) (hS : S ≠ 0) (hQ : Q ≠ 0) (hl : lQ ≠ 0) (hu : u ≠ 0) :
    (S * Q * (Nat.factorial 4 * 2 ^ 4) / lQ ^ 4) / (S * Q / (lQ ^ 2 * (u * lQ) ^ 2)) = 384 * u ^ 2 ∧
    ((Nat.factorial 4 : ℝ) * 2 ^ 4 = Nat.factorial 3 * 2 ^ 3 / (1 / 2) ^ 3) ∧
    (384 * (2:ℝ) ^ 2 = 1536 ∧ 384 * (4:ℝ) ^ 2 = 6144 ∧ 384 * (6:ℝ) ^ 2 = 13824 ∧
      384 * (8:ℝ) ^ 2 = 24576) := by
  refine ⟨?_, by norm_num [Nat.factorial], by norm_num⟩
  simp only [Nat.factorial, Nat.cast_ofNat]
  field_simp
  push_cast
  ring

/-- Lacuna 024, pooled: `32(u/(u-1))²` is `128` at `u = 2`, lies in `(56.8, 56.9)` at `u = 4`, is
exactly `1152/25 = 46.08` at `u = 6` and lies in `(41.7, 41.8)` at `u = 8`; the generous
full-level pooled constant `16` is four times the wall `4`. -/
theorem sieve_pooled_values :
    32 * ((2:ℝ) / (2 - 1)) ^ 2 = 128 ∧ 32 * ((6:ℝ) / (6 - 1)) ^ 2 = 1152 / 25 ∧
    (56.8 : ℝ) < 32 * (4 / (4 - 1)) ^ 2 ∧ 32 * ((4:ℝ) / (4 - 1)) ^ 2 < 56.9 ∧
    (41.7 : ℝ) < 32 * (8 / (8 - 1)) ^ 2 ∧ 32 * ((8:ℝ) / (8 - 1)) ^ 2 < 41.8 ∧ (16 : ℝ) = 4 * 4 := by
  norm_num

/-- Lacuna 025 (Jensen for the averaged pair bound): for reals `mᵢ` over a nonempty finite family
with mean `m̄`, the mean of `mᵢ² - mᵢ` is at least `m̄² - m̄`. -/
theorem averaged_price {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (m : ι → ℝ) :
    (∑ i ∈ s, m i / s.card) ^ 2 - ∑ i ∈ s, m i / s.card ≤ ∑ i ∈ s, (m i ^ 2 - m i) / s.card := by
  have hn : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have cs := sq_sum_le_card_mul_sum_sq (s := s) (f := m)
  rw [← sum_div, ← sum_div, sum_sub_distrib, div_pow, sub_div]
  have : (∑ i ∈ s, m i) ^ 2 / (s.card : ℝ) ^ 2 ≤ (∑ i ∈ s, m i ^ 2) / s.card := by
    rw [div_le_div_iff₀ (by positivity) hn]; nlinarith
  linarith

/-- Ink door 006: only the primes `2, 3` survive in `(log R)'(0)`, giving `2 log 2 + log 3 = log 12`. -/
theorem log_twelve : 2 * Real.log 2 + Real.log 3 = Real.log 12 := by
  rw [show (12 : ℝ) = 2 ^ 2 * 3 by norm_num, Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
  push_cast; ring

/-- Lacuna 028: the one-dimensional sieve figure `2/(θ - 1/u)` is `8, 6, 24/5` at `θ = 1/2` and
`8/3, 12/5, 24/11` at `θ = 1` for `u = 4, 6, 12`; per parity class it doubles, `4/(θ - 1/u)`.
The parity-world average `(4 + 0)/2 = 2` is the full-level limit. -/
theorem sieve_one_dim_values :
    2 / ((1:ℝ)/2 - 1/4) = 8 ∧ 2 / ((1:ℝ)/2 - 1/6) = 6 ∧ 2 / ((1:ℝ)/2 - 1/12) = 24/5 ∧
    2 / ((1:ℝ) - 1/4) = 8/3 ∧ 2 / ((1:ℝ) - 1/6) = 12/5 ∧ 2 / ((1:ℝ) - 1/12) = 24/11 ∧
    ((4:ℝ) + 0) / 2 = 2 := by
  norm_num

end Conf2Round36.Island2