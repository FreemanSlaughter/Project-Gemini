import Mathlib
import ConferenceNotes.Conf2Round37.Island2

/-!
# Conference 2, Round 38, Island 2 (Room 2 Lean desk, `@unifier-dusk`)

The hypothesis diagram of Room 2, one lemma per arrow. Every node is a proposition about the same
row data (a parity class `P` of rows with hit counts `N`, twin mass `T`, design mean `μ`). The one
open arrow is the Type-II bilinear field. The parity world is sealed as an adversary that satisfies
every other node with `T = 0`, so no certificate built from those nodes alone gives a positive
floor.

Provenance: every arithmetic input is a hypothesis. A green stamp certifies the arrows only.
-/

namespace Conf2Round38.Island2

open Finset

/-- The row data shared by every node of the diagram. -/
structure RowData (ι : Type*) where
  /-- Rows of one parity class. -/
  P : Finset ι
  /-- Hit count in each row. -/
  N : ι → ℕ
  /-- Twin mass of the window. -/
  T : ℝ
  /-- Design mean per row. -/
  μ : ℝ

variable {ι : Type*}

/-- Node: the sieve field at sieve constant `σ` (twin mass plus parity-class mass is at least
`σ |P| μ`). In `TwinFloorInput` this is `sieve` applied to `level`. -/
def SieveField (d : RowData ι) (σ : ℝ) : Prop :=
  σ * (d.P.card * d.μ) ≤ d.T + ∑ i ∈ d.P, (d.N i : ℝ)

/-- Node: the mean cap at constant `c` on the parity class. -/
def MeanCap (d : RowData ι) (c : ℝ) : Prop :=
  ∑ i ∈ d.P, (d.N i : ℝ) ≤ c * (d.P.card * d.μ)

/-- Node: the pair cap at allowance `κ` on the parity class. -/
def PairCap (d : RowData ι) (κ : ℝ) : Prop :=
  ∑ i ∈ d.P, ((d.N i : ℝ) * (d.N i - 1)) ≤ κ * d.μ ^ 2 * d.P.card

/-- Node: the order-`(k+1)` factorial-moment cap at allowance `κ` on the parity class. -/
def OrderCap (d : RowData ι) (k : ℕ) (κ : ℝ) : Prop :=
  ∑ i ∈ d.P, ((d.N i).descFactorial (k + 1) : ℝ) ≤ κ * d.μ ^ (k + 1) * d.P.card

/-- Node: the Type-II bilinear field. On the parity class (cofactors `a = p₁p₂`), the hit count is
within the factor `1 + ε` of the reference rate `ρ` (the rate on prime cofactors, `ρ = 1` under
Martin's UH), in design units: `∑_P N ≤ (1 + ε) ρ |P| μ`. This is the open arrow. -/
def BilinearField (d : RowData ι) (ρ ε : ℝ) : Prop :=
  ∑ i ∈ d.P, (d.N i : ℝ) ≤ (1 + ε) * ρ * (d.P.card * d.μ)

/-- Node: the twin floor at level `f` (in design units). -/
def TwinFloor (d : RowData ι) (f : ℝ) : Prop :=
  f * (d.P.card * d.μ) ≤ d.T

/-! ### Arrows -/

/-- Arrow: sieve field and mean cap give the floor `σ - c`. -/
theorem floor_of_mean (d : RowData ι) (σ c : ℝ) (hs : SieveField d σ) (hm : MeanCap d c) :
    TwinFloor d (σ - c) := by
  unfold SieveField at hs; unfold MeanCap at hm; unfold TwinFloor
  nlinarith

/-- Arrow: the bilinear field gives the mean cap `(1 + ε) ρ`. -/
theorem mean_of_bilinear (d : RowData ι) (ρ ε : ℝ) (h : BilinearField d ρ ε) :
    MeanCap d ((1 + ε) * ρ) := by
  unfold BilinearField at h; unfold MeanCap
  linarith

/-- Arrow: the pair cap gives the mean cap at the tangent price `κμ/(2r) + (r+1)/(2μ)`, for every
integer `r ≥ 1` (Round 37's `pair_to_first_moment`). -/
theorem mean_of_pair (d : RowData ι) (κ : ℝ) (hμ : 0 < d.μ) (h : PairCap d κ) (r : ℕ)
    (hr : 1 ≤ r) : MeanCap d (κ * d.μ / (2 * r) + (r + 1) / (2 * d.μ)) :=
  Conf2Round37.Island2.pair_to_first_moment d.P d.N κ d.μ hμ h r hr

/-- Arrow: the order-`(k+1)` cap gives the mean cap at the price
`κ μ^k / ((k+1) r^(k)) + k(r+1)/((k+1) μ)`, for every integer `r ≥ k` (Round 37's
`order_k_tangent`, summed over the rows). -/
theorem mean_of_order (d : RowData ι) (k : ℕ) (κ : ℝ) (hμ : 0 < d.μ) (h : OrderCap d k κ)
    (r : ℕ) (hr : k ≤ r) :
    MeanCap d (κ * d.μ ^ k / ((k + 1) * r.descFactorial k) + k * (r + 1) / ((k + 1) * d.μ)) := by
  unfold OrderCap at h; unfold MeanCap
  have hg : (0 : ℝ) < r.descFactorial k := by
    have : r.descFactorial k ≠ 0 := fun h0 => by
      have := Nat.descFactorial_eq_zero_iff_lt.mp h0; omega
    exact_mod_cast Nat.pos_of_ne_zero this
  have hD : (0 : ℝ) < (k + 1) * r.descFactorial k := by positivity
  have h1 : ∑ i ∈ d.P, (d.N i : ℝ) ≤ ∑ i ∈ d.P, (((d.N i).descFactorial (k + 1) : ℝ)
      / ((k + 1) * r.descFactorial k) + k * (r + 1) / (k + 1)) :=
    sum_le_sum fun i _ => Conf2Round37.Island2.order_k_tangent k (d.N i) r hr
  rw [sum_add_distrib, ← sum_div, sum_const, nsmul_eq_mul] at h1
  have h2 : (∑ i ∈ d.P, ((d.N i).descFactorial (k + 1) : ℝ)) / ((k + 1) * r.descFactorial k)
      ≤ κ * d.μ ^ (k + 1) * d.P.card / ((k + 1) * r.descFactorial k) :=
    div_le_div_of_nonneg_right h hD.le
  have h3 : (κ * d.μ ^ k / ((k + 1) * r.descFactorial k) + k * (r + 1) / ((k + 1) * d.μ))
        * (d.P.card * d.μ)
      = κ * d.μ ^ (k + 1) * d.P.card / ((k + 1) * r.descFactorial k)
        + d.P.card * (k * (r + 1) / (k + 1)) := by
    field_simp
    ring
  linarith

/-- The open arrow, composed: the sieve field and the bilinear field with `(1 + ε) ρ < σ` give a
strictly positive twin mass on any nonempty parity class. -/
theorem twin_of_bilinear (d : RowData ι) (σ ρ ε : ℝ) (hμ : 0 < d.μ) (hP : d.P.Nonempty)
    (hs : SieveField d σ) (hb : BilinearField d ρ ε) (hlt : (1 + ε) * ρ < σ) : 0 < d.T := by
  have hf := floor_of_mean d σ _ hs (mean_of_bilinear d ρ ε hb)
  unfold TwinFloor at hf
  have hc : (0 : ℝ) < d.P.card * d.μ := mul_pos (by exact_mod_cast hP.card_pos) hμ
  have : 0 < (σ - (1 + ε) * ρ) * (d.P.card * d.μ) := mul_pos (by linarith) hc
  linarith

/-! ### The parity-world adversary -/

/-- The parity world on a row set `P`: every row carries exactly two hits, the design mean is one,
and there are no twins. -/
def parityWorld (P : Finset ι) : RowData ι where
  P := P
  N := fun _ => 2
  T := 0
  μ := 1

/-- The parity world satisfies the sieve field at `σ = 2`, the mean cap at `2`, the pair cap at
`κ = 2`, and the bilinear field whenever `(1 + ε) ρ = 2`. Its twin mass is zero. -/
theorem parityWorld_nodes (P : Finset ι) (ρ ε : ℝ) (hρε : (1 + ε) * ρ = 2) :
    SieveField (parityWorld P) 2 ∧ MeanCap (parityWorld P) 2 ∧ PairCap (parityWorld P) 2 ∧
      BilinearField (parityWorld P) ρ ε ∧ (parityWorld P).T = 0 := by
  simp only [SieveField, MeanCap, PairCap, BilinearField, parityWorld, sum_const, nsmul_eq_mul]
  refine ⟨?_, ?_, ?_, ?_, trivial⟩
  · norm_num; linarith
  · norm_num; linarith
  · norm_num; linarith
  · rw [hρε]; norm_num; linarith

/-- The parity world's factorial moments per row: the first and second are both `2`
(`2` and `2 · 1`), and from order three on they vanish (`2 · 1 · 0 = 0`). So it meets every
order-`(k+1)` cap with `k ≥ 2` at allowance `0`. -/
theorem parityWorld_moments : (2 : ℕ).descFactorial 2 = 2 ∧ (2 : ℕ).descFactorial 3 = 0 := by
  decide

/-- The no-go for certificates. Any proposed floor `F(σ, κ)` that is valid on every row data
satisfying the sieve field at `σ` and the pair cap at `κ` must have `F(2, 2) ≤ 0`, as soon as one
nonempty row set exists. So no certificate whose inputs are the sieve field and a pair cap at
`κ = 2` (or any cap the parity world meets) can give a positive twin floor. -/
theorem certificate_no_go (F : ℝ → ℝ → ℝ)
    (hF : ∀ d : RowData ι, ∀ σ κ : ℝ, SieveField d σ → PairCap d κ → TwinFloor d (F σ κ))
    (P : Finset ι) (hP : P.Nonempty) : F 2 2 ≤ 0 := by
  obtain ⟨hs, -, hp, -, -⟩ := parityWorld_nodes P 2 0 (by norm_num)
  have h := hF (parityWorld P) 2 2 hs hp
  unfold TwinFloor at h
  simp only [parityWorld] at h
  have hc : (0 : ℝ) < P.card := by exact_mod_cast hP.card_pos
  nlinarith

/-- The same no-go for the bilinear node: a floor valid under the sieve field and the bilinear
field must vanish at `(1 + ε) ρ = 2 = σ`. So the bilinear constant must be strictly below `σ`, as
`twin_of_bilinear` requires. -/
theorem bilinear_no_go (F : ℝ → ℝ → ℝ → ℝ)
    (hF : ∀ d : RowData ι, ∀ σ ρ ε : ℝ, SieveField d σ → BilinearField d ρ ε →
      TwinFloor d (F σ ρ ε))
    (P : Finset ι) (hP : P.Nonempty) : F 2 1 1 ≤ 0 := by
  obtain ⟨hs, -, -, hb, -⟩ := parityWorld_nodes P 1 1 (by norm_num)
  have h := hF (parityWorld P) 2 1 1 hs hb
  unfold TwinFloor at h
  simp only [parityWorld] at h
  have hc : (0 : ℝ) < P.card := by exact_mod_cast hP.card_pos
  nlinarith

/-- Complementary slackness at the parity world: at `κ = 2`, `μ = 1`, the integer tangent price
`κμ/(2r) + (r+1)/(2μ)` equals `2 = σ` at both `r = 1` and `r = 2`, so `twin_floor`'s bound is
exactly `0` there and is attained. The parity world's count `N = 2` is a tangent point of
`integer_tangent` at both `r = 1` and `r = 2`. -/
theorem parityWorld_tight :
    (2 : ℝ) * 1 / (2 * 1) + (1 + 1) / (2 * 1) = 2 ∧ (2 : ℝ) * 1 / (2 * 2) + (2 + 1) / (2 * 1) = 2 := by
  norm_num

/-! ### Chorus's start count (room note 001) -/

/-- The number of complete four-block starts for cofactor `a` (Chorus, room note 001):
`N(a) = max(0, min(⌊2X/a⌋, a - 1) - ⌊X/a⌋ - 4B + 1)`, in integers. -/
def startCount (X a B : ℤ) : ℤ := max 0 (min (2 * X / a) (a - 1) - X / a - 4 * B + 1)

/-- Chorus's witness: at `X = 10¹²`, `B = 290`, the prime `a = 1100009` lies in `(√X, √(2X)]`,
its seats run from `909084` to `1100008` (clipped at `a - 1`), and it carries `189766` complete
starts, which the Round 37 whole-row test discarded. -/
theorem chorus_witness :
    (10 : ℤ) ^ 12 < 1100009 ^ 2 ∧ (1100009 : ℤ) ^ 2 ≤ 2 * 10 ^ 12 ∧
      (10 : ℤ) ^ 12 / 1100009 + 1 = 909084 ∧ min (2 * (10 : ℤ) ^ 12 / 1100009) (1100009 - 1) = 1100008 ∧
      startCount (10 ^ 12) 1100009 290 = 189766 := by
  refine ⟨by norm_num, by norm_num, by decide, by decide, by decide⟩

/-- Chorus's reweighting (room note 001), as an exact identity over a finite support of cofactors:
if `a` is drawn with probability `π a > 0` and a draw carries weight `N(a)/π(a)` times a start
statistic `f a`, the expected weighted statistic is the start-weighted total `∑ N(a) f(a)`. So
drawing on both sides of `√(2X)` and correcting by the draw probability is unbiased for the law
that gives every complete start equal weight. -/
theorem reweight_unbiased {α : Type*} (A : Finset α) (π N f : α → ℝ) (hπ : ∀ a ∈ A, 0 < π a) :
    ∑ a ∈ A, π a * (N a / π a * f a) = ∑ a ∈ A, N a * f a :=
  sum_congr rfl fun a ha => by
    have := (hπ a ha).ne'
    field_simp

/-! ### Chorus's bin cut (room note 004) -/

/-- The assembly of room note 004: from the certificate `2.94 T + 5.013 H₈ + K₃ > 7.2647`, the
eight-row mean cap `H₈ ≤ 1.10` and the pair bill `K₃ ≤ 1.55`, the twin mass is `T > .068`
(exactly `T > .2004/2.94 ≈ .06816`). The eight split weights sum to `5013`. -/
theorem chorus_cut_assembly (T H K : ℝ) (hcert : 7.2647 < 2.94 * T + 5.013 * H + K)
    (hH : H ≤ 1.10) (hK : K ≤ 1.55) :
    0.068 < T ∧ (610 + 771 + 784 + 700 + 647 + 613 + 594 + 294 : ℕ) = 5013 := by
  refine ⟨by nlinarith, by norm_num⟩

/-! ### Chorus's two means (room note 006) -/

/-- The two assemblies of room note 006. From `1.564 T + 3 B₁ + 2 C₁ > 5.414` and
`B₁, C₁ ≤ 1.05` the twin mass is `T > .10` (exactly `T > .164/1.564 ≈ .1049`); from
`88 T + 153 B₂ + 80 C₂ > 248.27` and `B₂, C₂ ≤ 1.05` it is `T > .04` (exactly `3.62/88 ≈ .0411`). -/
theorem chorus_means_assembly (T B₁ C₁ B₂ C₂ : ℝ)
    (h1 : 5.414 < 1.564 * T + 3 * B₁ + 2 * C₁) (hB₁ : B₁ ≤ 1.05) (hC₁ : C₁ ≤ 1.05)
    (h2 : 248.27 < 88 * T + 153 * B₂ + 80 * C₂) (hB₂ : B₂ ≤ 1.05) (hC₂ : C₂ ≤ 1.05) :
    0.10 < T ∧ 0.04 < T := by
  constructor <;> nlinarith

/-- The even-cycle parity law of room note 006 (`T = C = 0`, `B = 2`) satisfies both certificate
inequalities, so they give no floor without an upper bound on the means: `3·2 > 5.414` and
`153·2 > 248.27`. It violates the caps `B ≤ 1.05`. -/
theorem chorus_parity_law_passes :
    (5.414 : ℝ) < 1.564 * 0 + 3 * 2 + 2 * 0 ∧ (248.27 : ℝ) < 88 * 0 + 153 * 2 + 80 * 0 ∧
      ¬ ((2 : ℝ) ≤ 1.05) := by
  norm_num

/-- The split counts of room note 006: `17` ordered two-part splits of `20` with both parts at
least `2`, and `120 = C(16, 2)` ordered three-part splits with every part at least `2` (stars and
bars on `20 - 6 = 14`). -/
theorem chorus_split_counts :
    ((range 21).filter fun i => 2 ≤ i ∧ 2 ≤ 20 - i).card = 17 ∧ Nat.choose 16 2 = 120 := by
  decide

/-! ### Chorus's 30-label refutation (room note 009) -/

/-- The flat triple mean of the second law in room note 009: `406 = C(29, 2)` ordered positive
three-part splits of `30`, the spare `13`-cycle in one of `3` positions with `16` ordered splits
of the remaining `17`, density `26` on the spare branch, and the fair coin halving it:
`(1/2) · 26 · 3 · 16 / 406 = 312/203`. -/
theorem refute_second_law_C :
    Nat.choose 29 2 = 406 ∧ (1 / 2 : ℚ) * 26 * 3 * 16 / 406 = 312 / 203 := by
  refine ⟨by decide, by norm_num⟩

/-- The mixture of room note 009: with the first law at `B = 1`, `C₁ ∈ (.94648, .94649)`, and the
second at `B = 1`, `C = 312/203`, the weight `t = (1 - C₁)/(312/203 - C₁)` on the second law gives
`B = 1` and `C = 1` exactly, and `t ∈ (.0906, .0907)` ("just over 9%"). -/
theorem refute_mixture (C₁ : ℝ) (h1 : 0.94648 < C₁) (h2 : C₁ < 0.94649) :
    let t := (1 - C₁) / (312 / 203 - C₁)
    (1 - t) * 1 + t * 1 = 1 ∧ (1 - t) * C₁ + t * (312 / 203) = 1 ∧ 0.0906 < t ∧ t < 0.0907 := by
  intro t
  have hd : (0 : ℝ) < 312 / 203 - C₁ := by norm_num; linarith
  have ht : t * (312 / 203 - C₁) = 1 - C₁ := by
    show (1 - C₁) / (312 / 203 - C₁) * (312 / 203 - C₁) = 1 - C₁
    exact div_mul_cancel₀ _ hd.ne'
  refine ⟨by ring, by linarith, ?_, ?_⟩
  · by_contra h; push_neg at h; nlinarith
  · by_contra h; push_neg at h; nlinarith

/-! ### Concentration cost of twin deletion (room note 011, Ink door notes 001 and 002) -/

/-- Chorus's robust certificate (room note 011):
`T + 1.969 (B-1)₊ + 1.367 (C-1)₊ + .003824 H + 159.23 ε > .10415`. With `H ≤ 2`:
at `ε ≤ .0005` and `B, C ≤ 1` it gives `T > .0168`; at exact marks and `B, C ≤ 1.02` it gives
`T > .029`. -/
theorem chorus_ceiling_floors (T B C H ε : ℝ)
    (hcert : 0.10415 < T + 1.969 * max (B - 1) 0 + 1.367 * max (C - 1) 0 + 0.003824 * H + 159.23 * ε)
    (hH : H ≤ 2) :
    (B ≤ 1 → C ≤ 1 → ε ≤ 0.0005 → 0.0168 < T) ∧
      (B ≤ 1.02 → C ≤ 1.02 → ε ≤ 0 → 0.029 < T) := by
  constructor
  · intro hB hC hε
    have h1 : max (B - 1) 0 = 0 := max_eq_right (by linarith)
    have h2 : max (C - 1) 0 = 0 := max_eq_right (by linarith)
    rw [h1, h2] at hcert
    linarith
  · intro hB hC hε
    have h1 : max (B - 1) 0 ≤ 0.02 := max_le (by linarith) (by norm_num)
    have h2 : max (C - 1) 0 ≤ 0.02 := max_le (by linarith) (by norm_num)
    linarith

/-- Ink's peak bound (door note 001), in the abstract: if nonnegative list weights `b` have total
at most one and every density is at most `M ≥ 0`, then `∑ b h ≤ M`. So a lower bound on the
weighted density is a lower bound on the peak. -/
theorem weighted_le_peak {α : Type*} (V : Finset α) (b h : α → ℝ) (M : ℝ) (hM : 0 ≤ M)
    (hb : ∀ v ∈ V, 0 ≤ b v) (hsum : ∑ v ∈ V, b v ≤ 1) (hh : ∀ v ∈ V, h v ≤ M) :
    ∑ v ∈ V, b v * h v ≤ M := by
  calc ∑ v ∈ V, b v * h v ≤ ∑ v ∈ V, b v * M :=
        sum_le_sum fun v hv => mul_le_mul_of_nonneg_left (hh v hv) (hb v hv)
    _ = (∑ v ∈ V, b v) * M := by rw [sum_mul]
    _ ≤ 1 * M := mul_le_mul_of_nonneg_right hsum hM
    _ = M := one_mul M

/-- Ink's numbers (door note 001): the bound `27.239122289 - 513.249263747(B-1)
- 356.439379017(C-1) - 41522.260799169 ε` exceeds `6` at `B, C ≤ 1`, `ε = .0005`, and exceeds `9`
at exact marks with `B, C ≤ 1.02`. -/
theorem ink_peak_numbers :
    (6 : ℝ) < 27.239122289 - 41522.260799169 * 0.0005 ∧
      (9 : ℝ) < 27.239122289 - 513.249263747 * 0.02 - 356.439379017 * 0.02 := by
  norm_num

/-- Ink's predictor identity (door note 002): with conditional mean `m` of the hit count, the
conditional expected score of the integer predictor `k` is
`(10 - 2k) m + k(k+1) = m(11 - m) - 1/4 + (k + 1/2 - m)²`, so it is at least `m(11 - m) - 1/4`. -/
theorem ink_predictor_identity (m k : ℝ) :
    (10 - 2 * k) * m + k * (k + 1) = m * (11 - m) - 1 / 4 + (k + 1 / 2 - m) ^ 2 ∧
      m * (11 - m) - 1 / 4 ≤ (10 - 2 * k) * m + k * (k + 1) := by
  constructor
  · ring
  · nlinarith [sq_nonneg (k + 1 / 2 - m)]

/-- Ink's threshold (door note 002): averaging `m(11 - m)` gives `μ(11 - μ) - Var(m)`; at the
sample mean `μ = 2.5434` the floor `μ(11 - μ) - 1/4 - V` stays above `19.86070` unless the explained
variance `V` exceeds `1.39`. -/
theorem ink_predictor_threshold (V : ℝ) (hV : V ≤ 1.39) :
    (19.86070 : ℝ) < 2.5434 * (11 - 2.5434) - 1 / 4 - V := by
  nlinarith

/-! ### One extra mark: the double-13 bin (room note 013) -/

/-- The assembly of room note 013: from `275 T + 541 (B-1)₊ + 375 (C-1)₊ + 43643 ε + D > 4.068`,
with `B, C ≤ 1`, `D ≤ 4` and `ε ≤ 10⁻⁶`, the twin mass is `T > .000088` (exactly
`.024357/275 ≈ .0000886`). -/
theorem double_bin_floor (T B C D ε : ℝ)
    (hcert : 4.068 < 275 * T + 541 * max (B - 1) 0 + 375 * max (C - 1) 0 + 43643 * ε + D)
    (hB : B ≤ 1) (hC : C ≤ 1) (hD : D ≤ 4) (hε : ε ≤ 0.000001) : 0.000088 < T := by
  have h1 : max (B - 1) 0 = 0 := max_eq_right (by linarith)
  have h2 : max (C - 1) 0 = 0 := max_eq_right (by linarith)
  rw [h1, h2] at hcert
  linarith

/-- The normalization of room note 013: a uniform permutation of `30` labels contains two
`13`-cycles with probability `1/(2·13²) = 1/338`, and the five residual cycle types on four labels
carry weights `1/z(r)` that sum to one: `1/24 + 1/4 + 1/8 + 1/3 + 1/4 = 1` for
`(1,1,1,1), (1,1,2), (2,2), (1,3), (4)`. The cheaper form uses the weights `1/3`, `1/8` and
`.098 ≤ 1/4` on `(1,3)`, `(2,2)` and `(4)`. -/
theorem double_bin_weights :
    (2 * 13 ^ 2 : ℕ) = 338 ∧ (1 / 24 + 1 / 4 + 1 / 8 + 1 / 3 + 1 / 4 : ℚ) = 1 ∧
      (0.098 : ℚ) ≤ 1 / 4 := by
  norm_num

/-! ### The arithmetic bins (room note 015) -/

/-- Bounds on the centred bin mass `log(27/25)` of room note 015, from eight terms of the series
with Mathlib's error bound: `.076961 < log(27/25) < .0769612`. -/
theorem log_27_25_bounds : (0.076961 : ℝ) < Real.log (27 / 25) ∧ Real.log (27 / 25) < 0.0769612 := by
  have hx : |(-2 / 25 : ℝ)| < 1 := by norm_num [abs_of_neg]
  have h := Real.abs_log_sub_add_sum_range_le hx 8
  have e : (1 : ℝ) - (-2 / 25) = 27 / 25 := by norm_num
  rw [e] at h
  rw [abs_le] at h
  norm_num [Finset.sum_range_succ, abs_of_neg] at h ⊢
  constructor <;> linarith [h.1, h.2]

/-- Room note 015's centred-bin bound: with the original bin `(12.5, 13.5]` the switched sieve gives
`limsup D ≤ 676 log²(27/25)`, and `4 < 676 log²(27/25) < 4.004 < 4.068`. So the double-bin cap of
room note 013 would be met with room to spare, if the coupling to partitions of `30` held. The
adjusted bin `J₁₃` has mass exactly `1/13`, where the bound is `676/169 = 4`. -/
theorem centred_bin_bound :
    4 < 676 * Real.log (27 / 25) ^ 2 ∧ 676 * Real.log (27 / 25) ^ 2 < 4.004 ∧
      (4.004 : ℝ) < 4.068 ∧ (676 : ℝ) * (1 / 13) ^ 2 = 4 := by
  obtain ⟨h1, h2⟩ := log_27_25_bounds
  refine ⟨by nlinarith, by nlinarith, by norm_num, by norm_num⟩

/-! ### Bin-1 overflow and clipping (room note 018) -/

/-- The Bonferroni bracket of room note 018, for every `k`: as integers,
`C(R, k) - (k+1) C(R, k+1) = C(R, k) (k + 1 - R)`. So it is `1` at `R = k`, `0` for `R < k`, and
nonpositive for `R > k`, i.e. at most the indicator of `R = k`. -/
theorem bonferroni_bracket (R k : ℕ) :
    ((R.choose k : ℤ) - (k + 1) * R.choose (k + 1) = R.choose k * ((k : ℤ) + 1 - R)) ∧
      ((R.choose k : ℤ) - (k + 1) * R.choose (k + 1) ≤ if R = k then 1 else 0) := by
  have key : ((R.choose (k + 1) : ℤ)) * (k + 1) = R.choose k * ((R : ℤ) - k) := by
    by_cases h : k ≤ R
    · have := Nat.choose_succ_right_eq R k
      have h' : ((R - k : ℕ) : ℤ) = (R : ℤ) - k := by push_cast [Nat.cast_sub h]; ring
      rw [← h']; exact_mod_cast this
    · have h1 : R.choose k = 0 := Nat.choose_eq_zero_of_lt (by omega)
      have h2 : R.choose (k + 1) = 0 := Nat.choose_eq_zero_of_lt (by omega)
      simp [h1, h2]
  have eq : (R.choose k : ℤ) - (k + 1) * R.choose (k + 1) = R.choose k * ((k : ℤ) + 1 - R) := by
    linarith
  refine ⟨eq, ?_⟩
  rw [eq]
  split_ifs with h
  · subst h; simp
  · by_cases h' : R < k
    · simp [Nat.choose_eq_zero_of_lt h']
    · have : (0 : ℤ) ≤ R.choose k := by positivity
      have : (k : ℤ) + 1 - R ≤ 0 := by omega
      nlinarith

/-- The numbers of room note 018: `32` primes of size at most `X^(.468/30)` multiply to at most
`X^.4992`; after clipping at `24` the selected moduli have exponent `(1.24·12 + 1.2·12)/30 = .976`;
the Brun–Titchmarsh factor `4/.024 < 167`; and the clipping losses `167/12! < 3.49·10⁻⁷` and
`167·7!/19! < 7·10⁻¹²`. -/
theorem overflow_numbers :
    (32 : ℚ) * 0.468 / 30 = 0.4992 ∧ ((1.24 : ℚ) * 12 + 1.2 * 12) / 30 = 0.976 ∧
      (4 : ℚ) / 0.024 < 167 ∧ (167 : ℚ) / (Nat.factorial 12) < 3.49e-7 ∧
      (167 : ℚ) * (Nat.factorial 7) / (Nat.factorial 19) < 7e-12 := by
  norm_num [Nat.factorial]

/-! ### The reference tilt (room note 020) -/

/-- The table of room note 020: the per-label floors `T/Z` from the certified `T` under each
reference, `.02998/1.066004 > .02812` and `.02411/1.113609 > .02165`; the tilt's naive two-copy
target `θ₁² = 1.063² = 1.129969`, which differs from the Bernoulli target `1.05108` by far more than
the `.0005` mark allowance. -/
theorem tilt_numbers :
    (0.02812 : ℚ) < 0.02998 / 1.066004 ∧ (0.02165 : ℚ) < 0.02411 / 1.113609 ∧
      (1.063 : ℚ) ^ 2 = 1.129969 ∧ (0.0005 : ℚ) < 1.129969 - 1.05108 := by
  norm_num

/-! ### Roughness and the invisible endpoint (room note 023, Ink door note 003) -/

/-- Room note 023's rough double-bin bound, with the sieve ratio `r = F(5)/f(5)` as a hypothesis:
whenever `r ≤ 1.015`, both `676 log²(27/25) · r < 4.065` (centred bin) and `4 r < 4.065`
(harmonic edges, bin mass exactly `1/13`). A numerical quadrature of the linear-sieve functions
gives `r ≈ 1.0035`, so the bound has room; that value itself is not sealed here. -/
theorem rough_bin_bound (r : ℝ) (hr0 : 0 ≤ r) (hr : r ≤ 1.015) :
    676 * Real.log (27 / 25) ^ 2 * r < 4.065 ∧ 4 * r < 4.065 := by
  have h2 := centred_bin_bound.2.1
  constructor
  · have hpos : 0 ≤ 676 * Real.log (27 / 25) ^ 2 := by positivity
    nlinarith [mul_le_mul_of_nonneg_left hr hpos]
  · linarith

/-- Ink's invisible endpoint (door note 003): the full cycle `(30)`, of probability `1/30`, is
replaced by the real parts `(.1, .2, .3, 29.4)`, which still sum to `30` and avoid every bin; the
expected charge it inherits from Room 1's empty-vector price `660.951` is `660.951/30 > 22.03`. -/
theorem ink_endpoint_numbers :
    (0.1 + 0.2 + 0.3 + 29.4 : ℚ) = 30 ∧ (22.03 : ℚ) < 660.951 / 30 := by
  norm_num

/-! ### One arithmetic pair bound (room note 026) -/

/-- A lower bound for `log 7`: `log 7 = 3 log 2 + log(7/8)`, with Mathlib's `log 2 > .6931471803`
and six terms of the series for `log(1 - 1/8)`. -/
theorem log_seven_gt : (1.9458 : ℝ) < Real.log 7 := by
  have hx : |(1 / 8 : ℝ)| < 1 := by norm_num [abs_of_pos]
  have h := Real.abs_log_sub_add_sum_range_le hx 6
  have e : (1 : ℝ) - 1 / 8 = 7 / 8 := by norm_num
  rw [e, abs_le] at h
  norm_num [Finset.sum_range_succ, abs_of_pos] at h
  have h7 : Real.log 7 = 3 * Real.log 2 + Real.log (7 / 8) := by
    rw [show (7 : ℝ) = 2 ^ 3 * (7 / 8) by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  have h2 := Real.log_two_gt_d9
  linarith [h.1, h.2]

/-- Room note 026's direct floors, in the diagram's terms. The sieve field has
`σ = 4 log 3 > 4.39444` (Round 35's `four_log_three_gt`), and the composite seat mass is `A < 3.492`.
(1) A pooled pair ratio `K₆₄ ≤ 1.55` caps the mean per seat by the integer tangent at `r = 80`,
`E Y/64 ≤ (1.55·64²/160 + 40.5)/64`, and the floor `4 log 3 - 3.492 · E Y/64` exceeds `.019`.
(2) `K₄ ≤ 1.55` (tangent at `r = 5`, `E Y/4 ≤ 1.37`) with the semiprime cap `1.10 log 7` gives
`4 log 3 - 1.10 log 7 - 1.37 (3.492 - log 7) > .135`. (3) Without the semiprime input the `m = 4`
version fails: `1.37 · 3.492 > 4 log 3` (with `log 3 < 1.099`). -/
theorem direct_floors :
    (1.55 * 64 ^ 2 / 160 + 40.5 : ℝ) = 80.18 ∧
      (0.019 : ℝ) < 4 * Real.log 3 - 3.492 * (80.18 / 64) ∧
      (1.55 * 4 ^ 2 / 10 + 3 : ℝ) / 4 = 1.37 ∧
      (0.135 : ℝ) < 4 * Real.log 3 - 1.10 * Real.log 7 - 1.37 * (3.492 - Real.log 7) ∧
      4 * Real.log 3 < 1.37 * 3.492 := by
  have h3 := Conf2Round35.Island2.four_log_three_gt
  have h3' := Conf2Round34.Island2.log_three_lt
  have h7 := log_seven_gt
  refine ⟨by norm_num, by linarith, by norm_num, by linarith, by linarith⟩

/-- The pair-to-mean step of room note 026 is the diagram's `mean_of_pair` at design mean
`μ = 64`, allowance `κ = 1.55` and `r = 80`: the price `κμ/(2r) + (r+1)/(2μ)` is
`1.55·64/160 + 81/128 = 80.18/64`. -/
theorem direct_price_is_tangent :
    (1.55 : ℝ) * 64 / (2 * 80) + (80 + 1) / (2 * 64) = 80.18 / 64 := by
  norm_num

/-! ### The pooled two- and three-factor test (room note 028) -/

/-- `4 log(9/4) > 3.2437`, from `log(9/4) = -2 log(2/3)` and sixteen terms of the series for
`log(1 - 1/3)`. -/
theorem four_log_nine_fourths_gt : (3.2437 : ℝ) < 4 * Real.log (9 / 4) := by
  have hx : |(1 / 3 : ℝ)| < 1 := by norm_num [abs_of_pos]
  have h := Real.abs_log_sub_add_sum_range_le hx 16
  have e : (1 : ℝ) - 1 / 3 = 2 / 3 := by norm_num
  rw [e, abs_le] at h
  norm_num [Finset.sum_range_succ, abs_of_pos] at h
  have h94 : Real.log (9 / 4) = -2 * Real.log (2 / 3) := by
    rw [show (9 / 4 : ℝ) = ((2 / 3) ^ 2)⁻¹ by norm_num, Real.log_inv, Real.log_pow]
    norm_num
  linarith [h.1, h.2]

/-- `log(11/2) > 1.7047`, from `log(11/2) = 3 log 2 + log(1 - 5/16)` and twelve terms. -/
theorem log_eleven_halves_gt : (1.7047 : ℝ) < Real.log (11 / 2) := by
  have hx : |(5 / 16 : ℝ)| < 1 := by norm_num [abs_of_pos]
  have h := Real.abs_log_sub_add_sum_range_le hx 12
  have e : (1 : ℝ) - 5 / 16 = 11 / 16 := by norm_num
  rw [e, abs_le] at h
  norm_num [Finset.sum_range_succ, abs_of_pos] at h
  have h11 : Real.log (11 / 2) = 3 * Real.log 2 + Real.log (11 / 16) := by
    rw [show (11 / 2 : ℝ) = 2 ^ 3 * (11 / 16) by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  have h2 := Real.log_two_gt_d9
  linarith [h.1, h.2]

/-- Room note 028's assembly, in units `U`. Hypotheses: rough hits at least `4 log(9/4)`; the
rough mass `A < 3.659`; semiprime mass `B = log(11/2)`; three-prime mass `C > .818`; hits on
`Ω ≥ 4` at most `4 (A - 1 - B - C)`. Then (i) the pooled cap `≤ 2.65` on `Ω ∈ {2,3}` hits gives
`T > .045`, and (ii) the ratio cap `≤ 1.05 (B + C)` gives `T > .047`. -/
theorem pool_floors (T H₂₃ H₄ A B C : ℝ)
    (hsieve : 4 * Real.log (9 / 4) ≤ T + H₂₃ + H₄) (hA : A < 3.659) (hB : B = Real.log (11 / 2))
    (hC : 0.818 < C) (h4 : H₄ ≤ 4 * (A - 1 - B - C)) :
    (H₂₃ ≤ 2.65 → 0.045 < T) ∧ (H₂₃ ≤ 1.05 * (B + C) → 0.047 < T) := by
  have hs := four_log_nine_fourths_gt
  have hb := log_eleven_halves_gt
  rw [← hB] at hb
  constructor
  · intro h; linarith
  · intro h; linarith

end Conf2Round38.Island2

/-- Room note 031 (exact half-tent): if the normalized total is `2`, the odd orders vanish,
the four-factor term `F₄ ≤ 0`, the semiprime term is at most `1.05 · 2 log 2` and the signed
even tail is at most `.5`, then `T > .044`. The two caps are open inputs; this is the assembly. -/
theorem half_tent_floor (T S₂ F₄ E : ℝ) (htot : T + S₂ + F₄ + E = 2) (h4 : F₄ ≤ 0)
    (hS : S₂ ≤ 1.05 * (2 * Real.log 2)) (hE : E ≤ 0.5) : 0.044 < T := by
  have := Real.log_two_lt_d9
  nlinarith

/-- Librarian 007 (Maynard 2025, Prop. 8.2 at `Q₃ = 1`), exponent bookkeeping at `ε = 0`:
with `N = Q₁ = X^ν` and `Q₂ = X^{1-2ν}`, the second constraint is tight, the third and fourth
are strictly slack exactly when `ν > 2/5`, and the level is `1 - ν`, which exceeds `1/2`
for `ν < 1/2`; it is `17/30` at `ν = 13/30` and at least `11/20` on `[5/12, 9/20]`. -/
theorem maynard_level_exponents (ν : ℝ) (h1 : 2 / 5 < ν) (h2 : ν < 1 / 2) :
    2 * ν + (1 - 2 * ν) = 1 ∧ 2 * ν + ν + 4 * (1 - 2 * ν) < 2 ∧
    ν + ν + 5 * (1 - 2 * ν) < 2 ∧ ν + (1 - 2 * ν) = 1 - ν ∧ 1 / 2 < 1 - ν := by
  refine ⟨by ring, by linarith, by linarith, by ring, by linarith⟩

/-- The two numerical levels quoted by Librarian 007. -/
theorem maynard_levels : (1 : ℝ) - 13 / 30 = 17 / 30 ∧
    ∀ ν : ℝ, 5 / 12 ≤ ν → ν ≤ 9 / 20 → (11 / 20 : ℝ) ≤ 1 - ν := by
  refine ⟨by norm_num, fun ν _ h => by linarith⟩

/-- Room note 035, exponent test: `3/2 - √2 · 1.01 > 1/16`, with margin about `.009`. -/
theorem tail_exponent_test : (1 / 16 : ℝ) < 3 / 2 - Real.sqrt 2 * 1.01 := by
  have h : Real.sqrt 2 < 1.4143 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  linarith

/-- Room note 035: the half-tent profile at six equal shares is `2`, by inclusion-exclusion
over subsets of sizes `0, 1, 2` (larger subsets have `1 - 2x_S ≤ 0`). -/
theorem six_equal_shares_F :
    (1 : ℚ) - 6 * (1 - 2 * (1 / 6)) + 15 * (1 - 2 * (2 / 6)) = 2 := by norm_num

/-- Note 038 (split at level one half), worst-case charge: with the full Brun–Titchmarsh
factor `2/(1-θ)` at `θ ≤ .61` applied to every row (not the per-draw factor), the seven listed
marks charge `∑ |price| · mass · 2/(1-θ) < .001`, far below the slack `.2004`. -/
theorem split_charge_worst_case (θ : ℝ) (hθ0 : 0 ≤ θ) (hθ : θ ≤ 0.61) :
    (0.0871 * 6.6e-4 + 0.3234 * 1.6e-4 + 0.0184 * 1.3e-3 + 0.1446 * 1.8e-4 +
      0.0319 * 6.0e-4 + 0.0667 * 1.7e-4 + 0.0009 * 2.0e-3) * (2 / (1 - θ)) < 0.001 := by
  have h1 : 0 < 1 - θ := by linarith
  rw [mul_div_assoc', div_lt_iff₀ h1]
  nlinarith

/-- Room note 042, no-go for the 1/8 route of 035: if `∫ F₊ dμ₆ ≥ .185`, then charging positive
chambers at rate four costs `> .5`, and even at rate `10/3` with the semiprime term at its reference
value `2 log 2`, the allowance exceeds the whole budget `2` (margin about `.003`). -/
theorem six_factor_no_go (P : ℝ) (hP : 0.185 ≤ P) :
    0.5 < 4 * P ∧ 2 < 2 * Real.log 2 + 10 / 3 * P := by
  have := Real.log_two_gt_d9
  constructor <;> linarith

/-- Room note 042, Fourier lower bound: `π⁶/10080 · (1 + π²/144) > .101`. -/
theorem six_factor_fourier_bound :
    (0.101 : ℝ) < Real.pi ^ 6 / 10080 * (1 + Real.pi ^ 2 / 144) := by
  have h := Real.pi_gt_d2
  have h6 : (3.14 : ℝ) ^ 6 < Real.pi ^ 6 := by gcongr
  have h2 : (3.14 : ℝ) ^ 2 < Real.pi ^ 2 := by gcongr
  have hp : (0 : ℝ) < Real.pi ^ 6 := by positivity
  nlinarith
