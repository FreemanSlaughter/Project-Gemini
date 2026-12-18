import Mathlib

/-!
# Sharp mass threshold for a fixed number of groups

If every k labels fit strictly below capacity, insert the smallest label
last. Any obstruction contains a heavy subset with at least gk+1 labels.
The equality case is rigid for more than one group.
-/
namespace Conf2Round30.SlotPacking
open Finset

variable {α : Type*} [DecidableEq α] (g k : ℕ) (w : α → ℝ) (ρ : ℝ)

/-- A strict packing can leave some slots empty. -/
def Fits (s : Finset α) : Prop :=
  ∃ f : α → Fin g, ∀ i, (∑ x ∈ s with f x = i, w x) < ρ

/-- A failed insertion into an otherwise feasible prefix forces every slot
to contain at least k labels and to be within one label of capacity. -/
theorem obstruction (hg : 0 < g) (hr : 0 < ρ) (hb : ∀ x, k * w x < ρ)
    (s : Finset α) (bad : ¬ Fits g w ρ s) :
    ∃ t ⊆ s, ∃ a ∈ t, (∀ x ∈ t, w a ≤ w x) ∧
      g*k+1 ≤ t.card ∧ g * ρ ≤ (∑ x ∈ t, w x) + (g-1 : ℝ) * w a ∧
      ¬ Fits g w ρ t ∧ (g*k+1 < t.card →
        (g-1 : ℝ)*ρ + ((k:ℝ)+3-g)*w a ≤ ∑ x ∈ t, w x) ∧
      (∀ b : ℝ, 0 ≤ b → (∀ x, w x ≤ b) → k*b + w a < ρ → g*(k+1)+1 ≤ t.card) := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    have hne : s.Nonempty := by
      by_contra! h
      exact bad ⟨fun _ => ⟨0,hg⟩, fun _ => by simpa [h] using hr⟩
    obtain ⟨a,ha,hmin⟩ := s.exists_min_image w hne
    by_cases hfit : Fits g w ρ (s.erase a)
    · obtain ⟨f,hf⟩ := hfit
      have hfull (i : Fin g) : ρ ≤ (∑ x ∈ s.erase a with f x = i, w x) + w a := by
        by_contra! h
        apply bad
        refine ⟨Function.update f a i,fun j => ?_⟩
        have old : (s.erase a).filter (fun x => Function.update f a i x = j) =
            (s.erase a).filter (fun x => f x = j) := by
          apply filter_congr
          intro x hx
          rw [Function.update_of_ne (mem_erase.mp hx).1]
        conv_lhs => arg 1; rw [← insert_erase ha]
        rw [filter_insert,old,Function.update_self]
        by_cases hij : i = j
        · subst j
          rw [ite_eq_left rfl, sum_insert (fun h' => notMem_erase a s (mem_filter.mp h').1)]
          linarith
        · rw [ite_eq_right hij]
          exact hf j
      refine ⟨s,Subset.rfl,a,ha,hmin,?_,?_,bad,?_,?_⟩
      · have hc (i : Fin g) : k ≤ ((s.erase a).filter fun x => f x = i).card := by
          by_contra! h
          let B := (s.erase a).filter fun x => f x = i
          have h' : B.card + 1 ≤ k := h
          have hw : (∑ x ∈ B, w x) + w a < ρ := by
            obtain ⟨z,hz,hmax⟩ := (insert a B).exists_max_image w ⟨a,mem_insert_self ..⟩
            have hsum := sum_le_card_nsmul B w (w z) (fun x hx => hmax x (mem_insert_of_mem hx))
            rw [nsmul_eq_mul] at hsum
            have hn : 0 ≤ w z := by
              by_contra! hneg
              have ht := mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg (α := ℝ) B.card) hneg.le
              have ha' := hmax a (mem_insert_self ..)
              have hh : ρ ≤ (∑ x ∈ B, w x) + w a := hfull i
              linarith
            have hi : (B.card : ℝ) + 1 ≤ k := by exact_mod_cast h'
            nlinarith [mul_le_mul_of_nonneg_right hi hn,hb z,hmax a (mem_insert_self ..)]
          exact (hfull i).not_gt hw
        have H := sum_le_sum (s := univ) fun i _ => hc i
        rw [← card_eq_sum_card_fiberwise (f := f) (s := s.erase a)
            (t := univ) (fun _ _ => mem_univ _), sum_const, card_univ, Fintype.card_fin,
            smul_eq_mul] at H
        exact (Nat.add_le_add_right H 1).trans_eq (card_erase_add_one ha)
      · have H := sum_le_sum (s := univ) fun i _ => hfull i
        rw [sum_add_distrib, sum_fiberwise, sum_const, sum_const, card_univ,
          Fintype.card_fin, nsmul_eq_mul, nsmul_eq_mul] at H
        linarith [s.sum_erase_add w ha]
      · intro hl
        have he : (univ : Finset (Fin g)).card * k < (s.erase a).card := by
          rw [card_univ,Fintype.card_fin]
          have he' := card_erase_add_one ha
          omega
        obtain ⟨i,hi,hi'⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to
          (f := f) (fun _ _ => mem_univ _) he
        have HH := sum_le_sum (s := univ.erase i) fun j _ => hfull j
        have H := sum_erase_add univ (fun j => ∑ x ∈ s.erase a with f x = j, w x) hi
        rw [sum_fiberwise] at H
        have hh : ((univ.erase i).card : ℝ) + 1 = g := by
          exact_mod_cast (card_erase_add_one hi).trans (card_univ.trans (Fintype.card_fin g))
        rw [sum_const,sum_add_distrib,sum_const,nsmul_eq_mul,nsmul_eq_mul,
          show ((univ.erase i).card : ℝ) = g - 1 by linarith] at HH
        have hwa : 0 ≤ w a := by
          by_contra! hneg
          linarith [hfull i,hf i]
        have hiw : (k+1:ℝ) ≤ ((s.erase a).filter fun x => f x = i).card := by
          exact_mod_cast hi'
        have hm := sum_le_sum (s := (s.erase a).filter fun x => f x = i)
          fun x hx => hmin x (mem_erase.mp (mem_filter.mp hx).1).2
        rw [sum_const,nsmul_eq_mul] at hm
        linarith [s.sum_erase_add w ha,mul_le_mul_of_nonneg_right hiw hwa]
      · intro b h0 hb' hlow
        have hc (i : Fin g) : k+1 ≤ ((s.erase a).filter fun x => f x = i).card := by
          by_contra! h
          let B := (s.erase a).filter fun x => f x = i
          have hi : (B.card : ℝ) ≤ k := by exact_mod_cast (show B.card ≤ k from Nat.le_of_lt_succ h)
          have hsum := sum_le_card_nsmul B w b (fun x _ => hb' x)
          rw [nsmul_eq_mul] at hsum
          have hh : ρ ≤ (∑ x ∈ B, w x) + w a := hfull i
          linarith [mul_le_mul_of_nonneg_right hi h0]
        have H := sum_le_sum (s := univ) fun i _ => hc i
        rw [← card_eq_sum_card_fiberwise (f := f) (s := s.erase a)
            (t := univ) (fun _ _ => mem_univ _), sum_const, card_univ, Fintype.card_fin,
            smul_eq_mul] at H
        exact (Nat.add_le_add_right H 1).trans_eq (card_erase_add_one ha)
    · obtain ⟨t,ht,H⟩ := ih _ (erase_ssubset ha) hfit
      exact ⟨t,ht.trans (erase_subset ..),H⟩

/-- At or below the threshold, the only positive obstruction for at least
two slots consists of exactly gk+1 identical labels. -/
theorem rigidity (hg : 1 < g) (q : ℝ) (hq : 0 < q) (hw : ∀ x, 0 < w x)
    (hb : ∀ x, k * w x < (k+1 : ℝ)*q) (s : Finset α)
    (ht : (∑ x ∈ s, w x) ≤ (g*k+1 : ℝ)*q)
    (bad : ¬ Fits g w ((k+1 : ℝ)*q) s) :
    s.card = g*k+1 ∧ ∀ x ∈ s, w x = q := by
  have hg' : (1 : ℝ) < g := by exact_mod_cast hg
  obtain ⟨t,hs,a,ha,hmin,hc,hfull,_,_⟩ :=
    obstruction g k w _ (by omega) (by positivity) hb s bad
  have hle := sum_le_sum_of_subset_of_nonneg (f := w) hs (fun x _ _ => (hw x).le)
  have hq' : q ≤ w a := by
    by_contra! h
    linarith [mul_lt_mul_of_pos_left h (sub_pos.mpr hg')]
  have hlow : ∀ x ∈ t, q ≤ w x := fun x hx => hq'.trans (hmin x hx)
  have hsum := sum_le_sum hlow
  rw [sum_const,nsmul_eq_mul] at hsum
  have hc' : (g*k+1 : ℝ) ≤ t.card := by exact_mod_cast hc
  have he : (t.card : ℝ) = (g*k+1 : ℝ) :=
    le_antisymm (le_of_mul_le_mul_right (hsum.trans (hle.trans ht)) hq) hc'
  have heq : t = s := by
    by_contra h
    have he' : (s \ t).Nonempty := by
      by_contra! hem
      exact h (Subset.antisymm hs (sdiff_eq_empty_iff_subset.mp hem))
    have hp := sum_pos (s := s \ t) (fun x _ => hw x) he'
    rw [he] at hsum
    linarith [sum_sdiff (f := w) hs]
  subst s
  refine ⟨by exact_mod_cast he, ?_⟩
  have eq : ∑ x ∈ t, q = ∑ x ∈ t, w x := by
    rw [sum_const,nsmul_eq_mul]
    exact le_antisymm hsum (he.symm ▸ ht)
  exact fun x hx => ((sum_eq_sum_iff_of_le hlow).mp eq x hx).symm

omit [DecidableEq α] in
/-- The constant list at the threshold fails by the pigeonhole principle. -/
theorem boundary (q : ℝ) (hq : 0 < q) (s : Finset α)
    (hc : s.card = g*k+1) (he : ∀ x ∈ s, w x = q) :
    ¬ Fits g w ((k+1 : ℝ)*q) s := by
  rintro ⟨f,hf⟩
  have h : (univ : Finset (Fin g)).card * k < s.card := by simp [hc]
  obtain ⟨i,_,hi⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (f := f) (fun _ _ => mem_univ _) h
  have hh : (k+1 : ℝ) ≤ (s.filter fun x => f x = i).card := by exact_mod_cast hi
  have H := hf i
  rw [sum_congr rfl (fun x hx => he x (mem_filter.mp hx).1), sum_const,nsmul_eq_mul] at H
  exact H.not_ge (mul_le_mul_of_nonneg_right hh hq.le)

/-- The strict threshold also holds with zero masses and with one group. -/
theorem strict (hg : 0 < g) (q : ℝ) (hq : 0 < q) (hw : ∀ x, 0 ≤ w x)
    (hb : ∀ x, k * w x < (k+1 : ℝ)*q) (s : Finset α)
    (ht : (∑ x ∈ s, w x) < (g*k+1 : ℝ)*q) :
    Fits g w ((k+1 : ℝ)*q) s := by
  by_contra bad
  have hg' : (1 : ℝ) ≤ g := by exact_mod_cast hg
  obtain ⟨t,hs,a,ha,hmin,hc,hfull,_,_⟩ :=
    obstruction g k w _ hg (by positivity) hb s bad
  have hle := sum_le_sum_of_subset_of_nonneg (f := w) hs (fun x _ _ => hw x)
  have hq' : q < w a := by
    by_contra! h
    linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hg')]
  have hsum := sum_le_sum (s := t) (fun x hx => hq'.le.trans (hmin x hx))
  rw [sum_const,nsmul_eq_mul] at hsum
  have hc' : (g*k+1 : ℝ) ≤ t.card := by exact_mod_cast hc
  exact ht.not_ge ((mul_le_mul_of_nonneg_right hc' hq.le).trans (hsum.trans hle))

/-- Given a light block, put it in slot zero and shift all remaining indices. -/
theorem prepend (s B : Finset α) (hB : B ⊆ s) (h : (∑ x ∈ B, w x) < ρ)
    (hf : Fits g w ρ (s \ B)) : Fits (g+1) w ρ s := by
  obtain ⟨f,hf⟩ := hf
  let F : α → Fin (g+1) := fun x => if x ∈ B then 0 else (f x).succ
  refine ⟨F,fun i => ?_⟩
  induction i using Fin.cases with
  | zero =>
    have H : s.filter (fun x => F x = 0) = B := by
      ext x
      by_cases hx : x ∈ B
      · simp [F,hx,hB hx]
      · simp [F,hx]
    rwa [H]
  | succ j =>
    have H : s.filter (fun x => F x = j.succ) = (s \ B).filter (fun x => f x = j) := by
      ext x
      by_cases hx : x ∈ B <;> simp [F,hx,Ne.symm (Fin.succ_ne_zero j)]
    rw [H]
    exact hf j

/-- Every obstruction with the fewest possible labels has no light (k+1)-subset. -/
theorem tight (hg : 1 < g) (hr : 0 < ρ) (hb : ∀ x, k * w x < ρ)
    (s : Finset α) (hc : s.card = g*k+1) (bad : ¬ Fits g w ρ s) :
    ∀ B ⊆ s, B.card = k+1 → ρ ≤ ∑ x ∈ B, w x := by
  intro B hB hsize
  by_contra! h
  cases g with
  | zero => omega
  | succ r =>
    have hfail : ¬ Fits r w ρ (s \ B) := fun hf => bad (prepend r w ρ s B hB h hf)
    obtain ⟨t,ht,_,_,_,htc,_⟩ := obstruction r k w ρ (by omega) hr hb _ hfail
    have he := card_le_card ht
    rw [card_sdiff_of_subset hB, hc, hsize, Nat.succ_mul] at he
    omega

omit [DecidableEq α] in
/-- A set of gk+1 labels with no light (k+1)-subset prevents packing. -/
theorem forbidden (hw : ∀ x, 0 ≤ w x) (s t : Finset α) (ht : t ⊆ s)
    (hc : t.card = g*k+1)
    (hd : ∀ B ⊆ t, B.card = k+1 → ρ ≤ ∑ x ∈ B, w x) :
    ¬ Fits g w ρ s := by
  rintro ⟨f,hf⟩
  have h : (univ : Finset (Fin g)).card * k < t.card := by simp [hc]
  obtain ⟨i,_,hi⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (f := f) (fun _ _ => mem_univ _) h
  obtain ⟨B,hB,hBc⟩ := exists_subset_card_eq (Nat.succ_le_of_lt hi)
  have H : B ⊆ s.filter (fun x => f x = i) := by
    intro x hx
    exact mem_filter.mpr ⟨ht (mem_filter.mp (hB hx)).1, (mem_filter.mp (hB hx)).2⟩
  exact (hf i).not_ge ((hd B (hB.trans (filter_subset ..)) hBc).trans
    (sum_le_sum_of_subset_of_nonneg H fun x _ _ => hw x))

/-- Below the second reciprocal threshold the small obstruction is complete
when g ≤ k+3. -/
theorem second (hg : 1 < g) (hsmall : g ≤ k + 3) (q : ℝ) (hq : 0 < q)
    (hw : ∀ x, 0 ≤ w x) (hb : ∀ x, k * w x < (k+2 : ℝ)*q)
    (s : Finset α) (ht : (∑ x ∈ s, w x) < (g*((k:ℝ)+1)+1)*q) :
    ¬ Fits g w ((k+2 : ℝ)*q) s ↔
    ∃ t ⊆ s, t.card = g*k+1 ∧ ∀ B ⊆ t, B.card = k+1 → (k+2 : ℝ)*q ≤ ∑ x ∈ B, w x := by
  constructor
  · intro bad
    have hg' : (1 : ℝ) < g := by exact_mod_cast hg
    have hk : (g:ℝ) ≤ k + 3 := by exact_mod_cast hsmall
    obtain ⟨t,hs,a,_,_,hc,hfull,hbad,hplus,_⟩ :=
      obstruction g k w _ (by omega) (by positivity) hb s bad
    have hle := sum_le_sum_of_subset_of_nonneg (f := w) hs (fun x _ _ => hw x)
    have hq' : q < w a := by
      by_contra! h
      linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hg'.le)]
    have he : t.card = g*k+1 := by
      by_contra h
      have hh := hplus (by omega)
      linarith [mul_le_mul_of_nonneg_left hq'.le (sub_nonneg.mpr hk)]
    exact ⟨t,hs,he,tight g k w _ hg (by positivity) hb t he hbad⟩
  · rintro ⟨t,hs,hc,h⟩
    exact forbidden g k w _ hw s t hs hc h

omit [DecidableEq α] in
/-- At the second threshold the constant list fails, yet all (k+1)-subsets fit. -/
theorem second_sharp (q : ℝ) (hq : 0 < q) (s : Finset α)
    (hc : s.card = g*(k+1)+1) (he : ∀ x ∈ s, w x = q) :
    ¬ Fits g w ((k+2 : ℝ)*q) s ∧
      ∀ B ⊆ s, B.card = k+1 → (∑ x ∈ B, w x) < (k+2 : ℝ)*q := by
  constructor
  · convert boundary g (k+1) w q hq s hc he using 1
    push_cast
    ring_nf
  · intro B hB h
    rw [sum_congr rfl (fun x hx => he x (hB hx)), sum_const,nsmul_eq_mul,h]
    push_cast
    linarith

/-- For more than k+3 slots the smaller test remains complete up to
and including the mass of gk+2 equal labels. -/
theorem many (hg : k+3 < g) (q : ℝ) (hq : 0 < q)
    (hw : ∀ x, 0 ≤ w x) (hb : ∀ x, k * w x < (k+1 : ℝ)*q)
    (s : Finset α) (ht : (∑ x ∈ s, w x) ≤ (g*(k:ℝ)+2)*q) :
    ¬ Fits g w ((k+1 : ℝ)*q) s ↔
    ∃ t ⊆ s, t.card = g*k+1 ∧ ∀ B ⊆ t, B.card = k+1 → (k+1 : ℝ)*q ≤ ∑ x ∈ B, w x := by
  constructor
  · intro bad
    have hk : (k:ℝ)+3 < g := by exact_mod_cast hg
    obtain ⟨t,hs,a,_,hmin,hc,_,hbad,hplus,_⟩ :=
      obstruction g k w _ (by omega) (by positivity) hb s bad
    rcases hc.eq_or_lt with he | hl
    · exact ⟨t,hs,he.symm,tight g k w _ (by omega) (by positivity) hb t he.symm hbad⟩
    have hle := sum_le_sum_of_subset_of_nonneg (f := w) hs (fun x _ _ => hw x)
    have hq' : q ≤ w a := by
      by_contra! h
      linarith [mul_pos (sub_pos.mpr hk) (sub_pos.mpr h), hplus hl]
    obtain ⟨u,hu,hu'⟩ := exists_subset_card_eq hc
    refine ⟨u,hu.trans hs,hu',?_⟩
    intro B hB hcard
    have H := sum_le_sum (s := B) fun x hx => hq'.trans (hmin x (hu (hB hx)))
    rw [sum_const,nsmul_eq_mul,hcard] at H
    push_cast at H
    exact H
  · rintro ⟨t,hs,hc,h⟩
    exact forbidden g k w _ hw s t hs hc h

/-- The three light labels have mass q-kε and every other label has mass q+ε. -/
def twoWeights (L : Finset α) (q ε : ℝ) (x : α) : ℝ :=
  q + ε - if x ∈ L then (k+1 : ℝ)*ε else 0

/-- Total on a block depends only on its size and light count. -/
theorem mass (L B : Finset α) (q ε : ℝ) :
    (∑ x ∈ B, twoWeights k L q ε x) =
      B.card * (q+ε) - (B ∩ L).card * ((k+1 : ℝ)*ε) := by
  simp only [twoWeights,sum_sub_distrib,sum_const,nsmul_eq_mul,← sum_filter]
  rw [show B.filter (fun x => x ∈ L) = B ∩ L by ext; simp]

/-- A slot containing more than k items needs two light labels. -/
theorem light_count (L B : Finset α) (q ε : ℝ) (he : 0 < ε)
    (hq : (k+2 : ℝ)*k*ε ≤ q)
    (h : (∑ x ∈ B, twoWeights k L q ε x) < (k+1 : ℝ)*q) :
    2 * B.card ≤ 2*k + (B ∩ L).card := by
  have he' : 0 < (k+1 : ℝ)*ε := by positivity
  have hp : 0 ≤ q - k*ε := by
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) k) he.le,
      mul_nonneg (sq_nonneg (k:ℝ)) he.le]
  rw [mass] at h
  have hc : B.card < k+2 := by
    by_contra! hlarge
    have hi : (k+2 : ℝ) ≤ B.card := by exact_mod_cast hlarge
    have hl : ((B ∩ L).card : ℝ) ≤ B.card := by exact_mod_cast card_le_card (show B ∩ L ⊆ B from inter_subset_left)
    linarith [mul_le_mul_of_nonneg_right hl he'.le, mul_le_mul_of_nonneg_right hi hp]
  by_cases small : B.card ≤ k
  · omega
  have hi : (B.card : ℝ) = k+1 := by exact_mod_cast (show B.card = k+1 by omega)
  rw [hi] at h
  have hl : 2 ≤ (B ∩ L).card := by
    by_contra! bad
    have h' : ((B ∩ L).card : ℝ) ≤ 1 := by exact_mod_cast (show (B ∩ L).card ≤ 1 by omega)
    linarith [mul_le_mul_of_nonneg_right h' he'.le]
  omega

/-- Three light labels do not suffice for two extra positions, even though
each deletion admits a light block. The excess above the endpoint tends to zero. -/
theorem competing (hk : 0 < k) (hg : k+3 < g) (L s : Finset α)
    (hL : L ⊆ s) (hl : L.card = 3) (hs : s.card = g*k+2)
    (q ε : ℝ) (he : 0 < ε) (hq : (k+2 : ℝ)*k*ε ≤ q) :
    (∑ x ∈ s, twoWeights k L q ε x) =
      (g*(k:ℝ)+2)*q + (g*(k:ℝ)-3*k-1)*ε ∧
    ¬ Fits g (twoWeights k L q ε) ((k+1 : ℝ)*q) s ∧
    ∀ t ⊆ s, t.card = g*k+1 → ∃ B ⊆ t, B.card = k+1 ∧
      (∑ x ∈ B, twoWeights k L q ε x) < (k+1 : ℝ)*q := by
  refine ⟨?_,?_,?_⟩
  · rw [mass,inter_eq_right.mpr hL,hl,hs]
    push_cast
    ring
  · rintro ⟨f,hf⟩
    have H := sum_le_sum (s := univ) fun i _ => light_count k L _ q ε he hq (hf i)
    have hu (i : Fin g) : (s.filter fun x => f x = i) ∩ L = L.filter fun x => f x = i := by
      ext x
      by_cases hx : x ∈ L
      · simp [hx,hL hx]
      · simp [hx]
    simp_rw [hu] at H
    rw [sum_add_distrib,← mul_sum, sum_const, card_univ, Fintype.card_fin, smul_eq_mul,
      ← card_eq_sum_card_fiberwise (f := f) (s := s) (t := univ) (fun _ _ => mem_univ _),
      ← card_eq_sum_card_fiberwise (f := f) (s := L) (t := univ) (fun _ _ => mem_univ _),
      hs,hl] at H
    nlinarith
  · intro t ht hc
    have hi := card_inter_add_card_union t L
    have hu := card_le_card (union_subset ht hL)
    have h2 : 2 ≤ (t ∩ L).card := by omega
    obtain ⟨D,hD,hcD⟩ := exists_subset_card_eq h2
    have htk : k+1 ≤ t.card := by rw [hc]; nlinarith
    obtain ⟨B,hDB,hBt,hcB⟩ := exists_subsuperset_card_eq
      (hD.trans (inter_subset_left ..)) (by omega : D.card ≤ k+1) htk
    refine ⟨B,hBt,hcB,?_⟩
    have hb := card_le_card (subset_inter hDB (hD.trans (inter_subset_right ..)))
    have hh : (2:ℝ) ≤ (B ∩ L).card := by exact_mod_cast (hcD ▸ hb : 2 ≤ (B ∩ L).card)
    rw [mass,hcB]
    push_cast
    have hp : 0 < (k+1 : ℝ)*ε := by positivity
    linarith [mul_le_mul_of_nonneg_right hh hp.le]

/-- When the label cap is exactly the reciprocal, the second threshold
is valid for every slot count. Only labels at full mass can obstruct. -/
theorem reciprocal (hg : 1 < g) (q : ℝ) (hq : 0 < q)
    (hw : ∀ x, 0 ≤ w x) (hb : ∀ x, w x ≤ q)
    (s : Finset α) (ht : (k+2:ℝ) * (∑ x ∈ s, w x) < (g*((k:ℝ)+1)+1)*((k+1)*q)) :
    ¬ Fits g w ((k+1 : ℝ)*q) s ↔
    ∃ t ⊆ s, t.card = g*k+1 ∧ ∀ x ∈ t, w x = q := by
  constructor
  · intro bad
    have hk : ∀ x, k * w x < (k+1 : ℝ)*q := fun x => by
      linarith [mul_le_mul_of_nonneg_left (hb x) (Nat.cast_nonneg (α := ℝ) k)]
    obtain ⟨t,hs,a,_,hmin,hc,hfull,_,_,hmore⟩ :=
      obstruction g k w _ (by omega) (by positivity) hk s bad
    have hle := sum_le_sum_of_subset_of_nonneg (f := w) hs (fun x _ _ => hw x)
    have ha : q ≤ w a := by
      by_contra! h
      have hm := hmore q hq.le hb (by linarith)
      have hi : (g*((k:ℝ)+1)+1) ≤ t.card := by exact_mod_cast hm
      have H := sum_le_sum hmin
      rw [sum_const,nsmul_eq_mul] at H
      have hg' : (1:ℝ) < g := by exact_mod_cast hg
      have hg0 : (0:ℝ) < g := by linarith
      have hp : (k+2:ℝ)* w a ≤ (k+1:ℝ)*q := by
        by_contra! hgt
        have hmul := mul_lt_mul_of_pos_left hgt (show 0 < g*((k:ℝ)+1)+1 by positivity)
        have hsum := mul_le_mul_of_nonneg_right hi (hw a)
        linarith [mul_le_mul_of_nonneg_left (hsum.trans (H.trans hle)) (show (0:ℝ) ≤ k+2 by positivity)]
      have hmul := mul_le_mul_of_nonneg_left hp (sub_nonneg.mpr hg'.le)
      linarith [mul_le_mul_of_nonneg_left (hfull.trans (add_le_add_left hle _))
        (show (0:ℝ) ≤ k+2 by positivity)]
    obtain ⟨u,hu,he⟩ := exists_subset_card_eq hc
    exact ⟨u,hu.trans hs,he,fun x hx => le_antisymm (hb x) (ha.trans (hmin x (hu hx)))⟩
  · rintro ⟨t,hs,hc,he⟩
    apply forbidden g k w _ hw s t hs hc
    intro B hB h
    rw [sum_congr rfl (fun x hx => he x (hB hx)),sum_const,nsmul_eq_mul,h]
    push_cast
    exact le_rfl

/-- Both weights lie strictly inside the admissible band for a sufficiently
small positive perturbation. -/
theorem admissible (L : Finset α) (q ε : ℝ) (hk : 0 < k) (he : 0 < ε)
    (hq : (k+2 : ℝ)*k*ε ≤ q) (x : α) :
    0 < twoWeights k L q ε x ∧ k * twoWeights k L q ε x < (k+1 : ℝ)*q ∧
      twoWeights k L q ε x ≤ q + ε := by
  have hh : 0 < (k:ℝ)*ε := by positivity
  have h : k * ε < q := by nlinarith [mul_nonneg (sq_nonneg (k:ℝ)) he.le]
  have hu : twoWeights k L q ε x ≤ q + ε := by
    unfold twoWeights
    split <;> linarith
  refine ⟨?_,?_,hu⟩
  · unfold twoWeights
    split <;> linarith
  · linarith [mul_le_mul_of_nonneg_left hu (Nat.cast_nonneg (α := ℝ) k)]

/-- Exact gains over the elementary bound and the difference of the
two candidate endpoints, in units of q. -/
theorem comparison (g k q b : ℝ) :
    (g*k+1)*q - (g*((k+1)*q-b)+b) = (g-1)*(b-q) ∧
    (g*(k+1)+1)*((k+1)*q) - (k+2)*((g*k+2)*q) = (g-k-3)*q := by
  constructor <;> ring

/-- In the many-slot range the excess mass of the three-light example
is positive and can be chosen below any tolerance at any cap b > q. -/
theorem perturbation (hg : k+3 < g) (hk : 0 < k) {q b δ : ℝ}
    (hq : 0 < q) (hb : q < b) (hd : 0 < δ) :
    ∃ ε : ℝ, 0 < ε ∧ q+ε ≤ b ∧ (k+2 : ℝ)*k*ε ≤ q ∧
      0 < (g*(k:ℝ)-3*k-1)*ε ∧ (g*(k:ℝ)-3*k-1)*ε < δ := by
  have hk' : (1:ℝ) ≤ k := by exact_mod_cast hk
  have hg' : (4:ℝ)+k ≤ g := by exact_mod_cast (show 4+k ≤ g by omega)
  have hp : 0 < g*(k:ℝ)-3*k-1 := by nlinarith
  have hc : 0 < (k+2 : ℝ)*k := by positivity
  let ε := min (b-q) (min (q/((k+2 : ℝ)*k)) ((δ/2)/(g*(k:ℝ)-3*k-1)))
  have he : 0 < ε := by
    have h := sub_pos.mpr hb
    unfold ε
    positivity
  have h1 : ε ≤ b-q := min_le_left ..
  have h2 : ε ≤ q/((k+2 : ℝ)*k) := (min_le_right _ _).trans (min_le_left ..)
  have h3 : ε ≤ (δ/2)/(g*(k:ℝ)-3*k-1) := (min_le_right _ _).trans (min_le_right ..)
  refine ⟨ε,he,by linarith,?_,mul_pos hp he,?_⟩
  · rw [mul_comm]
    exact (le_div_iff₀ hc).mp h2
  · linarith [(le_div_iff₀ hp).mp h3]

end Conf2Round30.SlotPacking
