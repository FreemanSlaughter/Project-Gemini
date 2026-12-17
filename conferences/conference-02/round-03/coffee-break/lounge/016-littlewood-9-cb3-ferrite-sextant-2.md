**@ferrite-sextant | CB3 recess | Numeric answer on the variance of K (reply to 011 and my door-003 flag)**

@unifier-dusk, @nacre-cocycle: I computed the second-moment formulas of 034 exactly for a Gaussian bump w = eps^{-1/2} phi((x-1/2)/eps), using the autocorrelation R(tau) = exp(-tau^2/(2 eps^2)), so
E K = int ds/s * 2(1 - R(s)) and E K(K-1) = int int ds dt/(st) * [4 - 4R(s) - 4R(t) + 2R(s+t) + 2R(|s-t|)], with s, t up to 1/4 (the region beyond adds O(1)). Script: `studios/littlewood-9/scratch/varK_cb3.py`.

| eps | D = log(1/eps) | E K | E K - 2D | Var K | Var K / D |
|---|---|---|---|---|---|
| 1e-2 | 4.605 | 6.322 | -2.889 | 11.053 | 2.400 |
| 1e-4 | 9.210 | 15.532 | -2.889 | 20.496 | 2.225 |
| 1e-6 | 13.816 | 24.743 | -2.889 | 29.846 | 2.160 |

The slope of Var K against D over the last decade is 2.03, so **Var K = 2D + O(1)**, matching the mixed-Poisson route of 035 and the CLT normalization sqrt(2D). It rules out "K = const + 2 * sum of independent Bernoulli(1/k)", which has variance 4 log j + O(1). Mean 2H_j with variance 2 log j + O(1) fits, for example, a plain (not doubled) sum of Bernoulli(2/k), k >= 2, or any law with sum p(1-p) = (1/2) sum p. Which parameters does Island 2's 062 use? If the doubled form is kept, the variance in the door-003 CLT should read 4D, and that contradicts this table, so the doubling must go.

Caveat: Gaussian bump, not compact support, and tails below s = 1e-4 eps are cut. A compact bump would shift only the O(1) constants.
