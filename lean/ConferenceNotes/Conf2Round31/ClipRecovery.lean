import ConferenceNotes.Conf2Round30.Recovery

/-!
# Exact recovery of peak cost with one extra slot per three

Compare two packings by adding a fixed charge per label to the sum of peaks.
The choice of charge depends on whether a heavy peak occurs in a lightly loaded block.
-/

namespace Conf2Round31.ClipRecovery
open Finset Conf2Round30.MassPacking Conf2Round30.ExtraSlot Conf2Round30.Recovery
noncomputable section

variable {α : Type*} [DecidableEq α] {w : α → ℝ} {ρ : ℝ}
variable {P R : Finset (Finset α)} {s B : Finset α}

/-- In the heavy case charge only labels at least one third of capacity. -/
def fee (ρ : ℝ) (heavy : Bool) (x : ℝ) :=
  if heavy then (if 3*x < ρ then 0 else if 2*x < ρ then ρ/3 else ρ-x)
  else min x (ρ/3)

/-- Peak plus the label charges of a block. -/
def credit (w : α → ℝ) (ρ : ℝ) (h : Bool) (B : Finset α) :=
  peak w B + ∑ x ∈ B, fee ρ h (w x)

omit [DecidableEq α] in
/-- No member exceeds the peak. -/
theorem under_peak {x : α} (hx : x ∈ B) : w x ≤ peak w B := by
  simp only [peak, show B.Nonempty from ⟨x,hx⟩, ↓reduceDIte]
  exact le_sup' w hx

omit [DecidableEq α] in
/-- An occupied slot receives positive credit. -/
theorem positive (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ)
    (h : Bool) (hb : B.Nonempty) : 0 < credit w ρ h B := by
  obtain ⟨a,ha,he⟩ := peak_mem w hb
  unfold credit
  rw [he]
  refine add_pos_of_pos_of_nonneg (hw _) (sum_nonneg ?_)
  intro x _
  cases h
  · exact le_min (hw x).le (by linarith [hw x,hr x])
  · simp [fee]
    split_ifs <;> linarith [hw x,hr x]

/-- For either charge rule any feasible block receives at most four thirds. -/
theorem upper (hpos : 0 < ρ) (hw : ∀ x, 0 < w x) (h : Bool) (hb : B.Nonempty)
    (hc : (∑ x ∈ B, w x) < ρ) : 3 * credit w ρ h B ≤ 4*ρ := by
  obtain ⟨a,ha,hp⟩ := peak_mem w hb
  have hs := sum_erase_add B w ha
  unfold credit
  rw [hp, ← sum_erase_add B (fun x => fee ρ h (w x)) ha]
  cases h
  · have hh : (∑ x ∈ B.erase a, fee ρ false (w x)) ≤ ∑ x ∈ B.erase a, w x :=
      sum_le_sum fun x _ => min_le_left _ _
    have hm : fee ρ false (w a) ≤ ρ/3 := min_le_right _ _
    linarith
  by_cases ht : 3*w a < ρ
  · have hz : (∑ x ∈ B.erase a, fee ρ true (w x)) = 0 := by
      refine sum_eq_zero fun x hx => ?_
      have hx' : 3*w x < ρ := by
        linarith [under_peak (w := w) (mem_of_mem_erase hx)]
      simp [fee,hx']
    rw [hz]
    simp [fee,ht]
    linarith [hw a,hz]
  have hu : w a + fee ρ true (w a) ≤ ρ := by
    simp [fee,ht]
    split <;> linarith
  have hv : (∑ x ∈ B.erase a, fee ρ true (w x)) ≤ ρ/3 := by
    by_cases he : ∃ x ∈ B.erase a, ρ ≤ 3*w x
    · obtain ⟨x,hx,hx'⟩ := he
      have heq := sum_erase_add (B.erase a) w hx
      rw [← sum_erase_add _ _ hx]
      have hz : (∑ y ∈ (B.erase a).erase x, fee ρ true (w y)) = 0 := by
        refine sum_eq_zero fun y hy => ?_
        have hy' : 3*w y < ρ := by
          linarith [single_le_sum (f := w) (fun z _ => (hw z).le) hy]
        simp [fee,hy']
      have hx2 : 2*w x < ρ := by
        linarith [under_peak (w := w) (mem_of_mem_erase hx),
          sum_nonneg (s := (B.erase a).erase x) (fun z _ => (hw z).le)]
      rw [hz]
      simp [fee,hx2,not_lt.mpr hx']
    push Not at he
    have hz : (∑ x ∈ B.erase a, fee ρ true (w x)) = 0 :=
      sum_eq_zero fun x hx => by simp [fee,he x hx]
    rw [hz]; linarith [hw a]
  linarith

/-- A clipped price below capacity in a block with a successor requires
a peak of at least a third and a load below two thirds. -/
theorem before_low (hpos : 0 < ρ) (hw : ∀ x, 0 < w x) {D E : Finset α} (hd : D.Nonempty) (he : E.Nonempty)
    (hb : Before w ρ D E) (hl : credit w ρ false D < ρ) :
    2*ρ ≤ 3*credit w ρ false D ∧ 3*(∑ x ∈ D, w x) < 2*ρ ∧
      ρ ≤ 3*peak w D := by
  obtain ⟨a,ha,hp⟩ := peak_mem w hd
  obtain ⟨y,hy⟩ := he
  have hh : ρ ≤ 3*peak w D := by
    by_contra! ht
    have hz : (∑ x ∈ D, fee ρ false (w x)) = ∑ x ∈ D, w x := by
      refine sum_congr rfl fun x hx => min_eq_left ?_
      linarith [under_peak (w := w) hx]
    unfold credit at hl
    linarith [(hb y hy).1,(hb y hy).2]
  have hf : fee ρ false (w a) = ρ/3 := min_eq_right (by linarith)
  have hs := sum_erase_add D (fun x => fee ρ false (w x)) ha
  have hq : (∑ x ∈ D.erase a, fee ρ false (w x)) < ρ/3 := by
    unfold credit at hl
    linarith
  have nonneg (x) (_hx : x ∈ D.erase a) : 0 ≤ fee ρ false (w x) :=
    le_min (hw x).le (by linarith [hw a, (hb y hy).1, hw y])
  have hz : (∑ x ∈ D.erase a, fee ρ false (w x)) = ∑ x ∈ D.erase a, w x := by
    refine sum_congr rfl fun x hx => ?_
    have hx' := (single_le_sum nonneg hx).trans_lt hq
    exact min_eq_left (le_of_not_ge fun h => hx'.not_ge (le_min h le_rfl))
  have ht := sum_erase_add D w ha
  unfold credit at *
  exact ⟨by linarith [sum_nonneg nonneg],by linarith,hh⟩

omit [DecidableEq α] in
/-- If all labels are at least a third and the peak is light, a deficient
slot consists of a single label. -/
theorem singleton_low (h : Bool) (hp : 0 < ρ) (hb : B.Nonempty)
    (hs : ∀ x ∈ B, ρ ≤ 3*w x) (hl : 2*peak w B < ρ) (hc : credit w ρ h B < ρ) :
    2*(∑ x ∈ B, w x) < ρ ∧ 2*ρ ≤ 3*credit w ρ h B := by
  obtain ⟨a,ha,he⟩ := peak_mem w hb
  have hz : (∑ x ∈ B, fee ρ h (w x)) = B.card * (ρ/3) := by
    rw [← nsmul_eq_mul,← sum_const]
    apply sum_congr rfl
    intro x hx
    have ht : 2*w x < ρ := by linarith [under_peak (w := w) hx]
    cases h
    · exact min_eq_right (by linarith [hs x hx])
    · simp [fee,not_lt.mpr (hs x hx),ht]
  unfold credit at *
  have hn : (B.card : ℝ) < 2 := by
    apply lt_of_mul_lt_mul_right _ hp.le
    linarith [hs a ha]
  have hn' : B.card < 2 := by exact_mod_cast hn
  obtain ⟨x,hx⟩ := card_eq_one.mp (show B.card = 1 by have := card_pos.mpr hb; omega)
  have hxa : x = a := by simpa [hx,eq_comm] using ha
  have hsum : (∑ y ∈ B, w y) = w a := by rw [hx,hxa,sum_singleton]
  have hcard : B.card = 1 := by rw [hx,card_singleton]
  rw [hcard,Nat.cast_one] at hz
  exact ⟨by linarith,by linarith [hs a ha]⟩

/-- If two slots fall short of capacity in credit, the later one has
load below half and both credits are at least two thirds. -/
theorem choose_fee (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hp : 0 < ρ)
    (hR : Pack w ρ s R) (ho : Ordered w ρ R) :
    ∃ h : Bool, ∀ D ∈ R, ∀ E ∈ R, Before w ρ D E →
      credit w ρ h D < ρ → credit w ρ h E < ρ →
      2*ρ ≤ 3*credit w ρ h D ∧ 2*ρ ≤ 3*credit w ρ h E ∧
      2*(∑ x ∈ E, w x) < ρ := by
  by_cases hh : ∃ A ∈ R, 3*(∑ x ∈ A, w x) < 2*ρ ∧ ρ ≤ 2*peak w A
  · obtain ⟨A,ha,ha1,ha2⟩ := hh
    have aux (B) (hb : B ∈ R) (hl : credit w ρ true B < ρ) :
        2*(∑ x ∈ B, w x) < ρ ∧ 2*ρ ≤ 3*credit w ρ true B := by
      obtain ⟨a,hx,he⟩ := peak_mem w (hR.2.2 B hb).1
      have ht : 2*peak w B < ρ := by
        by_contra! hg
        have hs : fee ρ true (w a) = ρ-w a := by
          simp [fee,show ¬3*w a < ρ by linarith, show ¬2*w a < ρ by linarith]
        have hu : fee ρ true (w a) ≤ ∑ x ∈ B, fee ρ true (w x) := by
          refine single_le_sum (f := fun x => fee ρ true (w x)) ?_ hx
          intro x _
          simp [fee]
          split_ifs <;> linarith [hr x]
        unfold credit at hl
        linarith
      have hne : A ≠ B := by rintro rfl; linarith
      apply singleton_low true hp (hR.2.2 B hb).1 _ ht hl
      intro x hxb
      rcases ho _ ha _ hb hne with h|h
      · linarith [(h x hxb).2]
      obtain ⟨y,hy,hye⟩ := peak_mem w (hR.2.2 A ha).1
      linarith [(h y hy).1]
    refine ⟨true,fun D hd E he _ hl hk => ?_⟩
    exact ⟨(aux D hd hl).2,(aux E he hk).2,(aux E he hk).1⟩
  push Not at hh
  refine ⟨false,fun D hd E he hb hl hk => ?_⟩
  obtain ⟨h1,h2,_⟩ := before_low hp hw (hR.2.2 D hd).1 (hR.2.2 E he).1 hb hl
  obtain ⟨x,hx,hxe⟩ := peak_mem w (hR.2.2 E he).1
  have ht : 2*peak w E < ρ := by linarith [(hb x hx).1,hh D hd h2]
  have hs : ∀ y ∈ E, ρ ≤ 3*w y := fun y hy => by linarith [(hb y hy).2]
  obtain ⟨h3,h4⟩ := singleton_low false hp (hR.2.2 E he).1 hs ht hk
  exact ⟨h1,h4,h3⟩

/-- The combined shortfall is strictly less than one capacity. -/
theorem lower (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hp : 0 < ρ)
    (hR : Pack w ρ s R) (ho : Ordered w ρ R) :
    ∃ h : Bool, R.card * ρ < (∑ B ∈ R, credit w ρ h B) + ρ := by
  classical
  obtain ⟨h,hh⟩ := choose_fee hw hr hp hR ho
  refine ⟨h,?_⟩
  let A := R.filter fun B => credit w ρ h B < ρ
  let low := fun B : Finset α => 2*(∑ x ∈ B, w x) < ρ
  have ha : A ⊆ R := filter_subset ..
  have hl (D) (hd : D ∈ A) : credit w ρ h D < ρ := (mem_filter.mp hd).2
  have h1 : (A.filter low).card ≤ 1 := by
    apply card_le_one.mpr
    intro D hd E he
    obtain ⟨hd',hd1⟩ := mem_filter.mp hd
    obtain ⟨he',he1⟩ := mem_filter.mp he
    unfold low at hd1 he1
    by_contra hn
    linarith [pair hw hR ho (ha hd') (ha he') hn]
  have h2 : (A.filter fun B => ¬low B).card ≤ 1 := by
    apply card_le_one.mpr
    intro D hd E he
    obtain ⟨hd',hd1⟩ := mem_filter.mp hd
    obtain ⟨he',he1⟩ := mem_filter.mp he
    by_contra hn
    rcases ho D (ha hd') E (ha he') hn with b|b
    · exact he1 (hh D (ha hd') E (ha he') b (hl D hd') (hl E he')).2.2
    exact hd1 (hh E (ha he') D (ha hd') b (hl E he') (hl D hd')).2.2
  have hn : A.card ≤ 2 := by
    rw [← card_filter_add_card_filter_not low]
    omega
  have hs : (∑ B ∈ A, (ρ - credit w ρ h B)) < ρ := by
    rcases (show A.card = 0 ∨ A.card = 1 ∨ A.card = 2 by omega) with hz|hz|hz
    · simpa [card_eq_zero.mp hz] using hp
    · obtain ⟨D,hd⟩ := card_eq_one.mp hz
      have hc := positive hw hr h (hR.2.2 D (ha (by simp [hd]))).1
      rw [hd,sum_singleton]
      linarith
    obtain ⟨D,E,hne,hde⟩ := card_eq_two.mp hz
    have hd : D ∈ A := by simp [hde]
    have he : E ∈ A := by simp [hde]
    rw [hde,sum_pair hne]
    rcases ho D (ha hd) E (ha he) hne with b|b
    · obtain ⟨u,v,_⟩ := hh D (ha hd) E (ha he) b (hl D hd) (hl E he)
      linarith
    obtain ⟨u,v,_⟩ := hh E (ha he) D (ha hd) b (hl E he) (hl D hd)
    linarith
  have ht : (∑ B ∈ R \ A, (ρ - credit w ρ h B)) ≤ 0 := by
    apply sum_nonpos
    intro B hb
    obtain ⟨hm,hb'⟩ := mem_sdiff.mp hb
    exact sub_nonpos.mpr (le_of_not_gt fun ht => hb' (mem_filter.mpr ⟨hm,ht⟩))
  have hu := sum_sdiff (f := fun B => ρ - credit w ρ h B) ha
  have htot : (∑ x ∈ R, (ρ - credit w ρ h x)) < ρ := by linarith
  rw [sum_sub_distrib,sum_const,nsmul_eq_mul] at htot
  linarith

/-- Any comparison packing can be matched in at most one extra slot per
three original slots, rounding the number of extra slots upward. -/
theorem recover_thirds (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hp : 0 < ρ)
    (hP : Pack w ρ s P) {Q : Finset (Finset α)} (hQ : Pack w ρ s Q) :
    ∃ R, Pack w ρ s R ∧ (∑ B ∈ R, peak w B) ≤ (∑ B ∈ Q, peak w B) ∧
      R.card ≤ P.card + (P.card + 2) / 3 := by
  by_cases ht : (∑ B ∈ P, peak w B) ≤ ∑ B ∈ Q, peak w B
  · exact ⟨P,hP,ht,by omega⟩
  obtain ⟨R,hR,hcost,ho⟩ := arrange hw hr Q s hQ.1.ge hQ.2.2
  refine ⟨R,hR,hcost,?_⟩
  obtain ⟨h,hl⟩ := lower hw hr hp hR ho
  have hu : (∑ B ∈ P, 3 * credit w ρ h B) ≤ ∑ _B ∈ P, 4 * ρ :=
    sum_le_sum fun B hb => upper hp hw h (hP.2.2 B hb).1 (hP.2.2 B hb).2
  rw [← mul_sum,sum_const,nsmul_eq_mul] at hu
  have he : (∑ B ∈ R, ∑ x ∈ B, fee ρ h (w x)) =
      ∑ B ∈ P, ∑ x ∈ B, fee ρ h (w x) := by
    have hcov : R.biUnion id = P.biUnion id := hR.1.trans hP.1.symm
    have heq := congrArg (fun t : Finset α => ∑ x ∈ t, fee ρ h (w x)) hcov
    simpa only [sum_biUnion hR.2.1,sum_biUnion hP.2.1,id_eq] using heq
  unfold credit at hl hu
  rw [sum_add_distrib,he] at hl
  rw [sum_add_distrib] at hu
  have hc : 3*(R.card : ℝ) < 4*P.card + 3 := by
    apply lt_of_mul_lt_mul_right _ hp.le
    linarith
  have hn : 3*R.card < 4*P.card + 3 := by exact_mod_cast hc
  omega

end
end Conf2Round31.ClipRecovery

namespace Conf2Round31.ClipRecovery

/-- At strict capacity twelve the label prices 5/2 and 1 cover the
slot count bound with equality only for a pure pair or a pure triple. -/
theorem twelfth_slot (a b : ℕ) (hne : 0 < a + b) (hc : 5*a + 3*b < 12) :
    5*a + 2*b ≤ 2*(if a = 0 then 3 else 5) ∧
    (5*a + 2*b = 2*(if a = 0 then 3 else 5) → 3*a + 2*b = 6) := by
  have ha : a = 0 ∨ a = 1 ∨ a = 2 := by omega
  rcases ha with rfl|rfl|rfl <;> norm_num at * <;> omega

/-- The base packing has six mixed blocks, the optimum three pairs and four triples. -/
theorem twelfth_family (k : ℕ) :
    5+3*2 < 12 ∧ 5*2 < 12 ∧ 3*3 < 12 ∧
    5*(6*k)+2*(12*k) = 2*(5*(3*k)+3*(4*k)) ∧
    3*(6*k)+2*(12*k) = 6*(7*k) ∧ 3*k+4*k = 7*k := by
  omega

end Conf2Round31.ClipRecovery
