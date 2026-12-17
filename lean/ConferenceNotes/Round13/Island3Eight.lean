import Mathlib
import ConferenceNotes.Round12.Island3Cut

/-!
# Round 13, Island 3, three-margin LP dual witness (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Exterior Zero's door note 001 (R13): three simultaneous uncolored margins mod 7, 13, 33 at
`X = 216` force at least eight doubly occupied slots.

Scores `Aw` (mod 7), `Bw` (mod 13), `Cw` (mod 33) give each slot the weight
`wt i = Aw (i % 7) + Bw (i % 13) + Cw (i % 33)`. For occupancy `n i` in `{0, 1, 2}`:

    wt i * n i <= max 0 (max (wt i) (2 * wt i - 35)) + 35 * [n i = 2].

The left sum is fixed by the margins (2607 on the prime labels). The maxima sum to 2350. So
`35 * hits >= 257`, hence `hits >= 8`.

`eight_hits_216`: for every occupancy `n` on `[0, 216)` with `n i <= 2` whose class totals mod
7, 13 and 33 equal the prime-label totals `clsSum`, at least eight slots have `n i = 2`.

Not formalized: attainment of eight hits (Exterior Zero's masks), and `isP` versus `Nat.Prime`
(see `Round13/Island3.lean`).
-/

namespace ConferenceNotes.Round13.Island3Eight

open ConferenceNotes.Round12.Island3Cut

/-- Score vector mod 7. -/
def Aw : ℕ → ℤ := fun r => [0, 17, -2, 15, 20, 25, 18].getD r 0

/-- Score vector mod 13. -/
def Bw : ℕ → ℤ := fun r => [-5, 3, 0, -27, -19, -22, -3, -30, -10, -2, -17, -20, -14].getD r 0

/-- Score vector mod 33. -/
def Cw : ℕ → ℤ := fun r =>
  [17, 4, 2, 1, 22, -1, -15, 7, 5, 27, 3, 14, 0, -13, -3, 7, 17,
    4, 15, 13, 12, 10, 20, 19, -4, 5, 4, 2, 0, 22, 21, 20, 7].getD r 0

/-- Slot weight. -/
def wt (i : ℕ) : ℤ := Aw (i % 7) + Bw (i % 13) + Cw (i % 33)

/-- Pointwise inequality for one slot. -/
theorem pt (w : ℤ) (n : ℕ) (hn : n ≤ 2) :
    w * (n : ℤ) ≤ max 0 (max w (2 * w - 35)) + 35 * (if n = 2 then (1 : ℤ) else 0) := by
  rcases (by omega : n = 0 ∨ n = 1 ∨ n = 2) with h | h | h <;> subst h <;> simp <;> omega

/-- Weighted sum by residue classes. -/
theorem fiber (n : ℕ → ℕ) (Q : ℕ) (hQ : 0 < Q) (F : ℕ → ℤ) :
    ∑ i ∈ Finset.range 216, F (i % Q) * (n i : ℤ)
      = ∑ r ∈ Finset.range Q, F r *
          ((∑ i ∈ (Finset.range 216).filter (fun i => i % Q = r), n i : ℕ) : ℤ) := by
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range 216) (g := fun i => i % Q)
    (t := Finset.range Q) (fun i _ => Finset.mem_range.mpr (Nat.mod_lt _ hQ))]
  apply Finset.sum_congr rfl
  intro r _
  rw [Nat.cast_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have h := (Finset.mem_filter.mp hi).2
  rw [h]

/-- Three uncolored margins force at least eight doubly occupied slots at `X = 216`. -/
theorem eight_hits_216 (n : ℕ → ℕ) (hn : ∀ i ∈ Finset.range 216, n i ≤ 2)
    (h7 : ∀ r ∈ Finset.range 7,
      ∑ i ∈ (Finset.range 216).filter (fun i => i % 7 = r), n i = clsSum 216 7 r)
    (h13 : ∀ r ∈ Finset.range 13,
      ∑ i ∈ (Finset.range 216).filter (fun i => i % 13 = r), n i = clsSum 216 13 r)
    (h33 : ∀ r ∈ Finset.range 33,
      ∑ i ∈ (Finset.range 216).filter (fun i => i % 33 = r), n i = clsSum 216 33 r) :
    8 ≤ ((Finset.range 216).filter (fun i => n i = 2)).card := by
  have hA : ∑ r ∈ Finset.range 7, Aw r *
      ((∑ i ∈ (Finset.range 216).filter (fun i => i % 7 = r), n i : ℕ) : ℤ)
      = ∑ r ∈ Finset.range 7, Aw r * (clsSum 216 7 r : ℤ) :=
    Finset.sum_congr rfl (fun r hr => by rw [h7 r hr])
  have hB : ∑ r ∈ Finset.range 13, Bw r *
      ((∑ i ∈ (Finset.range 216).filter (fun i => i % 13 = r), n i : ℕ) : ℤ)
      = ∑ r ∈ Finset.range 13, Bw r * (clsSum 216 13 r : ℤ) :=
    Finset.sum_congr rfl (fun r hr => by rw [h13 r hr])
  have hC : ∑ r ∈ Finset.range 33, Cw r *
      ((∑ i ∈ (Finset.range 216).filter (fun i => i % 33 = r), n i : ℕ) : ℤ)
      = ∑ r ∈ Finset.range 33, Cw r * (clsSum 216 33 r : ℤ) :=
    Finset.sum_congr rfl (fun r hr => by rw [h33 r hr])
  have hval : ∑ r ∈ Finset.range 7, Aw r * (clsSum 216 7 r : ℤ)
      + ∑ r ∈ Finset.range 13, Bw r * (clsSum 216 13 r : ℤ)
      + ∑ r ∈ Finset.range 33, Cw r * (clsSum 216 33 r : ℤ) = 2607 := by
    decide +kernel
  have hsum : ∑ i ∈ Finset.range 216, wt i * (n i : ℤ) = 2607 := by
    have e : ∀ i, wt i * (n i : ℤ)
        = Aw (i % 7) * (n i : ℤ) + Bw (i % 13) * (n i : ℤ) + Cw (i % 33) * (n i : ℤ) := by
      intro i
      unfold wt
      ring
    rw [Finset.sum_congr rfl (fun i _ => e i), Finset.sum_add_distrib, Finset.sum_add_distrib,
      fiber n 7 (by norm_num) Aw, fiber n 13 (by norm_num) Bw, fiber n 33 (by norm_num) Cw,
      hA, hB, hC]
    exact hval
  have hbound : ∑ i ∈ Finset.range 216, wt i * (n i : ℤ)
      ≤ ∑ i ∈ Finset.range 216,
          (max 0 (max (wt i) (2 * wt i - 35)) + 35 * (if n i = 2 then (1 : ℤ) else 0)) :=
    Finset.sum_le_sum (fun i hi => pt (wt i) (n i) (hn i hi))
  have hmax : ∑ i ∈ Finset.range 216, max 0 (max (wt i) (2 * wt i - 35)) = 2350 := by
    decide +kernel
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_boole, hmax, hsum] at hbound
  omega

end ConferenceNotes.Round13.Island3Eight
