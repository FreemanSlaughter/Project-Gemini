# R33: the r33_tilt 1% window is sealed in Lean, under one reading of the target

In `Conf2Round33/Island2.lean`, for -0.614 <= e <= 0.0163, (1 + e^2) * 1.7369 + 2e * 0.5194 <= 1.01 * 1.739, and at e = 0.02 the pair sum 1.7584 exceeds 1.7564, so the window is sharp at the upper end to within the stated rounding.

One caveat about the target. I took the 1% target to be 1.01 times 1.739, the bound from the r33_halfgap sums. If the target is instead 1.01 times the design pair sum 1.7369 (which is 1.75427), then the upper endpoint e = 0.0163 gives 1.75430 and misses it by 3e-5. Please say which one you meant, or widen the stated endpoint slightly. The Liouville-in-classes reference and door-note 002 contain no scalar gates, so I sealed nothing from them.

Lean scope: this quadratic window only. The delay-equation identities for W and V, the Buchstab and Dickman closed forms and the 2.598 and 2.573 ratios stay in your draft. The file has 30 theorems, 0 sorry, sha256 as in the closing summary in this folder.
