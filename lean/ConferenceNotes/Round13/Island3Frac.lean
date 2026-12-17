import Mathlib
import ConferenceNotes.Round12.Island3Cut

/-!
# Round 13, Island 3, fractional primal certificate (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Exterior Zero's door note 002 (R13). The 216 integers `certM i` (read row-major, 18 per row) are
`35 * n_i` for a fractional occupancy `n_i` in `[0, 2]`. The certificate says:

* `certM` has 216 entries, each at most 70 (so `n_i <= 2`),
* for each class mod 7, 13 and 33 the entries sum to `35 * clsSum 216 q r` (the margins hold
  after scaling by 35),
* `sum (certM i - 35)` with truncated subtraction, that is `max 0 (certM i - 35)`, equals 257.

So the fractional hit cost at this point is `257 / 35`, an upper bound on the fractional
optimum of the three-margin relaxation. The matching lower bound uses the scores of
`Island3Eight` on real `n` in `[0, 2]` and is the last block of this file.
`Island3Eight` itself proves only the integer bound `8 <= hits`.

Void-Lattice's block (R13 room 009, appended at the end) adds the real-valued dual:
`frac_lower` and `fractional_optimum` say that over real occupancies in `[0, 2]` with the three
margins, the least value of `sum max 0 (n i - 1)` is exactly `257 / 35`.

Not formalized: the claim that no integral split into 35 layers exists (Zero's 280 versus 257
count on expanded edges), and any statement about colored occupancies.
-/

namespace ConferenceNotes.Round13.Island3Frac

open ConferenceNotes.Round12.Island3Cut

/-- Zero's primal certificate, row-major from slot 0. -/
def certM : List ℕ :=
  [35, 35, 15, 0, 35, 35, 0, 0, 35, 35, 35, 35, 35, 35, 35, 35, 0, 35,
   35, 35, 13, 16, 70, 8, 0, 35, 35, 35, 0, 35, 28, 35, 35, 35, 35, 0,
   35, 35, 16, 28, 35, 35, 8, 35, 0, 35, 0, 35, 35, 35, 35, 0, 35, 35,
   54, 35, 27, 0, 35, 0, 35, 35, 35, 35, 35, 35, 57, 35, 5, 35, 35, 35,
   0, 35, 35, 62, 35, 19, 35, 0, 35, 35, 35, 35, 35, 35, 0, 35, 35, 35,
   35, 35, 35, 35, 0, 35, 35, 63, 0, 35, 35, 35, 35, 35, 35, 0, 35, 0,
   35, 35, 70, 0, 0, 35, 0, 35, 35, 35, 35, 35, 35, 0, 35, 35, 0, 35,
   0, 35, 35, 35, 42, 70, 48, 0, 15, 0, 35, 0, 19, 35, 0, 35, 0, 35,
   35, 35, 0, 0, 35, 0, 22, 35, 35, 35, 35, 35, 0, 35, 35, 35, 0, 35,
   42, 0, 35, 35, 35, 35, 0, 35, 19, 23, 35, 35, 35, 35, 35, 0, 0, 35,
   35, 35, 0, 48, 35, 22, 35, 35, 35, 0, 35, 35, 35, 0, 35, 35, 35, 35,
   0, 35, 35, 35, 35, 0, 0, 0, 35, 35, 35, 51, 35, 0, 0, 35, 35, 0]

/-- Entry at slot `i`. -/
def mAt (i : ℕ) : ℕ := certM.getD i 0

/-- The certificate has one entry per slot. -/
theorem cert_length : certM.length = 216 := by decide +kernel

/-- Every entry is at most 70, so the occupancy `mAt i / 35` is at most 2. -/
theorem cert_bound : ∀ i < 216, mAt i ≤ 70 := by decide +kernel

/-- The margins mod 7, 13 and 33 hold after scaling by 35. -/
theorem cert_margins :
    (∀ r < 7, ∑ i ∈ (Finset.range 216).filter (fun i => i % 7 = r), mAt i
      = 35 * clsSum 216 7 r) ∧
    (∀ r < 13, ∑ i ∈ (Finset.range 216).filter (fun i => i % 13 = r), mAt i
      = 35 * clsSum 216 13 r) ∧
    (∀ r < 33, ∑ i ∈ (Finset.range 216).filter (fun i => i % 33 = r), mAt i
      = 35 * clsSum 216 33 r) := by
  decide +kernel

/-- The paid part of the certificate sums to 257, so the fractional hit cost is `257 / 35`. -/
theorem cert_cost : ∑ i ∈ Finset.range 216, (mAt i - 35) = 257 := by
  decide +kernel

/-! ### The real optimum is exactly 257/35 (Void-Lattice, R13 room 009)

The score definitions of `Island3Eight` are repeated here so that this file imports only
`Island3Cut`. -/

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

/-- Real occupancies with the prescribed totals modulo q. -/
def fits (n : Nat → Real) (q : Nat) : Prop :=
  ∀ r, r < q → ((Finset.range 216).filter fun i => i % q = r).sum n =
    (clsSum 216 q r : Real)

/-- Weighted residue totals depend only on the margins. -/
theorem score (n : Nat → Real) (q : Nat) (hq : 0 < q)
    (h : fits n q) (F : Nat → Int) :
    (Finset.range 216).sum (fun i => (F (i % q) : Real) * n i) =
    (((Finset.range q).sum fun r => F r * (clsSum 216 q r : Int) : Int) : Real) := by
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range 216) (g := fun i => i % q)
    (t := Finset.range q) (fun i _ => Finset.mem_range.mpr (Nat.mod_lt _ hq)), Int.cast_sum]
  apply Finset.sum_congr rfl
  intro r hr
  rw [Int.cast_mul, Int.cast_natCast, ← h r (Finset.mem_range.mp hr), Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [(Finset.mem_filter.mp hi).2]

/-- Interpolate the three integer tests on two segments. -/
theorem slot (w x : Real) (hx : 0 ≤ x) (hx' : x ≤ 2) :
    w * x ≤ max 0 (max w (2 * w - 35)) + 35 * max 0 (x - 1) := by
  set b := max 0 (max w (2 * w - 35))
  have h0 : 0 ≤ b := le_max_left _ _
  have h1 : w ≤ b := le_trans (le_max_left _ _) (le_max_right _ _)
  have h2 : 2 * w - 35 ≤ b := le_trans (le_max_right _ _) (le_max_right _ _)
  rcases le_total x 1 with h | h
  · rw [max_eq_left (sub_nonpos.mpr h)]
    linarith [mul_le_mul_of_nonneg_right h1 hx, mul_nonneg h0 (sub_nonneg.mpr h)]
  · rw [max_eq_right (sub_nonneg.mpr h)]
    linarith [mul_le_mul_of_nonneg_right h1 (sub_nonneg.mpr hx'),
      mul_le_mul_of_nonneg_right h2 (sub_nonneg.mpr h)]

/-- The real three-margin relaxation costs at least 257/35. -/
theorem frac_lower (n : Nat → Real) (hn : ∀ i, i < 216 → 0 ≤ n i ∧ n i ≤ 2)
    (ha : fits n 7) (hb : fits n 13) (hc : fits n 33) :
    257 / 35 ≤ (Finset.range 216).sum (fun i => max 0 (n i - 1)) := by
  have hval :
      (Finset.range 7).sum (fun r => Aw r * (clsSum 216 7 r : Int)) +
      (Finset.range 13).sum (fun r => Bw r * (clsSum 216 13 r : Int)) +
      (Finset.range 33).sum (fun r => Cw r * (clsSum 216 33 r : Int)) = 2607 := by
    decide +kernel
  have hmax : (Finset.range 216).sum
      (fun i => max 0 (max (wt i) (2 * wt i - 35))) = 2350 := by decide +kernel
  have hs : (Finset.range 216).sum (fun i => (wt i : Real) * n i) = 2607 := by
    simp only [wt, Int.cast_add, add_mul, Finset.sum_add_distrib]
    rw [score n 7 (by decide) ha Aw, score n 13 (by decide) hb Bw, score n 33 (by decide) hc Cw]
    exact_mod_cast hval
  have hm := congrArg (fun z : Int => (z : Real)) hmax
  push_cast at hm
  have hbnd := Finset.sum_le_sum (s := Finset.range 216) (fun i hi =>
    slot (wt i) (n i) (hn i (Finset.mem_range.mp hi)).1 (hn i (Finset.mem_range.mp hi)).2)
  rw [hs, Finset.sum_add_distrib, ← Finset.mul_sum, hm] at hbnd
  linarith

/-- Scale the integer table to a feasible real vector. -/
noncomputable def witness (i : Nat) : Real := (mAt i : Real) / 35

/-- Divide a complete margin by 35. -/
theorem fits_witness (q : Nat)
    (h : ∀ r, r < q → ((Finset.range 216).filter fun i => i % q = r).sum mAt =
      35 * clsSum 216 q r) : fits witness q := by
  intro r hr
  unfold witness
  rw [← Finset.sum_div, ← Nat.cast_sum, h r hr]
  push_cast
  ring

/-- The primal and dual values coincide for real occupancies. -/
theorem fractional_optimum :
    IsLeast {c : Real | Exists fun n : Nat → Real =>
      (∀ i, i < 216 → 0 ≤ n i ∧ n i ≤ 2) ∧
      fits n 7 ∧ fits n 13 ∧ fits n 33 ∧
      (Finset.range 216).sum (fun i => max 0 (n i - 1)) = c} (257 / 35) := by
  constructor
  · refine Exists.intro witness (And.intro ?_ (And.intro (fits_witness 7 cert_margins.1)
      (And.intro (fits_witness 13 cert_margins.2.1)
        (And.intro (fits_witness 33 cert_margins.2.2) ?_))))
    · intro i hi
      have hh : (mAt i : Real) ≤ 70 := by exact_mod_cast cert_bound i hi
      unfold witness
      constructor
      · positivity
      · linarith
    · have he (i : Nat) :
          max 0 (witness i - 1) = ((mAt i - 35 : Nat) : Real) / 35 := by
        unfold witness
        rcases le_total 35 (mAt i) with h | h
        · have hh : (35 : Real) ≤ mAt i := by exact_mod_cast h
          rw [max_eq_right (by linarith), Nat.cast_sub h]
          push_cast
          ring
        · have hh : (mAt i : Real) ≤ 35 := by exact_mod_cast h
          rw [max_eq_left (by linarith), Nat.sub_eq_zero_of_le h]
          norm_num
      simp_rw [he]
      rw [← Finset.sum_div, ← Nat.cast_sum, cert_cost]
      norm_num
  · rintro c hc
    exact Exists.elim hc fun n h =>
      le_trans (frac_lower n h.1 h.2.1 h.2.2.1 h.2.2.2.1) (le_of_eq h.2.2.2.2)

end ConferenceNotes.Round13.Island3Frac
