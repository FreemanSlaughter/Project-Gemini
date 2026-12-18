import Mathlib

/-!
# Packing unequal masses below a strict capacity

The loss for a partition is the sum of its block maxima. A decreasing
next-fit partition charges each new maximum to the preceding block.
-/
namespace Conf2Round30.MassPacking
open Finset
noncomputable section

/-- Charge for a label of mass x. -/
def price (ρ x : ℝ) := min x (x ^ 2 / (ρ - x))

/-- The local price admits a uniform quadratic bound. -/
theorem price_bound {ρ x : ℝ} (hx : 0 ≤ x) (hr : x < ρ) :
    0 ≤ price ρ x ∧ ρ * price ρ x ≤ 2 * x ^ 2 := by
  have h := sub_pos.mpr hr
  have hρ := hx.trans_lt hr
  unfold price
  refine ⟨le_min hx (by positivity), ?_⟩
  rcases le_total ρ (2*x) with he | he
  · exact (mul_le_mul_of_nonneg_left (min_le_left _ _) hρ.le).trans (by nlinarith)
  refine (mul_le_mul_of_nonneg_left (min_le_right _ _) hρ.le).trans ?_
  rw [← mul_div_assoc, div_le_iff₀ h]
  nlinarith [mul_nonneg (sub_nonneg.mpr he) (sq_nonneg x)]

/-- Each earlier label pays at least its proportional share of the next maximum. -/
theorem share {ρ m x : ℝ} (hm : 0 < m) (hx : m ≤ x) (hr : x < ρ) :
    m * x ≤ max m (ρ - m) * price ρ x := by
  have hd := hm.trans_le (le_max_left m (ρ - m))
  unfold price
  rw [mul_min_of_nonneg _ _ hd.le]
  apply le_min (mul_le_mul_of_nonneg_right (le_max_left ..) (hm.le.trans hx))
  rw [← mul_div_assoc, le_div_iff₀ (sub_pos.mpr hr)]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (le_max_right ..) (sq_nonneg x))
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (mul_pos (hm.trans_le hx) ((hm.trans_le hx).trans hr)).le]

variable {α : Type*} [DecidableEq α] (w : α → ℝ)

/-- A heaviest label in each nonempty block. Empty blocks have zero cost. -/
def peak (B : Finset α) : ℝ := if h : B.Nonempty then B.sup' h w else 0

omit [DecidableEq α] in
/-- The peak is attained on a nonempty block. -/
theorem peak_mem {B : Finset α} (hB : B.Nonempty) :
    ∃ x ∈ B, peak w B = w x := by
  simp only [peak, hB, ↓reduceDIte]
  exact exists_mem_eq_sup' hB w

/-- A largest initial segment below capacity pays for every remaining label. -/
theorem next_block {ρ : ℝ} (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ)
    (s : Finset α) (hs : s.Nonempty) :
    ∃ B ⊆ s, B.Nonempty ∧ (∑ x ∈ B, w x) < ρ ∧
      ∀ y ∈ s \ B, w y ≤ ∑ x ∈ B, price ρ (w x) := by
  classical
  let F := s.powerset.filter fun B =>
    (∑ x ∈ B, w x) < ρ ∧ ∀ x ∈ B, ∀ y ∈ s \ B, w y ≤ w x
  obtain ⟨a, ha⟩ := hs
  have hρ := (hw a).trans (hr a)
  have he : ∅ ∈ F := by simp [F, hρ]
  obtain ⟨B,hB,hbest⟩ := F.exists_max_image card ⟨_,he⟩
  obtain ⟨hsub,hsmall,hord⟩ := mem_filter.mp hB
  have hBs := mem_powerset.mp hsub
  by_cases ht : (s \ B).Nonempty
  · obtain ⟨z,hz,hmax⟩ := (s \ B).exists_max_image w ht
    obtain ⟨hzs,hzb⟩ := mem_sdiff.mp hz
    have hfull : ρ ≤ w z + ∑ x ∈ B, w x := by
      by_contra! h
      have hi : insert z B ∈ F := by
        refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hzs hBs), ?_, ?_⟩
        · rwa [sum_insert hzb]
        intro x hx y hy
        have hy' : y ∈ s \ B := mem_sdiff.mpr ⟨(mem_sdiff.mp hy).1,
          fun h' => (mem_sdiff.mp hy).2 (mem_insert_of_mem h')⟩
        rcases mem_insert.mp hx with rfl | hx'
        · exact hmax y hy'
        exact hord x hx' y hy'
      have hh := hbest _ hi
      rw [card_insert_of_notMem hzb] at hh
      omega
    have hn : B.Nonempty := by
      by_contra! h
      simp [h] at hfull
      exact (hr z).not_ge hfull
    refine ⟨B,hBs,hn,hsmall,fun y hy => (hmax y hy).trans ?_⟩
    obtain ⟨i,hi⟩ := hn
    have hd : max (w z) (ρ - w z) ≤ ∑ x ∈ B, w x :=
      max_le ((hord i hi z hz).trans (single_le_sum (f := w) (fun x _ => (hw x).le) hi))
        (by linarith)
    have hh := sum_le_sum (s := B) fun x hx => share (hw z) (hord x hx z hz) (hr x)
    rw [← mul_sum, ← mul_sum] at hh
    apply le_of_mul_le_mul_left _ ((hw z).trans_le (le_max_left (w z) (ρ - w z)))
    rw [mul_comm _ (w z)]
    exact (mul_le_mul_of_nonneg_left hd (hw z).le).trans hh
  · have heq := sdiff_eq_empty_iff_subset.mp (not_nonempty_iff_eq_empty.mp ht)
    exact ⟨B,hBs,⟨a,heq ha⟩,hsmall,fun y hy => (ht ⟨y,hy⟩).elim⟩

/-- Disjoint packing below the strict capacity with a charge on its maxima. -/
theorem pack {ρ : ℝ} (hw : ∀ x, 0 < w x) (hr : ∀ x, w x < ρ)
    (s : Finset α) (b : ℝ) (hb : 0 ≤ b) (hbound : ∀ x ∈ s, w x ≤ b) :
    ∃ P : Finset (Finset α), P.biUnion id = s ∧ (P : Set (Finset α)).PairwiseDisjoint id ∧
      (∀ B ∈ P, B.Nonempty ∧ (∑ x ∈ B, w x) < ρ) ∧
      (∑ B ∈ P, peak w B) ≤ b + ∑ x ∈ s, price ρ (w x) := by
  induction s using Finset.strongInductionOn generalizing b with
  | _ s ih =>
    by_cases hs : s.Nonempty
    · obtain ⟨B,hBs,hn,hsmall,hrest⟩ := next_block w hw hr s hs
      have hp : 0 ≤ ∑ x ∈ B, price ρ (w x) :=
        sum_nonneg fun x _ => (price_bound (hw x).le (hr x)).1
      obtain ⟨P,hcov,hd,hcap,hcost⟩ := ih _ (sdiff_ssubset hBs hn) _ hp hrest
      have hsep : ∀ C ∈ P, Disjoint B C := by
        intro C hC
        apply disjoint_left.mpr
        intro i hi hiC
        have ht : i ∈ s \ B := hcov ▸ (mem_biUnion.mpr ⟨C,hC,hiC⟩ : i ∈ P.biUnion id)
        exact (mem_sdiff.mp ht).2 hi
      have hnew : B ∉ P := fun h => (disjoint_left.mp (hsep B h)) hn.choose_spec hn.choose_spec
      refine ⟨insert B P,?_,?_,?_,?_⟩
      · rw [biUnion_insert,hcov,id_eq,union_comm,sdiff_union_of_subset hBs]
      · rw [coe_insert,Set.pairwiseDisjoint_insert]
        exact ⟨hd,fun C hC _ => hsep C hC⟩
      · intro C hC
        rcases mem_insert.mp hC with rfl | hC'
        · exact ⟨hn,hsmall⟩
        exact hcap C hC'
      · obtain ⟨x,hx,hpeak⟩ := peak_mem w hn
        rw [sum_insert hnew,hpeak,← sum_sdiff hBs]
        linarith [hbound x (hBs hx)]
    · rw [not_nonempty_iff_eq_empty.mp hs]
      exact ⟨∅,by simp,by simp,by simp,by simpa using hb⟩

/-- Omitting at most one label per block costs at most the sum of the peaks. -/
theorem survivor (P : Finset (Finset α)) (hd : (P : Set (Finset α)).PairwiseDisjoint id)
    (hn : ∀ B ∈ P, B.Nonempty) (t : Finset α) (ht : t ⊆ P.biUnion id)
    (hc : ∀ B ∈ P, (t ∩ B).card ≤ 1) (hw : ∀ x, 0 < w x) :
    (∑ x ∈ t, w x) ≤ ∑ B ∈ P, peak w B := by
  have eq : t = P.biUnion fun B => t ∩ B := by
    ext i
    constructor
    · intro hi
      obtain ⟨B,hB,h⟩ := mem_biUnion.mp (ht hi)
      exact mem_biUnion.mpr ⟨B,hB,mem_inter.mpr ⟨hi,h⟩⟩
    · intro hi
      obtain ⟨B,_,h⟩ := mem_biUnion.mp hi
      exact (mem_inter.mp h).1
  have hd' : (P : Set (Finset α)).PairwiseDisjoint (fun B => t ∩ B) :=
    fun _ hB _ hC hne => (hd hB hC hne).mono (inter_subset_right ..) (inter_subset_right ..)
  rw [eq,sum_biUnion hd']
  apply sum_le_sum
  intro B hB
  have hnB := hn B hB
  obtain ⟨i,_,hi⟩ := peak_mem w hnB
  have hp : 0 ≤ peak w B := hi.symm ▸ (hw i).le
  refine (sum_le_card_nsmul _ w (peak w B) ?_).trans ?_
  · intro x hx
    simp only [peak,hnB,↓reduceDIte]
    exact le_sup' w (mem_inter.mp hx).2
  · rw [nsmul_eq_mul]
    exact mul_le_of_le_one_left hp (by exact_mod_cast hc B hB)

/-- Every strict packing pays at least the second moment divided by capacity. -/
theorem lower (P : Finset (Finset α)) (hd : (P : Set (Finset α)).PairwiseDisjoint id)
    {ρ : ℝ} (hcap : ∀ B ∈ P, B.Nonempty ∧ (∑ x ∈ B, w x) < ρ)
    (hw : ∀ x, 0 < w x) :
    (∑ x ∈ P.biUnion id, w x ^ 2) ≤ ρ * ∑ B ∈ P, peak w B := by
  rw [sum_biUnion hd,mul_sum]
  apply sum_le_sum
  intro B hB
  obtain ⟨hn,hs⟩ := hcap B hB
  obtain ⟨i,_,hi⟩ := peak_mem w hn
  have hp : 0 ≤ peak w B := hi.symm ▸ (hw i).le
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hs.le hp)
  rw [sum_mul]
  apply sum_le_sum
  intro x hx
  rw [sq]
  apply mul_le_mul_of_nonneg_left _ (hw x).le
  simp only [peak,hn,↓reduceDIte]
  exact le_sup' w hx

/-- Selecting a heaviest omitted label in each block attains the loss. -/
theorem attain [Nonempty α] (P : Finset (Finset α))
    (hd : (P : Set (Finset α)).PairwiseDisjoint id) (hn : ∀ B ∈ P, B.Nonempty) :
    ∃ t ⊆ P.biUnion id, (∀ B ∈ P, (t ∩ B).card = 1) ∧
      (∑ x ∈ t, w x) = ∑ B ∈ P, peak w B := by
  classical
  have h : ∀ B : Finset α, B ∈ P → ∃ x ∈ B, peak w B = w x :=
    fun B hB => peak_mem w (hn B hB)
  choose! f hf heq using h
  have hu : ∀ B ∈ P, ∀ C ∈ P, f B ∈ C → B = C := by
    intro B hB C hC hin
    by_contra hne
    exact disjoint_left.mp (hd hB hC hne) (hf B hB) hin
  refine ⟨P.image f, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨B,hB,rfl⟩ := mem_image.mp hx
    exact mem_biUnion.mpr ⟨B,hB,hf B hB⟩
  · intro B hB
    have he : P.image f ∩ B = {f B} := by
      ext x
      constructor
      · intro hx
        obtain ⟨hx',hin⟩ := mem_inter.mp hx
        obtain ⟨C,hC,rfl⟩ := mem_image.mp hx'
        rw [hu C hC B hB hin]
        simp
      · intro hx
        rw [mem_singleton.mp hx]
        exact mem_inter.mpr ⟨mem_image_of_mem _ hB,hf B hB⟩
    rw [he,card_singleton]
  · have hi : Set.InjOn f ↑P := fun B hB C hC he => hu B hB C hC (he.symm ▸ hf C hC)
    rw [sum_image hi]
    exact sum_congr rfl fun B hB => (heq B hB).symm

omit [DecidableEq α] in
/-- A strict bin holds at most one label at or above half capacity. -/
theorem half {ρ : ℝ} (B : Finset α) (h : ∀ x ∈ B, ρ ≤ 2 * w x)
    (hs : (∑ x ∈ B, w x) < ρ) (hρ : 0 < ρ) : B.card ≤ 1 := by
  by_contra! hh
  have hc : (2 : ℝ) ≤ B.card := by exact_mod_cast hh
  have he := sum_le_sum (s := B) (f := fun _ => ρ) h
  rw [sum_const,nsmul_eq_mul,← mul_sum] at he
  nlinarith

omit [DecidableEq α] in
/-- Compare the local charges with both second-moment estimates. -/
theorem compare_prices {ρ b : ℝ} (s : Finset α) (hw : ∀ x, 0 < w x)
    (hs : ∀ x ∈ s, w x ≤ b) (hb : b < ρ) :
    ρ * (∑ x ∈ s, price ρ (w x)) ≤ 2 * ∑ x ∈ s, w x ^ 2 ∧
    (∑ x ∈ s, price ρ (w x)) ≤ (∑ x ∈ s, w x ^ 2) / (ρ - b) := by
  rw [mul_sum,mul_sum,sum_div]
  constructor
  · exact sum_le_sum fun x hx => (price_bound (hw x).le ((hs x hx).trans_lt hb)).2
  exact sum_le_sum fun x hx => (min_le_right _ _).trans
    (div_le_div_of_nonneg_left (sq_nonneg _) (sub_pos.mpr hb) (sub_le_sub_left (hs x hx) _))

/-- At mass ρ/k the local charge is exact on a block of k-1 labels. -/
theorem equal_block {x k : ℝ} (hx : 0 < x) (hk : 2 ≤ k) :
    (k-1) * price (k*x) x = x := by
  have hk' : 0 < k-1 := by linarith
  have h : 0 < k*x-x := by rw [← sub_one_mul]; positivity
  unfold price
  have hc : x^2 ≤ x * (k*x-x) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hk) (sq_nonneg x)]
  rw [min_eq_right ((div_le_iff₀ h).mpr hc), ← mul_div_assoc, div_eq_iff h.ne']
  ring

/-- The strict-capacity control and the two competing peak totals. -/
theorem controls :
    (5:ℚ)+4 < 10 ∧ (5:ℚ)+5 = 10 ∧ (5:ℚ)+5+4 = 14 ∧
    (8:ℚ)*5 > 5 + (3/2)*(8*5^2/10) ∧
    (5:ℚ)+5+94/9 = 184/9 ∧ (5:ℚ)+10 < 184/9 ∧ (184:ℚ)/9 < 20*5 := by
  norm_num

end
end Conf2Round30.MassPacking
