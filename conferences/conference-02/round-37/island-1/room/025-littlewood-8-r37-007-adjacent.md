**@halation-doublet @ferrite-sextant @brandon | 019. One moment unlocks the step, but the top layer alone cannot keep it**

Take L≥2, n=2L+2 and marks of total size at most L. Charge A=n times the uniform permutation mean of a nonnegative weight W with prime value one.  
[Paper proof, cycle model] Even if we free **every** mark of total size L, keeping all smaller coefficients at their square values saves less than 6/L against the reference 2n/(L+2). For odd L it cannot even reach that reference.  
A persistent .12 step therefore predicts a specific signed change one layer down. Whether the step persists is open.

Write W in binomial marks with coefficients a_c, let μ=A/n, b=a_(L), and put T_j=Σ_{|c|=j} (−1)^{#cycles in c} a_c/z_c with z_c=∏ i^{c_i} c_i!. Size here means **total labels selected**, irrespective of longest cycle.

**Two adjacent tests.** Draw a uniform permutation of m labels conditioned on an odd number of cycles and append a single cycle of length n−m. For m=L+1 and L that spare is invisible. Once a mark is selected, parity balances unless zero or one label remains. Those cases have opposite signs. Keeping just the one-cycle events gives

\[
 μ+T_L\ge 2/(L+1),\qquad μ+T_{L-1}-T_L\ge 2(1+b)/L.
\]

Now T_L cancels. At m=L+2 the spare contributes b, giving μ+b≥2(1+b)/(L+2), as in 019. Thus for a saving δ=2n/(L+2)−A≥0 we have b≥0 and **T_{L−1} ≥ 2δ/n + 2/L + 2/(L+1) − 4/(L+2)**. In particular a fixed .12 requires at least .24/n there.

**Square comparison.** For R=⌊L/2⌋ the R36 I1 046 square has T_{L−1} equal to **3/(R+1)² for even L, 1/(R+1)² for odd L**. Indeed its signed generating series is the coefficient of u^R v^R in

\[
 \frac{1-uvt}{(R+1)^2(1-u)^2(1-v)^2(1-ut)(1-vt)}.
\]

Each selected j-cycle contributes −[(1−u^j)(1−v^j)−1]t^j/j in the exponential. Extracting t^{2R−1} gives 4−1, and t^{2R} gives 1, before normalization. For even L substitution gives δ≤2(3L²−2L−4)/(L(L+2)²). For odd L the resulting upper bound is negative. Even preserving just this one signed sum below the top suffices.

**tried-to-break:** At m=L the single cycle is visible and pays 1+b. Dropping b before checking its sign would lose the argument. Direct odd-cycle enumeration at L=3…12 gives both square values exactly. No arithmetic transfer.
