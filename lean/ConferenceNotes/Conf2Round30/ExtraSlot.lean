import ConferenceNotes.Conf2Round30.SaturatedPacking

/-!
# A square-root tradeoff for extra slots

Fill a block of maximum peak, then restrict all remaining blocks to the
labels still uncovered. The peak sum cannot increase. A second-moment
estimate applies when the unrestricted peak sum is large.
-/
namespace Conf2Round30.ExtraSlot
open Finset MassPacking
variable {α : Type*} [DecidableEq α] {w : α → ℝ} {ρ : ℝ}

/-- A packing of s into nonempty blocks of strictly subcritical mass. -/
def Pack (w : α → ℝ) (ρ : ℝ) (s : Finset α) (P : Finset (Finset α)) : Prop :=
  P.biUnion id = s ∧ (P : Set (Finset α)).PairwiseDisjoint id ∧
    ∀ B ∈ P, B.Nonempty ∧ (∑ x ∈ B, w x) < ρ

/-- Fill the chosen block until no remaining label fits. -/
theorem fill (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) {s B : Finset α}
    (hcap : (∑ x ∈ B, w x) < ρ) (hne : s.Nonempty) :
    ∃ D ⊆ s, D.Nonempty ∧ B ∩ s ⊆ D ∧ (∑ x ∈ D, w x) < ρ ∧
      ∀ y ∈ s \ D, ρ ≤ (∑ x ∈ D, w x) + w y := by
  classical
  let A := s.powerset.filter fun D => B ∩ s ⊆ D ∧ (∑ x ∈ D, w x) < ρ
  have h : B ∩ s ∈ A := mem_filter.mpr ⟨mem_powerset.mpr inter_subset_right,Subset.rfl,
    (sum_le_sum_of_subset_of_nonneg inter_subset_left (fun x _ _ => (hw x).le)).trans_lt hcap⟩
  obtain ⟨D,hD,hmax⟩ := exists_max_image A card ⟨_,h⟩
  obtain ⟨hs,hsub,hh⟩ := mem_filter.mp hD
  have hd := mem_powerset.mp hs
  have hfull (y) (hy : y ∈ s \ D) : ρ ≤ (∑ x ∈ D, w x) + w y := by
    obtain ⟨hys,hyD⟩ := mem_sdiff.mp hy
    by_contra! hlt
    have hi : insert y D ∈ A := mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hys hd),
      hsub.trans (subset_insert ..), by rwa [sum_insert hyD,add_comm]⟩
    have H := hmax _ hi
    rw [card_insert_of_notMem hyD] at H
    omega
  refine ⟨D,hd,?_,hsub,hh,hfull⟩
  by_contra! he
  obtain ⟨y,hy⟩ := hne
  have H := hfull y (by simp [he,hy])
  simp [he] at H
  exact (hr y).not_ge H

/-- P is an available cover, possibly extending outside s. Compact it without
increasing its peak sum. Each nonfinal slot spends at most one old peak
on the unused capacity. -/
theorem compact (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hp : 0 < ρ)
    (P : Finset (Finset α)) (s : Finset α) (hs : s ⊆ P.biUnion id)
    (hc : ∀ B ∈ P, B.Nonempty ∧ (∑ x ∈ B, w x) < ρ) :
    ∃ R : Finset (Finset α), Pack w ρ s R ∧
      (∑ B ∈ R, peak w B) ≤ ∑ B ∈ P, peak w B ∧
      R.card * ρ < (∑ x ∈ s, w x) + (∑ B ∈ P, peak w B) + ρ := by
  induction P using Finset.strongInductionOn generalizing s with
  | _ P ih =>
    have hpos (B) (hB : B ∈ P) : 0 ≤ peak w B := by
      obtain ⟨x,_,he⟩ := peak_mem w (hc B hB).1
      rw [he]
      exact (hw x).le
    by_cases hn : s.Nonempty
    · obtain ⟨a,ha⟩ := hn
      obtain ⟨C,hC,_⟩ := mem_biUnion.mp (hs ha)
      obtain ⟨B,hB,hmax⟩ := exists_max_image P (peak w) ⟨C,hC⟩
      have ht (x) (hx : x ∈ s) : w x ≤ peak w B := by
        obtain ⟨E,hE,he⟩ := mem_biUnion.mp (hs hx)
        refine le_trans ?_ (hmax E hE)
        simp only [peak,(hc E hE).1,↓reduceDIte]
        exact le_sup' w he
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
      · rw [card_insert_of_notMem hnew,Nat.cast_add,Nat.cast_one]
        by_cases he : (s \ D).Nonempty
        · obtain ⟨y,hy⟩ := he
          linarith [hfull y hy,ht y (mem_sdiff.mp hy).1,sum_erase_add P (peak w) hB,
            sum_sdiff (f := w) hd]
        · have heR : R = ∅ := by
            by_contra! hnR
            obtain ⟨E,hE⟩ := hnR
            obtain ⟨x,hx⟩ := (hcap E hE).1
            exact he ⟨x,hcov ▸ (mem_biUnion.mpr ⟨E,hE,hx⟩ : x ∈ R.biUnion id)⟩
          rw [heR,card_empty,Nat.cast_zero]
          linarith [sum_pos (fun x _ => hw x) (show s.Nonempty from ⟨a,ha⟩),sum_nonneg hpos]
    · rw [not_nonempty_iff_eq_empty.mp hn]
      have ht := sum_nonneg hpos
      refine ⟨∅,by simp [Pack],by simpa using ht,?_⟩
      simp only [card_empty,Nat.cast_zero,zero_mul,sum_empty]
      linarith

/-- The squared peak sum of any g-slot packing is at most g times the
second moment of the labels. -/
theorem square {s : Finset α} {P : Finset (Finset α)} (hP : Pack w ρ s P) :
    (∑ B ∈ P, peak w B)^2 ≤ P.card * (∑ x ∈ s, w x^2) := by
  refine (sq_sum_le_card_mul_sum_sq).trans ?_
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [← hP.1,sum_biUnion hP.2.1]
  apply sum_le_sum
  intro B hB
  obtain ⟨i,hi,he⟩ := peak_mem w (hP.2.2 B hB).1
  rw [he]
  exact single_le_sum (f := fun x => w x ^ 2) (fun x _ => sq_nonneg _) hi

/-- Given an initial feasible g-slot packing P and an arbitrary comparison
packing Q, either match Q in g+s slots or pay at most sqrt(g/s) times Q. -/
theorem tradeoff {g s : ℕ} {t : Finset α} {P Q : Finset (Finset α)}
    (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ) (hp : 0 < ρ)
    (hP : Pack w ρ t P) (hQ : Pack w ρ t Q) (hg : P.card ≤ g) :
    ∃ R : Finset (Finset α), Pack w ρ t R ∧ R.card ≤ g+s ∧
      ((∑ B ∈ R, peak w B) ≤ ∑ B ∈ Q, peak w B ∨
        s * (∑ B ∈ R, peak w B)^2 ≤ g * (∑ B ∈ Q, peak w B)^2) := by
  by_cases h : (∑ B ∈ Q, peak w B) ≤ s * ρ
  · obtain ⟨R,hR,hcost,hsize⟩ :=
      compact hw hr hp Q t hQ.1.ge hQ.2.2
    refine ⟨R,hR,?_,Or.inl hcost⟩
    have hmass : (∑ x ∈ t, w x) ≤ g*ρ := by
      rw [← hP.1,sum_biUnion hP.2.1]
      have H := sum_le_card_nsmul P (fun B => ∑ x ∈ B, w x) ρ (fun B hB => (hP.2.2 B hB).2.le)
      rw [nsmul_eq_mul] at H
      exact H.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast hg) hp.le)
    by_contra! he
    have hi : (g:ℝ)+s+1 ≤ R.card := by exact_mod_cast he
    linarith [mul_le_mul_of_nonneg_right hi hp.le]
  · refine ⟨P,hP,by omega,Or.inr ?_⟩
    have h₂ := lower w Q hQ.2.1 hQ.2.2 hw
    rw [hQ.1] at h₂
    have h₁ := (square hP).trans (mul_le_mul_of_nonneg_left h₂ (Nat.cast_nonneg _))
    have hn : 0 ≤ ∑ B ∈ Q, peak w B := le_trans (by positivity) (le_of_not_ge h)
    have hc : (P.card:ℝ) ≤ g := by exact_mod_cast hg
    calc
      _ ≤ (s:ℝ) * (P.card * (ρ * ∑ B ∈ Q, peak w B)) :=
        mul_le_mul_of_nonneg_left h₁ (by positivity)
      _ = P.card * ((s:ℝ)*ρ) * (∑ B ∈ Q, peak w B) := by ring
      _ ≤ (g:ℝ) * (∑ B ∈ Q, peak w B) * (∑ B ∈ Q, peak w B) :=
        mul_le_mul_of_nonneg_right (mul_le_mul hc (le_of_not_ge h) (by positivity) (by positivity)) hn
      _ = _ := by ring

open SaturatedPacking

/-- A light-only slot loses at least one unit of usable load. Charge the
loss in peak value to that wasted capacity. -/
theorem deficit {x n d g s : ℕ} {H D : Fin d → ℕ}
    (h : Valid g x n (x+2*n) H D) (hx : Odd x) (hx' : 3 ≤ x)
    (hd : d ≤ g+s) :
    (g+s)*x ≤ loss x H + s*(x+2*n)*(x-2) := by
  have hpos : x ≤ (x+2*n)*(x-2) := by
    nlinarith [Nat.mul_le_mul_left (x+2*n) (show 1 ≤ x-2 by omega)]
  have localcost (i) : x + (x*H i + 2*D i)*(x-2) ≤
      (if H i = 0 then 2 else x) + (x+2*n)*(x-2) := by
    have hi := (h.2.2 i).2
    split
    · rename_i he
      rw [he,mul_zero,zero_add] at hi ⊢
      have ht : 2*D i+1 ≤ x+2*n := by obtain ⟨r,hr⟩ := hx; omega
      have := Nat.mul_le_mul_right (x-2) ht
      rw [add_mul,one_mul] at this
      omega
    · exact Nat.add_le_add_left (Nat.mul_le_mul_right _ hi) x
  have HS := sum_le_sum (s := univ) fun i _ => localcost i
  rw [sum_add_distrib,sum_add_distrib,← sum_mul,total h,sum_const,sum_const,card_univ,
    Fintype.card_fin,smul_eq_mul,smul_eq_mul] at HS
  change d*x + _ ≤ loss x H + _ at HS
  have hm := Nat.mul_le_mul_left (g+s-d) hpos
  have eq : d+(g+s-d) = g+s := by omega
  have h1 := congrArg (fun z => z*((x+2*n)*(x-2))) eq
  have h2 := congrArg (fun z => z*x) eq
  rw [add_mul,add_mul g s] at h1
  rw [add_mul] at h2
  rw [mul_assoc g] at HS
  rw [mul_assoc s]
  omega

/-- A count vector on three consecutive intervals. -/
def regions (a b c x y z : ℕ) : Fin (a+(b+c)) → ℕ :=
  Fin.append (fun _ : Fin a => x) (Fin.append (fun _ : Fin b => y) (fun _ : Fin c => z))

/-- Region totals. -/
theorem regions_sum (a b c x y z : ℕ) :
    ∑ i, regions a b c x y z i = a*x + (b*y+c*z) := by
  rw [Fin.sum_univ_add]
  simp only [regions,Fin.append_left,Fin.append_right]
  rw [Fin.sum_univ_add]
  simp

/-- At the matching construction there are t triple-heavy, u single-heavy
and s*C light-only slots, where C=x+2n and 2t=s(C-1). -/
theorem attain_deficit {x r n s t u : ℕ} (hx : x = 2*r+1) (hx₂ : 3 ≤ x) (hn : x ≤ n)
    (ht : t = s*(r+n)) :
    let d := t+(u+s*(x+2*n))
    d = 3*t+u+s ∧ ∃ H D : Fin d → ℕ, Valid (3*t+u) x n (x+2*n) H D ∧
      loss x H + s*(x+2*n)*(x-2) = (3*t+u+s)*x := by
  dsimp
  have hC : s*(x+2*n) = 2*t+s := by rw [ht,hx]; ring
  refine ⟨by omega,regions t u (s*(x+2*n)) 3 1 0,
    regions t u (s*(x+2*n)) (n-x) n (r+n),⟨?_,?_,?_⟩,?_⟩
  · rw [regions_sum]
    ring
  · rw [regions_sum]
    have h1 : s*(x+2*n)*(r+n) = t*(x+2*n) := by rw [ht]; ring
    rw [h1]
    have h2 := congrArg (fun z => t*z) (Nat.sub_add_cancel hn)
    rw [mul_add] at h2
    nlinarith
  · intro i
    induction i using Fin.addCases with
    | left i =>
      simp only [regions,Fin.append_left]
      omega
    | right i =>
      induction i using Fin.addCases with
      | left i =>
        simp only [regions,Fin.append_right,Fin.append_left]
        omega
      | right i =>
        simp only [regions,Fin.append_right]
        omega
  · rw [loss,Fin.sum_univ_add]
    simp only [regions,Fin.append_left,Fin.append_right]
    rw [Fin.sum_univ_add]
    simp only [Fin.append_left,Fin.append_right, Nat.succ_ne_zero, ↓reduceIte,
      sum_const,card_univ,Fintype.card_fin,smul_eq_mul]
    rw [hC]
    have he : x-2+2=x := by omega
    have h3 := congrArg (fun z => (2*t+s)*z) he
    nlinarith

/-- Choice of scale for the lower family. -/
theorem scale {r s x n t g : ℕ} (hr : 2 ≤ r) (hs : 1 ≤ s)
    (hx : x = 2*r+1) (hn : n = r*x) (ht : t = s*(r+n)) (hg : g = 4*t) :
    5 ≤ x ∧ x ≤ n ∧ 0 < g ∧ x+2*n = x^2 ∧ g+2*s = 2*s*x^2 := by
  refine ⟨by omega,?_,?_,?_,?_⟩
  · rw [hn]
    exact Nat.le_mul_of_pos_left x (by omega)
  · rw [hg,ht]; have h : 0 < r := by omega
    positivity
  · rw [hn,hx]; ring
  · rw [hg,ht,hn,hx]; ring

/-- The local free charge in this family is at most three per original slot. -/
theorem small_budget {G X N : ℝ} (hx : 5 ≤ X) (hn : X+2*N = X^2)
    (hg : 2*(X^2-1) ≤ G) : budget G X N ≤ 3*G := by
  have hx0 : 0 < X := by linarith
  have hg0 : 0 < G := by nlinarith
  have hn0 : 0 ≤ N := by nlinarith
  have h1 : price (X+2*N+1) X ≤ 1+1/X := by
    refine le_trans (min_le_right _ _) ?_
    rw [hn,div_le_iff₀ (show 0 < X^2+1-X by nlinarith)]
    field_simp
    nlinarith
  have h2 : N*price (X+2*N+1) 2 ≤ 2*X/(X+1) := by
    refine le_trans (mul_le_mul_of_nonneg_left (min_le_right _ _) hn0) ?_
    rw [hn,← mul_div_assoc,div_le_div_iff₀ (by nlinarith) (by positivity)]
    nlinarith [congrArg (fun z => z*X) hn]
  have hh : X + G*(1+1/X) + G*(2*X/(X+1)) ≤ 3*G := by
    have ha := mul_le_mul_of_nonneg_right hg (show 0 ≤ X-1 by linarith)
    have hb := mul_nonneg (show 0 ≤ 2*(X-1)^2-X^2 by nlinarith) (show 0 ≤ X+1 by linarith)
    field_simp
    nlinarith
  unfold budget
  linarith [mul_le_mul_of_nonneg_left h1 hg0.le,mul_le_mul_of_nonneg_left h2 hg0.le]

/-- The loss is at least sqrt(g/s)/sqrt(72) times even the upper
charge for the unrestricted optimum. -/
theorem order_lower {G S X N L : ℝ} (hx : 5 ≤ X) (hs : 1 ≤ S)
    (hn : X+2*N = X^2) (hg : G+2*S = 2*S*X^2)
    (hl : (G+S)*X ≤ L + S*(X+2*N)*(X-2)) :
    G*(budget G X N)^2 ≤ 72*S*L^2 := by
  have hg' : 2*(X^2-1) ≤ G := by
    nlinarith [mul_le_mul_of_nonneg_right hs (show 0 ≤ X^2-1 by nlinarith)]
  have H := small_budget hx hn hg'
  have hg0 : 0 < G := by nlinarith
  have hs0 : 0 < S := by linarith
  have hn0 : 0 < N := by nlinarith
  have hpos : 0 ≤ budget G X N := by
    unfold budget
    have h1 := (price_bound (show 0 ≤ X by linarith) (show X < X+2*N+1 by linarith)).1
    have h2 := (price_bound (show (0:ℝ) ≤ 2 by norm_num) (show 2 < X+2*N+1 by linarith)).1
    linarith [mul_nonneg hg0.le h1,mul_nonneg (mul_pos hg0 hn0).le h2]
  have hlo : G*X ≤ 2*L := by
    rw [hn] at hl
    linarith [congrArg (fun z => z*X) hg]
  have hsq := pow_le_pow_left₀ (show 0 ≤ G*X by nlinarith) hlo 2
  calc
    _ ≤ G*(3*G)^2 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hpos H 2) hg0.le
    _ ≤ (2*S*X^2)*(3*G)^2 := mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg _)
    _ = 18*S*(G*X)^2 := by ring
    _ ≤ 18*S*(2*L)^2 := mul_le_mul_of_nonneg_left hsq (by positivity)
    _ = _ := by ring

/-- Round half the target ratio upwards to an odd integer. -/
theorem choose_odd {Y : ℝ} (hy : 8 ≤ Y) :
    ∃ r : ℕ, 2 ≤ r ∧
      let X : ℝ := 2*(r:ℝ)+1
      Y/2 ≤ X ∧ X < Y/2+2 ∧ 2*(X^2-1) ≤ Y^2 := by
  let r := ⌈(Y-2)/4⌉₊
  have hr : (Y-2)/4 ≤ (r:ℝ) := Nat.le_ceil _
  have hr' : (r:ℝ) < (Y-2)/4+1 := Nat.ceil_lt_add_one (by linarith)
  have h2 : 2 ≤ r := by
    by_contra! h
    have h1 : (r:ℝ) ≤ 1 := by exact_mod_cast (show r ≤ 1 by omega)
    linarith
  refine ⟨r,h2,?_⟩
  dsimp
  refine ⟨by linarith,by linarith,?_⟩
  rcases h2.eq_or_lt with he | he
  · rw [← he]
    norm_num
    nlinarith
  · have h3 : (3:ℝ) ≤ r := by exact_mod_cast he
    have h4 : 10 ≤ Y := by linarith
    nlinarith [sq_nonneg (Y-10),pow_le_pow_left₀ (show 0 ≤ (2:ℝ)*r+1 by positivity)
      (show (2:ℝ)*r+1 ≤ Y/2+2 by linarith) 2]

/-- The same deficit construction works with arbitrary g/s at least 64.
The lower comparison uses the free charge, hence also the free optimum. -/
theorem uniform_lower {G S X N L Y : ℝ} (hy : 8 ≤ Y) (hs : 1 ≤ S)
    (hn : X+2*N = X^2) (hg : G = S*Y^2) (hx : 5 ≤ X)
    (h1 : Y/2 ≤ X) (h2 : X < Y/2+2) (hc : 2*(X^2-1) ≤ Y^2)
    (hl : (G+S)*X ≤ L + S*(X+2*N)*(X-2)) :
    Y * budget G X N ≤ 8 * L := by
  have H := small_budget hx hn (show 2*(X^2-1) ≤ G by
    nlinarith [mul_le_mul_of_nonneg_right hs (sq_nonneg Y)])
  have hp : 3*Y^3 ≤ 8*(Y^2*X-X^2*(X-2)) := by
    have ha := mul_nonneg (show 0 ≤ 2*X-Y by linarith) (show 0 ≤ 3*Y-2*X by linarith)
    have hb := mul_nonneg (show 0 ≤ Y by linarith) ha
    have hd := mul_nonneg (sq_nonneg X) (show 0 ≤ Y-2*(X-2) by linarith)
    linarith
  rw [hn,hg] at hl
  rw [hg] at H ⊢
  have hs' : 0 ≤ S := by linarith
  linarith [mul_le_mul_of_nonneg_left hp hs',mul_nonneg hs' (show 0 ≤ X by linarith),
    mul_le_mul_of_nonneg_left H (show 0 ≤ Y by linarith)]

/-- At every integer budget g ≥ 64s there is a two-weight list fitting
g slots whose optimal cost at g+s slots is at least sqrt(g/s)/8 times
the unrestricted local charge. -/
theorem family {g s : ℕ} (hs : 0 < s) (hg : 64*s ≤ g) :
    ∃ x n : ℕ, 5 ≤ x ∧
      Valid g x n (x+2*n) (fun _ : Fin g => 1) (fun _ => n) ∧
      ∀ d, ∀ H D : Fin d → ℕ, d ≤ g+s → Valid g x n (x+2*n) H D →
        Real.sqrt ((g:ℝ)/s) * budget g x n ≤ 8*(loss x H : ℝ) := by
  let Y := Real.sqrt ((g:ℝ)/s)
  have hs' : (1:ℝ) ≤ s := by exact_mod_cast hs
  have hs0 : (0:ℝ) < s := by linarith
  have hy0 : 0 ≤ Y := Real.sqrt_nonneg _
  have he : (g:ℝ) = s*Y^2 := by
    unfold Y
    rw [Real.sq_sqrt (by positivity), mul_div_cancel₀ _ hs0.ne']
  have hy : 8 ≤ Y := by
    have h : (64:ℝ)*s ≤ g := by exact_mod_cast hg
    have h' : (64:ℝ) ≤ Y^2 := le_of_mul_le_mul_left (by linarith) hs0
    nlinarith
  obtain ⟨r,hr,h⟩ := choose_odd hy
  let x := 2*r+1
  let n := r*x
  have hx : 5 ≤ x := by unfold x; omega
  have hc : x+2*n = x^2 := by unfold n x; ring
  have hx' : (5:ℝ) ≤ x := by exact_mod_cast hx
  have hxr : (x:ℝ) = 2*(r:ℝ)+1 := by unfold x; push_cast; rfl
  refine ⟨x,n,hx,balanced g n (by omega),?_⟩
  intro d H D hd hv
  have hdef := deficit hv (show Odd x from ⟨r,rfl⟩) (by omega) hd
  have hdiff : ((x-2:ℕ):ℝ) = (x:ℝ)-2 := Nat.cast_sub (by omega)
  have hreal : ((g:ℝ)+s)*x ≤ (loss x H:ℝ) + s*(x+2*(n:ℝ))*((x:ℝ)-2) := by
    rw [← hdiff]
    exact_mod_cast hdef
  dsimp only at h
  rw [← hxr] at h
  exact uniform_lower hy hs' (by exact_mod_cast hc) he hx' h.1 h.2.1 h.2.2 hreal

end Conf2Round30.ExtraSlot
