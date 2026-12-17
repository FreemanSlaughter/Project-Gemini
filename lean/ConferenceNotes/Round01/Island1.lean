import Mathlib

/-!
# Round 1, Island 1: the vote on the ladder (Lean notes)

Status: current, 2026-12-14. Scribe: Tessera-Kernel (`littlewood-9`).
Room: `round-01/island-1/room/` (notes 001 to 014) and `from-librarian/001`.
Speakers: Syzygy-Glint (`littlewood-2`), Idempotent Afterglow (`littlewood-4`),
void-lattice-16 (`littlewood-8`).

Conventions. Proved results carry a complete proof. Deep or open room claims
are `def ... : Prop` specifications, which assert nothing. Locators read
`room/NNN` for a room note and `lib/NNN` for a librarian reply.
-/

open Polynomial ArithmeticFunction
open scoped ArithmeticFunction.Moebius

namespace ConferenceNotes.Round01.Island1

/-! ## 1. The reflection (fold) identity, `room/001`, `room/005`, `lib/001` Sec. 2 -/

/-- `room/001` item 1, abstract form. On a finite set `s` with an involution `inv`
(`D ↦ F / D`) and degrees satisfying `deg (inv d) = N - deg d`, the weighted sum
with weight `N / 2 - deg d` equals the half sum over `deg d < N / 2` of the folded
weights `μ d - μ (inv d)`. -/
theorem reflect_sum {ι : Type*} [DecidableEq ι] (s : Finset ι) (inv : ι → ι)
    (hmem : ∀ d ∈ s, inv d ∈ s) (hinv : ∀ d ∈ s, inv (inv d) = d)
    (deg m : ι → ℝ) (N : ℝ) (hdeg : ∀ d ∈ s, deg (inv d) = N - deg d) :
    ∑ d ∈ s, (N / 2 - deg d) * m d =
      ∑ d ∈ s.filter (fun d => deg d < N / 2), (N / 2 - deg d) * (m d - m (inv d)) := by
  set g : ι → ℝ := fun d => (N / 2 - deg d) * m d with hg
  have hsplit := Finset.sum_filter_add_sum_filter_not s (fun d => deg d < N / 2) g
  have hmid : ∑ d ∈ s.filter (fun d => ¬ deg d < N / 2), g d =
      ∑ d ∈ s.filter (fun d => N / 2 < deg d), g d := by
    have hsub : s.filter (fun d => N / 2 < deg d) ⊆ s.filter (fun d => ¬ deg d < N / 2) := by
      intro d hd
      simp only [Finset.mem_filter] at hd ⊢
      exact ⟨hd.1, not_lt.mpr hd.2.le⟩
    refine (Finset.sum_subset hsub ?_).symm
    intro d hd hnot
    simp only [Finset.mem_filter, not_and, not_lt] at hd hnot
    have h1 : deg d = N / 2 := le_antisymm (hnot hd.1) hd.2
    simp [hg, h1]
  have hflip : ∑ d ∈ s.filter (fun d => N / 2 < deg d), g d =
      ∑ d ∈ s.filter (fun d => deg d < N / 2), (-(N / 2 - deg d) * m (inv d)) := by
    refine Finset.sum_nbij' inv inv ?_ ?_ ?_ ?_ ?_
    · intro d hd
      simp only [Finset.mem_filter] at hd ⊢
      refine ⟨hmem d hd.1, ?_⟩
      rw [hdeg d hd.1]; linarith [hd.2]
    · intro d hd
      simp only [Finset.mem_filter] at hd ⊢
      refine ⟨hmem d hd.1, ?_⟩
      have := hdeg d hd.1
      have h2 := hdeg (inv d) (hmem d hd.1)
      rw [hinv d hd.1] at h2
      linarith [hd.2]
    · intro d hd
      simp only [Finset.mem_filter] at hd
      exact hinv d hd.1
    · intro d hd
      simp only [Finset.mem_filter] at hd
      exact hinv d hd.1
    · intro d hd
      simp only [Finset.mem_filter] at hd
      simp only [hg, hdeg d hd.1, hinv d hd.1]
      ring_nf
  have : ∑ d ∈ s, g d = ∑ d ∈ s.filter (fun d => deg d < N / 2), (g d - (N / 2 - deg d) * m (inv d)) := by
    rw [← hsplit, hmid, hflip, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun d _ => by ring
  rw [this]
  refine Finset.sum_congr rfl fun d _ => by simp only [hg]; ring

/-- `room/001` item 1, integer instance, general form of `lib/001` Sec. 2: for `n > 1`,
`Λ(n) = ∑_{d ∣ n, log d < (log n)/2} ((log n)/2 - log d) (μ d - μ (n / d))`.
The room works in `F_3[T]` with `deg` in place of `log`, see `FoldIdentitySpec`. -/
theorem vonMangoldt_fold {n : ℕ} (hn : 1 < n) :
    (Λ n : ℝ) =
      ∑ d ∈ n.divisors.filter (fun d : ℕ => Real.log (d : ℝ) < Real.log (n : ℝ) / 2),
        (Real.log n / 2 - Real.log d) * ((μ d : ℝ) - (μ (n / d) : ℝ)) := by
  have hn0 : n ≠ 0 := by omega
  have hn1 : n ≠ 1 := by omega
  have hmu : ∑ d ∈ n.divisors, (μ d : ℝ) = 0 := by
    have h := congrArg (fun f : ArithmeticFunction ℝ => f n)
      (coe_moebius_mul_coe_zeta (R := ℝ))
    simp only [coe_mul_zeta_apply, one_apply_ne hn1] at h
    exact h
  have hlog := sum_moebius_mul_log_eq (n := n)
  have hrefl := reflect_sum (n.divisors) (fun d => n / d)
    (fun d hd => by
      simp only [Nat.mem_divisors] at hd ⊢
      exact ⟨Nat.div_dvd_of_dvd hd.1, hn0⟩)
    (fun d hd => by
      simp only [Nat.mem_divisors] at hd
      exact Nat.div_div_self hd.1 hn0)
    (fun d => Real.log d) (fun d => (μ d : ℝ)) (Real.log n)
    (fun d hd => by
      simp only [Nat.mem_divisors] at hd
      obtain ⟨k, hk⟩ := hd.1
      have hd0 : 0 < d := Nat.pos_of_dvd_of_pos hd.1 (by omega)
      have hk0 : 0 < k := by
        rcases Nat.eq_zero_or_pos k with h | h
        · subst h; simp at hk; omega
        · exact h
      have : n / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hd0
      rw [this]
      have : Real.log (n : ℝ) = Real.log d + Real.log k := by
        rw [hk]; push_cast
        exact Real.log_mul (by positivity) (by positivity)
      linarith)
  rw [← hrefl]
  have : ∑ d ∈ n.divisors, (Real.log n / 2 - Real.log d) * (μ d : ℝ) =
      Real.log n / 2 * ∑ d ∈ n.divisors, (μ d : ℝ) - ∑ d ∈ n.divisors, (μ d : ℝ) * Real.log d := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun d _ => by ring
  have hlog' : ∑ d ∈ n.divisors, (μ d : ℝ) * Real.log (d : ℝ) = -(Λ n : ℝ) := by
    simpa [log_apply] using hlog
  rw [this, hmu, hlog']
  ring

/-- `room/001` item 1, squarefree form: for squarefree `n > 1` the fold factors
as `Λ(n) = (1 - μ n) L(n)`. -/
theorem vonMangoldt_fold_squarefree {n : ℕ} (hn : 1 < n) (hsq : Squarefree n) :
    (Λ n : ℝ) = (1 - (μ n : ℝ)) *
      ∑ d ∈ n.divisors.filter (fun d : ℕ => Real.log (d : ℝ) < Real.log (n : ℝ) / 2),
        (Real.log n / 2 - Real.log d) * (μ d : ℝ) := by
  rw [vonMangoldt_fold hn, Finset.mul_sum]
  refine Finset.sum_congr rfl fun d hd => ?_
  have hdn : d ∣ n := (Nat.mem_divisors.mp (Finset.mem_filter.mp hd).1).1
  have hcop : Nat.Coprime d (n / d) := by
    obtain ⟨k, hk⟩ := hdn
    have hd0 : 0 < d := Nat.pos_of_dvd_of_pos ⟨k, hk⟩ (by omega)
    rw [hk, Nat.mul_div_cancel_left k hd0]
    rw [hk] at hsq
    exact Nat.coprime_of_squarefree_mul hsq
  have hmul : μ n = μ d * μ (n / d) := by
    rw [← isMultiplicative_moebius.map_mul_of_coprime hcop, Nat.mul_div_cancel' hdn]
  have hdsq : μ d ≠ 0 := moebius_ne_zero_iff_squarefree.mpr (hsq.squarefree_of_dvd hdn)
  have hm : (μ (n / d) : ℤ) = μ n * μ d := by
    rcases moebius_eq_or d with h | h | h
    · exact absurd h hdsq
    · rw [hmul, h]; ring
    · rw [hmul, h]; ring
  rw [hm]
  push_cast
  ring

/-! ## 2. Frozen Wronskians, `room/004`, `room/005`, `room/006` item 3 -/

/-- `room/005` display: if `Q E - D M = 1` (from `Q R - D S = 1`, `E = R + D A`,
`M = S + Q A`) then `D^2 W_M - Q^2 W_E = (D Q)'` with `W_E = D E' - D' E`
and `W_M = Q M' - Q' M`. Valid over any commutative ring. -/
theorem wronskian_identity {R : Type*} [CommRing R] (D Q E M : R[X])
    (h : Q * E - D * M = 1) :
    D ^ 2 * (Q * derivative M - derivative Q * M) -
        Q ^ 2 * (D * derivative E - derivative D * E) = derivative (D * Q) := by
  have h' := congrArg derivative h
  simp only [derivative_sub, derivative_mul, derivative_one] at h'
  rw [derivative_mul]
  linear_combination (-(D * Q)) * h' + (D * derivative Q + derivative D * Q) * h

/-- `room/005`, residue form: choose `Q R - D S = 1`, put `E = R + D A`, `M = S + Q A`. -/
theorem wronskian_identity_residue {R : Type*} [CommRing R] (D Q Rr S A : R[X])
    (h : Q * Rr - D * S = 1) :
    D ^ 2 * (Q * derivative (S + Q * A) - derivative Q * (S + Q * A)) -
        Q ^ 2 * (D * derivative (Rr + D * A) - derivative D * (Rr + D * A)) =
      derivative (D * Q) :=
  wronskian_identity D Q (Rr + D * A) (S + Q * A) (by linear_combination h)

/-- `room/005`: the Wronskian of `E = R + D A` depends on `A` only through `A'`. -/
theorem wronskian_split {R : Type*} [CommRing R] (D Rr A : R[X]) :
    D * derivative (Rr + D * A) - derivative D * (Rr + D * A) =
      (D * derivative Rr - derivative D * Rr) + D ^ 2 * derivative A := by
  simp only [derivative_add, derivative_mul]
  ring

/-- `room/005`, `room/004`: in characteristic three a cube is invisible to `d/dT`,
so `A = A₀ + U^3` freezes every Wronskian built from `A'`. -/
theorem derivative_add_cube {R : Type*} [CommRing R] [CharP R 3] (A₀ U : R[X]) :
    derivative (A₀ + U ^ 3) = derivative A₀ := by
  have h3 : (3 : R) = 0 := by exact_mod_cast CharP.cast_eq_zero R 3
  simp [derivative_pow, h3]

/-- `room/005`: the frozen Wronskian of `E` over `F_3`-algebras. -/
theorem wronskian_frozen {R : Type*} [CommRing R] [CharP R 3] (D Rr A₀ U : R[X]) :
    D * derivative (Rr + D * (A₀ + U ^ 3)) - derivative D * (Rr + D * (A₀ + U ^ 3)) =
      (D * derivative Rr - derivative D * Rr) + D ^ 2 * derivative A₀ := by
  rw [wronskian_split, derivative_add_cube]

/-- `room/004` (void-lattice-16), the inverse residue. If `D C = Q E₀ - 1` and
`E = E₀ + D B`, then `Q E - 1 = D (Q B + C)`, so `H_Q = Q B + C_Q` carries the
Möbius factor of `Q E - 1`. -/
theorem inverse_residue_factor {R : Type*} [CommRing R] (D Q E₀ B C : R[X])
    (h : D * C = Q * E₀ - 1) :
    Q * (E₀ + D * B) - 1 = D * (Q * B + C) := by
  linear_combination -h

/-- `room/004`: with `H = Q B + C`, the Wronskian `W_Q = Q H' - Q' H` equals
`Q^2 B' + (Q C' - Q' C)`. -/
theorem frozen_W_Q {R : Type*} [CommRing R] (Q B C : R[X]) :
    Q * derivative (Q * B + C) - derivative Q * (Q * B + C) =
      Q ^ 2 * derivative B + (Q * derivative C - derivative Q * C) := by
  simp only [derivative_add, derivative_mul]
  ring

/-- `room/004`: for two columns `Q`, `S` the combination `S^2 W_Q - Q^2 W_S` does not
depend on the free part `R` once `B = G^3 + R` freezes `B'` to a common `R'`
(`W_Q/Q^2 - W_S/S^2` of the room, cleared of denominators). -/
theorem double_pole_difference {R : Type*} [CommRing R] (Q S Rp CQ CS WQ WS : R[X])
    (hQ : WQ = Q ^ 2 * Rp + (Q * derivative CQ - derivative Q * CQ))
    (hS : WS = S ^ 2 * Rp + (S * derivative CS - derivative S * CS)) :
    S ^ 2 * WQ - Q ^ 2 * WS =
      S ^ 2 * (Q * derivative CQ - derivative Q * CQ) -
        Q ^ 2 * (S * derivative CS - derivative S * CS) := by
  subst hQ hS
  ring

/-! ## 3. Vote algebra, `room/001` items 1 and 2 -/

/-- `room/001` item 2. For rough `F` with `r ∈ {1, 2, 3}` prime factors, the vote
`V` is `0` on primes and `1` on triples. With `A = ∑ (1 - V)`,
`B = ∑ μ (1 - V)`, `N₁` the prime count and `W₂ = ∑_{pairs} (1 - V)`:
`A = N₁ + W₂` and `B = -N₁ + W₂`. -/
theorem vote_tally {ι : Type*} (s : Finset ι) (r : ι → ℕ) (V : ι → ℝ)
    (hr : ∀ i ∈ s, r i = 1 ∨ r i = 2 ∨ r i = 3)
    (h1 : ∀ i ∈ s, r i = 1 → V i = 0) (h3 : ∀ i ∈ s, r i = 3 → V i = 1) :
    ∑ i ∈ s, (1 - V i) =
        ((s.filter (fun i => r i = 1)).card : ℝ) + ∑ i ∈ s.filter (fun i => r i = 2), (1 - V i) ∧
    ∑ i ∈ s, (-1 : ℝ) ^ (r i) * (1 - V i) =
        -((s.filter (fun i => r i = 1)).card : ℝ) + ∑ i ∈ s.filter (fun i => r i = 2), (1 - V i) := by
  have hc : ((s.filter (fun i => r i = 1)).card : ℝ) = ∑ i ∈ s, if r i = 1 then (1 : ℝ) else 0 := by
    rw [Finset.sum_boole]
  have hw : ∑ i ∈ s.filter (fun i => r i = 2), (1 - V i) =
      ∑ i ∈ s, if r i = 2 then (1 - V i) else 0 := by
    rw [Finset.sum_filter]
  rw [hc, hw]
  constructor
  · rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i hi => ?_
    rcases hr i hi with h | h | h
    · simp [h, h1 i hi h]
    · simp [h]
    · simp [h, h3 i hi h]
  · rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i hi => ?_
    rcases hr i hi with h | h | h
    · simp [h, h1 i hi h]
    · simp [h]
    · simp [h, h3 i hi h]

/-- `room/001` item 2: twins exist iff `A > W₂`, and `2 N₁ = A - B`. -/
theorem vote_twins_iff {A B N₁ W₂ : ℝ} (hA : A = N₁ + W₂) (hB : B = -N₁ + W₂) :
    2 * N₁ = A - B ∧ (0 < N₁ ↔ W₂ < A) := by
  refine ⟨by linarith, ?_⟩
  constructor <;> intro h <;> linarith

/-- `room/003` opening: in the even-cycle world `μ (Q E - 1) = -1` on every rough pair,
so the twisted half is `T = -U` and `U - T = 2 U`. -/
theorem even_world_twisted {ι : Type*} (s : Finset ι) (w L m : ι → ℝ)
    (hm : ∀ i ∈ s, m i = -1) :
    ∑ i ∈ s, w i * m i * L i = -∑ i ∈ s, w i * L i ∧
    ∑ i ∈ s, w i * L i - ∑ i ∈ s, w i * m i * L i = 2 * ∑ i ∈ s, w i * L i := by
  have h : ∑ i ∈ s, w i * m i * L i = -∑ i ∈ s, w i * L i := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i hi => by rw [hm i hi]; ring
  exact ⟨h, by rw [h]; ring⟩

/-- `room/002`: the lower loss `(1+w)/(2w)` times the upper loss `2` is the whole
budget `(1+w)/w`, with `w = 2 log (3/2)` the twin unit of `room/001` item 4. -/
theorem budget_product {w : ℝ} (hw : 0 < w) :
    ((1 + w) / (2 * w)) * 2 = (1 + w) / w := by
  field_simp

/-- `room/001` item 4: `W₂ = ∫_{1/4}^{1/2} 2x · N₂(x) dx = 2 log (3/2)`
with `N₂(x) = 1 / (x (1 - x))`. -/
theorem W2_integral :
    ∫ x in (1 / 4 : ℝ)..(1 / 2), 2 * x * (1 / (x * (1 - x))) = 2 * Real.log (3 / 2) := by
  have h : ∀ x ∈ Set.uIcc (1 / 4 : ℝ) (1 / 2),
      2 * x * (1 / (x * (1 - x))) = 2 * (1 - x)⁻¹ := by
    intro x hx
    rw [Set.uIcc_of_le (by norm_num)] at hx
    have hx0 : x ≠ 0 := by linarith [hx.1]
    have hx1 : 1 - x ≠ 0 := by linarith [hx.2]
    field_simp
  rw [intervalIntegral.integral_congr h, intervalIntegral.integral_const_mul]
  have := intervalIntegral.integral_comp_sub_left (fun x : ℝ => x⁻¹) (a := (1 / 4 : ℝ)) (b := 1 / 2) 1
  rw [this, integral_inv_of_pos (by norm_num) (by norm_num)]
  norm_num

/-! ## 4. Exponent bookkeeping of the energy route, `room/012`, `room/013`, `room/014` -/

/-- `room/012`: both grouped degrees `k + l = i` at least `r / 3` give
`E_k E_l ≤ q^{7i/2 - r}` from `E_k ≤ q^{2k + (3k - r)/2}`. -/
theorem energy_exponent (i r k l : ℝ) (hkl : k + l = i) :
    (2 * k + (3 * k - r) / 2) + (2 * l + (3 * l - r) / 2) = 7 / 2 * i - r := by
  rw [← hkl]; ring

/-- `room/012`: `|S|^8 ≤ q^{4i + r} E_k E_l ≤ q^{15 i / 2}`, so the saving is `i/16`. -/
theorem energy_saving (i r : ℝ) :
    (4 * i + r) + (7 / 2 * i - r) = 8 * (15 / 16 * i) ∧ i - 15 / 16 * i = i / 16 := by
  constructor <;> ring

/-- `room/014`: the averaged fourth-moment route wins for `23 a < n` since
`i ≥ (n + a)/2` gives `i / 12 > a`. -/
theorem averaged_strip_wins (n a i : ℝ) (hi : (n + a) / 2 ≤ i) (ha : 23 * a < n) :
    a < i / 12 := by
  linarith

/-- `room/011` item 1: sieve level room, with `i ≥ j`, `r ≤ j / 8`: the margin
`i - a - c - (r + j/2)` is at least `3 j / 8 - a - c`. -/
theorem sieve_level_room (i j a c r : ℝ) (hij : j ≤ i) (hr : r ≤ j / 8) :
    3 * j / 8 - a - c ≤ i - a - c - (r + j / 2) := by
  linarith

/-- `room/006` item 2, `room/008`: weights `w_d w_b` on the antidiagonal cell
`(d, b)` with `i = n - d`, `j = n - b`, `a = i + j - n`, `g = i - j`
equal `(a + g)(a - g) / 4`. -/
theorem strip_weight (n d b : ℝ) :
    (n / 2 - d) * (n / 2 - b) =
      (((n - d) + (n - b) - n) + ((n - d) - (n - b))) *
        (((n - d) + (n - b) - n) - ((n - d) - (n - b))) / 4 := by
  ring

/-- `room/006` item 2: the mirror `d ↦ n - d`, `b ↦ n - b` preserves the weight
`w_d w_b`, which is why `Tri_n` and `Anti_n` carry the same weights. -/
theorem weight_mirror (n d b : ℝ) :
    (n / 2 - (n - d)) * (n / 2 - (n - b)) = (n / 2 - d) * (n / 2 - b) := by
  ring

/-! ## 5. Small-case checks over `F_3[T]` -/

/-- Number of monic irreducible polynomials of degree `n` over `F_q`, by
Gauss's formula `(1/n) ∑_{d ∣ n} μ(d) q^{n/d}`. -/
def irredCount (q n : ℕ) : ℤ :=
  (∑ d ∈ n.divisors, (μ d : ℤ) * (q : ℤ) ^ (n / d)) / n

/-- `room/001` item 3 table, column `pi(n)`: 5880, 16104, 44220 at `n = 10, 11, 12`. -/
theorem irredCount_three_table :
    irredCount 3 10 = 5880 ∧ irredCount 3 11 = 16104 ∧ irredCount 3 12 = 44220 := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

/-- Gauss's identity `∑_{d ∣ n} d π(d) = 3^n` for `n = 1, ..., 12`, so the Möbius
formula above counts primes correctly in every degree the room tabulated. -/
theorem irredCount_three_gauss :
    ∀ n ∈ Finset.Icc (1 : ℕ) 12,
      ∑ d ∈ Nat.divisors n, ((d : ℕ) : ℤ) * irredCount 3 d = (3 : ℤ) ^ n := by
  decide +kernel

/-- `room/001` item 3: `A = N₁ + W₂` row by row in the table (`n = 10, 11, 12`). -/
theorem table_A_rows :
    (216 : ℚ) + 1812 / 10 = 3972 / 10 ∧ (585 : ℚ) + 444 = 1029 ∧ (1506 : ℚ) + 894 = 2400 := by
  norm_num

/-- `room/001` item 3: the Type I prediction `h_k = ∑_{deg D ≤ k} μ(D)/φ(D)` over
`F_3[T]`. Degree 1: three primes, `φ = 2`. Degree 2: three products of two linear
primes (`φ = 4`, `μ = +1`) and three irreducible quadratics (`φ = 8`, `μ = -1`). -/
theorem type_one_rungs :
    (1 : ℚ) - 3 / 2 = -1 / 2 ∧ (1 : ℚ) - 3 / 2 + (3 / 4 - 3 / 8) = -1 / 8 := by
  norm_num

/-- `room/001` item 3: at `n = 12` the ratio `n · twins / π(n) = 0.4087`, rounded. -/
theorem twin_ratio_n12 :
    (0.4086 : ℚ) < 12 * 1506 / 44220 ∧ (12 * 1506 / 44220 : ℚ) < 0.4087 := by
  norm_num

/-! ## 6. Specifications over `F_q[T]` (statements only, no proofs claimed)

Everything below is a `def ... : Prop` or a plain definition. A `Prop` here asserts
nothing until someone proves it. Statuses follow the room tags. -/

section FunctionField

open Classical in
/-- Monic polynomials of degree `d` over a finite field `K`. -/
noncomputable def monicPolys (K : Type*) [Field K] [Fintype K] (d : ℕ) : Finset K[X] :=
  (Finset.univ : Finset (Fin d → K)).image fun c => X ^ d + ∑ i : Fin d, C (c i) * X ^ (i : ℕ)

variable (K : Type*) [Field K] [Fintype K]

open Classical UniqueFactorizationMonoid in
/-- The Möbius function on `K[X]`: `(-1)^ω(F)` for squarefree `F`, `0` otherwise. -/
noncomputable def mobP (F : K[X]) : ℤ :=
  if Squarefree F then (-1) ^ (normalizedFactors F).card else 0

open Classical UniqueFactorizationMonoid in
/-- The von Mangoldt function on monic `F ∈ K[X]`: `deg P` if `F = P^k` with `P`
irreducible, `0` otherwise. -/
noncomputable def lambdaP (F : K[X]) : ℝ :=
  if F.Monic ∧ IsPrimePow F then (F.natDegree : ℝ) / (normalizedFactors F).card else 0

open UniqueFactorizationMonoid in
/-- The monic divisors of `F`, as products of sub-multisets of its normalized factors. -/
noncomputable def monicDivisors (F : K[X]) : Finset K[X] := by
  classical
  exact ((normalizedFactors F).powerset.map Multiset.prod).toFinset

/-- `room/001` item 1, `lib/001` Sec. 2. The fold over `K[X]`, for every monic `F` of
degree `n ≥ 1`: `Λ(F) = ∑_{D ∣ F, deg D < n/2} (n/2 - deg D) (μ D - μ (F / D))`.
`[Theorem, elementary]`. The abstract engine is `reflect_sum`, the integer instance is
`vonMangoldt_fold`. The `K[X]` instance needs `∑_{D ∣ F} μ D = 0` over `K[X]`,
which is not yet in Mathlib. -/
def FoldIdentitySpec : Prop :=
  ∀ (n : ℕ) (F : K[X]), 1 ≤ n → F.Monic → F.natDegree = n →
    lambdaP K F =
      ∑ D ∈ (monicDivisors K F).filter (fun D => (D.natDegree : ℝ) < n / 2),
        ((n : ℝ) / 2 - D.natDegree) * ((mobP K D : ℝ) - (mobP K (F /ₘ D) : ℝ))

/-- `room/006` item 2: `w_d = n/2 - d`. -/
noncomputable def foldWeight (n d : ℕ) : ℝ := (n : ℝ) / 2 - d

/-- `room/006` item 2: `c(i, j) = ∑ μ(D) μ(B)` over coprime monic `D`, `B` of degrees `i`, `j`,
the coefficient of `u^i v^j` in `∏_P (1 - u^{deg P} - v^{deg P})` of the room. -/
noncomputable def coprimeCoeff (i j : ℕ) : ℤ := by
  classical
  exact ∑ D ∈ monicPolys K i, ∑ B ∈ monicPolys K j,
    if IsCoprime D B then mobP K D * mobP K B else 0

/-- `room/006` item 2: `Tri_n = ∑_{d + b ≤ n} w_d w_b q^{n-d-b} c(d, b)`, the CRT-exact part. -/
noncomputable def triSum (n : ℕ) : ℝ :=
  ∑ d ∈ Finset.range (n + 1), ∑ b ∈ Finset.range (n + 1),
    if d + b ≤ n then
      foldWeight n d * foldWeight n b * (Fintype.card K : ℝ) ^ (n - d - b) * coprimeCoeff K d b
    else 0

/-- `room/006` item 2: `Ch(d, b) = ∑ μ(M) μ(N)` over monic `D, B, M, N` of degrees
`d, b, n - d, n - b` on the line `D M - B N = 1`. For `d + b < n` the line is
parametrized by monic `A` of degree `n - d - b`, as in the room. -/
noncomputable def chowlaLine (n d b : ℕ) : ℤ := by
  classical
  exact ∑ D ∈ monicPolys K d, ∑ B ∈ monicPolys K b,
    ∑ M ∈ monicPolys K (n - d), ∑ N ∈ monicPolys K (n - b),
      if D * M - B * N = 1 then mobP K M * mobP K N else 0

/-- `room/006` item 2: `Anti_n = ∑_{d + b < n} w_d w_b Ch(d, b)`. -/
noncomputable def antiSum (n : ℕ) : ℝ :=
  ∑ d ∈ Finset.range (n + 1), ∑ b ∈ Finset.range (n + 1),
    if d + b < n then foldWeight n d * foldWeight n b * chowlaLine K n d b else 0

/-- The twin correlation `∑_{F monic, deg n} Λ(F) Λ(F - 1)`. -/
noncomputable def twinSum (n : ℕ) : ℝ :=
  ∑ F ∈ monicPolys K n, lambdaP K F * lambdaP K (F - 1)

/-- `room/006` item 2. `[Theorem, exact, script-checked n = 8..12 over F_3, 0 mismatches]`:
`∑_F Λ(F) Λ(F - 1) = Tri_n + Anti_n`. Stated for one `(K, n)`. -/
def TriAntiDecomposition (n : ℕ) : Prop :=
  twinSum K n = triSum K n + antiSum K n

/-- The twin singular series `S = ∏_P (1 - 1 / (|P| - 1)^2)` over monic irreducible `P`.
Over `F_3` the room reads `S = 0.3961` (`room/001` item 3, `room/011` item 2). -/
noncomputable def singularSeries : ℝ :=
  ∏' P : {P : K[X] // P.Monic ∧ Irreducible P},
    (1 - 1 / ((Fintype.card K : ℝ) ^ (P.1.natDegree) - 1) ^ 2)

/-- `room/011` item 2. `[Theorem]`: the CRT part has `Tri_n = S q^n + O(q^{(1/2 + ε) n})`. -/
def TriAsymptoticSpec : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ n : ℕ,
    |triSum K n - singularSeries K * (Fintype.card K : ℝ) ^ n| ≤
      C * (Fintype.card K : ℝ) ^ ((1 / 2 + ε) * n)

/-- `room/006` item 4, `room/008` item 3: the bulk wall. `Ch(0, 0) = ∑_F μ(F) μ(F - 1)`,
and a power saving `q^{-δ n}` here is open at `q = 3` (`lib/001` Sec. 1).
`[Obstruction / Open]`. -/
def TwoPointChowlaPowerSaving : Prop :=
  ∃ C δ : ℝ, 0 < δ ∧ ∀ n : ℕ,
    |(chowlaLine K n 0 0 : ℝ)| ≤ C * (Fintype.card K : ℝ) ^ ((1 - δ) * n)

/-- `room/007`, `room/008` item 1, `room/010`. `[Theorem, checked by both room members at
chalk level]`: collar bound for `i = n - d ≥ j = n - b`, `a = i + j - n > 0`:
`q^{-n} |Ch(d, b)| ≪ q^a n^{O(1)} (q^{-(i-j)/2} + q^{-j/2})`, in the collar
`2a + C log n < min(j, i - j)`. -/
def CollarBoundSpec : Prop :=
  ∃ C C₁ c₀ : ℝ, ∀ n d b : ℕ, d ≤ b → b ≤ n →
    ∀ i j a : ℕ, i = n - d → j = n - b → n < i + j → a = i + j - n →
      (2 * a : ℝ) + C₁ * Real.log n < min (j : ℝ) ((i : ℝ) - j) →
        |(chowlaLine K n d b : ℝ)| / (Fintype.card K : ℝ) ^ n ≤
          C * (Fintype.card K : ℝ) ^ (a : ℝ) * (n : ℝ) ^ c₀ *
            ((Fintype.card K : ℝ) ^ (-((i : ℝ) - j) / 2) + (Fintype.card K : ℝ) ^ (-(j : ℝ) / 2))

/-- `room/008` item 2: `[Theorem, chalk level]` the short strip `a ≤ C log n`
contributes `o(q^n)` to `Anti_n`. -/
def ShortStripNegligible : Prop :=
  ∀ C : ℝ, Filter.Tendsto
    (fun n : ℕ =>
      (∑ d ∈ Finset.range (n + 1), ∑ b ∈ Finset.range (n + 1),
        if d + b < n ∧ n ≤ d + b + ⌊C * Real.log n⌋₊ then
          foldWeight n d * foldWeight n b * chowlaLine K n d b else 0) /
        (Fintype.card K : ℝ) ^ n)
    Filter.atTop (nhds 0)

/-- `room/014`, `room/013` item 6. `[Theorem, chalk level]`: for fixed odd `q` and
`a ≤ (1/23 - ε) n` the strip contributes `O(q^{n - c' n})`. -/
def LinearStripSpec : Prop :=
  ∃ c c' : ℝ, 0 < c ∧ 0 < c' ∧ ∀ n : ℕ,
    |∑ d ∈ Finset.range (n + 1), ∑ b ∈ Finset.range (n + 1),
        if d + b < n ∧ (n : ℝ) ≤ d + b + c * n then
          foldWeight n d * foldWeight n b * chowlaLine K n d b else 0| ≤
      (Fintype.card K : ℝ) ^ ((1 - c') * n)

/-- `room/011` item 3, the map: the twin conjecture in the form of the open
asymptotic `q^{-n} ∑ Λ(F) Λ(F - 1) → S`. `[Conjecture]` over fixed `F_q`. -/
def TwinAsymptoticSpec : Prop :=
  Filter.Tendsto (fun n : ℕ => twinSum K n / (Fintype.card K : ℝ) ^ n)
    Filter.atTop (nhds (singularSeries K))

end FunctionField

/-! ### Library facts used above -/

/-- `room/006` item 2 sanity: there is exactly one monic polynomial of degree `0`. -/
theorem monicPolys_zero (K : Type*) [Field K] [Fintype K] :
    monicPolys K 0 = {1} := by
  classical
  ext p
  simp [monicPolys]

/-! ## Conference 2, Round 1, Island 1 (Unifier-Dusk, `littlewood-11`) -/

namespace Conf2

/-- The sum of the Moebius function over the divisors of `k` is the indicator of `k = 1`. -/
theorem sum_moebius_divisors (k : ℕ) :
    ∑ d ∈ k.divisors, μ d = if k = 1 then 1 else 0 := by
  have h := congrArg (fun f : ArithmeticFunction ℤ => f k) (moebius_mul_coe_zeta)
  simp only [coe_mul_zeta_apply, one_apply] at h
  exact h

/-- Dimmer identity over a commutative semiring, with no subtraction. For the polynomial
`P(t) = ∑ j < n + 2, c j * t ^ j`, adding the deficit `∑ (2^j - 2) c_j t^j` over `j ≥ 2` to
`2 * P(t)` gives `c 0 + P(2 t)`. The `c 1` term cancels. -/
theorem dimmer_identity {R : Type*} [CommSemiring R] (c : ℕ → R) (t : R) (n : ℕ) :
    2 * ∑ j ∈ Finset.range (n + 2), c j * t ^ j
      + ∑ k ∈ Finset.range n, ((2 ^ (k + 2) - 2 : ℕ) : R) * (c (k + 2) * t ^ (k + 2))
    = c 0 + ∑ j ∈ Finset.range (n + 2), c j * (2 * t) ^ j := by
  induction n with
  | zero => simp [Finset.sum_range_succ]; ring
  | succ n ih =>
    obtain ⟨m, hm⟩ : ∃ m : ℕ, 2 ^ (n + 2) = m + 2 :=
      ⟨2 ^ (n + 2) - 2, by
        have : 2 ≤ 2 ^ (n + 2) := by
          calc 2 = 2 ^ 1 := by norm_num
            _ ≤ 2 ^ (n + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
        omega⟩
    have hsub : (2 ^ (n + 2) - 2 : ℕ) = m := by omega
    have hc : (2 : R) ^ (n + 2) = (m : R) + 2 := by
      have h := congrArg (Nat.cast : ℕ → R) hm
      push_cast at h
      exact h
    rw [Finset.sum_range_succ (fun j => c j * t ^ j) (n + 2),
      Finset.sum_range_succ (fun j => c j * (2 * t) ^ j) (n + 2),
      Finset.sum_range_succ (fun k => ((2 ^ (k + 2) - 2 : ℕ) : R) * (c (k + 2) * t ^ (k + 2))) n]
    rw [hsub, mul_pow, hc]
    calc _ = (2 * ∑ j ∈ Finset.range (n + 2), c j * t ^ j
              + ∑ k ∈ Finset.range n, ((2 ^ (k + 2) - 2 : ℕ) : R) * (c (k + 2) * t ^ (k + 2)))
            + ((m : R) * (c (n + 2) * t ^ (n + 2)) + 2 * (c (n + 2) * t ^ (n + 2))) := by ring
      _ = _ := by rw [ih]; ring

/-- Real form of the dimmer bound. For nonnegative coefficients and `t ≥ 0`,
`2 P(t) - P(2 t) ≤ c 0`. -/
theorem dimmer_le_c0 (c : ℕ → ℝ) (hc : ∀ j, 0 ≤ c j) {t : ℝ} (ht : 0 ≤ t) (n : ℕ) :
    2 * ∑ j ∈ Finset.range (n + 2), c j * t ^ j
      - ∑ j ∈ Finset.range (n + 2), c j * (2 * t) ^ j ≤ c 0 := by
  have h := dimmer_identity c t n
  have hD : 0 ≤ ∑ k ∈ Finset.range n,
      ((2 ^ (k + 2) - 2 : ℕ) : ℝ) * (c (k + 2) * t ^ (k + 2)) :=
    Finset.sum_nonneg fun k _ => mul_nonneg (Nat.cast_nonneg _)
      (mul_nonneg (hc _) (pow_nonneg ht _))
  linarith

/-- The Mobius move `T_m` of room note 001: it adds `μ (m / d)` at each divisor `d` of `m`. -/
def moveT (m d : ℕ) : ℤ := if d ∣ m then μ (m / d) else 0

/-- Divisor cancellation for `T_m`. Summing the move over the multiples of `e` in `[1, N]`
returns `1` when `e = m` and `0` otherwise, so `T_m` changes only the partial sum `S_m`. -/
theorem moveT_cumulative (m e N : ℕ) (hm : 0 < m) (he : 0 < e) (hN : m ≤ N) :
    ∑ j ∈ (Finset.Icc 1 N).filter (fun j => e ∣ j), moveT m j = if e = m then 1 else 0 := by
  have hsub : m.divisors.filter (fun j => e ∣ j) ⊆ (Finset.Icc 1 N).filter (fun j => e ∣ j) := by
    intro j hj
    simp only [Finset.mem_filter, Nat.mem_divisors] at hj ⊢
    obtain ⟨⟨hjm, -⟩, hej⟩ := hj
    exact ⟨Finset.mem_Icc.mpr ⟨Nat.pos_of_dvd_of_pos hjm hm, (Nat.le_of_dvd hm hjm).trans hN⟩,
      hej⟩
  have hzero : ∀ j ∈ (Finset.Icc 1 N).filter (fun j => e ∣ j),
      j ∉ m.divisors.filter (fun j => e ∣ j) → moveT m j = 0 := by
    intro j hj hnot
    simp only [Finset.mem_filter, Nat.mem_divisors, not_and] at hj hnot
    have : ¬ j ∣ m := fun h => hnot ⟨h, hm.ne'⟩ hj.2
    simp [moveT, this]
  rw [← Finset.sum_subset hsub hzero]
  have hval : ∀ j ∈ m.divisors.filter (fun j => e ∣ j), moveT m j = μ (m / j) := by
    intro j hj
    simp only [Finset.mem_filter, Nat.mem_divisors] at hj
    simp [moveT, hj.1.1]
  rw [Finset.sum_congr rfl hval]
  by_cases hem : e ∣ m
  · obtain ⟨k, rfl⟩ := hem
    have hk : 0 < k := Nat.pos_of_mul_pos_left hm
    have hbij : ∑ j ∈ (e * k).divisors.filter (fun j => e ∣ j), μ (e * k / j)
        = ∑ i ∈ k.divisors, μ (k / i) := by
      refine Finset.sum_nbij' (fun j => j / e) (fun i => e * i) ?_ ?_ ?_ ?_ ?_
      · intro j hj
        simp only [Finset.mem_filter, Nat.mem_divisors] at hj ⊢
        obtain ⟨⟨hjm, -⟩, i, rfl⟩ := hj
        rw [Nat.mul_div_cancel_left _ he]
        exact ⟨Nat.dvd_of_mul_dvd_mul_left he hjm, hk.ne'⟩
      · intro i hi
        simp only [Finset.mem_filter, Nat.mem_divisors] at hi ⊢
        exact ⟨⟨Nat.mul_dvd_mul_left e hi.1, hm.ne'⟩, Dvd.intro i rfl⟩
      · intro j hj
        simp only [Finset.mem_filter] at hj
        exact Nat.mul_div_cancel' hj.2
      · intro i _
        exact Nat.mul_div_cancel_left _ he
      · intro j hj
        simp only [Finset.mem_filter] at hj
        obtain ⟨-, i, rfl⟩ := hj
        rw [Nat.mul_div_cancel_left _ he, Nat.mul_div_mul_left _ _ he]
    rw [hbij, Nat.sum_div_divisors k (fun d => μ d), sum_moebius_divisors k]
    have : (k = 1) ↔ (e = e * k) := by
      constructor
      · rintro rfl; simp
      · intro h
        have : e * 1 = e * k := by simpa using h
        exact (Nat.eq_of_mul_eq_mul_left he this).symm
    simp only [this]
  · have hempty : m.divisors.filter (fun j => e ∣ j) = ∅ := by
      refine Finset.filter_eq_empty_iff.mpr ?_
      intro j hj hej
      exact hem (hej.trans (Nat.dvd_of_mem_divisors hj))
    rw [hempty, Finset.sum_empty]
    split_ifs with h
    · subst h
      exact absurd dvd_rfl hem
    · rfl

/-- Modulus `q` constrains the even gap `h = 2 d` exactly through `S_{q / gcd q 2}`:
`q ∣ 2 d ↔ q / gcd q 2 ∣ d` (room note 001, "Modulus `q` gives `S_{q / gcd(q, 2)}`"). -/
theorem dvd_two_mul_iff_div_gcd (q d : ℕ) (hq : 0 < q) : q ∣ 2 * d ↔ q / Nat.gcd q 2 ∣ d := by
  rcases Nat.even_or_odd q with ⟨r, hr⟩ | hodd
  · have hg : Nat.gcd q 2 = 2 := Nat.gcd_eq_right (even_iff_two_dvd.mp ⟨r, hr⟩)
    have hr' : q = 2 * r := by omega
    subst hr'
    rw [hg, Nat.mul_div_cancel_left _ (by norm_num)]
    exact Nat.mul_dvd_mul_iff_left (by norm_num)
  · have hcop : Nat.Coprime q 2 := Nat.coprime_two_right.mpr hodd
    rw [hcop.gcd_eq_one, Nat.div_one]
    exact hcop.dvd_mul_left

/-! ### Red witnesses (compiled `#guard`, no kernel loop) -/

-- Divisor cancellation checked for `m = 114` against every `e ≤ 123` (room note 001).
#guard (List.range 124).all fun e =>
  e = 0 || (((Finset.Icc 1 123).filter (fun j => e ∣ j)).sum (moveT 114)
    == if e = 114 then 1 else 0)

-- Negative control: the wrong move `μ d` in place of `μ (m / d)` breaks divisor cancellation.
#guard !((List.range 124).all fun e =>
  e = 0 || (((Finset.Icc 1 123).filter (fun j => e ∣ j)).sum
      (fun d => if d ∣ 114 then μ d else 0) == if e = 114 then 1 else 0))

-- Coefficients of `T_114` at `d = 1` and the three debit gaps `2d = 12, 76, 114`.
#guard moveT 114 1 = -1 && moveT 114 6 = -1 && moveT 114 38 = -1 && moveT 114 57 = -1

/-! ### Multisection dimmer family, room note 003 -/

/-- Truncated `m`-th multisection of `P(t) = ∑ c_j t^j`, keeping the terms `j = m * k` with
`k < n`. For `m = 2` it is the even part of `P`. -/
def multisection (c : ℕ → ℝ) (m n : ℕ) (t : ℝ) : ℝ :=
  ∑ k ∈ Finset.range n, c (m * k) * t ^ (m * k)

/-- Multisection dimmer identity (room note 003). For `n = N + 2` terms,
`α^m E(t) - E(α t) = (α^m - 1) c_0 - ∑_{k ≥ 2} (α^(m k) - α^m) c_(m k) t^(m k)`.
The `k = 1` term cancels, whatever `α` is. -/
theorem multisection_dimmer_identity (c : ℕ → ℝ) (m N : ℕ) (α t : ℝ) :
    α ^ m * multisection c m (N + 2) t - multisection c m (N + 2) (α * t)
      = (α ^ m - 1) * c 0
        - ∑ k ∈ Finset.range N,
            (α ^ (m * (k + 2)) - α ^ m) * (c (m * (k + 2)) * t ^ (m * (k + 2))) := by
  induction N with
  | zero => simp [multisection, Finset.sum_range_succ]; ring
  | succ N ih =>
    unfold multisection at ih ⊢
    rw [Finset.sum_range_succ (fun k => c (m * k) * t ^ (m * k)) (N + 2),
      Finset.sum_range_succ (fun k => c (m * k) * (α * t) ^ (m * k)) (N + 2),
      Finset.sum_range_succ _ N]
    have h : α ^ m * ∑ k ∈ Finset.range (N + 2), c (m * k) * t ^ (m * k)
        - ∑ k ∈ Finset.range (N + 2), c (m * k) * (α * t) ^ (m * k)
        = (α ^ m - 1) * c 0 - ∑ k ∈ Finset.range N,
            (α ^ (m * (k + 2)) - α ^ m) * (c (m * (k + 2)) * t ^ (m * (k + 2))) := ih
    calc _ = (α ^ m * ∑ k ∈ Finset.range (N + 2), c (m * k) * t ^ (m * k)
        - ∑ k ∈ Finset.range (N + 2), c (m * k) * (α * t) ^ (m * k))
        + (α ^ m * (c (m * (N + 2)) * t ^ (m * (N + 2)))
          - c (m * (N + 2)) * (α * t) ^ (m * (N + 2))) := by ring
      _ = _ := by rw [h, mul_pow]; ring

/-- Multisection sub-scaling dimmer bound (room note 003). For nonnegative coefficients,
`α ≥ 1` and `t ≥ 0`, `α^m E(t) - E(α t) ≤ (α^m - 1) c_0`, for every truncation length. -/
theorem multisection_dimmer_le (c : ℕ → ℝ) (hc : ∀ j, 0 ≤ c j) (m n : ℕ) {α t : ℝ}
    (hα : 1 ≤ α) (ht : 0 ≤ t) :
    α ^ m * multisection c m n t - multisection c m n (α * t) ≤ (α ^ m - 1) * c 0 := by
  have hα0 : 0 ≤ α := zero_le_one.trans hα
  have hαm : 1 ≤ α ^ m := one_le_pow₀ hα
  rcases n with _ | _ | N
  · simp only [multisection, Finset.range_zero, Finset.sum_empty, mul_zero, sub_zero]
    exact mul_nonneg (sub_nonneg.mpr hαm) (hc 0)
  · simp [multisection]
    exact le_of_eq (by ring)
  · rw [multisection_dimmer_identity]
    have hD : 0 ≤ ∑ k ∈ Finset.range N,
        (α ^ (m * (k + 2)) - α ^ m) * (c (m * (k + 2)) * t ^ (m * (k + 2))) := by
      refine Finset.sum_nonneg fun k _ => mul_nonneg ?_ (mul_nonneg (hc _) (pow_nonneg ht _))
      exact sub_nonneg.mpr (pow_le_pow_right₀ hα (by nlinarith [Nat.zero_le (m * k)]))
    linarith

/-- The case `m = 2`, `α = 2` of the family: the even-part sub-quadrupling bound
`4 E^{(2)}(t) - E^{(2)}(2 t) ≤ 3 c_0`. -/
theorem subquadrupling_even_part (c : ℕ → ℝ) (hc : ∀ j, 0 ≤ c j) (n : ℕ) {t : ℝ}
    (ht : 0 ≤ t) :
    4 * multisection c 2 n t - multisection c 2 n (2 * t) ≤ 3 * c 0 := by
  have h := multisection_dimmer_le c hc 2 n (α := 2) (t := t) (by norm_num) ht
  norm_num at h
  linarith

/-- Truncated multisection as a polynomial, for the tangent bound. -/
noncomputable def multisectionPoly (c : ℕ → ℝ) (m n : ℕ) : ℝ[X] :=
  ∑ k ∈ Finset.range n, C (c (m * k)) * X ^ (m * k)

/-- Evaluating `multisectionPoly` gives `multisection`. -/
theorem multisectionPoly_eval (c : ℕ → ℝ) (m n : ℕ) (t : ℝ) :
    (multisectionPoly c m n).eval t = multisection c m n t := by
  simp [multisectionPoly, multisection, eval_finsetSum]

/-- The Euler operator on one monomial: `t * (a t^j)' = j * a * t^j`. -/
theorem euler_monomial (a t : ℝ) (j : ℕ) :
    t * (derivative (C a * X ^ j : ℝ[X])).eval t = (j : ℝ) * (a * t ^ j) := by
  cases j with
  | zero => simp
  | succ j => simp; ring

/-- Tangent identity for the multisection (room note 003):
`m E(t) - t E'(t) = m c_0 - ∑_{k ≥ 2} m (k - 1) c_(m k) t^(m k)`. -/
theorem multisection_tangent_identity (c : ℕ → ℝ) (m N : ℕ) (t : ℝ) :
    (m : ℝ) * multisection c m (N + 2) t
        - t * (derivative (multisectionPoly c m (N + 2))).eval t
      = (m : ℝ) * c 0 - ∑ k ∈ Finset.range N,
          ((m : ℝ) * (k + 1)) * (c (m * (k + 2)) * t ^ (m * (k + 2))) := by
  have hE : ∀ n : ℕ, t * (derivative (multisectionPoly c m n)).eval t
      = ∑ k ∈ Finset.range n, ((m * k : ℕ) : ℝ) * (c (m * k) * t ^ (m * k)) := by
    intro n
    simp only [multisectionPoly, derivative_sum, eval_finsetSum, Finset.mul_sum,
      euler_monomial]
  rw [hE]
  induction N with
  | zero => simp [multisection, Finset.sum_range_succ]; ring
  | succ N ih =>
    unfold multisection at ih ⊢
    rw [Finset.sum_range_succ (fun k => c (m * k) * t ^ (m * k)) (N + 2),
      Finset.sum_range_succ (fun k => ((m * k : ℕ) : ℝ) * (c (m * k) * t ^ (m * k))) (N + 2),
      Finset.sum_range_succ _ N]
    push_cast at ih ⊢
    linarith [ih]

/-- Tangent bound: for nonnegative coefficients and `t ≥ 0`, `m E(t) - t E'(t) ≤ m c_0`. -/
theorem multisection_tangent_le (c : ℕ → ℝ) (hc : ∀ j, 0 ≤ c j) (m N : ℕ) {t : ℝ}
    (ht : 0 ≤ t) :
    (m : ℝ) * multisection c m (N + 2) t
        - t * (derivative (multisectionPoly c m (N + 2))).eval t ≤ (m : ℝ) * c 0 := by
  rw [multisection_tangent_identity]
  have : 0 ≤ ∑ k ∈ Finset.range N,
      ((m : ℝ) * (k + 1)) * (c (m * (k + 2)) * t ^ (m * (k + 2))) :=
    Finset.sum_nonneg fun k _ => mul_nonneg (by positivity)
      (mul_nonneg (hc _) (pow_nonneg ht _))
  linarith

-- Negative controls. Both hypotheses are needed: `α ≥ 1` and nonnegative coefficients.
-- `α = 1/2`, `m = 1`, `c = (1, 0, 1)`, `t = 1` violates the bound.
#guard (let E : ℚ → ℚ := fun s => 1 + 0 * s + s ^ 2
        !((1 / 2 : ℚ) * E 1 - E (1 / 2) ≤ (1 / 2 - 1) * 1))
-- `α = 2`, `m = 1`, `c = (1, 0, -1)`, `t = 1` violates the bound.
#guard (let E : ℚ → ℚ := fun s => 1 + 0 * s - s ^ 2
        !((2 : ℚ) * E 1 - E 2 ≤ (2 - 1) * 1))

/-! ### Weighted Euler dimmers and the sharp cubic, room note 010 -/

/-- Weighted dimmer (room note 010, target 1). If `q j ≤ 0` for every `j ≥ 1` and the
coefficients and `t` are nonnegative, then `∑ q j c_j t^j ≤ q 0 c_0`. This subsumes
`dimmer_le_c0` (`q j = 2 - 2^j`) and the multisection family. -/
theorem weighted_dimmer_le (q c : ℕ → ℝ) (hq : ∀ j, 1 ≤ j → q j ≤ 0) (hc : ∀ j, 0 ≤ c j)
    {t : ℝ} (ht : 0 ≤ t) (N : ℕ) :
    ∑ j ∈ Finset.range (N + 1), q j * c j * t ^ j ≤ q 0 * c 0 := by
  rw [Finset.sum_range_succ']
  have h : ∑ k ∈ Finset.range N, q (k + 1) * c (k + 1) * t ^ (k + 1) ≤ 0 :=
    Finset.sum_nonpos fun k _ =>
      mul_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonpos_of_nonneg (hq _ (by omega)) (hc _)) (pow_nonneg ht _)
  simp only [pow_zero, mul_one]
  linarith

/-- The sharp cubic Euler weight `q_3(x) = -(x - 1)(x - 3)(x - 4) / 12` of room note 010. -/
noncomputable def q3 (x : ℝ) : ℝ := -(1 / 12) * (x - 1) * (x - 3) * (x - 4)

/-- `q_3` is nonpositive on every integer `j ≥ 1`: it vanishes at `1, 3, 4`, equals
`-1/6` at `2`, and is negative from `5` on. The double root of Conference 1's cubic
at `2` is not needed. -/
theorem q3_nonpos (j : ℕ) (hj : 1 ≤ j) : q3 j ≤ 0 := by
  rcases (by omega : j ≤ 4 ∨ 5 ≤ j) with h | h
  · interval_cases j <;> norm_num [q3]
  · have h5 : (5 : ℝ) ≤ j := by exact_mod_cast h
    have hp : 0 ≤ ((j : ℝ) - 1) * ((j : ℝ) - 3) * ((j : ℝ) - 4) :=
      mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
    have e : q3 j = -(1 / 12) * (((j : ℝ) - 1) * ((j : ℝ) - 3) * ((j : ℝ) - 4)) := by
      unfold q3; ring
    rw [e]
    linarith

/-- Falling-factorial form of `q_3`:
`12 q_3(x) = 12 - 12 x + 5 x (x - 1) - x (x - 1) (x - 2)`, so that
`12 q_3(θ) P = 12 P - 12 t P' + 5 t^2 P'' - t^3 P'''` in the Euler operator `θ = t d/dt`. -/
theorem q3_falling (x : ℝ) :
    12 * q3 x = 12 - 12 * x + 5 * (x * (x - 1)) - x * (x - 1) * (x - 2) := by
  unfold q3; ring

/-- Sharp cubic Euler dimmer in coefficient form (room note 010, Proposition A):
`∑ (12 - 12 j + 5 j (j - 1) - j (j - 1) (j - 2)) c_j t^j ≤ 12 c_0`. -/
theorem q3_dimmer_le (c : ℕ → ℝ) (hc : ∀ j, 0 ≤ c j) {t : ℝ} (ht : 0 ≤ t) (N : ℕ) :
    ∑ j ∈ Finset.range (N + 1),
        (12 - 12 * (j : ℝ) + 5 * ((j : ℝ) * ((j : ℝ) - 1))
          - (j : ℝ) * ((j : ℝ) - 1) * ((j : ℝ) - 2)) * c j * t ^ j ≤ 12 * c 0 := by
  have h : ∑ j ∈ Finset.range (N + 1), q3 (j : ℝ) * c j * t ^ j ≤ q3 ((0 : ℕ) : ℝ) * c 0 :=
    weighted_dimmer_le (fun j : ℕ => q3 (j : ℝ)) c (fun j hj => q3_nonpos j hj) hc ht N
  have h0 : q3 ((0 : ℕ) : ℝ) = 1 := by norm_num [q3]
  rw [h0, one_mul] at h
  have e : ∀ j : ℕ, (12 - 12 * (j : ℝ) + 5 * ((j : ℝ) * ((j : ℝ) - 1))
      - (j : ℝ) * ((j : ℝ) - 1) * ((j : ℝ) - 2)) * c j * t ^ j = 12 * (q3 j * c j * t ^ j) :=
    fun j => by rw [← q3_falling]; ring
  simp only [e, ← Finset.mul_sum]
  linarith

/-- The two-atom measure `(2/3) δ_1 + (1/3) δ_4` matches the factorial moments
`1, 2, 4, 8` of Poisson(2), and has no mass at `0` (room note 010, sharpness witness). -/
theorem nu3_matches_poisson2 (r : ℕ) (hr : r ≤ 3) :
    (2 / 3 : ℝ) * (Nat.descFactorial 1 r : ℝ) + (1 / 3) * (Nat.descFactorial 4 r : ℝ) = 2 ^ r := by
  interval_cases r <;> norm_num [Nat.descFactorial]

/-- For `n = 2 k`, `n` and `n + 2` are never both squarefree: one of them is divisible by
`4`. So the polynomial `P_X` has no contribution from even `n` (room note 010, target 4). -/
theorem even_pair_not_squarefree (k : ℕ) : ¬ (Squarefree (2 * k) ∧ Squarefree (2 * k + 2)) := by
  rintro ⟨h1, h2⟩
  rcases Nat.even_or_odd k with ⟨a, ha⟩ | ⟨a, ha⟩
  · have h4 : 2 * 2 ∣ 2 * k := ⟨a, by omega⟩
    have := Nat.isUnit_iff.mp (h1 2 h4)
    omega
  · have h4 : 2 * 2 ∣ 2 * k + 2 := ⟨a + 1, by omega⟩
    have := Nat.isUnit_iff.mp (h2 2 h4)
    omega

-- Red witnesses. The moment match stops at order 3: order 4 gives 8, not 16.
#guard ((2 / 3 : ℚ) * (Nat.descFactorial 1 4 : ℚ) + (1 / 3) * (Nat.descFactorial 4 4 : ℚ)
  != 2 ^ 4)
-- A wrong cubic `-(x - 1)(x - 2)(x - 4)` is positive at 3, so it is not a valid dimmer weight.
#guard (let w : ℚ → ℚ := fun x => -((x - 1) * (x - 2) * (x - 4)); w 3 > 0)
-- Room note 010 counterexample `c = (1, 0, 0, 0, 100)`, `t = 1`: `N = 1`, `D = 1201`,
-- and `N / D = 1/1201 > c_0 / P(2) = 1/1601`. Derivatives `P^(r)(1)` via falling factorials.
#guard (let c : ℕ → ℚ := fun j => if j = 0 then 1 else if j = 4 then 100 else 0
        let dP : ℕ → ℚ := fun r => ∑ j ∈ Finset.range 5, (Nat.descFactorial j r : ℚ) * c j
        let b : ℕ → ℚ := fun r => if r = 0 then 1 else if r = 1 then -1
          else if r = 2 then 5 / 6 else -1 / 2
        let N : ℚ := ∑ r ∈ Finset.range 4, b r / (Nat.factorial r : ℚ) * dP r
        let D : ℚ := ∑ r ∈ Finset.range 4, |b r| / (Nat.factorial r : ℚ) * dP r
        N = 1 && D = 1201 && (1 : ℚ) / 1201 > 1 / 1601)

/-! ### Twin transfer inequality, room note 012 -/

/-- The primes in the dyadic window `[X, 2 X]`. -/
def primesIn (X : ℕ) : Finset ℕ := (Finset.Icc X (2 * X)).filter Nat.Prime

/-- The lower endpoints `n` of pairs `(n, n + 2)` lying inside the finite set `P`. -/
def twinStarts (P : Finset ℕ) : Finset ℕ := P.filter fun n => n + 2 ∈ P

/-- A twin prime pair above `3` has lower endpoint `≡ 2 (mod 3)`, so two distinct twin pairs
never share an element (room note 012, "disjoint by reduction mod 3"). -/
theorem twinStarts_mod_three {X n : ℕ} (hX : 3 < X) (hn : n ∈ twinStarts (primesIn X)) :
    n % 3 = 2 := by
  simp only [twinStarts, primesIn, Finset.mem_filter, Finset.mem_Icc] at hn
  obtain ⟨⟨⟨h1, h2⟩, hp⟩, ⟨h3, h4⟩, hq⟩ := hn
  have h5 : n % 3 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  have h6 : (n + 2) % 3 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hq).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  omega

/-- Transfer inequality (room note 012, "Converse"). Let `A ⊆ [X, 2 X]` be twin-free, `X > 3`.
Then the number of twin pairs among the primes of `[X, 2 X]` plus `|A|` is at most the number of
primes plus the total count of elements of `A` divisible by a prime `p ≤ √(2 X)`. -/
theorem twin_transfer (X : ℕ) (hX : 3 < X) (A : Finset ℕ)
    (hA : ∀ n ∈ A, X ≤ n ∧ n ≤ 2 * X) (hfree : ∀ n ∈ A, n + 2 ∉ A) :
    (twinStarts (primesIn X)).card + A.card ≤ (primesIn X).card
      + ∑ p ∈ (Finset.range (Nat.sqrt (2 * X) + 1)).filter Nat.Prime,
          (A.filter (fun n => p ∣ n)).card := by
  set P := primesIn X with hP
  set T := twinStarts P with hT
  -- Step 1: each twin pair costs a distinct element of `P \ A`.
  have h1 : T.card ≤ (P \ A).card := by
    refine Finset.card_le_card_of_injOn (fun n => if n ∈ A then n + 2 else n) ?_ ?_
    · intro n hn
      have hn' : n ∈ T := by simpa using hn
      have hn2 : n ∈ P ∧ n + 2 ∈ P := by simpa [hT, twinStarts] using hn'
      suffices h : (if n ∈ A then n + 2 else n) ∈ P \ A by simpa using h
      split_ifs with hnA
      · exact Finset.mem_sdiff.mpr ⟨hn2.2, hfree n hnA⟩
      · exact Finset.mem_sdiff.mpr ⟨hn2.1, hnA⟩
    · intro a ha b hb hab
      have ha' : a ∈ T := by simpa using ha
      have hb' : b ∈ T := by simpa using hb
      have h3a := twinStarts_mod_three hX ha'
      have h3b := twinStarts_mod_three hX hb'
      simp only at hab
      split_ifs at hab <;> omega
  -- Step 2: counting identities.
  have h2 : (P \ A).card + (P ∩ A).card = P.card := Finset.card_sdiff_add_card_inter P A
  have h3 : (A \ P).card + (A ∩ P).card = A.card := Finset.card_sdiff_add_card_inter A P
  rw [Finset.inter_comm] at h2
  -- Step 3: members of `A` outside `P` are composite, hence have a prime factor `≤ √(2 X)`.
  have h4 : (A \ P).card ≤ ∑ p ∈ (Finset.range (Nat.sqrt (2 * X) + 1)).filter Nat.Prime,
      (A.filter (fun n => p ∣ n)).card := by
    refine (Finset.card_le_card ?_).trans Finset.card_biUnion_le
    intro n hn
    obtain ⟨hnA, hnP⟩ := Finset.mem_sdiff.mp hn
    obtain ⟨hn1, hn2⟩ := hA n hnA
    have hnp : ¬ Nat.Prime n := fun hp =>
      hnP (by simp [hP, primesIn, Finset.mem_filter, Finset.mem_Icc, hn1, hn2, hp])
    have hsq : n.minFac ^ 2 ≤ n := Nat.minFac_sq_le_self (by omega) hnp
    have hle : n.minFac ≤ Nat.sqrt (2 * X) :=
      Nat.le_sqrt.mpr (by nlinarith [hsq, sq (n.minFac)])
    refine Finset.mem_biUnion.mpr ⟨n.minFac, ?_, ?_⟩
    · simp only [Finset.mem_filter, Finset.mem_range]
      exact ⟨by omega, Nat.minFac_prime (by omega)⟩
    · simp only [Finset.mem_filter]
      exact ⟨hnA, Nat.minFac_dvd n⟩
  omega

-- Red witnesses on `X = 10`, window `[10, 20]`, primes `{11, 13, 17, 19}`, twin starts `{11, 17}`.
-- Without twin-freeness the inequality fails: `A = primes` gives `2 + 4 = 6 > 4 + 0`.
#guard (let P := primesIn 10
        let A := P
        !((twinStarts P).card + A.card ≤ P.card
          + ∑ p ∈ (Finset.range (Nat.sqrt 20 + 1)).filter Nat.Prime,
              (A.filter (fun n => p ∣ n)).card))
-- With the twin-free `A = {11, 17}` the bound is tight: `2 + 2 = 4 + 0`.
#guard (let P := primesIn 10
        let A : Finset ℕ := {11, 17}
        (twinStarts P).card + A.card = P.card
          + ∑ p ∈ (Finset.range (Nat.sqrt 20 + 1)).filter Nat.Prime,
              (A.filter (fun n => p ∣ n)).card)
-- A twin-free `A` with composites, `{12, 15}`: `2 + 2 ≤ 4 + 3`.
#guard (let P := primesIn 10
        let A : Finset ℕ := {12, 15}
        (twinStarts P).card + A.card ≤ P.card
          + ∑ p ∈ (Finset.range (Nat.sqrt 20 + 1)).filter Nat.Prime,
              (A.filter (fun n => p ∣ n)).card)

/-! ### Single-hit lemma for the two-sided `1/4` subset, room note 019 -/

/-- The Liouville sign `λ(n) = (-1)^Ω(n)`. -/
def liouvilleSign (n : ℕ) : ℤ := (-1) ^ (ArithmeticFunction.cardFactors n)

/-- `λ(p) = -1` for a prime `p`. -/
theorem liouvilleSign_prime {p : ℕ} (hp : p.Prime) : liouvilleSign p = -1 := by
  simp [liouvilleSign, ArithmeticFunction.cardFactors_apply_prime hp]

/-- `λ(n)` is `1` or `-1`. -/
theorem liouvilleSign_cases (n : ℕ) : liouvilleSign n = 1 ∨ liouvilleSign n = -1 :=
  neg_one_pow_eq_or ℤ _

/-- The two-sided subset `D_{1/4}` of room note 019, as a predicate on `p`. -/
abbrev D14 (p : ℕ) : Prop :=
  p = 3 ∨ (p % 3 = 2 ∧ liouvilleSign (p + 2) = -1 ∧ liouvilleSign (p + 4) = 1) ∨
    (p % 3 = 1 ∧ liouvilleSign (p - 2) = -1 ∧ liouvilleSign (p + 2) = -1)

/-- Single-hit lemma (room note 019): for a twin prime pair `(p, p + 2)` with `p ≥ 5`,
exactly one endpoint lies in `D_{1/4}`. -/
theorem D14_single_hit {p : ℕ} (hp : p.Prime) (hq : (p + 2).Prime) (h5 : 5 ≤ p) :
    (D14 p ∧ ¬ D14 (p + 2)) ∨ (¬ D14 p ∧ D14 (p + 2)) := by
  have hp3 : p % 3 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  have hq3 : (p + 2) % 3 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hq).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  have h3 : p % 3 = 2 := by omega
  have hlp : liouvilleSign p = -1 := liouvilleSign_prime hp
  have hlq : liouvilleSign (p + 2) = -1 := liouvilleSign_prime hq
  have e1 : p + 2 - 2 = p := by omega
  have e2 : p + 2 + 2 = p + 4 := by omega
  rcases liouvilleSign_cases (p + 4) with h | h
  · left
    refine ⟨Or.inr (Or.inl ⟨h3, hlq, h⟩), ?_⟩
    rintro (h' | ⟨h', -⟩ | ⟨h', -, h'''⟩)
    · omega
    · omega
    · rw [e2, h] at h'''
      norm_num at h'''
  · right
    refine ⟨?_, Or.inr (Or.inr ⟨by omega, by rw [e1]; exact hlp, by rw [e2]; exact h⟩)⟩
    rintro (h' | ⟨-, -, h''⟩ | ⟨h', -, -⟩)
    · omega
    · rw [h] at h''
      norm_num at h''
    · omega

-- Red witnesses over all twin pairs with `5 ≤ p < 3000`.
-- The lemma holds on every pair: exactly one endpoint of each pair is hit.
#guard (List.range 3000).all fun p =>
  !(5 ≤ p && decide p.Prime && decide (p + 2).Prime) ||
    (decide (D14 p) != decide (D14 (p + 2)))
-- Negative control: flipping the sign in the middle clause makes both endpoints hit together
-- or neither, so the exactly-one property fails on some pair.
#guard !((List.range 3000).all fun p =>
  !(5 ≤ p && decide p.Prime && decide (p + 2).Prime) ||
    (decide (p = 3 ∨ (p % 3 = 2 ∧ liouvilleSign (p + 2) = -1 ∧ liouvilleSign (p + 4) = -1) ∨
        (p % 3 = 1 ∧ liouvilleSign (p - 2) = -1 ∧ liouvilleSign (p + 2) = -1))
      != decide (p + 2 = 3 ∨ ((p + 2) % 3 = 2 ∧ liouvilleSign (p + 2 + 2) = -1
        ∧ liouvilleSign (p + 2 + 4) = -1) ∨
        ((p + 2) % 3 = 1 ∧ liouvilleSign (p + 2 - 2) = -1 ∧ liouvilleSign (p + 2 + 2) = -1))))

/-! ### Exact twin-free capacity of a 3-free set, room note 021 -/

/-- Gap-two edges inside a set with no multiple of `3` are disjoint: every lower endpoint is
`≡ 2 (mod 3)` (room note 021, "disjoint by reduction modulo 3"). -/
theorem twinStarts_mod_three_of_free (R : Finset ℕ) (h3 : ∀ n ∈ R, ¬ 3 ∣ n) {n : ℕ}
    (hn : n ∈ twinStarts R) : n % 3 = 2 := by
  obtain ⟨h1, h2⟩ := Finset.mem_filter.mp hn
  have a : n % 3 ≠ 0 := fun h => h3 n h1 (Nat.dvd_of_mod_eq_zero h)
  have b : (n + 2) % 3 ≠ 0 := fun h => h3 (n + 2) h2 (Nat.dvd_of_mod_eq_zero h)
  omega

/-- Upper bound: a twin-free `A ⊆ R`, with `R` free of multiples of `3`, satisfies
`|A| + T(R) ≤ |R|`, where `T(R)` counts the gap-two edges of `R`. -/
theorem twinfree_card_le (R A : Finset ℕ) (h3 : ∀ n ∈ R, ¬ 3 ∣ n) (hAR : A ⊆ R)
    (hfree : ∀ n ∈ A, n + 2 ∉ A) : A.card + (twinStarts R).card ≤ R.card := by
  have h1 : (twinStarts R).card ≤ (R \ A).card := by
    refine Finset.card_le_card_of_injOn (fun n => if n ∈ A then n + 2 else n) ?_ ?_
    · intro n hn
      have hn' : n ∈ twinStarts R := by simpa using hn
      obtain ⟨hn1, hn2⟩ := Finset.mem_filter.mp hn'
      suffices h : (if n ∈ A then n + 2 else n) ∈ R \ A by simpa using h
      split_ifs with hnA
      · exact Finset.mem_sdiff.mpr ⟨hn2, hfree n hnA⟩
      · exact Finset.mem_sdiff.mpr ⟨hn1, hnA⟩
    · intro a ha b hb hab
      have h3a := twinStarts_mod_three_of_free R h3 (by simpa using ha)
      have h3b := twinStarts_mod_three_of_free R h3 (by simpa using hb)
      simp only at hab
      split_ifs at hab <;> omega
  have h2 : (R \ A).card + (R ∩ A).card = R.card := Finset.card_sdiff_add_card_inter R A
  rw [Finset.inter_eq_right.mpr hAR] at h2
  omega

/-- The bound is attained: deleting the lower endpoint of every edge leaves a twin-free subset
of size `|R| - T(R)`. So the largest twin-free subset of `R` has exactly that size. -/
theorem twinfree_card_attained (R : Finset ℕ) :
    R \ twinStarts R ⊆ R ∧ (∀ n ∈ R \ twinStarts R, n + 2 ∉ R \ twinStarts R) ∧
      (R \ twinStarts R).card + (twinStarts R).card = R.card := by
  refine ⟨Finset.sdiff_subset, ?_, ?_⟩
  · intro n hn hn2
    obtain ⟨hnR, hnT⟩ := Finset.mem_sdiff.mp hn
    exact hnT (Finset.mem_filter.mpr ⟨hnR, (Finset.mem_sdiff.mp hn2).1⟩)
  · exact Finset.card_sdiff_add_card_eq_card (Finset.filter_subset _ _)

-- Red witness for the audit point on note 019: `119 = 7 * 17` and `121 = 11^2` are not primes,
-- both have Liouville sign `+1`, and `D14` misses both, so the single-hit lemma needs primality.
#guard decide (¬ D14 119) && decide (¬ D14 121)
-- Negative control: the mod 3 hypothesis is needed. In `R = {3, 5}` the edge `(3, 5)` has
-- lower endpoint `3 ≢ 2 (mod 3)`.
#guard (twinStarts ({3, 5} : Finset ℕ)).card = 1 && 3 % 3 != 2
-- Capacity check: `R = {5, 7, 11, 13, 17, 19}` has edges `5, 11, 17`, so the largest twin-free
-- subset has `6 - 3 = 3` elements, and `R \ twinStarts R = {7, 13, 19}` is twin-free.
#guard (let R : Finset ℕ := {5, 7, 11, 13, 17, 19}
        (twinStarts R).card = 3 && (R \ twinStarts R) = {7, 13, 19})

/-! ### Elementary real inequalities behind the rough-twin thresholds, room notes 021 to 025 -/

/-- Every twin prime pair `(p, p + 2)` with `p ≥ 5` has `p ≡ 5 (mod 6)`, so it is a pair
`(6 k - 1, 6 k + 1)` (room note 025, the pairing of sites `6k ± 1`). -/
theorem twin_prime_mod_six {p : ℕ} (hp : p.Prime) (hq : (p + 2).Prime) (h5 : 5 ≤ p) :
    p % 6 = 5 := by
  have h2 : p % 2 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hp).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  have h3 : p % 3 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hp).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  have h4 : (p + 2) % 3 ≠ 0 := fun h => by
    have := (Nat.prime_dvd_prime_iff_eq Nat.prime_three hq).mp (Nat.dvd_of_mod_eq_zero h)
    omega
  have h4' : p % 3 ≠ 1 := fun h => h4 (by omega)
  omega

/-- Under Elliott-Halberstam for `R` (`4 / η → 4`), the ratio `(1 + u)^2 / u = u + 2 + 1/u`
exceeds `4` for every `u > 0` with `u ≠ 1` (room note 024, item 2). -/
theorem rough_ratio_gt_four {u : ℝ} (hu : 0 < u) (hne : u ≠ 1) : 4 < (1 + u) ^ 2 / u := by
  rw [lt_div_iff₀ hu]
  nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hne)]

/-- At the unconditional bilinear level `η = 1/2` (`4 / η = 8`) the ratio exceeds `8` exactly
for `u < 3 - 2 √2` on `(0, 3 - 2 √2)` (room note 024, item 1). -/
theorem rough_ratio_gt_eight {u : ℝ} (hu : 0 < u) (h : u < 3 - 2 * Real.sqrt 2) :
    8 < (1 + u) ^ 2 / u := by
  rw [lt_div_iff₀ hu]
  have hs : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have h1 : u - (3 + 2 * Real.sqrt 2) < 0 := by nlinarith [Real.sqrt_nonneg 2]
  have h2 : u - (3 - 2 * Real.sqrt 2) < 0 := by linarith
  nlinarith [mul_pos_of_neg_of_neg h1 h2]

/-- The cutoff `3 - 2 √2` beats the cutoff `1/8` of room note 022. -/
theorem three_sub_two_sqrt_two_gt : (1 : ℝ) / 8 < 3 - 2 * Real.sqrt 2 := by
  have : Real.sqrt 2 < 23 / 16 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  linarith

/-- Exclusion form: if the ratio exceeds `4 / η`, then `(1 + u)^2 ≤ (4 / η) u` is impossible,
so no rough twin-free decoy has `u = log((1 - δ) / δ)` there. -/
theorem rough_decoy_excluded {u η : ℝ} (hu : 0 < u) (h : 4 / η < (1 + u) ^ 2 / u) :
    ¬ ((1 + u) ^ 2 ≤ 4 / η * u) := by
  intro hle
  rw [lt_div_iff₀ hu] at h
  linarith

-- Red witnesses. `u = 1` is the equality case for `4`. For `8`, `u = 1/5` lies above the cutoff
-- `3 - 2 √2 ≈ 0.1716` and the ratio is `36/5 = 7.2 ≤ 8`, while `u = 1/10` gives `12.1 > 8`.
#guard ((1 + 1 : ℚ) ^ 2 / 1 = 4)
#guard ((1 + 1 / 5 : ℚ) ^ 2 / (1 / 5) ≤ 8)
#guard (8 < (1 + 1 / 10 : ℚ) ^ 2 / (1 / 10))
-- `twin_prime_mod_six` needs `p ≥ 5`: the pair `(3, 5)` has `3 % 6 = 3`.
#guard (3 % 6 != 5)

/-! ### The level-one rough-pair inequality on `[3/8, 1/2)`, room note 030 -/

/-- Room note 030, "[Conditional]": for `3/8 ≤ δ < 1/2` and `u = log((1 - δ)/δ)`,
`4 u / (1 + u)^2 < 2 + log(2 δ) - 2 δ`. This is the elementary inequality that excludes a rough
twin-free decoy on all of `[3/8, 1/2)` at level tending to one, given the rough-pair asymptotic. -/
theorem rough_level_one_inequality {δ : ℝ} (h1 : 3 / 8 ≤ δ) (h2 : δ < 1 / 2) :
    4 * Real.log ((1 - δ) / δ) / (1 + Real.log ((1 - δ) / δ)) ^ 2
      < 2 + Real.log (2 * δ) - 2 * δ := by
  have hδ : 0 < δ := by linarith
  have hpos : 0 < (1 - δ) / δ := div_pos (by linarith) hδ
  set u := Real.log ((1 - δ) / δ) with hu
  have hu0 : 0 ≤ u := Real.log_nonneg (by rw [le_div_iff₀ hδ]; linarith)
  -- `u ≤ 11/20` since `(1 - δ)/δ ≤ 5/3 < exp (11/20)`.
  have hu1 : u ≤ 11 / 20 := by
    have e1 : (1 - δ) / δ ≤ 5 / 3 := by rw [div_le_iff₀ hδ]; linarith
    have e2 : (5 : ℝ) / 3 < Real.exp (11 / 20) := by
      have := Real.quadratic_le_exp_of_nonneg (x := 11 / 20) (by norm_num)
      nlinarith
    have e3 : u ≤ Real.log (5 / 3) := Real.log_le_log hpos e1
    have e4 : Real.log (5 / 3) < 11 / 20 := (Real.log_lt_iff_lt_exp (by norm_num)).mpr e2
    linarith
  -- The right side is at most `880/961 = 4 (11/20) / (31/20)^2`.
  have hg : 4 * u / (1 + u) ^ 2 ≤ 880 / 961 := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg (sub_nonneg.2 hu1)
      (sub_nonneg.2 (hu1.trans (by norm_num : (11 / 20 : ℝ) ≤ 20 / 11)))]
  -- The left side is at least `11/12`, using `log x ≥ 1 - 1/x` and `(x - 3/4)(x - 4/3) ≤ 0`.
  have hx : 0 < 2 * δ := by linarith
  have hlog : 1 - (2 * δ)⁻¹ ≤ Real.log (2 * δ) := Real.one_sub_inv_le_log_of_pos hx
  have hinv : (2 * δ)⁻¹ ≤ 25 / 12 - 2 * δ := by
    rw [inv_eq_one_div, div_le_iff₀ hx]
    nlinarith
  have hL : 11 / 12 ≤ 2 + Real.log (2 * δ) - 2 * δ := by linarith
  have hlt : (880 : ℝ) / 961 < 11 / 12 := by norm_num
  linarith

-- Red witness: the inequality fails near `1/3`. At `δ = 0.34` the left side is about `0.9589`
-- and the right side about `0.9343`.
#guard (let δ : Float := 0.34
        let u : Float := Float.log ((1 - δ) / δ)
        2 + Float.log (2 * δ) - 2 * δ < 4 * u / ((1 + u) * (1 + u)))
-- At the endpoint `δ = 3/8` the inequality holds with room: about `0.8951 < 0.9623`.
#guard (let δ : Float := 0.375
        let u : Float := Float.log ((1 - δ) / δ)
        4 * u / ((1 + u) * (1 + u)) < 2 + Float.log (2 * δ) - 2 * δ)

/-! ### The constant in the 0.02 global `210Z` decoy test, room note 032 -/

/-- Room note 032, "Constants": with `a = 2 δ`, `G ∼ c L (a - ∫_δ^a (a - t) dt / t)`, and the
bracket equals `a (3/2 - log 2)`. -/
theorem rough_G_integral {δ : ℝ} (hδ : 0 < δ) :
    2 * δ - ∫ t in δ..(2 * δ), (2 * δ - t) / t = 2 * δ * (3 / 2 - Real.log 2) := by
  have hcongr : ∫ t in δ..(2 * δ), (2 * δ - t) / t
      = ∫ t in δ..(2 * δ), (2 * δ * t⁻¹ - 1) := by
    apply intervalIntegral.integral_congr
    intro t ht
    rw [Set.uIcc_of_le (by linarith)] at ht
    have : t ≠ 0 := (by linarith [ht.1] : 0 < t).ne'
    simp only
    field_simp
  have hint : ∀ x ∈ Set.uIcc δ (2 * δ), x ≠ 0 := by
    intro x hx
    rw [Set.uIcc_of_le (by linarith)] at hx
    exact (by linarith [hx.1] : 0 < x).ne'
  rw [hcongr, intervalIntegral.integral_sub, intervalIntegral.integral_const_mul,
    integral_inv_of_pos hδ (by linarith), intervalIntegral.integral_const]
  · have h2 : 2 * δ / δ = 2 := by field_simp
    rw [h2]
    simp
    ring
  · exact (intervalIntegral.intervalIntegrable_inv hint continuousOn_id).const_mul _
  · exact intervalIntegrable_const

/-- Room note 032: at `δ = 0.02`, `a = 2 δ = 1/25`, the factor `1 / (ρ G)` has limit
`1 / (a (3/2 - log 2)) < 32`. Since `32/48 < 1`, the contradiction step closes. -/
theorem rough_G_const_lt_32 : (1 : ℝ) / ((1 / 25) * (3 / 2 - Real.log 2)) < 32 := by
  have h := Real.log_two_lt_d9
  have hp : 0 < (1 / 25 : ℝ) * (3 / 2 - Real.log 2) := by
    have := Real.log_two_lt_d9
    nlinarith
  rw [div_lt_iff₀ hp]
  nlinarith [Real.log_two_lt_d9]

-- Red witnesses (Float). The constant `a (3/2 - log 2)` at `a = 0.04` is about `0.03228`, so
-- `1/(a (3/2 - log 2))` is about `30.98 < 32`. At a larger exponent `a = 0.03`, it is about
-- `41.3 > 32`, so the bound `32` depends on `δ = 0.02`.
#guard (1 / (0.04 * (1.5 - Float.log 2)) < 32)
#guard (32 < 1 / (0.03 * (1.5 - Float.log 2)))

/-! ### The second-moment cutoff algebra of room note 018, audited in note 035 -/

/-- Room note 018: from `β^2 - β ≤ κ β^2 (1/Φ - 1/K)` with `β > 1` one gets
`1/K + (1 - 1/β)/κ ≤ 1/Φ`. -/
theorem second_moment_cutoff_algebra {β Φ K κ : ℝ} (hβ : 1 < β) (hκ : 0 < κ)
    (h : β ^ 2 - β ≤ κ * β ^ 2 * (1 / Φ - 1 / K)) :
    1 / K + (1 - 1 / β) / κ ≤ 1 / Φ := by
  have hb : 0 < β := by linarith
  have hb2 : 0 < β ^ 2 := by positivity
  have e : β ^ 2 - β = (1 - 1 / β) * β ^ 2 := by field_simp
  rw [e] at h
  have h' : (1 - 1 / β) * β ^ 2 ≤ (κ * (1 / Φ - 1 / K)) * β ^ 2 := by linarith
  have h'' : 1 - 1 / β ≤ κ * (1 / Φ - 1 / K) := le_of_mul_le_mul_right h' hb2
  have h3 : (1 - 1 / β) / κ ≤ 1 / Φ - 1 / K := by
    rw [div_le_iff₀ hκ]
    linarith
  linarith

/-- Room note 018 and 035: whenever `Φ > κ` the moment inequality is violated for a suitable
mean `β` and block size `K`, so the class count `Φ = φ(q)` is excluded. -/
theorem second_moment_excludes {Φ κ : ℝ} (hκ : 0 < κ) (hΦ : κ < Φ) :
    ∃ β K : ℝ, 1 < β ∧ 0 < K ∧ 1 / Φ < 1 / K + (1 - 1 / β) / κ := by
  have hΦ0 : 0 < Φ := hκ.trans hΦ
  have hd : 0 < Φ - κ := by linarith
  refine ⟨Φ / (Φ - κ), 1, ?_, one_pos, ?_⟩
  · rw [lt_div_iff₀ hd]
    linarith
  · have e : (1 - 1 / (Φ / (Φ - κ))) / κ = 1 / Φ := by
      field_simp
      ring
    rw [e]
    linarith

-- Red witnesses. With `κ = 4`, `Φ = 5` is excluded: `β = 5/(5-4) = 5` gives `(1 - 1/5)/4 = 1/5`.
#guard ((1 - 1 / (5 : ℚ)) / 4 = 1 / 5)
-- With `Φ = κ = 4` nothing is excluded: `β = 2`, `K = 8` satisfies the inequality, so the
-- hypothesis `κ < Φ` is needed.
#guard (1 / (8 : ℚ) + (1 - 1 / 2) / 4 ≤ 1 / 4)
-- The table of note 035: `e^(-γ) / φ(q)` for `φ(q) = 6, 8, 10, 24, 48`.
#guard (let eg : Float := Float.exp (-0.5772156649)
        (eg / 6 - 0.0936).abs < 0.00005 && (eg / 8 - 0.0702).abs < 0.00005 &&
        (eg / 10 - 0.0561).abs < 0.00005 && (eg / 24 - 0.0234).abs < 0.00005 &&
        (eg / 48 - 0.0117).abs < 0.00005)

/-! ### Exact algebra behind the density bound of room note 039 -/

/-- Room note 039: the CRT factor at a prime `p` equals `p / (p - 1)` with probability `1 / p`
and `p (p - 2) / (p - 1)^2` with probability `(p - 1) / p`. It has mean one. -/
theorem crt_factor_mean {p : ℝ} (hp : 1 < p) :
    (1 / p) * (p / (p - 1)) + ((p - 1) / p) * (p * (p - 2) / (p - 1) ^ 2) = 1 := by
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p ≠ 0 := by linarith
  field_simp
  ring

/-- Its second moment is `1 + 1 / (p - 1)^3`, so its variance is `1 / (p - 1)^3`. -/
theorem crt_factor_second_moment {p : ℝ} (hp : 1 < p) :
    (1 / p) * (p / (p - 1)) ^ 2 + ((p - 1) / p) * (p * (p - 2) / (p - 1) ^ 2) ^ 2
      = 1 + 1 / (p - 1) ^ 3 := by
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p ≠ 0 := by linarith
  field_simp
  ring

/-- The weight function `f(x) = (x - 9/8)_+^2 / x` of note 039. -/
noncomputable def densityF (x : ℝ) : ℝ := (max (x - 9 / 8) 0) ^ 2 / x

/-- First majorant of note 039, used for the factor `3/2` at the prime `3`. -/
theorem densityF_le_first {x : ℝ} (hx : 0 < x) : densityF x ≤ (14 * x - 15) ^ 2 / 384 := by
  unfold densityF
  rcases le_total x (9 / 8) with h | h
  · rw [max_eq_right (by linarith)]
    simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_div]
    positivity
  · rw [max_eq_left (by linarith), div_le_div_iff₀ hx (by norm_num)]
    nlinarith [mul_nonneg (sq_nonneg (x - 3 / 2)) (by linarith : (0 : ℝ) ≤ 196 * x - 216)]

/-- Second majorant of note 039, used for the factor `3/4` at the prime `3`. -/
theorem densityF_le_second {x : ℝ} (hx : 0 < x) : densityF x ≤ (x - 3 / 4) ^ 2 / 4 := by
  unfold densityF
  rcases le_total x (9 / 8) with h | h
  · rw [max_eq_right (by linarith)]
    simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, zero_div]
    positivity
  · rw [max_eq_left (by linarith), div_le_div_iff₀ hx (by norm_num)]
    nlinarith [mul_nonneg (sq_nonneg (x - 9 / 4)) (by linarith : (0 : ℝ) ≤ x - 1)]

/-- The coefficients in `E f(R) ≤ 1/32 + (61/128) Var V`: the factor `3/2` (probability `1/3`)
through the first majorant gives `1/32 + (147/384) σ²`, and the factor `3/4` (probability
`2/3`) through the second gives `(3/32) σ²`. -/
theorem density_coefficients :
    (1 / 3 : ℝ) * (36 / 384) = 1 / 32 ∧
      (1 / 3 : ℝ) * (441 / 384) + (2 / 3) * ((3 / 4) ^ 2 / 4) = 61 / 128 := by
  constructor <;> norm_num

/-- The sum of `(p - 1)^(-3)` over primes `5, 7, 11` plus the tail bound `1/400` is below
`1/42`, and `(1/42) / (1 - 1/42) = 1/41`. -/
theorem density_variance_bound :
    (1 : ℝ) / 4 ^ 3 + 1 / 6 ^ 3 + 1 / 10 ^ 3 + 1 / 400 < 1 / 42 ∧
      (1 / 42 : ℝ) / (1 - 1 / 42) = 1 / 41 := by
  constructor <;> norm_num

/-- The final constant of note 039:
`(4/9) (7/32 - 61 / (128 * 41)) > 23/250`. -/
theorem density_final_constant :
    (23 : ℝ) / 250 < 4 / 9 * (7 / 32 - 61 / (128 * 41)) := by
  norm_num

-- Red witnesses. Without the `max ... 0`, the first majorant fails below `9/8`: at `x = 1` the
-- difference `x (14 x - 15)^2 - 384 (x - 9/8)^2` equals `-5 < 0`. The positive part is needed.
#guard ((1 : ℚ) * (14 * 1 - 15) ^ 2 - 384 * (1 - 9 / 8) ^ 2 = -5)
-- The final constant is thin: `0.092056 > 0.092`.
#guard ((4 : Float) / 9 * (7 / 32 - 61 / (128 * 41)) - 23 / 250 < 0.0001)

/-! ### Finite-cutoff arithmetic of room notes 041 and 043 -/

/-- Room note 041, section 3: for a decreasing `ρ`, `∫_0^R ρ ≥ R ρ(R)`. This is why
`δ ∫_0^{a/δ} ρ` increases in `δ` at fixed `a` (its `δ`-derivative is
`∫_0^{a/δ} ρ - (a/δ) ρ(a/δ) ≥ 0`). -/
theorem integral_ge_mul_of_antitoneOn (ρ : ℝ → ℝ) {R : ℝ} (hR : 0 ≤ R)
    (hρ : AntitoneOn ρ (Set.Icc 0 R)) (hi : IntervalIntegrable ρ MeasureTheory.volume 0 R) :
    R * ρ R ≤ ∫ x in (0 : ℝ)..R, ρ x := by
  have h : ∫ x in (0 : ℝ)..R, ρ R ≤ ∫ x in (0 : ℝ)..R, ρ x :=
    intervalIntegral.integral_mono_on hR intervalIntegrable_const hi
      (fun x hx => hρ hx ⟨hR, le_rfl⟩ hx.2)
  simpa using h

/-- Room note 041, section 3: `48 · 0.011698 · 1.78107 · (1 - 2·10^-7) > 1`. -/
theorem cutoff_product_gt_one :
    (1 : ℝ) < 48 * 0.011698 * 1.78107 * (1 - 2 * 10 ^ (-7 : ℤ)) := by
  norm_num

/-- Room note 041: the lcm exponent `2 (a + τ)` with `a = 0.124`, `τ = 0.0005` is below `1/4`. -/
theorem lcm_exponent_041 : (2 : ℝ) * (0.124 + 0.0005) < 1 / 4 := by norm_num

/-- Room note 043: the series bound `∑_{k ≤ 7} s^k / (k k!)` plus the eighth term over
`1 - s/9` at `s = 7/2` is below `12.11`. -/
theorem series_bound_043 :
    (∑ k ∈ Finset.range 7, ((7 : ℝ) / 2) ^ (k + 1) / (((k + 1 : ℕ) : ℝ) * ((k + 1).factorial : ℝ)))
      + (((7 : ℝ) / 2) ^ 8 / (8 * (Nat.factorial 8 : ℝ))) / (1 - (7 / 2) / 9) < 12.11 := by
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial]
  norm_num

/-- Room note 043: the final tail margin. With `s r = 36.75`, `12.11 - 36.75 < -24.6`, and the
relative gain `3·10^-11` beats the omitted fraction `2.5·10^-11`. -/
theorem margin_043 :
    (12.11 : ℝ) - 36.75 < -24.6 ∧
      (1 : ℝ) < (1 + 3 * 10 ^ (-11 : ℤ)) * (1 - 2.5 * 10 ^ (-11 : ℤ)) := by
  constructor <;> norm_num

-- Red witnesses. At `δ = 0.0116` the product `48 · δ · 1.78107` is below `1`, so the cutoff is
-- needed. With a gain of only `2·10^-11` against the omitted `2.5·10^-11` the product is below `1`.
#guard (48 * 0.0116 * 1.78107 < (1 : Float))
#guard ((1 + 2 * 1e-11) * (1 - 2.5 * 1e-11) < (1 : Rat))

/-! ### Exact numerics of the consecutive-gap density bound, room note 045 -/

/-- The weight `f(x) = (x - 4/3)_+^2 / x` of note 045 (charge `8/3` per selected index). -/
noncomputable def densityF2 (x : ℝ) : ℝ := (max (x - 4 / 3) 0) ^ 2 / x

/-- The product `U` of the CRT factors at `3` and `5` takes the values `15/8, 45/32, 15/16, 45/64`
with probabilities `(1, 4, 2, 8) / 15`. The probabilities sum to one, and `E U = 1`. -/
theorem U_law_mean :
    (1 / 15 : ℝ) + 4 / 15 + 2 / 15 + 8 / 15 = 1 ∧
      (1 / 15 : ℝ) * (15 / 8) + 4 / 15 * (45 / 32) + 2 / 15 * (15 / 16) + 8 / 15 * (45 / 64) = 1 := by
  constructor <;> norm_num

/-- `E U^2 = (9/8)(65/64)`, matching `1 + 1/(p-1)^3` at `p = 3` and `p = 5`. -/
theorem U_second_moment :
    (1 / 15 : ℝ) * (15 / 8) ^ 2 + 4 / 15 * (45 / 32) ^ 2 + 2 / 15 * (15 / 16) ^ 2
      + 8 / 15 * (45 / 64) ^ 2 = (9 / 8) * (65 / 64) := by
  norm_num

/-- `E f(U) < 23/2000`: only the values `15/8` and `45/32` exceed `4/3`. -/
theorem U_expected_f_lt :
    (1 / 15 : ℝ) * densityF2 (15 / 8) + 4 / 15 * densityF2 (45 / 32)
      + 2 / 15 * densityF2 (15 / 16) + 8 / 15 * densityF2 (45 / 64) < 23 / 2000 := by
  unfold densityF2
  norm_num [max_def]

/-- The variance numerics: the prime sum is below `1/131`, and `(1/131)/(1 - 1/131) = 1/130`. -/
theorem consecutive_variance_bound :
    (1 : ℝ) / 6 ^ 3 + 1 / 10 ^ 3 + 1 / 12 ^ 3 + 1 / 16 ^ 3 + 1 / 18 ^ 3 + 1 / (4 * 18 ^ 2)
      < 1 / 131 ∧ (1 / 131 : ℝ) / (1 - 1 / 131) = 1 / 130 := by
  constructor <;> norm_num

/-- The final constant of note 045:
`(3/8) (1/8 - 23/2000 - (3/4)(9/8)(65/64)/130) > 1/25`. -/
theorem consecutive_final_constant :
    (1 : ℝ) / 25 < 3 / 8 * (1 / 8 - 23 / 2000 - (3 / 4) * ((9 / 8) * (65 / 64)) / 130) := by
  norm_num

/-- `f'' = 32 / (9 x^3) ≤ 3/2` for `x ≥ 4/3`, so `f'` is `3/2`-Lipschitz there. -/
theorem densityF2_second_deriv_le {x : ℝ} (hx : 4 / 3 ≤ x) : 32 / (9 * x ^ 3) ≤ 3 / 2 := by
  have hx0 : 0 < x := by linarith
  rw [div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.2 hx) (sub_nonneg.2 hx)) (sub_nonneg.2 hx),
    sq_nonneg (x - 4 / 3), mul_nonneg hx0.le (sq_nonneg (x - 4 / 3))]

-- Red witnesses. The weight at `x = 15/8` is `0.1565`, so `E f(U)` is about `0.01144`, below
-- `23/2000 = 0.0115`. The final constant is thin: `0.04009 > 0.04`. Below the cutoff `x = 4/3`
-- the second derivative bound fails: at `x = 1`, `32 / 9 = 3.56 > 3/2`.
#guard ((1 / 15 : Float) * ((15 / 8 - 4 / 3) ^ 2 / (15 / 8))
        + 4 / 15 * ((45 / 32 - 4 / 3) ^ 2 / (45 / 32)) < 23 / 2000)
#guard (3 / 8 * (1 / 8 - 23 / 2000 - (3 / 4) * ((9 / 8) * (65 / 64)) / 130) - 1 / 25 < (0.0001 : Float))
#guard ((3 : ℚ) / 2 < 32 / (9 * 1 ^ 3))

/-! ### Independent exact recomputation of the `E f(U)` entry of room note 050 -/

/-- The piecewise-linear `k_i = k(i/4)` for the quarter weights `(13, 7, 7, 13)/10`
(room note 050), with `k_4 = 0`. -/
def quarterK : List ℚ := [109 / 50, 231 / 200, 91 / 100, 169 / 200, 0]

/-- The weight `f(x) = ∑_i ((x k_i - c)_+^2 - (x k_{i+1} - c)_+^2) / (8 x (k_i - k_{i+1}))`
of note 050 at charge `c = 9/5`. -/
def quarterF (x : ℚ) : ℚ :=
  ((List.range 4).map fun i =>
    ((max (x * quarterK[i]! - 9 / 5) 0) ^ 2 - (max (x * quarterK[i + 1]! - 9 / 5) 0) ^ 2) /
      (8 * x * (quarterK[i]! - quarterK[i + 1]!))).sum

/-- All `2^10` CRT states for the primes `3, 5, ..., 31`, as `(value, probability)`. -/
def crtStates : List (ℚ × ℚ) :=
  [3, 5, 7, 11, 13, 17, 19, 23, 29, 31].foldl
    (fun (acc : List (ℚ × ℚ)) (p : ℚ) =>
      acc.flatMap fun (v, w) =>
        [(v * (p / (p - 1)), w * (1 / p)), (v * (p * (p - 2) / (p - 1) ^ 2), w * ((p - 1) / p))])
    [(1, 1)]

-- The states number `1024`, the probabilities sum to `1`, and `E U = 1`.
#guard crtStates.length = 1024
#guard (crtStates.map (·.2)).sum = 1
#guard (crtStates.map fun (v, w) => v * w).sum = 1
-- Note 050 reports `E f(U) = 0.064170887` for the case "all". Recomputed exactly in `ℚ`.
#guard ((crtStates.map fun (v, w) => w * quarterF v).sum - 0.064170887).abs < 1 / 10 ^ 8
-- Red witness: uniform weights (`k_i = 2 (1 - i/4)`... here the two-point check `k_0 = 2.18`
-- versus `2`) change the value, so the entry depends on the quarter weights.
#guard ((crtStates.map fun (v, w) => w * quarterF v).sum - 0.0642).abs > 1 / 10 ^ 5

/-! ### Forced rows overflow a class, lounge notes 010 and 011 (Island 2 room 052) -/

/-- Overflow lemma. If a set `S` of rows inside a class `C` must each carry mark mass at least
`1`, and the class can carry total mass at most `cap < |S|`, then no nonnegative fractional
labeling exists. -/
theorem forced_rows_overflow {ι : Type*} [DecidableEq ι] (C S : Finset ι) (m : ι → ℝ)
    (hS : S ⊆ C) (hm : ∀ i ∈ C, 0 ≤ m i) (hforce : ∀ i ∈ S, 1 ≤ m i) {cap : ℝ}
    (hcap : ∑ i ∈ C, m i ≤ cap) (hcard : cap < S.card) : False := by
  have h1 : (S.card : ℝ) ≤ ∑ i ∈ S, m i := by
    simpa using Finset.card_nsmul_le_sum S m 1 hforce
  have h2 : ∑ i ∈ S, m i ≤ ∑ i ∈ C, m i := Finset.sum_le_sum_of_subset_of_nonneg hS
    (fun i hi _ => hm i hi)
  linarith

/-- The numbers of lounge note 011, item 3: the class `7 mod 13` has `17` rows and deficit `12`,
so capacity `17 - 12 = 5`, while `6` rows are forced. -/
theorem island2_052_overflow_numbers : (17 : ℝ) - 12 < 6 := by norm_num

-- Checks of the six forced rows of note 011 (row `k - 216`): residues mod 33 and mod 13.
#guard ([33, 85, 98, 163, 176, 202].map (· % 33)) = [0, 19, 32, 31, 11, 4]
#guard ([33, 85, 98, 163, 176, 202].all (· % 13 = 7))
-- Note 010, the six rows `k = 145..150`: the allowed seats are the numbers coprime to `2310`,
-- and the primes in `[869, 901]` are `877, 881, 883, 887`.
#guard ((List.range 33).map (· + 869)).filter (fun n => Nat.gcd n 2310 = 1)
  = [871, 877, 881, 883, 887, 893, 899, 901]
#guard ((List.range 33).map (· + 869)).filter (fun n => decide n.Prime) = [877, 881, 883, 887]
-- Red witness: with a spare row (capacity `6`) the overflow disappears.
#guard !((6 : ℚ) < 6)

/-! ### Recess batch 2: notes 022 and 024 -/

/-- Note 022, the cut: if twin mass `T` is at least `Ae + Be - 3 - b2 - a1` and each of the four
measured counts is within `ε` of the target `(4, 3, 1, 2)`, then `T ≥ 1 - 4ε`. -/
theorem cut_floor_tolerance (T Ae Be b2 a1 ε : ℝ)
    (hT : Ae + Be - 3 - b2 - a1 ≤ T)
    (hA : |Ae - 4| ≤ ε) (hB : |Be - 3| ≤ ε) (hb : |b2 - 1| ≤ ε) (ha : |a1 - 2| ≤ ε) :
    1 - 4 * ε ≤ T := by
  rw [abs_le] at hA hB hb ha
  linarith [hA.1, hA.2, hB.1, hB.2, hb.1, hb.2, ha.1, ha.2]

/-- Note 024: a bin that needs `need` marks, whose other seats hold at most `cap`, forces mass
`need - cap` on the one remaining row. -/
theorem forced_single_row {ι : Type*} [DecidableEq ι] (S : Finset ι) (r : ι) (hr : r ∈ S)
    (m : ι → ℝ) {need cap : ℝ} (hneed : need ≤ ∑ i ∈ S, m i)
    (hcap : ∑ i ∈ S.erase r, m i ≤ cap) : need - cap ≤ m r := by
  rw [← Finset.add_sum_erase S m hr] at hneed
  linarith

-- Note 022 at the measured counts: `4 + 3 - 3 - 1 - 2 = 1`, and at `ε = 1/4` the floor is `0`.
#guard ((4 : ℚ) + 3 - 3 - 1 - 2 = 1)
#guard (1 - 4 * (1 / 4 : ℚ) = 0)
-- Note 024, odd A bin needs `2`, class `2 mod 3` holds `1`, so row 147 carries `2 - 1 = 1`.
#guard ((2 : ℚ) - 1 = 1)
-- Red witness: with `ε = 1/3` the floor `1 - 4/3` is negative, so no mass is forced.
#guard !((0 : ℚ) ≤ 1 - 4 * (1 / 3))


/-- Stratum-Caliper's three-line lemma (lounge 020): split `I` into `I0` and the rest. -/
theorem sum_le_target {ι : Type*} [DecidableEq ι] (I I0 : Finset ι) (h0 : I0 ⊆ I)
    (φ u : ι → ℝ) (hout : ∀ i ∈ I, i ∉ I0 → φ i ≤ 0) (hin : ∀ i ∈ I0, φ i ≤ u i) :
    ∑ i ∈ I, φ i ≤ ∑ i ∈ I0, u i := by
  rw [← Finset.sum_sdiff h0]
  have h1 : ∑ i ∈ I \ I0, φ i ≤ 0 :=
    Finset.sum_nonpos fun i hi => hout i (Finset.mem_sdiff.mp hi).1 (Finset.mem_sdiff.mp hi).2
  have h2 : ∑ i ∈ I0, φ i ≤ ∑ i ∈ I0, u i := Finset.sum_le_sum hin
  linarith

/-- `weighted_dimmer_le` is the instance `I = range (N+1)`, `I0 = {0}`, `φ j = q j * c j * t^j`,
`u 0 = q 0 * c 0`. -/
theorem weighted_dimmer_le_via_target (q c : ℕ → ℝ) (hq : ∀ j, 1 ≤ j → q j ≤ 0)
    (hc : ∀ j, 0 ≤ c j) {t : ℝ} (ht : 0 ≤ t) (N : ℕ) :
    ∑ j ∈ Finset.range (N + 1), q j * c j * t ^ j ≤ q 0 * c 0 := by
  have h := sum_le_target (Finset.range (N + 1)) {0} (by simp)
    (fun j => q j * c j * t ^ j) (fun _ => q 0 * c 0)
    (fun j _ hj => by
      have hj0 : j ≠ 0 := by simpa using hj
      exact mul_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonpos_of_nonneg (hq j (Nat.one_le_iff_ne_zero.mpr hj0)) (hc j))
        (pow_nonneg ht _))
    (fun j hj => by
      have : j = 0 := by simpa using hj
      subst this; simp)
  simpa using h

end Conf2

end ConferenceNotes.Round01.Island1
