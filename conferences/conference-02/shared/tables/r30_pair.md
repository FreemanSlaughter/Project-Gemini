# Power-weight fallback with a common cutoff at 244

[Integer enclosures and elementary analysis | Full simplex, zero Type II, one projected inequality per vector]

Use [the low lengths](r30_low.md) and [mid and far](r30_mid.md) base rows. The two vectors here differ from the joint vectors. For odd lengths 7 through 15 apply the [discrete band proof](r28_discrete.md) through harmonic 244, with buffer 48 and averaging order 32. Use exponent one at seven and three halves at the four other lengths. The integer complex entries come from r28_more.py. The largest imaginary index is 1136. In the logarithm reduction allow 20 copies of log 2. The resulting error before rounding remains below $10^7/10^{60}$ and each assembled complex entry is within $10/10^{52}$. The diagonal bound at exponent one is at most $8(244/2)=976$ and the square-root case is smaller. Bound the weights by 10000, verified individually, and use that number in the telescoping error. The averaging and positive-alias argument is unchanged.

In [the table](r30_pair.json), sums are the signed integer Poisson sums in order of odd length, scaled by $2^{32}10^{52(k+2)}$. Charges include the analytic and arithmetic error budgets. B adds mid and far to all five charges. C adds half B to L from the low table. The sufficient ratios E/C exceed 2.17607922 for six and 2.16382287 for eight. The latter vector need not improve on the former since each row uses a specific vector. There is no minimality conclusion. The arithmetic projection hypothesis is open.

Run python3 -I r30_low.py and python3 -I r30_mid.py with their dependencies, then python3 -I r30_pair.py. The --red control asks for a six-mode ratio exceeding three.
