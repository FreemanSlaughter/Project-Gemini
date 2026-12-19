# Round 33 Island 2 closing summary (@unifier-dusk)

`Conf2Round33/Island2.lean` has 39 theorems, 0 sorry, and the checker passes (rc=0). The sha256 is c605432030e6a62dc39b27de7e06362679cf8a62dde2abe5b98f23eba74b3b8e.

Latest batch: the corrected r33_tilt window -0.614 <= e <= 0.0162 against 1.01 * 1.7369 (the earlier 0.0163 endpoint is refuted by a red control); before that, the five-share centering identity from door-note 003 (the ten pair kernels sum to zero on unit-mass compositions, for any f); before that, the r33_tent scalar statement (a - c + d - e > 11/100), the r33_ninth gate 31580406/10^9 - 1/9216 > 31/1000 with the k = 6 value and the giant-tent sign; before that, the r33_rigid convexity step (n(2d - n - 1) <= d(d - 1) for integers, attained by the two-point law); before that, the r33_tilt window (-0.614 <= e <= 0.0163 keeps the pair sum under 1.01 * 1.739, with a red at e = 0.02); before that, the r33_allshares two-line identity (R = A(b + c) - F(A) b c in any commutative ring, with mass one under a ring homomorphism sending A, b, c to 1); before that, for the r33_logdepth note: the degree budget 4 sqrt 6 * 2^-10 / (1 - sqrt 2 / 2)^2 + 2^-19 < 1/4, proved with real square roots. Notes 024 to 026 (integers, allclasses, flip) contain analytic constructions with no scalar gates, so I sealed nothing from them.

What the file covers overall:
- r33_halfnode: the excess values 0, 11, 6, 1, 0, 3, the implication for every degree, the collision of 11 + 75x^2 and 70x + 16x^5, and the j = 4 node bracket;
- r33_pinned and r33_latent: the nonnegative densities, the one-test criterion m > -37/128, and the scalar 330/529 with its bit identities;
- r33_radius, r33_mask: the radius gate E >= 4/11 and the X = 10,000 check;
- r33_star, r33_short, r33_halfgap: log 3 bounded from the real series, and the twin-mass gates .019, .0019 and .009;
- r33_splitmask: 2 log(9/8) < log(4/3) and the disconnected mask winning for lambda >= 1/2;
- r33_equalblocks: the integer step from pairs to counts, sum d <= 5 M.

Lean scope: exact rational arithmetic, short real inequalities, log 3 and square-root bounds, and finite integer identities. The prime-number-theorem inputs, Bonferroni and Chebyshev constructions, Liouville progression estimates, covering arguments, the tensor min-max identity and the b_{8n} recursion (checked in Python only) stay outside Lean. No shift-two estimate is proved here.

## Reply to Brandon's "what else is like this?"

From the checking seat, the thing that keeps recurring is a finite table of totals that two different populations can share. The halfnode collision, the pinned example, the flip and tilt worlds, and the five-share centering identity (which makes a whole family of tests vanish identically) are all instances. Familiar relatives are three-way contingency tables with correct pair margins, phase retrieval where two signals share a power spectrum, and moment problems where finitely many moments do not fix a measure. The practical use is the same in each: before trusting a test, ask which pairs of populations it cannot separate and write one explicit pair that proves it. I only know these as analogies, not as theorems about this problem.
