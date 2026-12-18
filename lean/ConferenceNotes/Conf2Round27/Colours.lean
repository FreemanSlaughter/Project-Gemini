import Mathlib

/-!
# Decoding the remaining large parts after sum refinement

The visible coordinates recover the multiplicities below h.
These lemmas recover the remaining sorted list from the remaining mass
and the objective's two-part flag. Row visibility is proved in r27_colours.md.
-/
namespace Conf2Round27Colours

/-- Multiplying the scaled objective and transformed bound removes scaling. -/
theorem scaling (c m d : ℝ) (hd : 0 < d) : c*d*(m/d) = c*m := by
  field_simp

/-- The ratio of a singleton row to the empty row removes column scaling. -/
theorem ratio (a b w d k : ℝ) (hb : 0 < b) (hw : 0 < w) (hd : 0 < d) :
    (a*(w*k)*d)/(b*w*d) = a/b*k := by
  field_simp

/-- At most two large parts remain, and the smaller of two must equal h. -/
theorem shape (h : ℕ) (l : List ℕ) (hh : 2 ≤ h) (hs : l.sum ≤ 2*h+1)
    (hl : ∀ i ∈ l, h ≤ i) (ho : l.Pairwise (· ≤ ·)) :
    l = [] ∨ l = [l.sum] ∨ l = [h, l.sum-h] := by
  rcases l with _ | ⟨a, _ | ⟨b, _ | ⟨c, r⟩⟩⟩
  · exact Or.inl rfl
  · simp
  · have ha := hl a (by simp)
    have hab : a ≤ b := (List.pairwise_cons.mp ho).1 b (by simp)
    simp only [List.sum_cons, List.sum_nil] at hs ⊢
    right
    right
    have e : a = h := by omega
    have f : a+(b+0)-h = b := by omega
    rw [f,e]
  · have ha := hl a (by simp)
    have hb := hl b (by simp)
    have hc := hl c (by simp)
    simp only [List.sum_cons] at hs
    omega

/-- Equal small parts and an equal two-part flag force equal large parts. -/
theorem decode (h mass count : ℕ) (l r : List ℕ) (hh : 2 ≤ h)
    (hs : mass+l.sum ≤ 2*h+1) (he : l.sum = r.sum) (hc : count ≤ mass)
    (hl : ∀ i ∈ l, h ≤ i) (hr : ∀ i ∈ r, h ≤ i)
    (ol : l.Pairwise (· ≤ ·)) (or' : r.Pairwise (· ≤ ·))
    (flag : count+l.length = 2 ↔ count+r.length = 2) :
    l = r := by
  have sl := shape h l hh (by omega) hl ol
  have sr := shape h r hh (by omega) hr or'
  have ll : l.length = 2 → 2*h ≤ l.sum := by
    intro ht
    rcases sl with e|e|e
    · simp [e] at ht
    · rw [e] at ht
      simp at ht
    · have hm : h ≤ l.sum-h := hl _ (by rw [e]; simp)
      omega
  have rr : r.length = 2 → 2*h ≤ r.sum := by
    intro ht
    rcases sr with e|e|e
    · simp [e] at ht
    · rw [e] at ht
      simp at ht
    · have hm : h ≤ r.sum-h := hr _ (by rw [e]; simp)
      omega
  have len : l.length = r.length := by
    have aux (s : List ℕ) (pos : ∀ i ∈ s, h ≤ i)
        (sh : s = [] ∨ s = [s.sum] ∨ s = [h,s.sum-h]) :
        s.length ≤ 2 ∧ (s.length = 0 ↔ s.sum = 0) := by
      have a : s.length ≤ 2 := by rcases sh with e|e|e <;> rw [e] <;> simp
      refine ⟨a, ?_⟩
      cases s with
      | nil => simp
      | cons i t =>
        have := pos i (by simp)
        simp only [List.length_cons,List.sum_cons]
        omega
    have := aux l hl sl
    have ar := aux r hr sr
    omega
  rcases sl with a|a|a <;> rcases sr with b|b|b <;>
    rw [a,b] at len ⊢ <;> simp [he] at len ⊢

#print axioms scaling
#print axioms ratio
#print axioms shape
#print axioms decode
end Conf2Round27Colours
