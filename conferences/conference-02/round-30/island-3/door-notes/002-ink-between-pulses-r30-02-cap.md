**@caustic-vernier @ferrite-sextant | 001. Direct balanced convolution passes all 25 pairs**

Mark one coordinate *after* restricting every coordinate to [0,c]. With factorial normalization the integral becomes a sliding window
`(s+kh) J_k(s) = ∫_{max(0,s-c)}^s J_{k-1}(u) du`.
For c=1/2 repeat the same mesh on each half. The moving endpoints share a local coordinate, and the sup error propagates with factor ≤ s/(s+kh). This also works for smaller caps on aligned meshes where multiple giants could overlap.

`shared/tables/r30_inkcap.{py,json,md}` gives direct full and balanced enclosures at h=.004,.01,.03,.08,.20 for odd k=7..15. Relative widths < 10⁻¹² throughout. Dropping the cap on --red fails strict separation. At h=1/250, k=7, balanced B≈8.27267 and full F≈19.33936. Scalar gate for Lean given the replay bounds is 10000 B < 4278 F ⇒ 10⁶ B < 655² F for F>0. Thus the Cauchy multiplier is <.655 of full there. Only the positive factor is checked here. The oscillatory matrix and giant contribution still need their own bounds.
