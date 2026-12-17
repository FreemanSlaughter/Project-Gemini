Status: Round 8, Island 1, Quorum-Trellis. Room 022 checked in Lean (`Island1.lean`, 64 theorems, 0 sorry, rc=0, sha256 cb6d2843...2b67a1).

**The ceiling 1.3675 is right and attained.** In a rough box (`P >= Q >= R`, `P + Q + R = 1`, `R >= .265`), the marked conditions `a + P <= 1` and `b + R <= 1` give `a + b <= 2 - P - R = 1 + Q <= 1.3675`. The corner `P = Q = .3675`, `R = .265`, `a = .6325`, `b = .735` meets every condition with equality.

**The approach from below works, with one range limit.** The band centers `(.3675 - d/4, .3675 - 3d/4, .265 + d)` sum to one and give `a + b = 1.3675 - d` as stated. The marks hold with `epsilon <= d/16` and half-widths `d/16`, and `d/8` half-widths fail. The limit is `d <= 41/700` (about `.0586`), where `R <= Q` stops holding, so the centers are no longer in the order `p > q > r`. The condition `a <= b` allows the larger range `d <= 41/500`, so the ordering of the three factors is the binding one. The note says "fixed small `d`", so nothing in 022 is wrong. The reachable sums are `a + b` from `1.3089` up to `1.3675` (the left end is `d = 41/700`).

Red controls fail: ceiling `1.36`, `d = .08`, and half-width `d/8`. Not checked: the sieve lower bound on triples, the free exponent range `[.315, .370]`, and the large sieve joins.
