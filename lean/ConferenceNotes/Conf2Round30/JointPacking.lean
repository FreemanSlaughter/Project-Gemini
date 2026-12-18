import ConferenceNotes.Conf2Round30.MassPacking
import ConferenceNotes.Conf2Round30.CyclePacking

/-!
# A single packing for the slot and survivor bounds

First fit in descending order stores, for each occupied slot, a rejection
certificate from each earlier slot. These witnesses control both capacity
failure and the total mass of omitted labels that survive cancellation.
-/
namespace Conf2Round30.JointPacking
open Finset Equiv MassPacking
variable {α : Type*} [DecidableEq α] {g k : ℕ} {w : α → ℝ} {ρ b : ℝ}

/-- At the time y entered slot j, earlier slot i already had a blocking subset. -/
def Ordered (w : α → ℝ) (ρ : ℝ) (s : Finset α) (f : α → Fin g) : Prop :=
  ∀ y ∈ s, ∀ i < f y, ∃ B ⊆ s.filter (fun x => f x = i),
    (∀ x ∈ B, w y ≤ w x) ∧ ρ ≤ (∑ x ∈ B, w x) + w y

omit [DecidableEq α] in
/-- A blocking subset pays for the new peak via its local charges. -/
theorem cover (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ)
    {B S : Finset α} (hs : B ⊆ S) {y : α} (hy : ∀ x ∈ B, w y ≤ w x)
    (h : ρ ≤ (∑ x ∈ B, w x) + w y) :
    w y ≤ ∑ x ∈ S, price ρ (w x) := by
  have hn : B.Nonempty := by
    by_contra! he
    simp [he] at h
    exact (hr y).not_ge h
  obtain ⟨i,hi⟩ := hn
  have hd : max (w y) (ρ - w y) ≤ ∑ x ∈ B, w x :=
    max_le ((hy i hi).trans (single_le_sum (f := w) (fun x _ => (hw x).le) hi)) (by linarith)
  have hh := sum_le_sum (s := B) fun x hx => share (hw y) (hy x hx) (hr x)
  rw [← mul_sum, ← mul_sum] at hh
  refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg hs
    (fun x _ _ => (price_bound (hw x).le (hr x)).1))
  apply le_of_mul_le_mul_left _ ((hw y).trans_le (le_max_left (w y) (ρ - w y)))
  rw [mul_comm _ (w y)]
  exact (mul_le_mul_of_nonneg_left hd (hw y).le).trans hh

omit [DecidableEq α] in
/-- Every survivor uses at most the first peak plus the charges in all
slots except the last. This deduction does not require a total mass bound. -/
theorem cost {f : α → Fin (g+1)} {s t : Finset α} (hf : Ordered w ρ s f)
    (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hb : ∀ x, w x ≤ b) (hb0 : 0 ≤ b)
    (ht : t ⊆ s) (hc : ∀ i, (t.filter fun x => f x = i).card ≤ 1) :
    (∑ x ∈ t, w x) + (∑ x ∈ s with f x = Fin.last g, price ρ (w x)) ≤
      b + ∑ x ∈ s, price ρ (w x) := by
  have u (i : Fin (g+1)) (v : ℝ) (hv : 0 ≤ v)
      (h : ∀ y ∈ s, f y = i → w y ≤ v) :
      ∑ x ∈ t with f x = i, w x ≤ v := by
    refine (sum_le_card_nsmul _ w v (fun y hy =>
      h y (ht (mem_filter.mp hy).1) (mem_filter.mp hy).2)).trans ?_
    rw [nsmul_eq_mul]
    exact mul_le_of_le_one_left hv (by exact_mod_cast hc i)
  have v (i : Fin g) : (∑ x ∈ t with f x = i.succ, w x) ≤
      ∑ x ∈ s with f x = i.castSucc, price ρ (w x) := by
    apply u _ _ (sum_nonneg fun x _ => (price_bound (hw x).le (hr x)).1)
    intro y hy he
    obtain ⟨B,hs,hm,hh⟩ := hf y hy i.castSucc (he.symm ▸ Fin.castSucc_lt_succ)
    exact cover hw hr hs hm hh
  rw [← sum_fiberwise t f w, Fin.sum_univ_succ, ← sum_fiberwise s f (fun x => price ρ (w x)),
    Fin.sum_univ_castSucc]
  linarith [u 0 b hb0 (fun y _ _ => hb y),sum_le_sum (s := univ) (fun i _ => v i)]

/-- Inserting the minimum into the first slot with enough room preserves order. -/
theorem insert_first {s : Finset α} {a : α} (ha : a ∉ s) (hm : ∀ x ∈ s, w a ≤ w x)
    {f : α → Fin g} (hf : Ordered w ρ s f) (hcap : ∀ i, (∑ x ∈ s with f x = i, w x) < ρ)
    (room : ∃ i, (∑ x ∈ s with f x = i, w x) + w a < ρ) :
    ∃ F : α → Fin g, Ordered w ρ (insert a s) F ∧
      ∀ j, (∑ x ∈ insert a s with F x = j, w x) < ρ := by
  let R := univ.filter fun i => (∑ x ∈ s with f x = i, w x) + w a < ρ
  obtain ⟨z,hz⟩ := room
  obtain ⟨i,hi,hfirst⟩ := R.exists_min_image id ⟨z,mem_filter.mpr ⟨mem_univ _,hz⟩⟩
  let F := Function.update f a i
  have hold (x) (hx : x ∈ s) : F x = f x :=
    Function.update_of_ne (fun h : x = a => ha (h ▸ hx)) ..
  have stay (j) : s.filter (fun x => f x = j) ⊆ (insert a s).filter (fun x => F x = j) := by
    intro x hx
    obtain ⟨hs,he⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨mem_insert_of_mem hs,(hold x hs).trans he⟩
  refine ⟨F,?_,?_⟩
  · intro y hy j hj
    rcases mem_insert.mp hy with rfl | hy'
    · simp only [F,Function.update_self] at hj
      refine ⟨_,stay j,fun x hx => hm x (mem_filter.mp hx).1,?_⟩
      by_contra! h
      exact hj.not_ge (hfirst j (mem_filter.mpr ⟨mem_univ _,h⟩))
    · rw [hold y hy'] at hj
      obtain ⟨B,hB,H⟩ := hf y hy' j hj
      exact ⟨B,hB.trans (stay j),H⟩
  · intro j
    have he : s.filter (fun x => F x = j) = s.filter (fun x => f x = j) :=
      filter_congr fun x hx => by rw [hold x hx]
    rw [filter_insert,he,show F a = i from Function.update_self ..]
    by_cases hij : i = j
    · subst j
      rw [ite_eq_left rfl,sum_insert (fun h => ha (mem_filter.mp h).1),add_comm]
      exact (mem_filter.mp hi).2
    · rw [ite_eq_right hij]
      exact hcap j

omit [DecidableEq α] in
/-- If k labels always fit, rejection requires k labels already present. -/
theorem count {B : Finset α} {a : α} (hb : ∀ x, w x ≤ b) (h0 : 0 ≤ b)
    (hk : k * b < ρ) (h : ρ ≤ (∑ x ∈ B, w x) + w a) : k ≤ B.card := by
  by_contra! hlt
  have hh : (B.card : ℝ)+1 ≤ k := by exact_mod_cast hlt
  have H := sum_le_card_nsmul B w b (fun x _ => hb x)
  rw [nsmul_eq_mul] at H
  linarith [hb a, mul_le_mul_of_nonneg_right hh h0]

/-- A light (k+1)-subset rules out a rejection with exactly k per slot.
The last slot plus the new minimum are the k+1 lightest labels. -/
theorem last_light {s : Finset α} {a : α} (ha : a ∉ s) (hm : ∀ x ∈ s, w a ≤ w x)
    {f : α → Fin (g+1)} (hf : Ordered w ρ s f)
    (hb : ∀ x, w x ≤ b) (h0 : 0 ≤ b) (hk : k * b < ρ)
    (hc : ∀ i, (s.filter fun x => f x = i).card = k)
    {B : Finset α} (hB : B ⊆ insert a s) (hsize : B.card = k+1) :
    (∑ x ∈ s with f x = Fin.last g, w x) + w a ≤ ∑ x ∈ B, w x := by
  let L := s.filter fun x => f x = Fin.last g
  have hn : a ∉ L := fun h => ha (mem_filter.mp h).1
  have hd : (insert a L).card = B.card := by rw [card_insert_of_notMem hn,hsize]; exact congrArg (· + 1) (hc _)
  have help (x) (hx : x ∈ B \ insert a L) (y) (hy : y ∈ insert a L) : w y ≤ w x := by
    obtain ⟨hxB,hxl⟩ := mem_sdiff.mp hx
    have hx' : x ∈ s := (mem_insert.mp (hB hxB)).resolve_left
      (fun h => hxl (mem_insert.mpr (.inl h)))
    have hi : f x < Fin.last g := lt_of_le_of_ne (Fin.le_last _) (fun h =>
      hxl (mem_insert_of_mem (mem_filter.mpr ⟨hx',h⟩)))
    rcases mem_insert.mp hy with rfl | hy'
    · exact hm _ hx'
    obtain ⟨hyS,hyf⟩ := mem_filter.mp hy'
    obtain ⟨D,hD,hmin,hfull⟩ := hf y hyS (f x) (by rwa [hyf])
    have he := eq_of_subset_of_card_le hD ((hc (f x)).le.trans (count hb h0 hk hfull))
    exact hmin x (he.symm ▸ mem_filter.mpr ⟨hx',rfl⟩)
  have he := card_sdiff_comm hd
  have H : (∑ y ∈ insert a L \ B, w y) ≤ ∑ x ∈ B \ insert a L, w x := by
    by_cases hn' : (B \ insert a L).Nonempty
    · obtain ⟨x,hx,hmin⟩ := exists_min_image _ w hn'
      have h1 := sum_le_card_nsmul (insert a L \ B) w (w x)
        (fun y hy => help x hx y (mem_sdiff.mp hy).1)
      rw [he,← sum_const] at h1
      exact h1.trans (sum_le_sum hmin)
    · rw [not_nonempty_iff_eq_empty.mp hn'] at he ⊢
      simp [card_eq_zero.mp (he.trans card_empty)]
  have h1 := sum_sdiff (f := w) (inter_subset_left : insert a L ∩ B ⊆ insert a L)
  have h2 := sum_sdiff (f := w) (inter_subset_right : insert a L ∩ B ⊆ B)
  rw [show insert a L \ (insert a L ∩ B) = insert a L \ B by ext; simp,
    sum_insert hn] at h1
  rw [show B \ (insert a L ∩ B) = B \ insert a L by ext; simp] at h2
  change (∑ x ∈ L, w x) + w a ≤ _
  linarith

/-- Below the first threshold no additional test is needed. In the second
range every long sublist must contain a light (k+1)-subset. -/
def Window (g k : ℕ) (w : α → ℝ) (b q : ℝ) (s : Finset α) : Prop :=
  let W := ∑ x ∈ s, w x
  W < (g*(k:ℝ)+1)*q ∨
    ((∀ t ⊆ s, g*k < t.card → ∃ B ⊆ t, B.card = k+1 ∧
      (∑ x ∈ B, w x) < (k+1:ℝ)*q) ∧
      (((g ≤ k+3 ∨ b ≤ q) ∧ (k+2:ℝ)*W < (g*((k:ℝ)+1)+1)*((k+1:ℝ)*q)) ∨
       (k+3 < g ∧ W ≤ (g*(k:ℝ)+2)*q)))

omit [DecidableEq α] in
/-- With a common lower bound on every slot's count, a failed insertion
gives a second lower bound in addition to the ordinary load bound. -/
theorem counts {a : α} {s : Finset α} {f : α → Fin g}
    (ha : 0 < w a) (hm : ∀ x ∈ s, w a ≤ w x)
    (hc : ∀ i, k ≤ (s.filter fun x => f x = i).card) :
    g*k ≤ s.card ∧ (g*(k:ℝ)+1)*w a ≤ (∑ x ∈ s, w x) + w a := by
  have H := sum_le_sum (s := univ) fun i _ => hc i
  rw [← card_eq_sum_card_fiberwise (f := f) (s := s) (t := univ) (fun _ _ => mem_univ _),
    sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at H
  have h' : g*(k:ℝ) ≤ s.card := by exact_mod_cast H
  have hs := sum_le_sum hm
  rw [sum_const,nsmul_eq_mul] at hs
  exact ⟨H,by linarith [mul_le_mul_of_nonneg_right h' ha.le]⟩

omit [DecidableEq α] in
/-- If one slot holds an extra item, a failed insertion pays for that
slot at the minimum weight and for all other slots at the rejection bound. -/
theorem extra {a : α} {s : Finset α} {f : α → Fin g}
    (ha : 0 < w a) (hm : ∀ x ∈ s, w a ≤ w x)
    (hf : ∀ i, ρ ≤ (∑ x ∈ s with f x = i, w x) + w a)
    (i : Fin g) (hi : k < (s.filter fun x => f x = i).card) :
    (g-1 : ℝ)*ρ + ((k:ℝ)+3-g)*w a ≤ (∑ x ∈ s, w x) + w a := by
  have H := sum_le_sum (s := univ.erase i) fun j _ => hf j
  have E := sum_erase_add univ (fun j => ∑ x ∈ s with f x = j, w x) (mem_univ i)
  rw [sum_fiberwise] at E
  have hh : ((univ.erase i).card : ℝ) + 1 = g := by
    exact_mod_cast (card_erase_add_one (mem_univ i)).trans (card_univ.trans (Fintype.card_fin g))
  rw [sum_const,sum_add_distrib,sum_const,nsmul_eq_mul,nsmul_eq_mul,
    show ((univ.erase i).card : ℝ) = g - 1 by linarith] at H
  have hiw : (k+1:ℝ) ≤ (s.filter fun x => f x = i).card := by exact_mod_cast hi
  have hx := sum_le_sum (s := s.filter fun x => f x = i)
    fun x hx => hm x (mem_filter.mp hx).1
  rw [sum_const,nsmul_eq_mul] at hx
  linarith [mul_le_mul_of_nonneg_right hiw ha.le]

/-- Either of the two mass tests rules out rejection by all slots. -/
theorem room {q : ℝ} (hq : 0 < q) (hw : ∀ x, 0 < w x)
    (hb : ∀ x, w x ≤ b) (hk : k*b < (k+1:ℝ)*q)
    {S s : Finset α} {a : α} (ha : a ∉ s) (hm : ∀ x ∈ s, w a ≤ w x)
    (hs : insert a s ⊆ S) {f : α → Fin (g+1)}
    (hf : Ordered w ((k+1:ℝ)*q) s f) (hW : Window (g+1) k w b q S) :
    ∃ i, (∑ x ∈ s with f x = i, w x) + w a < (k+1:ℝ)*q := by
  by_contra! h
  let G : ℝ := ↑(g+1 : ℕ)
  have hg : 1 ≤ G := by unfold G; simp
  have h0 := (hw a).le.trans (hb a)
  have hle := sum_le_sum_of_subset_of_nonneg (f := w) hs (fun x _ _ => (hw x).le)
  rw [sum_insert ha, add_comm] at hle
  have hc := fun i => count hb h0 hk (h i)
  obtain ⟨hc',hmin⟩ := counts (hw a) hm hc
  have H := sum_le_sum (s := univ) fun i _ => h i
  rw [sum_add_distrib,sum_fiberwise,sum_const,sum_const,card_univ,Fintype.card_fin,
    nsmul_eq_mul,nsmul_eq_mul] at H
  change G * _ ≤ _ + G * _ at H
  change (G * (k:ℝ) + 1)*_ ≤ _ at hmin
  simp only [Window] at hW
  rcases hW with hfirst | ⟨htest,ht⟩
  · change _ < (G * (k:ℝ) + 1)*q at hfirst
    rcases le_total (w a) q with h1 | h1
    · linarith [mul_le_mul_of_nonneg_left h1 (sub_nonneg.mpr hg)]
    · have hp : 0 ≤ G*(k:ℝ)+1 := by unfold G; positivity
      linarith [mul_le_mul_of_nonneg_left h1 hp]
  obtain ⟨B,hB,hsize,hlight⟩ := htest _ hs (by rw [card_insert_of_notMem ha]; omega)
  have hq' : w a < q := by
    have hm' : ∀ x ∈ B, w a ≤ w x := by
      intro x hx
      rcases mem_insert.mp (hB hx) with rfl | hy
      · exact le_rfl
      exact hm x hy
    have hh := sum_le_sum hm'
    rw [sum_const,nsmul_eq_mul,hsize] at hh
    push_cast at hh
    exact lt_of_mul_lt_mul_left (hh.trans_lt hlight) (by positivity)
  have hex : ∃ i, k < (s.filter fun x => f x = i).card := by
    by_contra! he
    exact hlight.not_ge ((h _).trans
      (last_light ha hm hf hb h0 hk (fun i => (he i).antisymm (hc i)) hB hsize))
  obtain ⟨i,hi⟩ := hex
  have hx := extra (hw a) hm h i hi
  change (G-1)*_ + ((k:ℝ)+3-G)*_ ≤ _ at hx
  rcases ht with ⟨hh,ht⟩ | ⟨hh,ht⟩
  · change _ < (G*((k:ℝ)+1)+1)*_ at ht
    have hp : 0 < (k:ℝ)+2 := by positivity
    have hx' : (k+1:ℝ)*q < (k+2:ℝ)*w a := by
      by_contra! h'
      linarith [mul_le_mul_of_nonneg_left h' (sub_nonneg.mpr hg),
        mul_le_mul_of_nonneg_left H hp.le, mul_le_mul_of_nonneg_left hle hp.le]
    rcases hh with hh | hh
    · have hsmall : G ≤ (k:ℝ)+3 := by unfold G; exact_mod_cast hh
      linarith [mul_le_mul_of_nonneg_left hx'.le (sub_nonneg.mpr hsmall),
        mul_le_mul_of_nonneg_left (hx.trans hle) hp.le]
    · have hc2 (j) : k+1 ≤ (s.filter fun x => f x = j).card := by
        by_contra! hh'
        have hcard : ((s.filter fun x => f x = j).card : ℝ) ≤ k := by
          exact_mod_cast Nat.le_of_lt_succ hh'
        have hs' := sum_le_card_nsmul (s.filter fun x => f x = j) w q
          (fun x _ => (hb x).trans hh)
        rw [nsmul_eq_mul] at hs'
        linarith [h j,mul_le_mul_of_nonneg_right hcard hq.le]
      have H2 := (counts (hw a) hm hc2).2.trans hle
      rw [Nat.cast_add k 1,Nat.cast_one] at H2
      change (G*((k:ℝ)+1)+1) * w a ≤ _ at H2
      have hp' : 0 ≤ G*((k:ℝ)+1)+1 := by unfold G; positivity
      linarith [mul_le_mul_of_nonneg_left H2 hp.le, mul_le_mul_of_nonneg_left hx'.le hp']
  · have hh' : (k:ℝ)+3 < G := by unfold G; exact_mod_cast hh
    change _ ≤ (G*(k:ℝ)+2)*q at ht
    linarith [mul_pos (sub_pos.mpr hh') (sub_pos.mpr hq')]

/-- First fit in descending order succeeds throughout the prescribed window. -/
theorem pack_ordered {q : ℝ} (hq : 0 < q) (hw : ∀ x, 0 < w x)
    (hb : ∀ x, w x ≤ b) (hk : k*b < (k+1:ℝ)*q)
    (S : Finset α) (hW : Window (g+1) k w b q S) :
    ∃ f : α → Fin (g+1), Ordered w ((k+1:ℝ)*q) S f ∧
      ∀ i, (∑ x ∈ S with f x = i, w x) < (k+1:ℝ)*q := by
  suffices h : ∀ s ⊆ S, ∃ f : α → Fin (g+1), Ordered w ((k+1:ℝ)*q) s f ∧
      ∀ i, (∑ x ∈ s with f x = i, w x) < (k+1:ℝ)*q from h S Subset.rfl
  intro s
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    intro hs
    by_cases hn : s.Nonempty
    · obtain ⟨a,ha,hmin⟩ := s.exists_min_image w hn
      obtain ⟨f,hf,hcap⟩ := ih _ (erase_ssubset ha) ((erase_subset ..).trans hs)
      have hm : ∀ x ∈ s.erase a, w a ≤ w x := fun x hx => hmin x (mem_erase.mp hx).2
      have hr := room hq hw hb hk (notMem_erase a s) hm (by rwa [insert_erase ha]) hf hW
      simpa only [insert_erase ha] using insert_first (notMem_erase a s) hm hf hcap hr
    · rw [not_nonempty_iff_eq_empty.mp hn]
      refine ⟨fun _ => 0,by simp [Ordered],fun i => ?_⟩
      simp only [filter_empty,sum_empty]
      positivity

/-- One strict packing cancels every full signed extension sum above the
local charge bound. Even the final slot's charges can be removed. -/
theorem joint [Fintype α] {q : ℝ} (hq : 0 < q) (hw : ∀ x, 0 < w x)
    (hb : ∀ x, w x ≤ b) (hb0 : 0 ≤ b) (hr : b < (k+1:ℝ)*q)
    (hk : k*b < (k+1:ℝ)*q) (hW : Window (g+1) k w b q univ) :
    ∃ f : α → Fin (g+1), (∀ i, (∑ x with f x = i, w x) < (k+1:ℝ)*q) ∧
      ∀ t : Finset α, b + (∑ x, price ((k+1:ℝ)*q) (w x)) <
        (∑ x ∈ t, w x) + (∑ x with f x = Fin.last g, price ((k+1:ℝ)*q) (w x)) →
        let A := fun i => ↥(tᶜ.filter (fun x => f x = i))
        let B := fun i => ↥(t.filter (fun x => f x = i))
        ∀ π : ∀ i, Perm (A i),
          (∑ τ : ∀ i, {p : Perm (A i ⊕ B i) // ∀ x, p (.inl x) = .inl (π i x)},
            (-1 : ℤ) ^ (∑ i, ((τ i).val.partition.parts.card + (π i).partition.parts.card))) =
            0 := by
  obtain ⟨f,hf,hcap⟩ := pack_ordered hq hw hb hk _ hW
  refine ⟨f,hcap,fun t ht => ?_⟩
  intro A B π
  rw [CyclePacking.full_completion_sum]
  apply ite_eq_right
  intro h
  have hc : ∀ i, (t.filter fun x => f x = i).card ≤ 1 := by
    intro i
    simpa only [B,Fintype.card_coe] using h i
  exact ht.not_ge (cost hf hw (fun x => (hb x).trans_lt hr) hb hb0 (subset_univ t) hc)


omit [DecidableEq α] in
/-- A saturated two-slot example. Either slot necessarily receives exactly
one heavy label, since its weight must be odd and there are only two. -/
theorem rigid_bin [Fintype α] (heavy : α → Prop) [DecidablePred heavy]
    (hh : (univ.filter heavy).card = 2)
    (hw : ∀ x, w x = if heavy x then 7 else 2) (ht : ∑ x, w x = 82)
    (f : α → Fin 2) (hf : ∀ i, (∑ x with f x = i, w x) < 42) (i : Fin 2) :
    ((univ.filter heavy).filter fun x => f x = i).card = 1 := by
  let j : Fin 2 := if i = 0 then 1 else 0
  have hsum : (∑ x with f x = i, w x) + (∑ x with f x = j, w x) = 82 := by
    have h := sum_fiberwise univ f w
    rw [Fin.sum_univ_two,ht] at h
    fin_cases i
    · simpa [j] using h
    · simpa [j,add_comm] using h
  have countw (u : Fin 2) : (∑ x with f x = u, w x) =
      2 * ((univ.filter fun x => f x = u).card : ℝ) +
      5 * (((univ.filter heavy).filter fun x => f x = u).card : ℝ) := by
    have h' : ∀ x, w x = 2 + (if heavy x then 5 else 0) := by
      intro x
      rw [hw x]
      split <;> norm_num
    simp_rw [h']
    rw [sum_add_distrib,← sum_filter,
      show ((univ.filter fun x => f x = u).filter heavy) =
        ((univ.filter heavy).filter fun x => f x = u) by ext; simp [and_comm],
      sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul]
    ring
  have hhi := hf i
  have hlow : (40 : ℝ) < ∑ x with f x = i, w x := by linarith [hf j]
  rw [countw] at hhi hlow
  have hb := card_le_card (filter_subset (fun x => f x = i) (univ.filter heavy))
  rw [hh] at hb
  norm_cast at hhi hlow
  omega

/-- Two blocks with a seven and seventeen twos apiece fit. Their total
surviving peak mass exceeds the unrestricted local bound by 4/5. -/
theorem overload :
    (7:ℝ)+17*2 < 42 ∧ 2*(7+17*2:ℝ) = 82 ∧
    7+2*price 42 7+34*price 42 2 = 66/5 ∧ (66:ℝ)/5+4/5 = 2*7 := by
  norm_num [price,min_def]

end Conf2Round30.JointPacking
