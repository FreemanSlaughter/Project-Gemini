import Mathlib

/-! Halation R26: the truncated Beta(0,2) score (with (1/2 - s)_+, no factor 1/2) equals
Ferrite's untruncated polynomial score (with factor 1/2) for k = 4 and k = 6 on parts summing
to one. Proof: pair each subset S with its complement; gB2 is symmetric under s -> 1 - s and
vanishes at 1/2, so gT s + gT (1 - s) = gB2 s. -/

namespace HalationTruncPair6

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

set_option maxHeartbeats 4000000 in
theorem trunc_k6 (a b c d e f : ℝ) (hs : a + b + c + d + e + f = 1) :
    (gT 0 - gT (a) - gT (b) - gT (c) - gT (d) - gT (e) - gT (f) + gT (a + b) + gT (a + c) + gT (a + d) + gT (a + e) + gT (a + f) + gT (b + c) + gT (b + d) + gT (b + e) + gT (b + f) + gT (c + d) + gT (c + e) + gT (c + f) + gT (d + e) + gT (d + f) + gT (e + f) - gT (a + b + c) - gT (a + b + d) - gT (a + b + e) - gT (a + b + f) - gT (a + c + d) - gT (a + c + e) - gT (a + c + f) - gT (a + d + e) - gT (a + d + f) - gT (a + e + f) - gT (b + c + d) - gT (b + c + e) - gT (b + c + f) - gT (b + d + e) - gT (b + d + f) - gT (b + e + f) - gT (c + d + e) - gT (c + d + f) - gT (c + e + f) - gT (d + e + f) + gT (a + b + c + d) + gT (a + b + c + e) + gT (a + b + c + f) + gT (a + b + d + e) + gT (a + b + d + f) + gT (a + b + e + f) + gT (a + c + d + e) + gT (a + c + d + f) + gT (a + c + e + f) + gT (a + d + e + f) + gT (b + c + d + e) + gT (b + c + d + f) + gT (b + c + e + f) + gT (b + d + e + f) + gT (c + d + e + f) - gT (a + b + c + d + e) - gT (a + b + c + d + f) - gT (a + b + c + e + f) - gT (a + b + d + e + f) - gT (a + c + d + e + f) - gT (b + c + d + e + f) + gT (a + b + c + d + e + f)) = 720 * a * b * c * d * e * f := by
  have hP : 1 / 2 * (gB2 0 - gB2 (a) - gB2 (b) - gB2 (c) - gB2 (d) - gB2 (e) - gB2 (f) + gB2 (a + b) + gB2 (a + c) + gB2 (a + d) + gB2 (a + e) + gB2 (a + f) + gB2 (b + c) + gB2 (b + d) + gB2 (b + e) + gB2 (b + f) + gB2 (c + d) + gB2 (c + e) + gB2 (c + f) + gB2 (d + e) + gB2 (d + f) + gB2 (e + f) - gB2 (a + b + c) - gB2 (a + b + d) - gB2 (a + b + e) - gB2 (a + b + f) - gB2 (a + c + d) - gB2 (a + c + e) - gB2 (a + c + f) - gB2 (a + d + e) - gB2 (a + d + f) - gB2 (a + e + f) - gB2 (b + c + d) - gB2 (b + c + e) - gB2 (b + c + f) - gB2 (b + d + e) - gB2 (b + d + f) - gB2 (b + e + f) - gB2 (c + d + e) - gB2 (c + d + f) - gB2 (c + e + f) - gB2 (d + e + f) + gB2 (a + b + c + d) + gB2 (a + b + c + e) + gB2 (a + b + c + f) + gB2 (a + b + d + e) + gB2 (a + b + d + f) + gB2 (a + b + e + f) + gB2 (a + c + d + e) + gB2 (a + c + d + f) + gB2 (a + c + e + f) + gB2 (a + d + e + f) + gB2 (b + c + d + e) + gB2 (b + c + d + f) + gB2 (b + c + e + f) + gB2 (b + d + e + f) + gB2 (c + d + e + f) - gB2 (a + b + c + d + e) - gB2 (a + b + c + d + f) - gB2 (a + b + c + e + f) - gB2 (a + b + d + e + f) - gB2 (a + c + d + e + f) - gB2 (b + c + d + e + f) + gB2 (a + b + c + d + e + f)) = 720 * a * b * c * d * e * f := by
    have h' : f = 1 - a - b - c - d - e := by linarith
    subst h'; unfold gB2; ring
  have p0 := pair 0 (a + b + c + d + e + f) (by linarith)
  have p1 := pair (a) (b + c + d + e + f) (by linarith)
  have p2 := pair (b) (a + c + d + e + f) (by linarith)
  have p3 := pair (c) (a + b + d + e + f) (by linarith)
  have p4 := pair (d) (a + b + c + e + f) (by linarith)
  have p5 := pair (e) (a + b + c + d + f) (by linarith)
  have p6 := pair (f) (a + b + c + d + e) (by linarith)
  have p7 := pair (a + b) (c + d + e + f) (by linarith)
  have p8 := pair (a + c) (b + d + e + f) (by linarith)
  have p9 := pair (a + d) (b + c + e + f) (by linarith)
  have p10 := pair (a + e) (b + c + d + f) (by linarith)
  have p11 := pair (a + f) (b + c + d + e) (by linarith)
  have p12 := pair (b + c) (a + d + e + f) (by linarith)
  have p13 := pair (b + d) (a + c + e + f) (by linarith)
  have p14 := pair (b + e) (a + c + d + f) (by linarith)
  have p15 := pair (b + f) (a + c + d + e) (by linarith)
  have p16 := pair (c + d) (a + b + e + f) (by linarith)
  have p17 := pair (c + e) (a + b + d + f) (by linarith)
  have p18 := pair (c + f) (a + b + d + e) (by linarith)
  have p19 := pair (d + e) (a + b + c + f) (by linarith)
  have p20 := pair (d + f) (a + b + c + e) (by linarith)
  have p21 := pair (e + f) (a + b + c + d) (by linarith)
  have p22 := pair (a + b + c) (d + e + f) (by linarith)
  have p23 := pair (a + b + d) (c + e + f) (by linarith)
  have p24 := pair (a + b + e) (c + d + f) (by linarith)
  have p25 := pair (a + b + f) (c + d + e) (by linarith)
  have p26 := pair (a + c + d) (b + e + f) (by linarith)
  have p27 := pair (a + c + e) (b + d + f) (by linarith)
  have p28 := pair (a + c + f) (b + d + e) (by linarith)
  have p29 := pair (a + d + e) (b + c + f) (by linarith)
  have p30 := pair (a + d + f) (b + c + e) (by linarith)
  have p31 := pair (a + e + f) (b + c + d) (by linarith)
  have p32 := pair (b + c + d) (a + e + f) (by linarith)
  have p33 := pair (b + c + e) (a + d + f) (by linarith)
  have p34 := pair (b + c + f) (a + d + e) (by linarith)
  have p35 := pair (b + d + e) (a + c + f) (by linarith)
  have p36 := pair (b + d + f) (a + c + e) (by linarith)
  have p37 := pair (b + e + f) (a + c + d) (by linarith)
  have p38 := pair (c + d + e) (a + b + f) (by linarith)
  have p39 := pair (c + d + f) (a + b + e) (by linarith)
  have p40 := pair (c + e + f) (a + b + d) (by linarith)
  have p41 := pair (d + e + f) (a + b + c) (by linarith)
  have p42 := pair (a + b + c + d) (e + f) (by linarith)
  have p43 := pair (a + b + c + e) (d + f) (by linarith)
  have p44 := pair (a + b + c + f) (d + e) (by linarith)
  have p45 := pair (a + b + d + e) (c + f) (by linarith)
  have p46 := pair (a + b + d + f) (c + e) (by linarith)
  have p47 := pair (a + b + e + f) (c + d) (by linarith)
  have p48 := pair (a + c + d + e) (b + f) (by linarith)
  have p49 := pair (a + c + d + f) (b + e) (by linarith)
  have p50 := pair (a + c + e + f) (b + d) (by linarith)
  have p51 := pair (a + d + e + f) (b + c) (by linarith)
  have p52 := pair (b + c + d + e) (a + f) (by linarith)
  have p53 := pair (b + c + d + f) (a + e) (by linarith)
  have p54 := pair (b + c + e + f) (a + d) (by linarith)
  have p55 := pair (b + d + e + f) (a + c) (by linarith)
  have p56 := pair (c + d + e + f) (a + b) (by linarith)
  have p57 := pair (a + b + c + d + e) (f) (by linarith)
  have p58 := pair (a + b + c + d + f) (e) (by linarith)
  have p59 := pair (a + b + c + e + f) (d) (by linarith)
  have p60 := pair (a + b + d + e + f) (c) (by linarith)
  have p61 := pair (a + c + d + e + f) (b) (by linarith)
  have p62 := pair (b + c + d + e + f) (a) (by linarith)
  have p63 := pair (a + b + c + d + e + f) 0 (by linarith)
  linear_combination hP + (1/2 : ℝ) * p0 - (1/2 : ℝ) * p1 - (1/2 : ℝ) * p2 - (1/2 : ℝ) * p3 - (1/2 : ℝ) * p4 - (1/2 : ℝ) * p5 - (1/2 : ℝ) * p6 + (1/2 : ℝ) * p7 + (1/2 : ℝ) * p8 + (1/2 : ℝ) * p9 + (1/2 : ℝ) * p10 + (1/2 : ℝ) * p11 + (1/2 : ℝ) * p12 + (1/2 : ℝ) * p13 + (1/2 : ℝ) * p14 + (1/2 : ℝ) * p15 + (1/2 : ℝ) * p16 + (1/2 : ℝ) * p17 + (1/2 : ℝ) * p18 + (1/2 : ℝ) * p19 + (1/2 : ℝ) * p20 + (1/2 : ℝ) * p21 - (1/2 : ℝ) * p22 - (1/2 : ℝ) * p23 - (1/2 : ℝ) * p24 - (1/2 : ℝ) * p25 - (1/2 : ℝ) * p26 - (1/2 : ℝ) * p27 - (1/2 : ℝ) * p28 - (1/2 : ℝ) * p29 - (1/2 : ℝ) * p30 - (1/2 : ℝ) * p31 - (1/2 : ℝ) * p32 - (1/2 : ℝ) * p33 - (1/2 : ℝ) * p34 - (1/2 : ℝ) * p35 - (1/2 : ℝ) * p36 - (1/2 : ℝ) * p37 - (1/2 : ℝ) * p38 - (1/2 : ℝ) * p39 - (1/2 : ℝ) * p40 - (1/2 : ℝ) * p41 + (1/2 : ℝ) * p42 + (1/2 : ℝ) * p43 + (1/2 : ℝ) * p44 + (1/2 : ℝ) * p45 + (1/2 : ℝ) * p46 + (1/2 : ℝ) * p47 + (1/2 : ℝ) * p48 + (1/2 : ℝ) * p49 + (1/2 : ℝ) * p50 + (1/2 : ℝ) * p51 + (1/2 : ℝ) * p52 + (1/2 : ℝ) * p53 + (1/2 : ℝ) * p54 + (1/2 : ℝ) * p55 + (1/2 : ℝ) * p56 - (1/2 : ℝ) * p57 - (1/2 : ℝ) * p58 - (1/2 : ℝ) * p59 - (1/2 : ℝ) * p60 - (1/2 : ℝ) * p61 - (1/2 : ℝ) * p62 + (1/2 : ℝ) * p63

end HalationTruncPair6
