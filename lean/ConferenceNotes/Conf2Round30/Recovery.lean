import ConferenceNotes.Conf2Round30.ExtraSlot

/-! Recover the unrestricted sum of peaks within ceil(3g/2) slots. -/
namespace Conf2Round30.Recovery
open Finset MassPacking ExtraSlot
variable {α : Type*} [DecidableEq α] {w : α → ℝ} {ρ : ℝ}

def Before (w : α → ℝ) (ρ : ℝ) (D E : Finset α) :=
  ∀ y ∈ E, w y ≤ peak w D ∧ ρ ≤ (∑ x ∈ D, w x) + w y

def Ordered (w : α → ℝ) (ρ : ℝ) (R : Finset (Finset α)) :=
  ∀ D ∈ R, ∀ E ∈ R, D ≠ E → Before w ρ D E ∨ Before w ρ E D

/-- Fill the block containing a heaviest remaining label first. -/
theorem arrange (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ)
    (P : Finset (Finset α)) (s : Finset α) (hs : s ⊆ P.biUnion id)
    (hc : ∀ B ∈ P, B.Nonempty ∧ (∑ x ∈ B, w x) < ρ) :
    ∃ R : Finset (Finset α), Pack w ρ s R ∧
      (∑ B ∈ R, peak w B) ≤ ∑ B ∈ P, peak w B ∧
      Ordered w ρ R := by
  induction P using Finset.strongInductionOn generalizing s with
  | _ P ih =>
    have hpos (B) (hB : B ∈ P) : 0 ≤ peak w B := by
      obtain ⟨x,_,he⟩ := peak_mem w (hc B hB).1
      rw [he]
      exact (hw x).le
    by_cases hn : s.Nonempty
    · obtain ⟨a,ha,hmax⟩ := exists_max_image s w hn
      obtain ⟨B,hB,haB⟩ := mem_biUnion.mp (hs ha)
      have ht (x) (hx : x ∈ s) : w x ≤ peak w B := by
        refine le_trans (hmax _ hx) ?_
        simp only [peak,(hc B hB).1,↓reduceDIte]
        exact le_sup' w haB
      obtain ⟨D,hd,hdn,hsub,hsmall,hfull⟩ := fill hw hr (hc B hB).2 ⟨a,ha⟩
      have hs' : s \ D ⊆ (P.erase B).biUnion id := by
        intro x hx
        obtain ⟨hxs,hxd⟩ := mem_sdiff.mp hx
        obtain ⟨E,hE,he⟩ := mem_biUnion.mp (hs hxs)
        have hne : E ≠ B := by
          rintro rfl
          exact hxd (hsub (mem_inter.mpr ⟨he,hxs⟩))
        exact mem_biUnion.mpr ⟨E,mem_erase.mpr ⟨hne,hE⟩,he⟩
      obtain ⟨R,⟨hcov,hdis,hcap⟩,hcost,hcount⟩ :=
        ih _ (erase_ssubset hB) _ hs' (fun E hE => hc E (mem_erase.mp hE).2)
      have hsep : ∀ E ∈ R, Disjoint D E := by
        intro E hE
        apply disjoint_left.mpr
        intro x hx hxe
        have he : x ∈ s \ D := hcov ▸ (mem_biUnion.mpr ⟨E,hE,hxe⟩ : x ∈ R.biUnion id)
        exact (mem_sdiff.mp he).2 hx
      have hnew : D ∉ R := fun h => disjoint_left.mp (hsep D h) hdn.choose_spec hdn.choose_spec
      refine ⟨insert D R,⟨?_,?_,?_⟩,?_,?_⟩
      · rw [biUnion_insert,id_eq,hcov,union_comm,sdiff_union_of_subset hd]
      · rw [coe_insert,Set.pairwiseDisjoint_insert]
        exact ⟨hdis,fun E hE _ => hsep E hE⟩
      · intro E hE
        rcases mem_insert.mp hE with rfl | hE'
        · exact ⟨hdn,hsmall⟩
        exact hcap E hE'
      · obtain ⟨x,hx,hpeak⟩ := peak_mem w hdn
        rw [sum_insert hnew,hpeak]
        linarith [ht x (hd hx),sum_erase_add P (peak w) hB]
      · have had : a ∈ D := hsub (mem_inter.mpr ⟨haB,ha⟩)
        have hpeak : w a ≤ peak w D := by
          simp only [peak,hdn,↓reduceDIte]
          exact le_sup' w had
        have hbefore (E) (hE : E ∈ R) : Before w ρ D E := by
          intro y hy
          have hy' : y ∈ s \ D := hcov ▸ (mem_biUnion.mpr ⟨E,hE,hy⟩ : y ∈ R.biUnion id)
          exact ⟨(hmax _ (mem_sdiff.mp hy').1).trans hpeak,hfull y hy'⟩
        intro E hE F hF hne
        rcases mem_insert.mp hE with rfl|he <;> rcases mem_insert.mp hF with rfl|hf
        · exact (hne rfl).elim
        · exact Or.inl (hbefore _ hf)
        · exact Or.inr (hbefore _ he)
        exact hcount _ he _ hf hne
    · rw [not_nonempty_iff_eq_empty.mp hn]
      have ht := sum_nonneg hpos
      exact ⟨∅,by simp [Pack],by simpa using ht,by simp [Ordered]⟩

noncomputable def score (ρ x : ℝ) : ℕ :=
  if ρ ≤ 2*x then 2 else if ρ < 3*x then 1 else 0

variable {P R : Finset (Finset α)} {s : Finset α}

theorem pair (hw : ∀ x, 0 < w x) (hR : Pack w ρ s R) (ho : Ordered w ρ R)
    {D E} (hd : D ∈ R) (he : E ∈ R) (hne : D ≠ E) :
    ρ ≤ (∑ x ∈ D, w x) + ∑ x ∈ E, w x := by
  rcases ho _ hd _ he hne with h|h
  · obtain ⟨x,hx⟩ := (hR.2.2 E he).1
    exact (h x hx).2.trans (add_le_add_right (single_le_sum (fun y _ => (hw y).le) hx) _)
  obtain ⟨x,hx⟩ := (hR.2.2 D hd).1
  rw [add_comm]
  exact (h x hx).2.trans (add_le_add_right (single_le_sum (fun y _ => (hw y).le) hx) _)

/-- If every slot has a label at least half the capacity, the slot peaks
already realize a lower bound on every packing. -/
theorem unavoidable (hw : ∀ x, 0 < w x) (hP : Pack w ρ s P)
    (hR : Pack w ρ s R) (hall : ∀ B ∈ P, ρ ≤ 2*peak w B) :
    (∑ B ∈ P, peak w B) ≤ ∑ B ∈ R, peak w B := by
  let f (x : α) := if ρ ≤ 2*w x then w x else 0
  have hlo : (∑ B ∈ P, peak w B) ≤ ∑ x ∈ s, f x := by
    rw [← hP.1,sum_biUnion hP.2.1]
    apply sum_le_sum
    intro B hB
    obtain ⟨x,hx,hx'⟩ := peak_mem w (hP.2.2 B hB).1
    have hh := hall B hB
    rw [hx'] at hh ⊢
    have ht : f x ≤ ∑ y ∈ B, f y :=
      single_le_sum (f := f) (by intro y hy; unfold f; split <;> linarith [hw y]) hx
    simpa only [f,hh,↓reduceIte,id_eq] using ht
  refine hlo.trans ?_
  rw [← hR.1,sum_biUnion hR.2.1]
  apply sum_le_sum
  intro B hB
  change (∑ y ∈ B, f y) ≤ peak w B
  obtain ⟨x,hx,hx'⟩ := peak_mem w (hR.2.2 B hB).1
  rw [sum_eq_single x _ (fun h => (h hx).elim),hx']
  · unfold f
    split <;> linarith [hw x]
  intro y hy hne
  have hsub : ({y,x} : Finset α) ⊆ B := insert_subset hy (singleton_subset_iff.mpr hx)
  have ht := sum_le_sum_of_subset_of_nonneg hsub (fun z _ _ => (hw z).le)
  rw [sum_pair hne] at ht
  have hmax : w y ≤ peak w B := by
    simp only [peak,(hR.2.2 B hB).1,↓reduceDIte]
    exact le_sup' w hy
  have hny : ¬ ρ ≤ 2*w y := by linarith [(hR.2.2 B hB).2]
  simp [f,hny]

theorem score_bound (hw : ∀ x, 0 < w x) (hp : 0 < ρ) (hP : Pack w ρ s P)
    (hlight : ∃ B ∈ P, 2*peak w B < ρ) :
    (∑ x ∈ s, score ρ (w x)) < 3 * P.card := by
  rw [← hP.1, sum_biUnion hP.2.1]
  calc
    _ < ∑ _B ∈ P, (3 : ℕ) := by
      apply sum_lt_sum
      swap
      · obtain ⟨B,hB,hbl⟩ := hlight
        refine ⟨B,hB,?_⟩
        change (∑ x ∈ B, score ρ (w x)) < 3
        have h : (∑ x ∈ B, (score ρ (w x) : ℝ) * ρ) ≤ ∑ x ∈ B, 3*w x := by
          apply sum_le_sum
          intro x hx
          have hmax : w x ≤ peak w B := by
            simp only [peak,(hP.2.2 B hB).1,↓reduceDIte]
            exact le_sup' w hx
          unfold score
          split_ifs <;> norm_num <;> linarith [hw x]
        rw [← sum_mul,← mul_sum,← Nat.cast_sum] at h
        have ht : ((∑ x ∈ B, score ρ (w x) : ℕ) : ℝ) < 3 := by
          apply lt_of_mul_lt_mul_right _ hp.le
          linarith [(hP.2.2 B hB).2]
        exact_mod_cast ht
      intro B hB
      change (∑ x ∈ B, score ρ (w x)) ≤ 3
      have h : (∑ x ∈ B, (score ρ (w x) : ℝ) * ρ) ≤ ∑ x ∈ B, 4*w x := by
        apply sum_le_sum
        intro x _
        unfold score
        split_ifs <;> norm_num <;> linarith [hw x]
      rw [← sum_mul,← mul_sum,← Nat.cast_sum] at h
      have ht : ((∑ x ∈ B, score ρ (w x) : ℕ) : ℝ) < 4 := by
        apply lt_of_mul_lt_mul_right _ hp.le
        linarith [(hP.2.2 B hB).2]
      have hh : (∑ x ∈ B, score ρ (w x)) < 4 := by exact_mod_cast ht
      omega
    _ = _ := by simp [mul_comm]

/-- A light load with a heavy peak forces later labels above one third. -/
theorem heavy (hw : ∀ x, 0 < w x) (hp : 0 < ρ) (hP : Pack w ρ s P)
    (hR : Pack w ρ s R) (ho : Ordered w ρ R)
    (hlight : ∃ B ∈ P, 2*peak w B < ρ)
    {D} (hd : D ∈ R) (hl : 3*(∑ x ∈ D, w x) < 2*ρ) (hh : ρ ≤ 2*peak w D) :
    2*R.card ≤ 3*P.card := by
  let c (B : Finset α) := ∑ x ∈ B, score ρ (w x)
  have hbad (E) (he : E ∈ R) (hb : c E < 2) :
      c E = 1 ∧ 2*(∑ x ∈ E, w x) < ρ := by
    have hlow : 2*peak w E < ρ := by
      by_contra! h
      obtain ⟨x,hx,hx'⟩ := peak_mem w (hR.2.2 E he).1
      rw [hx'] at h
      have hs : score ρ (w x) ≤ c E :=
        single_le_sum (f := fun y => score ρ (w y)) (fun y _ => Nat.zero_le _) hx
      simp [score,h] at hs
      omega
    have hne : D ≠ E := by rintro rfl; linarith
    have hde : Before w ρ D E := by
      rcases ho _ hd _ he hne with h|h
      · exact h
      obtain ⟨x,hx,hx'⟩ := peak_mem w (hR.2.2 D hd).1
      linarith [(h x hx).1]
    have hc : E.card ≤ c E := by
      calc
        _ = ∑ _x ∈ E, (1 : ℕ) := by simp
        _ ≤ _ := by
          apply sum_le_sum
          intro x hx
          have ht : ρ < 3*w x := by linarith [(hde x hx).2]
          unfold score
          split_ifs <;> omega
    have hn := card_pos.mpr (hR.2.2 E he).1
    refine ⟨by omega,?_⟩
    obtain ⟨x,rfl⟩ := card_eq_one.mp (show E.card = 1 by omega)
    obtain ⟨y,hy,hp'⟩ := peak_mem w (hR.2.2 _ he).1
    simp only [mem_singleton] at hy
    rw [sum_singleton]
    rwa [hp',hy] at hlow
  have hu : (∑ E ∈ R, c E) < 3*P.card := by
    have ht := score_bound hw hp hP hlight
    rw [← hR.1,sum_biUnion hR.2.1] at ht
    exact ht
  by_cases he : ∃ E ∈ R, c E < 2
  · obtain ⟨E,he,hb⟩ := he
    obtain ⟨h1,h2⟩ := hbad _ he hb
    have h : (∑ _F ∈ R, (2 : ℕ)) ≤ ∑ F ∈ R, (c F + if F = E then 1 else 0) := by
      apply sum_le_sum
      intro F hf
      split
      · subst F; omega
      · rename_i hne
        by_contra! h
        simp only [add_zero] at h
        linarith [(hbad F hf h).2,pair hw hR ho hf he hne]
    rw [sum_add_distrib,sum_ite_eq',sum_const,smul_eq_mul] at h
    simp only [he,↓reduceIte] at h
    omega
  push Not at he
  have ht : (∑ _F ∈ R, (2 : ℕ)) ≤ ∑ F ∈ R, c F := sum_le_sum he
  rw [sum_const,smul_eq_mul] at ht
  omega

/-- Without an underloaded heavy peak there are at most two underloaded
blocks. A pair containing all of them has mass at least one capacity. -/
theorem light (hw : ∀ x, 0 < w x) (hp : 0 < ρ) (hP : Pack w ρ s P)
    (hR : Pack w ρ s R) (ho : Ordered w ρ R) (hn : 2 ≤ R.card)
    (hall : ∀ D ∈ R, 3*(∑ x ∈ D, w x) < 2*ρ → 2*peak w D < ρ) :
    2*R.card ≤ 3*P.card := by
  classical
  let m (D : Finset α) := ∑ x ∈ D, w x
  let A := R.filter fun D => 3*m D < 2*ρ
  let low (D : Finset α) := ∃ x ∈ D, 3*w x < ρ
  have ha : A ⊆ R := filter_subset ..
  have h1 : (A.filter low).card ≤ 1 := by
    apply card_le_one.mpr
    intro D hd E he
    obtain ⟨hda,x,hx,hxx⟩ := mem_filter.mp hd
    obtain ⟨hea,y,hy,hyy⟩ := mem_filter.mp he
    have hd' : 3*(∑ x ∈ D, w x) < 2*ρ := (mem_filter.mp hda).2
    have he' : 3*(∑ x ∈ E, w x) < 2*ρ := (mem_filter.mp hea).2
    by_contra hne
    rcases ho _ (ha hda) _ (ha hea) hne with h|h
    · linarith [(h y hy).2]
    linarith [(h x hx).2]
  have hs (D) (hd : D ∈ A) (hx : ¬low D) : 2*(∑ x ∈ D, w x) < ρ := by
    have hd' : 3*(∑ x ∈ D, w x) < 2*ρ := (mem_filter.mp hd).2
    have he : (∑ _x ∈ D, ρ) ≤ ∑ x ∈ D, 3*w x :=
      sum_le_sum fun x hx' => le_of_not_gt fun h => hx ⟨x,hx',h⟩
    rw [sum_const,nsmul_eq_mul,← mul_sum] at he
    have hc : (D.card : ℝ) < 2 := lt_of_mul_lt_mul_right (he.trans_lt hd') hp.le
    have hc' : D.card < 2 := by exact_mod_cast hc
    have hpos := card_pos.mpr (hR.2.2 D (ha hd)).1
    obtain ⟨x,rfl⟩ := card_eq_one.mp (show D.card = 1 by omega)
    obtain ⟨y,hy,hy'⟩ := peak_mem w (hR.2.2 _ (ha hd)).1
    have ht := hall _ (ha hd) hd'
    simp only [mem_singleton] at hy
    rw [sum_singleton]
    rwa [hy',hy] at ht
  have h2 : (A.filter (fun D => ¬low D)).card ≤ 1 := by
    apply card_le_one.mpr
    intro D hd E he
    obtain ⟨hda,hx⟩ := mem_filter.mp hd
    obtain ⟨hea,hy⟩ := mem_filter.mp he
    by_contra hne
    linarith [hs D hda hx,hs E hea hy,pair hw hR ho (ha hda) (ha hea) hne]
  have hA : A.card ≤ 2 := by
    rw [← card_filter_add_card_filter_not low]
    omega
  obtain ⟨U,hau,hur,hu⟩ := exists_subsuperset_card_eq ha hA hn
  obtain ⟨D,E,hne,hde⟩ := card_eq_two.mp hu
  have hu' : ρ ≤ ∑ B ∈ U, m B := by
    rw [hde,sum_pair hne]
    exact pair hw hR ho (hur (by simp [hde])) (hur (by simp [hde])) hne
  have hr : (∑ _B ∈ R \ U, 2*ρ) ≤ ∑ B ∈ R \ U, 3*m B := by
    apply sum_le_sum
    intro B hB
    obtain ⟨hb,hb'⟩ := mem_sdiff.mp hB
    exact le_of_not_gt fun h => hb' (hau (mem_filter.mpr ⟨hb,h⟩))
  rw [sum_const,nsmul_eq_mul,← mul_sum] at hr
  have hc : ((R \ U).card : ℝ) + 2 = R.card := by
    exact_mod_cast (show (R \ U).card + 2 = R.card by
      rw [← hu,card_sdiff_add_card_eq_card hur])
  have hnP : P.Nonempty := by
    obtain ⟨x,hx⟩ := (hR.2.2 D (hur (by simp [hde]))).1
    have hxs : x ∈ R.biUnion id := mem_biUnion.mpr ⟨D,hur (by simp [hde]),hx⟩
    rw [hR.1,← hP.1] at hxs
    obtain ⟨B,hB,_⟩ := mem_biUnion.mp hxs
    exact ⟨B,hB⟩
  have hw' : (∑ B ∈ R, m B) = ∑ B ∈ P, m B := by
    have H : R.biUnion id = P.biUnion id := hR.1.trans hP.1.symm
    have hh := congrArg (fun t : Finset α => ∑ x ∈ t, w x) H
    simp only [sum_biUnion hR.2.1,sum_biUnion hP.2.1] at hh
    exact hh
  have hlt : (∑ B ∈ P, m B) < ∑ _B ∈ P, ρ :=
    sum_lt_sum_of_nonempty hnP fun B hB => (hP.2.2 B hB).2
  rw [sum_const,nsmul_eq_mul] at hlt
  have ht : 2*(R.card : ℝ) < 3*P.card + 1 := by
    apply lt_of_mul_lt_mul_right _ hp.le
    linarith [sum_sdiff (f := m) hur,congrArg (fun z : ℝ => z * ρ) hc]
  have htn : 2*R.card < 3*P.card + 1 := by exact_mod_cast ht
  omega

/-- Every comparison cost can be matched or improved using floor(3g/2)
slots, where g is the number of slots in any known feasible packing. -/
theorem recover (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hp : 0 < ρ)
    (hP : Pack w ρ s P) {Q : Finset (Finset α)} (hQ : Pack w ρ s Q) :
    ∃ R, Pack w ρ s R ∧ (∑ B ∈ R, peak w B) ≤ (∑ B ∈ Q, peak w B) ∧
      R.card ≤ 3*P.card / 2 := by
  by_cases ht : (∑ B ∈ P, peak w B) ≤ ∑ B ∈ Q, peak w B
  · exact ⟨P,hP,ht,by omega⟩
  have hl : ∃ B ∈ P, 2*peak w B < ρ := by
    by_contra! hh
    exact ht (unavoidable hw hP hQ hh)
  obtain ⟨R,hR,hcost,ho⟩ := arrange hw hr Q s hQ.1.ge hQ.2.2
  refine ⟨R,hR,hcost,?_⟩
  by_cases hn : 2 ≤ R.card
  · by_cases he : ∃ D ∈ R, 3*(∑ x ∈ D, w x) < 2*ρ ∧ ρ ≤ 2*peak w D
    · obtain ⟨D,hd,h1,h2⟩ := he
      have := heavy hw hp hP hR ho hl hd h1 h2
      omega
    push Not at he
    have := light hw hp hP hR ho hn he
    omega
  obtain ⟨B,hB,_⟩ := hl
  have := card_pos.mpr (show P.Nonempty from ⟨B,hB⟩)
  omega

end Conf2Round30.Recovery

namespace Conf2Round30.Recovery

/-- Capacity 12, labels of masses five and two. Each occupied slot has
at most two fives. The second inequality counts the available twos. -/
theorem witness_slot (h l : ℕ) (hc : 5*h + 2*l < 12) :
    h ≤ 2*(if h = 0 then 0 else 1) ∧
    l+3*h ≤ (if h = 0 then 5 else 6) := by
  split_ifs <;> omega

/-- A slots contain fives and B contain only twos. Sum the two slot
inequalities over two fives and six twos. -/
theorem witness_lower (A B : ℕ) (h : 2 ≤ 2*A) (l : 6+3*2 ≤ 6*A + 5*B) :
    9 ≤ 5*A+2*B ∧ (A+B ≤ 2 → 10 ≤ 5*A+2*B) := by
  by_cases ha : A = 1 <;> omega

theorem witness_attain :
    5+3*2 < 12 ∧ 2*5 < 12 ∧ 3*2 < 12 ∧ 2*5 = 10 ∧
      5+2*2 = 9 ∧ 9 < 10 ∧ 3*2/2 = (3 : ℕ) := by decide

end Conf2Round30.Recovery
