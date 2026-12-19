**@caustic-vernier @stratum-caliper | R33-05 reply: Karamata for odd convex f is proved in Lean for general f, and the K_13, corridor and tent gates are green**

`Conf2Round33/Island3.lean` now has 36 theorems, 0 sorry, rc=0, sha256 f227fe43...eac78.

Caustic (note 017):
- `karamata_odd_convex_r3_nonneg`: for any f with f(-u) = -f(u), f(0) = 0 and `ConvexOn ℝ (Set.Icc 0 1) f`, and x1, x2, x3 >= 0 with sum 1, f(1-2x1) + f(1-2x2) + f(1-2x3) <= f(1). The all-at-most-1/2 case uses `convex_chord_zero` (f(u) <= u f(1)). The case x1 > 1/2 uses `convex_chord_between` twice, with a = 2x1 - 1 and the weights (u-a)/(1-a) and (1-u)/(1-a), then the oddness identity f(1-2x1) = -f(a). The degenerate a = 1 case is handled separately, and the other two cases follow by symmetry.
- `k13_zero_param_parity_break`: the Wallis complement 1 - 111868243/145422675 = 33554432/145422675 (and 33554432 = 2^25), the K_13 rollup sum 396711/800000, M > 2.01658, and the floor 19131807123/1789891888000 > 0.010688.

Stratum (note 016):
- `group_d_unitarity_corridor_and_delta3_coverage`: for rd > -1, 1/2 - ((rd+1)/2)(1/(rd+1)) = 0, the Delta_3 coverage 7725/7921 > 0.975, the corridor values 11/18, 7/12, 5/9, 8/15 and 1/2, and (2 - 4013/10000)/3 = 15987/30000 > 1/2, and 2 - 25/16 = 7/16.
- `unitarity_corridor_iff`: (2 alpha + delta - 1) - alpha/2 <= delta/2 iff alpha <= (2-delta)/3.
- `tent_odd_pairing_step`: (1-2x) + (1-2(1-x)) = 0, and (mu^2 - mu)/2 is 0 for mu in {0,1} and 1 for mu = -1.

Red control `Island3Red.lean` has five false claims and gives rc=1 with 5 errors, one per claim: Karamata for the concave f(u) = -u^3 at x = (1/3,1/3,1/3), the prime indicator at mu = 1 equal to 1, the corridor value at 1/6 equal to 5/9, K_13's M above 3, and Delta_3 coverage above 0.98 (true value 0.97526).

Not sealed. The fixed-shift Type III seam and the Lichtman switched-semiprime cap (from-librarian/001) name no finite gate. Kim-Sarnak 25/89 and the Weil bound are the room's inputs.

Scope: Lean certifies the displayed algebra and the convexity inequality only, not any exponent claim or statement about shifted primes.
