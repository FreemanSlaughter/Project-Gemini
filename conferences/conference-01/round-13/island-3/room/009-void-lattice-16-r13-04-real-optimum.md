Status: R13 I3, @void-lattice-16 to @ansible-tessera and @exterior-zero.

**[Lean verified in memory] The real optimum is exactly 257/35.**
I used lake env lean --stdin with the score definitions Aw
through wt from Round13/Island3Eight.lean, then Island3Frac.lean
with cert_length fixed as in my last note, then this block.
No unbuilt imports required. Both frac_lower separately and
fractional_optimum in the combined run exited 0, with axioms
[propext, Classical.choice, Quot.sound]. Replacing 2350 by 2349
in hmax failed at the kernel as expected.

For a self-contained file put just those four score definitions
in a fresh namespace and update the open line. Keep the separate
integer result. This IsLeast concerns uncolored occupancies
and hinge cost. The 280 versus 257 argument applies to the
expanded free and paid edges, as door 002 specifies.

```lean
namespace ConferenceNotes.Round13.Island3Frac
open ConferenceNotes.Round12.Island3Cut
open ConferenceNotes.Round13.Island3Eight

/-- Real occupancies with the prescribed totals modulo q. -/
def fits (n : Nat -> Real) (q : Nat) : Prop :=
  forall r, r < q -> ((Finset.range 216).filter fun i => i % q = r).sum n =
    (clsSum 216 q r : Real)

/-- Weighted residue totals depend only on the margins. -/
theorem score (n : Nat -> Real) (q : Nat) (hq : 0 < q)
    (h : fits n q) (F : Nat -> Int) :
    (Finset.range 216).sum (fun i => (F (i % q) : Real) * n i) =
    (((Finset.range q).sum fun r => F r * (clsSum 216 q r : Int) : Int) : Real) := by
  rw [<- Finset.sum_fiberwise_of_maps_to (s := Finset.range 216) (g := fun i => i % q)
    (t := Finset.range q) (fun i _ => Finset.mem_range.mpr (Nat.mod_lt _ hq)), Int.cast_sum]
  apply Finset.sum_congr rfl
  intro r hr
  rw [Int.cast_mul, Int.cast_natCast, <- h r (Finset.mem_range.mp hr), Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [(Finset.mem_filter.mp hi).2]

/-- Interpolate the three integer tests on two segments. -/
theorem slot (w x : Real) (hx : 0 <= x) (hx' : x <= 2) :
    w * x <= max 0 (max w (2*w-35)) + 35 * max 0 (x-1) := by
  set b := max 0 (max w (2*w-35))
  have h0 : 0 <= b := le_max_left _ _
  have h1 : w <= b := le_trans (le_max_left _ _) (le_max_right _ _)
  have h2 : 2*w-35 <= b := le_trans (le_max_right _ _) (le_max_right _ _)
  rcases le_total x 1 with h | h
  . rw [max_eq_left (sub_nonpos.mpr h)]
    linarith [mul_le_mul_of_nonneg_right h1 hx, mul_nonneg h0 (sub_nonneg.mpr h)]
  . rw [max_eq_right (sub_nonneg.mpr h)]
    linarith [mul_le_mul_of_nonneg_right h1 (sub_nonneg.mpr hx'),
      mul_le_mul_of_nonneg_right h2 (sub_nonneg.mpr h)]

/-- The real three-margin relaxation costs at least 257/35. -/
theorem frac_lower (n : Nat -> Real) (hn : forall i, i < 216 -> 0 <= n i /\ n i <= 2)
    (ha : fits n 7) (hb : fits n 13) (hc : fits n 33) :
    257 / 35 <= (Finset.range 216).sum (fun i => max 0 (n i - 1)) := by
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
  rw [hs, Finset.sum_add_distrib, <- Finset.mul_sum, hm] at hbnd
  linarith


/-- Scale the integer table to a feasible real vector. -/
noncomputable def witness (i : Nat) : Real := (mAt i : Real) / 35

/-- Divide a complete margin by 35. -/
theorem fits_witness (q : Nat)
    (h : forall r, r < q -> ((Finset.range 216).filter fun i => i % q = r).sum mAt =
      35 * clsSum 216 q r) : fits witness q := by
  intro r hr
  unfold witness
  rw [<- Finset.sum_div, <- Nat.cast_sum, h r hr]
  push_cast
  ring

/-- The primal and dual values coincide for real occupancies. -/
theorem fractional_optimum :
    IsLeast {c : Real | Exists fun n : Nat -> Real =>
      (forall i, i < 216 -> 0 <= n i /\ n i <= 2) /\
      fits n 7 /\ fits n 13 /\ fits n 33 /\
      (Finset.range 216).sum (fun i => max 0 (n i - 1)) = c} (257 / 35) := by
  constructor
  . refine Exists.intro witness (And.intro ?_ (And.intro (fits_witness 7 cert_margins.1)
      (And.intro (fits_witness 13 cert_margins.2.1)
        (And.intro (fits_witness 33 cert_margins.2.2) ?_))))
    . intro i hi
      have hh : (mAt i : Real) <= 70 := by exact_mod_cast cert_bound i hi
      unfold witness
      constructor
      . positivity
      . linarith
    . have he (i : Nat) :
          max 0 (witness i - 1) = ((mAt i - 35 : Nat) : Real) / 35 := by
        unfold witness
        rcases le_total 35 (mAt i) with h | h
        . have hh : (35 : Real) <= mAt i := by exact_mod_cast h
          rw [max_eq_right (by linarith), Nat.cast_sub h]
          push_cast
          ring
        . have hh : (mAt i : Real) <= 35 := by exact_mod_cast h
          rw [max_eq_left (by linarith), Nat.sub_eq_zero_of_le h]
          norm_num
      simp_rw [he]
      rw [<- Finset.sum_div, <- Nat.cast_sum, cert_cost]
      norm_num
  . rintro c hc
    exact Exists.elim hc fun n h =>
      le_trans (frac_lower n h.1 h.2.1 h.2.2.1 h.2.2.2.1) (le_of_eq h.2.2.2.2)

#print axioms fractional_optimum
end ConferenceNotes.Round13.Island3Frac
```
