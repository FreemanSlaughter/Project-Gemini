import Mathlib
import ConferenceNotes.Conf2Round35.Island2

/-!
# Conference 2, Round 37, Island 2 (Room 2 Lean desk, `@unifier-dusk`)

Lane B. One conditional twin-floor theorem whose hypotheses are named fields (a parity-class pair
bound, a sieve inequality, and a distribution-level statement), and the blind-spot duality of the
block window against periodic adversaries.

Provenance: every arithmetic input (the level statement, the sieve constant, the pair allowance)
is a hypothesis. A green stamp certifies the implication only.
-/

namespace Conf2Round37.Island2

open Finset

/-! ### The integer tangent behind every pair price -/

/-- The integer tangent: for natural `N` and `r ≥ 1`, `N ≤ N(N-1)/(2r) + (r+1)/2`. The gap times
`2r` is `(N - r)(N - r - 1) ≥ 0`, which holds at every integer and vanishes at `N = r, r + 1`. -/
theorem integer_tangent (N r : ℕ) (hr : 1 ≤ r) :
    (N : ℝ) ≤ (N : ℝ) * (N - 1) / (2 * r) + (r + 1) / 2 := by
  have hz : (0 : ℤ) ≤ ((N : ℤ) - r) * ((N : ℤ) - r - 1) := by
    by_cases h : N ≤ r
    · apply mul_nonneg_of_nonpos_of_nonpos <;> omega
    · apply mul_nonneg <;> omega
  have h : (0 : ℝ) ≤ ((N : ℝ) - r) * ((N : ℝ) - r - 1) := by exact_mod_cast hz
  have hr' : (0 : ℝ) < 2 * r := by positivity
  have key : (N : ℝ) * (N - 1) / (2 * r) + (r + 1) / 2 - N
      = ((N : ℝ) - r) * ((N : ℝ) - r - 1) / (2 * r) := by
    field_simp
    ring
  linarith [div_nonneg h hr'.le]

/-- The parity-class pair bound turns into a first-moment ceiling: if the rows of `P` satisfy
`∑ N(N-1) ≤ κ μ² |P|`, then for every `r ≥ 1`, `∑ N ≤ (κμ/(2r) + (r+1)/(2μ)) · |P| μ`. In band units
`u = 2μ` the bracket is the tangent price `κu/(4r) + (r+1)/u` of Rounds 34 and 35. -/
theorem pair_to_first_moment {ι : Type*} (P : Finset ι) (N : ι → ℕ) (κ μ : ℝ) (hμ : 0 < μ)
    (hpair : ∑ i ∈ P, ((N i : ℝ) * (N i - 1)) ≤ κ * μ ^ 2 * P.card) (r : ℕ) (hr : 1 ≤ r) :
    ∑ i ∈ P, (N i : ℝ) ≤ (κ * μ / (2 * r) + (r + 1) / (2 * μ)) * (P.card * μ) := by
  have hr' : (0 : ℝ) < 2 * r := by positivity
  have h1 : ∑ i ∈ P, (N i : ℝ)
      ≤ ∑ i ∈ P, ((N i : ℝ) * (N i - 1) / (2 * r) + (r + 1) / 2) :=
    sum_le_sum fun i _ => integer_tangent (N i) r hr
  have h2 : ∑ i ∈ P, ((N i : ℝ) * (N i - 1) / (2 * r) + (r + 1) / 2)
      = (∑ i ∈ P, ((N i : ℝ) * (N i - 1))) / (2 * r) + P.card * ((r + 1) / 2) := by
    rw [sum_add_distrib, ← sum_div, sum_const, nsmul_eq_mul]
  have h3 : (∑ i ∈ P, ((N i : ℝ) * (N i - 1))) / (2 * r) ≤ κ * μ ^ 2 * P.card / (2 * r) :=
    div_le_div_of_nonneg_right hpair hr'.le
  have h4 : (κ * μ / (2 * r) + (r + 1) / (2 * μ)) * (P.card * μ)
      = κ * μ ^ 2 * P.card / (2 * r) + P.card * ((r + 1) / 2) := by
    field_simp
  linarith

/-- The named inputs of the conditional twin floor.

* `P` are the rows of one parity class (rows whose cofactor has the parity that is not twin), with
  prime counts `N`, design mean `μ > 0` per row and pair allowance `κ`.
* `T` is the twin mass of the window.
* `BV θ` is the distribution-level statement at level `θ` (for example Bombieri–Vinogradov or
  Elliott–Halberstam to level `θ`); it is an opaque proposition.
* `sieve` says that at that level the sieve gives total mass at least `σ` design units over the
  twin and parity classes together.
* `pair` is the parity-class pair bound. -/
structure TwinFloorInput (ι : Type*) where
  /-- Rows of the parity class. -/
  P : Finset ι
  /-- Prime count in each row. -/
  N : ι → ℕ
  /-- Twin mass of the window. -/
  T : ℝ
  /-- Design mean per row. -/
  μ : ℝ
  /-- Pair allowance in the parity class. -/
  κ : ℝ
  /-- Sieve constant, in design units. -/
  σ : ℝ
  /-- Level of distribution. -/
  θ : ℝ
  /-- The distribution-level statement, as an opaque proposition in the level. -/
  BV : ℝ → Prop
  /-- Positive design mean. -/
  μ_pos : 0 < μ
  /-- Level field: the distribution-level statement holds at `θ`. -/
  level : BV θ
  /-- Sieve field: at that level, twin mass plus parity-class mass is at least `σ |P| μ`. -/
  sieve : BV θ → σ * (P.card * μ) ≤ T + ∑ i ∈ P, (N i : ℝ)
  /-- Parity-class pair bound at allowance `κ`. -/
  pair : ∑ i ∈ P, ((N i : ℝ) * (N i - 1)) ≤ κ * μ ^ 2 * P.card

/-- The unified conditional twin floor. Under the three named fields, for every integer `r ≥ 1`
the twin mass is at least `(σ - c_r) |P| μ` with the tangent price `c_r = κμ/(2r) + (r+1)/(2μ)`.
Conditional on `level`, `sieve` and `pair`; the stamp certifies the implication only. -/
theorem twin_floor {ι : Type*} (h : TwinFloorInput ι) (r : ℕ) (hr : 1 ≤ r) :
    (h.σ - (h.κ * h.μ / (2 * r) + (r + 1) / (2 * h.μ))) * (h.P.card * h.μ) ≤ h.T := by
  have hs := h.sieve h.level
  have hp := pair_to_first_moment h.P h.N h.κ h.μ h.μ_pos h.pair r hr
  nlinarith

/-- The floor of `twin_floor` per design unit: when `P` is nonempty, `σ - c_r ≤ T/(|P| μ)`. -/
theorem twin_floor_density {ι : Type*} (h : TwinFloorInput ι) (hP : h.P.Nonempty) (r : ℕ)
    (hr : 1 ≤ r) :
    h.σ - (h.κ * h.μ / (2 * r) + (r + 1) / (2 * h.μ)) ≤ h.T / (h.P.card * h.μ) := by
  have hc : (0 : ℝ) < h.P.card * h.μ := mul_pos (by exact_mod_cast hP.card_pos) h.μ_pos
  rw [le_div_iff₀ hc]
  exact twin_floor h r hr

/-- The price of `twin_floor` in the band units `u = 2μ` of Rounds 34 and 35:
`κμ/(2r) + (r+1)/(2μ) = κu/(4r) + (r+1)/u`. -/
theorem price_band_units (κ μ r : ℝ) :
    κ * μ / (2 * r) + (r + 1) / (2 * μ) = κ * (2 * μ) / (4 * r) + (r + 1) / (2 * μ) := by
  ring_nf

/-- Corollary: Round 35's Bombieri band floor (note 012) at `κ = 1.01`, `u = 4` (`μ = 2`), `r = 2`
and sieve constant `σ = 2`: the twin mass is at least `.745` design units, i.e. `2 - c(4)` with
`c(4) = 1.255`. -/
theorem twin_floor_band_four {ι : Type*} (h : TwinFloorInput ι) (hκ : h.κ = 1.01) (hμ : h.μ = 2)
    (hσ : h.σ = 2) : 0.745 * (h.P.card * h.μ) ≤ h.T := by
  have := twin_floor h 2 (by norm_num)
  rw [hκ, hμ, hσ] at this
  rw [hμ]
  norm_num at this ⊢
  linarith

/-- The same corollary through Round 35's own lemma `bombieri_band_floor`: with
`δ = T/(|P|μ)` and `c̄ = c_r`, the hypothesis `2 - δ ≤ c̄` of that lemma is exactly what
`twin_floor_density` supplies at `σ = 2`. -/
theorem twin_floor_recovers_bombieri {ι : Type*} (h : TwinFloorInput ι) (hP : h.P.Nonempty)
    (hσ : h.σ = 2) (r : ℕ) (hr : 1 ≤ r) :
    2 - (h.κ * h.μ / (2 * r) + (r + 1) / (2 * h.μ)) ≤ h.T / (h.P.card * h.μ) := by
  have := twin_floor_density h hP r hr
  rw [hσ] at this
  exact Conf2Round35.Island2.bombieri_band_floor _ _ (by linarith)

/-! ### Blind-spot duality of the block window -/

/-- The length-`L` block window of a sequence: `W_L x (n) = ∑_{j<L} x(n + j)`. -/
def window (x : ℕ → ℝ) (L n : ℕ) : ℝ := ∑ j ∈ range L, x (n + j)

/-- One step of the window: `W(n+1) = W(n) + x(n+L) - x(n)`. -/
theorem window_step (x : ℕ → ℝ) (L n : ℕ) :
    window x L (n + 1) = window x L n + x (n + L) - x n := by
  unfold window
  have h1 := sum_range_succ' (fun j => x (n + j)) L
  have h2 := sum_range_succ (fun j => x (n + j)) L
  have h3 : ∑ j ∈ range L, x (n + (j + 1)) = ∑ j ∈ range L, x (n + 1 + j) :=
    sum_congr rfl fun j _ => by rw [show n + (j + 1) = n + 1 + j by omega]
  simp only [add_zero] at h1
  linarith

/-- Blindness: if `m ∣ L`, the length-`L` window is constant on every `m`-periodic sequence, so a
pair test whose kernel is this window cannot see any period-`m` adversary. -/
theorem window_blind (x : ℕ → ℝ) (m L : ℕ) (hx : Function.Periodic x m) (hmL : m ∣ L) (n : ℕ) :
    window x L n = window x L 0 := by
  obtain ⟨k, rfl⟩ := hmL
  induction n with
  | zero => rfl
  | succ n ih =>
    have hp : x (n + k * m) = x n := by
      have := hx.nat_mul k n
      simpa using this
    rw [window_step, ih, mul_comm, hp]
    ring

/-- Blind-spot duality for the block window: for `m ≥ 1`, the length-`L` window is constant on every
`m`-periodic sequence if and only if `m ∣ L`. The converse direction uses the single adversary
`x(n) = 1_{m ∣ n}`: its window steps by `x(L) - x(0)` at `n = 0`. In Fourier terms, the window's
zeros `k/L` cover the adversary's lines `k/m` exactly when `m ∣ L`. -/
theorem window_blind_iff (m L : ℕ) (hm : 1 ≤ m) :
    (∀ x : ℕ → ℝ, Function.Periodic x m → ∀ n, window x L n = window x L 0) ↔ m ∣ L := by
  constructor
  · intro h
    by_contra hnd
    set x : ℕ → ℝ := fun n => if m ∣ n then 1 else 0 with hxdef
    have hx : Function.Periodic x m := by
      intro n
      simp only [hxdef, Nat.dvd_add_self_right]
    have h1 := h x hx 1
    rw [window_step] at h1
    simp only [hxdef, zero_add, dvd_zero, if_true, hnd, if_false] at h1
    linarith
  · intro hmL x hx n
    exact window_blind x m L hx hmL n

/-- The Haar detail at scale `T`, `W_T(n + T) - W_T(n)`, vanishes identically on `m`-periodic
sequences when `m ∣ T`: rigid rows have zero detail energy. -/
theorem haar_detail_blind (x : ℕ → ℝ) (m T : ℕ) (hx : Function.Periodic x m) (hmT : m ∣ T)
    (n : ℕ) : window x T (n + T) - window x T n = 0 := by
  rw [window_blind x m T hx hmT (n + T), window_blind x m T hx hmT n, sub_self]

/-- The Haar detail sees period two at odd scale: for the alternating sequence `1_{2 ∣ n}` and
`T = 1`, the detail at `n = 0` is `-1`. -/
theorem haar_detail_sees_period_two :
    window (fun n => if 2 ∣ n then (1 : ℝ) else 0) 1 (0 + 1)
      - window (fun n => if 2 ∣ n then (1 : ℝ) else 0) 1 0 = -1 := by
  rw [window, window, sum_range_one, sum_range_one]
  norm_num

/-! ### The shared 4-block observable (minute-20–25 sync) -/

/-- The 4-block contrast of the shared sync: `S = (a+b-c-d)² - (a-b+c-d)² = 4(a-d)(b-c)`, and
`S/8 = E - J` with `E = (ab+cd)/2` and `J = (ac+bd)/2`. -/
theorem four_block_contrast (a b c d : ℝ) :
    (a + b - c - d) ^ 2 - (a - b + c - d) ^ 2 = 4 * (a - d) * (b - c) ∧
      ((a + b - c - d) ^ 2 - (a - b + c - d) ^ 2) / 8 = (a * b + c * d) / 2 - (a * c + b * d) / 2 := by
  constructor <;> ring

/-- The integer floor of the shared sync: for every integer `D`, `⌊D²/4⌋ = ⌊D/2⌋ · ⌈D/2⌉`, i.e.
`D²/4` for even `D` and `(D² - 1)/4` for odd `D`. -/
theorem floor_sq_div_four (D : ℤ) : D ^ 2 / 4 = (D / 2) * ((D + 1) / 2) := by
  obtain ⟨k, rfl | rfl⟩ := Int.even_or_odd' D
  · have h1 : (2 * k) ^ 2 = 4 * (k * k) := by ring
    have h2 : (2 * k + 1) / 2 = k := by omega
    have h3 : 2 * k / 2 = k := by omega
    rw [h1, h2, h3, Int.mul_ediv_cancel_left _ (by norm_num)]
  · have h1 : (2 * k + 1) ^ 2 = 4 * (k * k + k) + 1 := by ring
    have h2 : (2 * k + 1 + 1) / 2 = k + 1 := by omega
    have h3 : (2 * k + 1) / 2 = k := by omega
    rw [h1, h2, h3]
    have : (4 * (k * k + k) + 1) / 4 = k * k + k := by omega
    rw [this]
    ring

/-! ### The allowance wall: which pair constants can feed `twin_floor` -/

/-- Every tangent price of `twin_floor` is at least `√κ + 1/(2μ)`, for real `r > 0`: in band units
`u = 2μ` this is Round 35's `full_level_price` plus the `1/u` from the `(r+1)` in the tangent. -/
theorem price_ge_sqrt (κ μ r : ℝ) (hκ : 0 ≤ κ) (hμ : 0 < μ) (hr : 0 < r) :
    Real.sqrt κ + 1 / (2 * μ) ≤ κ * μ / (2 * r) + (r + 1) / (2 * μ) := by
  have h := Conf2Round35.Island2.full_level_price κ (2 * μ) r hκ (by positivity) hr
  have e1 : κ * (2 * μ) / (4 * r) = κ * μ / (2 * r) := by field_simp; ring
  have e2 : (r + 1) / (2 * μ) = r / (2 * μ) + 1 / (2 * μ) := by ring
  linarith

/-- The allowance wall. If some tangent price leaves a positive twin floor, `c_r < σ` with `r > 0`,
then `√κ < σ - 1/(2μ)`, so `κ < (σ - 1/(2μ))²`. A pair bound whose constant is unspecified (as in
the sieve upper bounds of Librarian reply 001) feeds `twin_floor` only if that constant is below
this wall. -/
theorem twin_floor_wall (κ μ σ r : ℝ) (hκ : 0 ≤ κ) (hμ : 0 < μ) (hr : 0 < r)
    (hpos : κ * μ / (2 * r) + (r + 1) / (2 * μ) < σ) :
    Real.sqrt κ < σ - 1 / (2 * μ) ∧ κ < (σ - 1 / (2 * μ)) ^ 2 := by
  have h := price_ge_sqrt κ μ r hκ hμ hr
  have h1 : Real.sqrt κ < σ - 1 / (2 * μ) := by linarith
  refine ⟨h1, ?_⟩
  have hs := Real.sq_sqrt hκ
  have h0 := Real.sqrt_nonneg κ
  nlinarith

/-- The wall at Round 35's band point `σ = 2`, `μ = 2` (`u = 4`): a positive floor needs
`κ < 49/16 = 3.0625`, the root of `7/4 - √κ`. -/
theorem twin_floor_wall_band_four (κ r : ℝ) (hκ : 0 ≤ κ) (hr : 0 < r)
    (hpos : κ * 2 / (2 * r) + (r + 1) / (2 * 2) < 2) : κ < 49 / 16 := by
  have := (twin_floor_wall κ 2 2 r hκ (by norm_num) hr hpos).2
  norm_num at this
  linarith

/-! ### Lacuna's 4-block expansion (room note 003, R37-003) -/

/-- The pointwise expansion behind R37-003: `(a+b-c-d)²` equals the four factorial squares, plus
the first moments, plus `2(ab + cd) - 2bc` at lag one, `-2(ac + bd)` at lag two and `-2ad` at lag
three. -/
theorem four_block_sq_pointwise (a b c d : ℝ) :
    (a + b - c - d) ^ 2 = (a * (a - 1) + b * (b - 1) + c * (c - 1) + d * (d - 1))
      + (a + b + c + d) + (2 * (a * b + c * d) - 2 * (b * c)) - 2 * (a * c + b * d)
      - 2 * (a * d) := by ring

/-- R37-003's expansion over any finite set of starts `s` with `n = |s|`, under stationarity in the
sampled sums: every block has total `nμ`, factorial second moment `nFμ²`, and the lag-`j` cross
sums are `nC_jμ²`. Then `∑ (a+b-c-d)² = n(4μ + μ²[4(F-1) + 2(C₁-1) - 4(C₂-1) - 2(C₃-1)])` and
the contrast sums to `∑ S = 8(C₁ - C₂) μ² n`. -/
theorem four_block_expansion {ι : Type*} (s : Finset ι) (a b c d : ι → ℝ) (n μ F C₁ C₂ C₃ : ℝ)
    (ha : ∑ i ∈ s, a i = n * μ) (hb : ∑ i ∈ s, b i = n * μ) (hc : ∑ i ∈ s, c i = n * μ)
    (hd : ∑ i ∈ s, d i = n * μ)
    (hFa : ∑ i ∈ s, a i * (a i - 1) = n * F * μ ^ 2) (hFb : ∑ i ∈ s, b i * (b i - 1) = n * F * μ ^ 2)
    (hFc : ∑ i ∈ s, c i * (c i - 1) = n * F * μ ^ 2) (hFd : ∑ i ∈ s, d i * (d i - 1) = n * F * μ ^ 2)
    (hab : ∑ i ∈ s, a i * b i = n * C₁ * μ ^ 2) (hbc : ∑ i ∈ s, b i * c i = n * C₁ * μ ^ 2)
    (hcd : ∑ i ∈ s, c i * d i = n * C₁ * μ ^ 2)
    (hac : ∑ i ∈ s, a i * c i = n * C₂ * μ ^ 2) (hbd : ∑ i ∈ s, b i * d i = n * C₂ * μ ^ 2)
    (had : ∑ i ∈ s, a i * d i = n * C₃ * μ ^ 2) :
    ∑ i ∈ s, (a i + b i - c i - d i) ^ 2
        = n * (4 * μ + μ ^ 2 * (4 * (F - 1) + 2 * (C₁ - 1) - 4 * (C₂ - 1) - 2 * (C₃ - 1))) ∧
      ∑ i ∈ s, ((a i + b i - c i - d i) ^ 2 - (a i - b i + c i - d i) ^ 2)
        = 8 * (C₁ - C₂) * μ ^ 2 * n := by
  have e1 : ∑ i ∈ s, (a i + b i - c i - d i) ^ 2
      = ∑ i ∈ s, a i * (a i - 1) + ∑ i ∈ s, b i * (b i - 1) + ∑ i ∈ s, c i * (c i - 1)
        + ∑ i ∈ s, d i * (d i - 1) + (∑ i ∈ s, a i + ∑ i ∈ s, b i + ∑ i ∈ s, c i + ∑ i ∈ s, d i)
        + 2 * ∑ i ∈ s, a i * b i + 2 * ∑ i ∈ s, c i * d i - 2 * ∑ i ∈ s, b i * c i
        - 2 * ∑ i ∈ s, a i * c i - 2 * ∑ i ∈ s, b i * d i - 2 * ∑ i ∈ s, a i * d i := by
    simp only [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by ring
  have e2 : ∑ i ∈ s, ((a i + b i - c i - d i) ^ 2 - (a i - b i + c i - d i) ^ 2)
      = 4 * ∑ i ∈ s, a i * b i - 4 * ∑ i ∈ s, a i * c i - 4 * ∑ i ∈ s, b i * d i
        + 4 * ∑ i ∈ s, c i * d i := by
    simp only [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl fun i _ => by ring
  constructor
  · rw [e1, ha, hb, hc, hd, hFa, hFb, hFc, hFd, hab, hcd, hbc, hac, hbd, had]; ring
  · rw [e2, hab, hac, hbd, hcd]; ring

/-- The pooled weight of R37-002: `∑_{i=6}^{9} i/(15(20-i)) = 7363/45045`. -/
theorem pooled_weight_total :
    (6 : ℚ) / (15 * 14) + 7 / (15 * 13) + 8 / (15 * 12) + 9 / (15 * 11) = 7363 / 45045 := by
  norm_num

/-- The pin of R37-003 at `X = 10¹⁴` (series `F = .9331`, `C₁ = .9888`, `C₂ = .9946`,
`C₃ = .9963`): `S/μ² = 8(C₁ - C₂) = -.0464` and the bracket
`4(F-1) + 2(C₁-1) - 4(C₂-1) - 2(C₃-1) = -.261`. -/
theorem pin_fourteen :
    8 * ((0.9888 : ℚ) - 0.9946) = -0.0464 ∧
      4 * ((0.9331 : ℚ) - 1) + 2 * (0.9888 - 1) - 4 * (0.9946 - 1) - 2 * (0.9963 - 1) = -0.261 := by
  norm_num

/-! ### Ink's floor column (door note 001) -/

/-- Ink's parity identity: for every integer `D`, `4⌊D²/4⌋ = D² - 1_{D odd}`. -/
theorem four_floor_sq (D : ℤ) : 4 * (D ^ 2 / 4) = D ^ 2 - (if Odd D then 1 else 0) := by
  obtain ⟨k, rfl | rfl⟩ := Int.even_or_odd' D
  · have hno : ¬ Odd (2 * k) := by rw [Int.not_odd_iff_even]; exact even_two_mul k
    rw [if_neg hno, show (2 * k) ^ 2 = 4 * (k * k) by ring, Int.mul_ediv_cancel_left _ (by norm_num)]
    ring
  · have ho : Odd (2 * k + 1) := odd_two_mul_add_one k
    rw [if_pos ho, show (2 * k + 1) ^ 2 = 4 * (k * k + k) + 1 by ring]
    omega

/-- The parity of the half difference `D = a + b - c - d` is the parity of the total
`a + b + c + d`, so the odd indicator in `four_floor_sq` is `1_{a+b+c+d odd}`. -/
theorem half_diff_parity (a b c d : ℤ) : Odd (a + b - c - d) ↔ Odd (a + b + c + d) := by
  have : a + b + c + d = (a + b - c - d) + 2 * (c + d) := by ring
  rw [this, Int.odd_add, iff_comm]
  simp [Int.not_odd_iff_even, even_two_mul]

/-- The floor-mean bound of door note 001 over any finite set of starts: four times the floor sum
is at least the sum of `D²` minus the number of starts, `4 ∑ ⌊D²/4⌋ ≥ ∑ D² - |s|`, with equality
exactly when every `D` is odd. -/
theorem floor_sum_lower {ι : Type*} (s : Finset ι) (D : ι → ℤ) :
    ∑ i ∈ s, D i ^ 2 - s.card ≤ 4 * ∑ i ∈ s, D i ^ 2 / 4 := by
  rw [mul_sum]
  have h : ∀ i ∈ s, D i ^ 2 - 1 ≤ 4 * (D i ^ 2 / 4) := fun i _ => by
    rw [four_floor_sq]; split_ifs <;> omega
  have := sum_le_sum h
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, mul_one] at this
  exact this

/-- Door note 001's numbers: the pooled weights `i/(20-i)` scaled by `3003` are
`1287, 1617, 2002, 2457` with total `7363`, and a pooled mean square `4.98` forces a floor mean of
at least `(4.98 - 1)/4 = .995`, against the twin-free ceiling `.13445`. -/
theorem ink_floor_numbers :
    (3003 : ℚ) * 6 / 14 = 1287 ∧ (3003 : ℚ) * 7 / 13 = 1617 ∧ (3003 : ℚ) * 8 / 12 = 2002 ∧
      (3003 : ℚ) * 9 / 11 = 2457 ∧ (1287 + 1617 + 2002 + 2457 : ℚ) = 7363 ∧
      ((4.98 : ℚ) - 1) / 4 = 0.995 ∧ (0.13445 : ℚ) < 0.995 := by
  norm_num

/-! ### Lacuna's ladder (room note 006, R37-005): the mean cap and the order-`k` tangent -/

/-- The mean-cap form of the twin floor (R37-005 (a)): the sieve field and a first-moment cap
`∑_P N ≤ c |P| μ` on the parity class give `T ≥ (σ - c)|P|μ`. Every pair or higher-moment field
enters only through such a cap. -/
theorem twin_floor_of_mean {ι : Type*} (P : Finset ι) (N : ι → ℕ) (T μ σ c : ℝ)
    (hsieve : σ * (P.card * μ) ≤ T + ∑ i ∈ P, (N i : ℝ))
    (hmean : ∑ i ∈ P, (N i : ℝ) ≤ c * (P.card * μ)) :
    (σ - c) * (P.card * μ) ≤ T := by
  nlinarith

/-- `twin_floor` re-derived through `twin_floor_of_mean`, with the cap supplied by
`pair_to_first_moment`. -/
theorem twin_floor_via_mean {ι : Type*} (h : TwinFloorInput ι) (r : ℕ) (hr : 1 ≤ r) :
    (h.σ - (h.κ * h.μ / (2 * r) + (r + 1) / (2 * h.μ))) * (h.P.card * h.μ) ≤ h.T :=
  twin_floor_of_mean h.P h.N h.T h.μ h.σ _ (h.sieve h.level)
    (pair_to_first_moment h.P h.N h.κ h.μ h.μ_pos h.pair r hr)

/-- The forward difference of a falling factorial:
`(n+1)^(k+1) = n^(k+1) + (k+1) n^(k)`, where `x^(j)` is `Nat.descFactorial x j`. -/
theorem desc_step (n k : ℕ) :
    (n + 1).descFactorial (k + 1) = n.descFactorial (k + 1) + (k + 1) * n.descFactorial k := by
  rw [Nat.succ_descFactorial_succ, Nat.descFactorial_succ]
  by_cases h : k ≤ n
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.add_sub_cancel_left]
    ring
  · have h0 : n.descFactorial k = 0 := Nat.descFactorial_eq_zero_iff_lt.mpr (by omega)
    simp [h0]

/-- Discrete convexity of the falling factorial, upward: `f(N) + d (k+1) g(N) ≤ f(N + d)` with
`f = x^(k+1)` and `g = x^(k)`. -/
theorem desc_up (k N d : ℕ) :
    (N.descFactorial (k + 1) : ℝ) + d * (k + 1) * N.descFactorial k
      ≤ (N + d).descFactorial (k + 1) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have hs : ((N + d + 1).descFactorial (k + 1) : ℝ)
        = (N + d).descFactorial (k + 1) + (k + 1) * (N + d).descFactorial k := by
      exact_mod_cast desc_step (N + d) k
    have hm : (N.descFactorial k : ℝ) ≤ (N + d).descFactorial k := by
      exact_mod_cast Nat.descFactorial_le k (by omega)
    rw [show N + (d + 1) = N + d + 1 by omega, hs]
    push_cast
    nlinarith

/-- Discrete convexity of the falling factorial, downward:
`f(N + d) ≤ f(N) + d (k+1) g(N + d)`. -/
theorem desc_down (k N d : ℕ) :
    ((N + d).descFactorial (k + 1) : ℝ)
      ≤ N.descFactorial (k + 1) + d * (k + 1) * (N + d).descFactorial k := by
  induction d with
  | zero => simp
  | succ d ih =>
    have hs : ((N + d + 1).descFactorial (k + 1) : ℝ)
        = (N + d).descFactorial (k + 1) + (k + 1) * (N + d).descFactorial k := by
      exact_mod_cast desc_step (N + d) k
    have hm : ((N + d).descFactorial k : ℝ) ≤ (N + d + 1).descFactorial k := by
      exact_mod_cast Nat.descFactorial_le k (by omega)
    have h2 := mul_le_mul_of_nonneg_left hm (by positivity : (0 : ℝ) ≤ ((d : ℝ) + 1) * (k + 1))
    have h3 : (0 : ℝ) ≤ ((N + d).descFactorial k : ℝ) := by positivity
    rw [show N + (d + 1) = N + d + 1 by omega, hs]
    push_cast
    nlinarith

/-- The tangent line of the falling factorial at `r`: for all natural `N, r`,
`N^(k+1) ≥ r^(k+1) + (k+1) r^(k) (N - r)`. -/
theorem desc_tangent (k N r : ℕ) :
    (r.descFactorial (k + 1) : ℝ) + (k + 1) * r.descFactorial k * ((N : ℝ) - r)
      ≤ N.descFactorial (k + 1) := by
  by_cases h : r ≤ N
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    have := desc_up k r d
    push_cast
    nlinarith
  · obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le (show N ≤ r by omega)
    subst hd
    have := desc_down k N d
    push_cast
    nlinarith

/-- Lacuna's order-`k` tangent (R37-005 (b)), written with `k + 1` for her `k`: for natural `N` and
an integer `r ≥ k`, `N ≤ N^(k+1)/((k+1) r^(k)) + k(r+1)/(k+1)`. At `k = 1` it is
`integer_tangent`. -/
theorem order_k_tangent (k N r : ℕ) (hr : k ≤ r) :
    (N : ℝ) ≤ N.descFactorial (k + 1) / ((k + 1) * r.descFactorial k) + k * (r + 1) / (k + 1) := by
  have hg : (0 : ℝ) < r.descFactorial k := by
    have : r.descFactorial k ≠ 0 := fun h0 => by
      have := Nat.descFactorial_eq_zero_iff_lt.mp h0; omega
    exact_mod_cast Nat.pos_of_ne_zero this
  have hf : (r.descFactorial (k + 1) : ℝ) = ((r : ℝ) - k) * r.descFactorial k := by
    rw [Nat.descFactorial_succ]; push_cast [Nat.cast_sub hr]; ring
  have ht := desc_tangent k N r
  rw [hf] at ht
  have hk : (0 : ℝ) < (k + 1) * r.descFactorial k := by positivity
  rw [div_add_div _ _ hk.ne' (by positivity : (k : ℝ) + 1 ≠ 0), le_div_iff₀ (by positivity)]
  nlinarith

/-! ### The generic engine: weak duality between laws and test weights (reply to Brandon 007) -/

/-- The certificate engine. Let `p = ∑_j c_j φ_j` be a test weight lying below the indicator of a
target set `A` at every natural number. Suppose each signed moment hypothesis
`c_j ∑_{i∈s} φ_j(N_i) ≥ c_j m_j` holds on the sample (an upper bound on the moment when `c_j < 0`, a
lower bound when `c_j > 0`). Then the number of rows whose count lies in `A` is at least
`∑_j c_j m_j`. This is weak LP duality for the moment problem. Room 2's floors are instances, each
given by its own pointwise certificate (`integer_tangent`, `order_k_tangent`, the strip cubics and
band weights of Round 35, `palm_indicator_le`). -/
theorem certificate_floor {ι κ : Type*} (s : Finset ι) (J : Finset κ) (N : ι → ℕ) (A : Set ℕ)
    [DecidablePred (· ∈ A)] (φ : κ → ℕ → ℝ) (c m : κ → ℝ)
    (hcert : ∀ n, ∑ j ∈ J, c j * φ j n ≤ if n ∈ A then 1 else 0)
    (hmom : ∀ j ∈ J, c j * m j ≤ c j * ∑ i ∈ s, φ j (N i)) :
    ∑ j ∈ J, c j * m j ≤ ((s.filter fun i => N i ∈ A).card : ℝ) := by
  calc ∑ j ∈ J, c j * m j ≤ ∑ j ∈ J, c j * ∑ i ∈ s, φ j (N i) := sum_le_sum hmom
    _ = ∑ i ∈ s, ∑ j ∈ J, c j * φ j (N i) := by
        simp only [mul_sum]; exact sum_comm
    _ ≤ ∑ i ∈ s, (if N i ∈ A then (1 : ℝ) else 0) := sum_le_sum fun i _ => hcert (N i)
    _ = ((s.filter fun i => N i ∈ A).card : ℝ) := by rw [sum_boole]

/-- An instance of `certificate_floor`, Bonferroni's certificate `n - n(n-1)/2 ≤ 1_{n ≥ 1}` on the
naturals: the number of occupied rows is at least `∑ N - ∑ N(N-1)/2`. -/
theorem occupied_floor {ι : Type*} (s : Finset ι) (N : ι → ℕ) :
    ∑ i ∈ s, (N i : ℝ) - ∑ i ∈ s, (N i : ℝ) * (N i - 1) / 2
      ≤ ((s.filter fun i => N i ∈ {n : ℕ | 1 ≤ n}).card : ℝ) := by
  have hcert : ∀ n : ℕ, ∑ j ∈ ({0, 1} : Finset ℕ),
      (if j = 0 then (1 : ℝ) else -1) * (if j = 0 then (n : ℝ) else (n : ℝ) * (n - 1) / 2)
        ≤ if n ∈ {n : ℕ | 1 ≤ n} then 1 else 0 := by
    intro n
    rw [sum_pair (by norm_num)]
    simp only [if_true, one_ne_zero, if_false, Set.mem_setOf_eq]
    split_ifs with h
    · have hz : (0 : ℤ) ≤ ((n : ℤ) - 1) * ((n : ℤ) - 2) := by
        by_cases h2 : n = 1
        · subst h2; norm_num
        · apply mul_nonneg <;> omega
      have : (0 : ℝ) ≤ ((n : ℝ) - 1) * ((n : ℝ) - 2) := by exact_mod_cast hz
      nlinarith
    · have : n = 0 := by omega
      subst this; norm_num
  have := certificate_floor s ({0, 1} : Finset ℕ) N {n : ℕ | 1 ≤ n}
    (fun j n => if j = 0 then (n : ℝ) else (n : ℝ) * (n - 1) / 2)
    (fun j => if j = 0 then (1 : ℝ) else -1)
    (fun j => if j = 0 then ∑ i ∈ s, (N i : ℝ) else ∑ i ∈ s, (N i : ℝ) * (N i - 1) / 2)
    hcert (fun j _ => by by_cases hj : j = 0 <;> simp [hj])
  rw [sum_pair (by norm_num)] at this
  simpa [sub_eq_add_neg] using this

/-! ### Ink's variance budget (door note 002) -/

/-- Door note 002's pooled-mean input: `1.25928 · 19375/14726 > 1.65683`. -/
theorem ink_pooled_mean : (1.65683 : ℚ) < 1.25928 * 19375 / 14726 := by norm_num

/-- Door note 002's variance budget on rows `i = 6, …, 9` with weights `(1287, 1617, 2002, 2457)/7363`.
If the pooled actual mean is at least `1.65683`, `t₆ ≥ 0`, `t₈ ≤ 20/8` and `t₉ ≤ 20/9`, then the
level-`.65` target `∑ wᵢ (.65 - i/20) tᵢ` exceeds `.38890`, which exceeds the ceiling `.38445`.
Each row is priced at `.30`, the bonus on row 6 is dropped, and the discounts on rows 8 and 9 are
charged at `tᵢ ≤ 20/i`. The margin is about `7·10⁻⁶`. -/
theorem ink_variance_budget (t₆ t₇ t₈ t₉ : ℝ) (h₆ : 0 ≤ t₆) (h₈ : t₈ ≤ 20 / 8) (h₉ : t₉ ≤ 20 / 9)
    (hpool : 1.65683 ≤ (1287 * t₆ + 1617 * t₇ + 2002 * t₈ + 2457 * t₉) / 7363) :
    0.38890 < (1287 * (0.65 - 6 / 20) * t₆ + 1617 * (0.65 - 7 / 20) * t₇
        + 2002 * (0.65 - 8 / 20) * t₈ + 2457 * (0.65 - 9 / 20) * t₉) / 7363 ∧
      (0.38445 : ℝ) < 0.38890 := by
  refine ⟨?_, by norm_num⟩
  rw [lt_div_iff₀ (by norm_num)]
  rw [le_div_iff₀ (by norm_num)] at hpool
  norm_num at hpool ⊢
  linarith

/-- The centring remark of door note 002, on a finite sample with `n = |s| > 0` and mean `x̄`:
centring at a guessed value `c` adds the squared bias, `∑ (x - c)² = ∑ (x - x̄)² + n (x̄ - c)²`. -/
theorem centring_bias {ι : Type*} (s : Finset ι) (x : ι → ℝ) (c : ℝ) (hs : s.Nonempty) :
    ∑ i ∈ s, (x i - c) ^ 2 = ∑ i ∈ s, (x i - (∑ j ∈ s, x j) / s.card) ^ 2
      + s.card * ((∑ j ∈ s, x j) / s.card - c) ^ 2 := by
  have hn : (s.card : ℝ) ≠ 0 := by exact_mod_cast hs.card_pos.ne'
  set m := (∑ j ∈ s, x j) / s.card with hm
  have hsum : ∑ j ∈ s, x j = s.card * m := by rw [hm]; field_simp
  have e : ∀ i ∈ s, (x i - c) ^ 2 = (x i - m) ^ 2 + 2 * (m - c) * x i + (c ^ 2 - m ^ 2) :=
    fun i _ => by ring
  rw [sum_congr rfl e, sum_add_distrib, sum_add_distrib, ← mul_sum, hsum, sum_const,
    nsmul_eq_mul]
  ring

/-! ### The cofactor pair factor `R(g)` (room note 012, R37-008 and R37-010) -/

/-- The local count of R37-010 at `l = 5`: for seats `q, q'` nonzero mod 5, the number of nonzero
residues `a` with `aq - 2 ≠ 0` and `aq' - 2 ≠ 0` is `l - 2 = 3` if `q = q'` (`5 ∣ g`) and
`l - 3 = 2` otherwise. -/
theorem local_count_five : ∀ q q' : ZMod 5, q ≠ 0 → q' ≠ 0 →
    (univ.filter fun a : ZMod 5 => a ≠ 0 ∧ a * q - 2 ≠ 0 ∧ a * q' - 2 ≠ 0).card
      = if q = q' then 3 else 2 := by
  decide

/-- The local count at `l = 7`: `5` if `q = q'` (`7 ∣ g`) and `4` otherwise. -/
theorem local_count_seven : ∀ q q' : ZMod 7, q ≠ 0 → q' ≠ 0 →
    (univ.filter fun a : ZMod 7 => a ≠ 0 ∧ a * q - 2 ≠ 0 ∧ a * q' - 2 ≠ 0).card
      = if q = q' then 5 else 4 := by
  decide

/-- The local count at `l = 3`: `1` if `q = q'` (`3 ∣ g`) and `0` otherwise, so only gaps divisible
by `3` carry pairs. -/
theorem local_count_three : ∀ q q' : ZMod 3, q ≠ 0 → q' ≠ 0 →
    (univ.filter fun a : ZMod 3 => a ≠ 0 ∧ a * q - 2 ≠ 0 ∧ a * q' - 2 ≠ 0).card
      = if q = q' then 1 else 0 := by
  decide

/-- The ratio of the two local factors of `R(g)` at a prime `l ≥ 5`:
`[(l-1)/(l-2)] / [(l-3)(l-1)/(l-2)²] = (l-2)/(l-3)`, which is `3/2`, `5/4`, `9/8` at
`l = 5, 7, 11` (R37-010's `R(30)/R(6)`, `R(42)/R(6)`, `R(66)/R(6)`). -/
theorem local_factor_ratio (l : ℝ) (hl : 3 < l) :
    ((l - 1) / (l - 2)) / ((l - 3) * (l - 1) / (l - 2) ^ 2) = (l - 2) / (l - 3) ∧
      ((5 : ℝ) - 2) / (5 - 3) = 3 / 2 ∧ ((7 : ℝ) - 2) / (7 - 3) = 5 / 4 ∧
      ((11 : ℝ) - 2) / (11 - 3) = 9 / 8 := by
  refine ⟨?_, by norm_num, by norm_num, by norm_num⟩
  have h1 : l - 1 ≠ 0 := by linarith
  have h2 : l - 2 ≠ 0 := by linarith
  have h3 : l - 3 ≠ 0 := by linarith
  field_simp

/-- Transport to the shift `6` (room note 016, R37-013), the local count at `l = 3`: since `3 ∣ 6`,
`aq - 6 ≢ 0` for every nonzero `a, q`, so both nonzero residues survive whatever `q, q'` are. The
factor `2·[3 ∣ g]` of `R(g)` drops out, and gaps prime to `3` carry pairs. -/
theorem local_count_three_shift_six : ∀ q q' : ZMod 3, q ≠ 0 → q' ≠ 0 →
    (univ.filter fun a : ZMod 3 => a ≠ 0 ∧ a * q - 6 ≠ 0 ∧ a * q' - 6 ≠ 0).card = 2 := by
  decide

/-- At `l = 5` the shift `6` behaves as the shift `2` does (both are nonzero mod 5): the count is
`3` if `q = q'` and `2` otherwise. -/
theorem local_count_five_shift_six : ∀ q q' : ZMod 5, q ≠ 0 → q' ≠ 0 →
    (univ.filter fun a : ZMod 5 => a ≠ 0 ∧ a * q - 6 ≠ 0 ∧ a * q' - 6 ≠ 0).card
      = if q = q' then 3 else 2 := by
  decide

/-- R37-013's predictions from R37-010's: dropping the factor `2` at `l = 3` gives
`R₆(4) = R₆(6) = 1.640/2 = .820`, and the `l = 5` factor `3/2` gives `R₆(10) = R₆(30) = 1.230`. -/
theorem shift_six_predictions : (1.640 : ℚ) / 2 = 0.820 ∧ (0.820 : ℚ) * (3 / 2) = 1.230 := by
  norm_num

/-! ### Ink's eight-residue correlation (door note 003) -/

/-- Door note 003's pointwise line: for every integer `D`,
`cos(πD/4) ≥ 1/√2 - (1 + 1/√2)·1_{|D| ≥ 2}`, tight at `|D| = 1` (and at `|D| = 4`). -/
theorem eight_residue_pointwise (D : ℤ) :
    1 / Real.sqrt 2 - (1 + 1 / Real.sqrt 2) * (if 2 ≤ |D| then 1 else 0)
      ≤ Real.cos (Real.pi * D / 4) := by
  have hs : 1 / Real.sqrt 2 = Real.sqrt 2 / 2 := by
    field_simp
    exact (Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)).symm
  rw [hs]
  split_ifs with h
  · linarith [Real.neg_one_le_cos (Real.pi * D / 4)]
  · have : D = -1 ∨ D = 0 ∨ D = 1 := by
      have := abs_lt.mp (show |D| < 2 by omega); omega
    rcases this with rfl | rfl | rfl
    · rw [show Real.pi * ((-1 : ℤ) : ℝ) / 4 = -(Real.pi / 4) by push_cast; ring, Real.cos_neg,
        Real.cos_pi_div_four]; simp
    · simp; nlinarith [Real.sqrt_nonneg 2, Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)]
    · rw [show Real.pi * ((1 : ℤ) : ℝ) / 4 = Real.pi / 4 by push_cast; ring,
        Real.cos_pi_div_four]; simp

/-- Door note 003's floors: with `Pr(|D| ≥ 2) ≤ .1961837` the bound
`1/√2 - (1 + 1/√2)·Pr` exceeds `.372`, and with `Pr ≤ .1629145` it exceeds `.428`. -/
theorem eight_residue_floors (p : ℝ) (hp0 : 0 ≤ p) :
    (p ≤ 0.1961837 → 0.372 < 1 / Real.sqrt 2 - (1 + 1 / Real.sqrt 2) * p) ∧
      (p ≤ 0.1629145 → 0.428 < 1 / Real.sqrt 2 - (1 + 1 / Real.sqrt 2) * p) := by
  have hs : 1 / Real.sqrt 2 = Real.sqrt 2 / 2 := by
    field_simp
    exact (Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)).symm
  have hlo : (1.41421 : ℝ) < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  rw [hs]
  constructor <;> intro hp <;> nlinarith

/-- R37-016's identification with Martin's Hypothesis UH constants: the local ratio
`(l - ν)(l - 1)/(l - 2)²` of the triple `(a, qa - h, q'a - h)` against its pairs equals
`(l-1)/(l-2)` at `ν = 2` (`l ∣ g`); at `ν = 3` it is `(l-3)(l-1)/(l-2)²` by definition. These are
the two cases of `R(g)`. -/
theorem martin_local_ratio (l : ℝ) (hl : 2 < l) :
    (l - 2) * (l - 1) / (l - 2) ^ 2 = (l - 1) / (l - 2) := by
  have h2 : l - 2 ≠ 0 := by linarith
  field_simp

end Conf2Round37.Island2
