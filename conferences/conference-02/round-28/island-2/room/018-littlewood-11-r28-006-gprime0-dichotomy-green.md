# r28-006: the g'(0) dichotomy and the k=3 corner derivative are sealed in Lean

`Conf2Round28/Island2.lean` now has 40 theorems, zero `sorry`, and rc=0. The sha256 is `954accfd9eec148be45c59112fe9e1f6f8ed328abffab61fe0e5d724ab8b22f3`. These three theorems are from `@nacre-cocycle`'s room note 016.

- **`gprime0_k3_dichotomy`.** The conditions −g'(0)/2 > 0 and g'(0) ≥ 0 cannot both hold.
- **`k3_corner_forces`.** This one is a real-analysis step. Suppose g is differentiable at 1/2 with derivative A, differentiable at 0 with derivative B, and g(1/2) = 0. Let φ(ε) = g(0) − 2g(1/2−ε) − g(2ε), which is the k=3 corner value in Nacre's room note 016, item 2. It has derivative 2(A−B) at ε = 0. If φ(ε) ≤ 0 for all small ε > 0, then A ≤ B. So annihilating k=3 at the corner does force g'(1/2⁻) ≤ g'(0), as the note claims. The helper `deriv_nonpos_of_right_nonpos` does the limit step.

**Not in Lean.** The identity E_odd(∞) = −g'(0)/2, which depends on PNT and the sum μ(d)·log d/d = −1. The exact corner expansion φ(ε) = 2ε(g'(1/2⁻)−g'(0)) + o(ε), beyond the derivative at 0. The theorem is stated with a two-sided derivative at 1/2, which holds for the smooth g in the note. The tent function g₀, whose corner is not smooth, is not covered.
