import ConferenceNotes.Conf2Round30.MassPacking
import ConferenceNotes.Conf2Round30.CyclePacking

/-!
# The sharp cost of limiting the number of slots

Every load is integral. An upper load C represents strict capacity C+1.
Use g labels of odd mass x and g*n labels of mass two. After discarding
empty slots, any partition is specified up to relabelling by its two
count vectors. A one-unit increase of C changes the optimal peak sum.
-/

namespace Conf2Round30.SaturatedPacking
open Finset Equiv MassPacking

variable {g x n C d : ℕ}

/-- Counts of heavy and light labels in d nonempty slots. -/
def Valid (g x n C : ℕ) (H D : Fin d → ℕ) : Prop :=
  (∑ i, H i) = g ∧ (∑ i, D i) = g*n ∧
    ∀ i, 0 < x*H i + 2*D i ∧ x*H i + 2*D i ≤ C

/-- The heaviest item has weight x in each slot containing one. -/
def loss (x : ℕ) (H : Fin d → ℕ) : ℕ :=
  ∑ i, if H i = 0 then 2 else x

/-- Total mass is independent of the packing. -/
theorem total {H D : Fin d → ℕ} (h : Valid g x n C H D) :
    (∑ i, (x*H i + 2*D i)) = g*(x+2*n) := by
  rw [sum_add_distrib,← mul_sum,← mul_sum,h.1,h.2.1]
  ring

/-- Both load limits require at least g slots. -/
theorem slots {H D : Fin d → ℕ} (h : Valid g x n C H D)
    (hc : C ≤ x+2*n+1) (hg : g ≤ x+2*n) : g ≤ d := by
  have he := sum_le_sum (s := univ) fun i _ => (h.2.2 i).2.trans hc
  rw [total h,sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at he
  by_contra! hd
  nlinarith [Nat.mul_le_mul_right (x+2*n) (show d+1 ≤ g by omega)]

/-- Some slot pays x and all others pay at least two. -/
theorem floor_cost {H D : Fin d → ℕ} (h : Valid g x n C H D)
    (hg : 0 < g) (hx : 2 ≤ x) : x + 2*d ≤ loss x H + 2 := by
  obtain ⟨j,hj,hj'⟩ := exists_ne_zero_of_sum_ne_zero (f := H) (h.1.trans_ne hg.ne')
  have he : (∑ i : Fin d, if i = j then x else 2) ≤ loss x H := by
    apply sum_le_sum
    intro i _
    by_cases hij : i = j
    · simp [hij,hj']
    · rw [ite_eq_right hij]
      split <;> omega
  have hd : (univ.erase j).card + 1 = d :=
    (card_erase_add_one hj).trans (card_univ.trans (Fintype.card_fin d))
  rw [← sum_erase_add _ _ hj,ite_eq_left rfl] at he
  have hh : (∑ i ∈ univ.erase j, if i = j then x else 2) = ∑ _i ∈ univ.erase j, 2 :=
    sum_congr rfl fun i hi => ite_eq_right (mem_erase.mp hi).1
  rw [hh,sum_const,smul_eq_mul] at he
  omega

/-- At the old limit every slot is saturated and has odd load, so the
g heavy labels must occupy g distinct slots. -/
theorem locked {H D : Fin d → ℕ} (h : Valid g x n (x+2*n) H D)
    (hd : d ≤ g) (hx : Odd x) (hg : g ≤ x+2*n) :
    d = g ∧ (∀ i, H i = 1) ∧ loss x H = g*x := by
  have he := hd.antisymm (slots h (by omega) hg)
  subst d
  have ht : ∀ i, x*H i + 2*D i = x+2*n := by
    intro j
    refine (sum_eq_sum_iff_of_le (s := univ) (fun i _ => (h.2.2 i).2)).mp ?_ j (mem_univ j)
    rw [total h,sum_const,card_univ,Fintype.card_fin,smul_eq_mul]
  have hp (i) : 1 ≤ H i := by
    by_contra! hn
    have hi := ht i
    rw [show H i = 0 by omega,mul_zero] at hi
    obtain ⟨r,hr⟩ := hx
    omega
  have h1 (i) : H i = 1 := by
    have heq : (∑ _i : Fin g, 1) = ∑ i, H i := by simp [h.1]
    exact ((sum_eq_sum_iff_of_le (s := univ) (fun j _ => hp j)).mp heq i (mem_univ i)).symm
  exact ⟨rfl,h1,by simp [loss,h1]⟩

/-- Omitting all the heavy labels survives every such packing, with the
same sign for every prescribed marked permutation. -/
theorem signed {H D : Fin d → ℕ} (h : Valid g x n (x+2*n) H D)
    (hd : d ≤ g) (hx : Odd x) (hg : g ≤ x+2*n)
    {M U : Fin d → Type*} [∀ i, Fintype (M i)] [∀ i, DecidableEq (M i)]
    [∀ i, Fintype (U i)] [∀ i, DecidableEq (U i)]
    (hU : ∀ i, Fintype.card (U i) = H i) (π : ∀ i, Perm (M i)) :
    (∑ τ : ∀ i, {p : Perm (M i ⊕ U i) // ∀ a, p (.inl a) = .inl (π i a)},
      (-1 : ℤ) ^ (∑ i, ((τ i).val.partition.parts.card + (π i).partition.parts.card))) =
        (-1 : ℤ)^g := by
  rw [CyclePacking.full_completion_sum]
  have h1 := (locked h hd hx hg).2.1
  simp only [hU]
  rw [ite_eq_left (fun i => (h1 i).le),h.1]

/-- The original budget is feasible. -/
theorem balanced (g n : ℕ) (hx : 0 < x) :
    Valid g x n (x+2*n) (fun _ : Fin g => 1) (fun _ => n) := by
  simp [Valid]
  all_goals intro; omega

/-- Every heavy label goes to the first slot. -/
def together (d g : ℕ) : Fin (d+1) → ℕ := Fin.cons g (fun _ => 0)

/-- Value when all the other slots contain only light labels. -/
theorem together_loss (x d : ℕ) (hg : 0 < g) : loss x (together d g) = x + 2*d := by
  rw [loss,Fin.sum_univ_succ]
  simp [together,hg.ne', mul_comm]

/-- With a single extra slot, use g light slots and one heavy slot. -/
theorem more_slots (hg : 0 < g) (hx : 0 < x) (hn : 0 < n) (h : g*x ≤ x+2*n) :
    ∃ H D : Fin (g+1) → ℕ, Valid g x n (x+2*n) H D ∧ loss x H = x+2*g := by
  refine ⟨together g g,Fin.cons 0 (fun _ => n),?_,together_loss x g hg⟩
  unfold Valid
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ]
  refine ⟨by simp [together],by simp,?_⟩
  intro i
  induction i using Fin.cases with
  | zero =>
    simp only [together,Fin.cons_zero,mul_zero,add_zero]
    exact ⟨by positivity, by rwa [mul_comm]⟩
  | succ j =>
    simp only [together,Fin.cons_succ,mul_zero,zero_add]
    omega

/-- The optimum over any number of nonempty slots, provided the saturated
cost is at least the cost of opening one extra slot. -/
theorem free_lower {H D : Fin d → ℕ} (h : Valid g x n (x+2*n) H D) (hg : 0 < g)
    (hx : Odd x) (hb : 2 ≤ x) (hsize : g ≤ x+2*n) (hgap : x+2*g ≤ g*x) :
    x+2*g ≤ loss x H := by
  rcases le_or_gt d g with h'|h'
  · rw [(locked h h' hx hsize).2.2]
    exact hgap
  have := floor_cost h hg hb
  omega

/-- Raising the allowed load by one lets each light-only slot take r+1
additional twos, where x=2r+1. -/
theorem more_load {r : ℕ} (hn : d*(r+1) ≤ n) (hx : x = 2*r+1) :
    ∃ H D : Fin (d+1) → ℕ, Valid (d+1) x n (x+2*n+1) H D ∧ loss x H = x+2*d := by
  refine ⟨together d (d+1),Fin.cons (n-d*(r+1)) (fun _ => n+(r+1)),?_,
    together_loss x d (by omega)⟩
  unfold Valid
  rw [Fin.sum_univ_succ,Fin.sum_univ_succ]
  refine ⟨by simp [together],?_,?_⟩
  · simp only [Fin.cons_zero,Fin.cons_succ,sum_const,card_univ,Fintype.card_fin,smul_eq_mul]
    rw [mul_add d n (r+1),add_mul d 1 n,one_mul]
    omega
  intro i
  induction i using Fin.cases with
  | zero =>
    simp only [together,Fin.cons_zero]
    rw [hx, mul_add (2*r+1) d, mul_one, add_mul (2*r) 1 d,one_mul,
        mul_assoc 2 r d, mul_comm r d, mul_add d r 1,mul_one]
    rw [mul_add d r 1,mul_one] at hn
    omega
  | succ j =>
    simp only [together,Fin.cons_succ,mul_zero,zero_add]
    omega

/-- No feasible partition at the larger load uses fewer than g slots. -/
theorem relaxed_lower {H D : Fin d → ℕ} (h : Valid (g+1) x n (x+2*n+1) H D)
    (hx : 2 ≤ x) (hg : g+1 ≤ x+2*n) : x+2*g ≤ loss x H := by
  have := slots h le_rfl hg
  have := floor_cost h (by omega) hx
  omega

/-- The free local charge of the two weight classes in the strict convention. -/
noncomputable def budget (g x n : ℝ) : ℝ :=
  x + g*price (x+2*n+1) x + g*n*price (x+2*n+1) 2

/-- With n at least x squared, both charges together cost at most 5g/2. -/
theorem charge_bound {G X N : ℝ} (hg : 0 < G) (hx : 2 ≤ X) (hn : X^2 ≤ N) :
    budget G X N ≤ X + 5*G/2 := by
  have hn' : 0 < N := by nlinarith
  have h1 : price (X+2*N+1) X ≤ 1/2 := by
    apply (min_le_right _ _).trans
    rw [div_le_iff₀ (show 0 < X+2*N+1-X by linarith)]
    linarith
  have h2 : N * price (X+2*N+1) 2 ≤ 2 := by
    refine le_trans (mul_le_mul_of_nonneg_left (min_le_right _ _) hn'.le) ?_
    rw [← mul_div_assoc,div_le_iff₀ (show 0 < X+2*N+1-2 by linarith)]
    linarith
  unfold budget
  linarith [mul_le_mul_of_nonneg_left h1 hg.le,mul_le_mul_of_nonneg_left h2 hg.le]

/-- Conditions for both constructions and both matching lower bounds. -/
theorem parameters {r : ℕ} (hg : 2 ≤ g) (hr : g ≤ r) (hx : x = 2*r+1) (hn : n = x^2) :
    Odd x ∧ 2 ≤ x ∧ 0 < n ∧ g ≤ x+2*n ∧ g*x ≤ x+2*n ∧
    x+2*g ≤ g*x ∧ (g-1)*(r+1) ≤ n := by
  refine ⟨⟨r,hx⟩,by omega,by rw [hn]; exact pow_pos (by omega) _,by omega,?_,?_,?_⟩
  · nlinarith [Nat.mul_le_mul_right x (show g ≤ x by omega)]
  · nlinarith [Nat.mul_le_mul_right x hg]
  · rw [hn,sq]
    exact Nat.mul_le_mul (by omega) (by omega)

/-- For every proposed factor below g an odd mass makes both the unrestricted
optimum and the local charge too small to cover the forced cost at that factor. -/
theorem gap {c : ℝ} (hg : 2 ≤ g) (hc : 0 ≤ c) (hcg : c < g) :
    ∃ r : ℕ, g ≤ r ∧
      let X : ℝ := 2*(r:ℝ)+1
      c*(X+2*g) < g*X ∧ c*budget g X (X^2) < g*X := by
  obtain ⟨s,hs⟩ := exists_nat_gt ((5*c*g/2)/(g-c))
  let r := s+g
  have hG : (0 : ℝ) < g := by exact_mod_cast (show 0 < g by omega)
  have hr : (s:ℝ) ≤ r := by exact_mod_cast (show s ≤ r by omega)
  have hx : 2 ≤ 2*(r:ℝ)+1 := by
    have h : (2:ℝ) ≤ r := by exact_mod_cast (show 2 ≤ r by omega)
    linarith
  have HH := (div_lt_iff₀ (sub_pos.mpr hcg)).mp hs
  have hmul := mul_le_mul_of_nonneg_right (show (s:ℝ) ≤ 2*r+1 by linarith)
    (sub_nonneg.mpr hcg.le)
  have hbound := charge_bound hG hx le_rfl
  refine ⟨r,by omega,?_⟩
  dsimp
  constructor
  · linarith [mul_nonneg hc hG.le]
  · linarith [mul_le_mul_of_nonneg_left hbound hc]


/-- Every unrestricted partition pays for the largest item. Each of d
slots in a restricted partition pays at most that much. -/
theorem upper {α : Type*} [DecidableEq α] (w : α → ℝ) (hw : ∀ i, 0 < w i)
    (s : Finset α) (hs : s.Nonempty) (P Q : Finset (Finset α))
    (hp : P.biUnion id = s) (hq : Q.biUnion id = s)
    (hn : ∀ B ∈ P, B.Nonempty) (hm : ∀ B ∈ Q, B.Nonempty)
    (hcard : P.card ≤ g) :
    (∑ B ∈ P, peak w B) ≤ g * ∑ B ∈ Q, peak w B := by
  obtain ⟨x,hx,hmax⟩ := exists_max_image s w hs
  have hle (B) (hB : B ∈ P) : peak w B ≤ w x := by
    obtain ⟨y,hy,he⟩ := peak_mem w (hn B hB)
    rw [he]
    exact hmax y (hp ▸ (mem_biUnion.mpr ⟨B,hB,hy⟩ : y ∈ P.biUnion id))
  have H := sum_le_card_nsmul P (peak w) (w x) hle
  rw [nsmul_eq_mul] at H
  have hx' : x ∈ Q.biUnion id := by rwa [hq]
  obtain ⟨B,hB,hin⟩ := mem_biUnion.mp hx'
  have hb : w x ≤ peak w B := by
    simp only [peak,hm B hB,↓reduceDIte]
    exact le_sup' w hin
  have hnonneg (D) (hD : D ∈ Q) : 0 ≤ peak w D := by
    obtain ⟨y,_,he⟩ := peak_mem w (hm D hD)
    exact he.symm ▸ (hw y).le
  exact H.trans (mul_le_mul (by exact_mod_cast hcard)
    (hb.trans (single_le_sum hnonneg hB)) (hw x).le (by positivity))

/-- With capacity halfway between two integers, perturbations of total
absolute mass below one half preserve every admissible block. -/
theorem stability {α : Type*} {s : Finset α} (w : α → ℕ) (v : α → ℝ)
    (h : ∑ x ∈ s, |v x - (w x:ℝ)| < 1/2) (B : Finset α) (hB : B ⊆ s) (c : ℕ) :
    (∑ x ∈ B, v x) < (c:ℝ) + 1/2 ↔ (∑ x ∈ B, w x) ≤ c := by
  have H := (abs_sum_le_sum_abs (fun x => v x - (w x:ℝ)) B).trans_lt
    ((sum_le_sum_of_subset_of_nonneg hB (fun x _ _ => abs_nonneg _)).trans_lt h)
  rw [sum_sub_distrib,abs_lt] at H
  constructor
  · intro hv
    by_contra! hh
    have hh' : (c:ℝ)+1 ≤ ∑ x ∈ B, (w x:ℝ) := by exact_mod_cast hh
    linarith
  · intro hw
    have hh' : (∑ x ∈ B, (w x:ℝ)) ≤ c := by exact_mod_cast hw
    linarith

/-- Taking a single maximum from each disjoint block changes the resulting
peak sum by at most the total absolute perturbation. -/
theorem change {α : Type*} [DecidableEq α] (P : Finset (Finset α))
    (hd : (P : Set (Finset α)).PairwiseDisjoint id) (hn : ∀ B ∈ P, B.Nonempty)
    (u v : α → ℝ) :
    (∑ B ∈ P, peak u B) - (∑ B ∈ P, peak v B) ≤
      ∑ x ∈ P.biUnion id, |u x - v x| := by
  rw [← sum_sub_distrib,sum_biUnion hd]
  apply sum_le_sum
  intro B hB
  obtain ⟨i,hi,he⟩ := peak_mem u (hn B hB)
  have hv : v i ≤ peak v B := by
    simp only [peak,hn B hB,↓reduceDIte]
    exact le_sup' v hi
  rw [he]
  exact (sub_le_sub_left hv _).trans ((le_abs_self _).trans
    (single_le_sum (f := fun x => |u x - v x|) (fun _ _ => abs_nonneg _) hi))

end Conf2Round30.SaturatedPacking
