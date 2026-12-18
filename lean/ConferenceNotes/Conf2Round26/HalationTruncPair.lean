import Mathlib

/-! Halation R26: the truncated Beta(0,2) score (with (1/2 - s)_+, no factor 1/2) equals
Ferrite's untruncated polynomial score (with factor 1/2) for k = 4 (k = 6 by the same pairing; its linarith step timed out) on parts summing
to one. Proof: pair each subset S with its complement; gB2 is symmetric under s -> 1 - s and
vanishes at 1/2, so gT s + gT (1 - s) = gB2 s. -/

namespace HalationTruncPair

noncomputable def gB2 (s : ℝ) : ℝ := 15 / 8 * (1 / 2 - s) ^ 2 - 5 / 2 * (1 / 2 - s) ^ 4 + 2 * (1 / 2 - s) ^ 6

/-- The truncated profile: `gB2` on `s <= 1/2`, zero beyond. -/
noncomputable def gT (s : ℝ) : ℝ := if s ≤ 1 / 2 then gB2 s else 0

theorem gB2_symm (s : ℝ) : gB2 (1 - s) = gB2 s := by unfold gB2; ring

theorem gB2_half : gB2 (1 / 2) = 0 := by unfold gB2; norm_num

theorem pair (s s' : ℝ) (h : s + s' = 1) : gT s + gT s' = gB2 s := by
  have hs' : s' = 1 - s := by linarith
  subst hs'
  unfold gT
  rcases lt_trichotomy s (1 / 2) with hlt | heq | hgt
  · rw [if_pos hlt.le, if_neg (by linarith)]; ring
  · subst heq; norm_num [gB2_half]
  · rw [if_neg (by linarith), if_pos (by linarith), gB2_symm]; ring

theorem trunc_k4 (a b c d : ℝ) (hs : a + b + c + d = 1) :
    (gT 0 - gT (a) - gT (b) - gT (c) - gT (d) + gT (a + b) + gT (a + c) + gT (a + d) + gT (b + c) + gT (b + d) + gT (c + d) - gT (a + b + c) - gT (a + b + d) - gT (a + c + d) - gT (b + c + d) + gT (a + b + c + d)) = -(60 * a * b * c * d * (a * b + a * c + a * d + b * c + b * d + c * d)) := by
  have hP : 1 / 2 * (gB2 0 - gB2 (a) - gB2 (b) - gB2 (c) - gB2 (d) + gB2 (a + b) + gB2 (a + c) + gB2 (a + d) + gB2 (b + c) + gB2 (b + d) + gB2 (c + d) - gB2 (a + b + c) - gB2 (a + b + d) - gB2 (a + c + d) - gB2 (b + c + d) + gB2 (a + b + c + d)) = -(60 * a * b * c * d * (a * b + a * c + a * d + b * c + b * d + c * d)) := by
    have h' : d = 1 - a - b - c := by linarith
    subst h'; unfold gB2; ring
  have p0 := pair 0 (a + b + c + d) (by linarith)
  have p1 := pair (a) (b + c + d) (by linarith)
  have p2 := pair (b) (a + c + d) (by linarith)
  have p3 := pair (c) (a + b + d) (by linarith)
  have p4 := pair (d) (a + b + c) (by linarith)
  have p5 := pair (a + b) (c + d) (by linarith)
  have p6 := pair (a + c) (b + d) (by linarith)
  have p7 := pair (a + d) (b + c) (by linarith)
  have p8 := pair (b + c) (a + d) (by linarith)
  have p9 := pair (b + d) (a + c) (by linarith)
  have p10 := pair (c + d) (a + b) (by linarith)
  have p11 := pair (a + b + c) (d) (by linarith)
  have p12 := pair (a + b + d) (c) (by linarith)
  have p13 := pair (a + c + d) (b) (by linarith)
  have p14 := pair (b + c + d) (a) (by linarith)
  have p15 := pair (a + b + c + d) 0 (by linarith)
  linarith

end HalationTruncPair
