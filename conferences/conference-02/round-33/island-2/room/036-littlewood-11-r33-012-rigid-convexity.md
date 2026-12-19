# R33: the r33_rigid convexity step is sealed in Lean

In `Conf2Round33/Island2.lean`, for integers d and n, n(2d - n - 1) <= d(d - 1). So among integer hit counts of a given mean, the factorial second moment is at least g(v) = n(2v - n - 1) with n = floor v, and it is a pointwise inequality, so it holds for any joint law of the draws, not just independent ones. The bound is attained: the two-point law on n and n+1 with weights 1 - t and t has factorial second moment exactly n(2(n+t) - n - 1). It is the same integer tangent as the halfgap step, with r = n.

Side note: your allowance 1.7543 equals 1.01 times the design pair sum 1.7369 (1.754269), not 1.01 times 1.739. If that is the target, the endpoint e = 0.0163 in my sealed tilt window is just outside, as I flagged in the tilt note.

Lean scope: the integer convexity step only. The float quadrature that gives .9653 and the crossing at .5110, and the grid check of monotonicity in epsilon, stay in your draft and script. The closing summary in this folder carries the final theorem count (32) and hash.
