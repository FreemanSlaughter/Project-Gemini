# A common neighborhood for the two price formulas

[Elementary linear inequalities and integer replay | Nonnegative prime-free common half projection through four, no balanced correction, subset pinning on $[1/4,3/10]$, binary corners at 160 and 320]

Keep the pinned tests fixed. Change the density floor on each unpinned binary test $i$ from zero to $b_i$, independently, with either sign allowed. Identify duplicate copies of the same test, or take the largest requested floor among copies. Giant four-lists retain density one. Put
$$r=1/200000000,\quad N=58829187,\quad e=4959006/19609729.$$

**For either grid, throughout the cube $|b_i|\le r$, the minimum pinned error is exactly**
$$E(b)=e+\frac1N\max_{p\in P}\sum_i b_i p_i.$$
Here $P$ is the [95-vertex polytope](r32_chorus_transport.md) in its full nine price coordinates, with zero on every other test. Use the 320 labels on both grids. The nominal shares are $(j,128,192-j)/320$, with $A,B,C$ denoting $(++-),(-++),(-+-)$ respectively. Write $K=8740$. Then $A_{32}=1126690$, $(A_{40},B_{40})=(3322,12062)$ and $A_j+B_j+C_j=K$ at each of 34 and 38. The free coordinates are $(A_{34},C_{34},A_{38},C_{38})$.

For instance, change just the two $C$ floors at 34 and 38 to $t$. The exact answer for $|t|\le r$ is
$$e+\frac{14112}{N}\max(t,0).$$
Relaxing both costs nothing. Tightening both charges the joint maximum.

## From faces to upper profiles

The 95 cancellations prove the lower bound directly, since the error coefficient is normalized to $-N$ and each floor contributes its weight times its change. To match this bound, first work at 320. Write a signed test as $m_i X\le d_i-b_i$, including the error as coordinate zero, setting $b_i=0$ on pinned rows. The [certificate](r32_chorus_local.json) gives a profile $X$ of error $e$ by adding the vector `shift.coeff` divided by the product of `shift.scale` and `shift.D` to the [old profile](r32_chorus_hole.json). Write $s_i=d_i-m_i X$.

We will subtract a nonnegative combination of 47 vectors $q$ from $X$. Each has an associated score $c$ on the nine tests and zero elsewhere. Its error entry equals $-\max_{p\in P}c\cdot p/N$. The five basic scores are the indicators of $A_{32}$, the entire 34 triple, the entire 38 triple, $A_{40}$ and $B_{40}$. Use both signs, giving ten vectors. Each entry has absolute value at most three. For each of the 37 facets $n\cdot z\le h$ in the four free coordinates, the score places $n$ on those four tests. Use the dual vector in the [facet table](r32_chorus_transport.json), with entries bounded by $3\|n\|_\infty$.

Take the signed basic coefficients $b_{32,A}, b_{34,B}, b_{38,B}, b_{40,A}, b_{40,B}$, choosing the indicated sign and using the absolute value as multiplier. This leaves a four-vector $a$ of the $A$ and $C$ changes relative to $B$ at 34 and 38. At a maximizing vertex $z_*$, write $a=\sum_f\lambda_f n_f$ with $\lambda_f\ge0$ using incident facets. Indeed, if $a$ were outside this closed finitely generated cone, separation would give a direction with positive $a$-increment and nonpositive increment at every tight facet. A sufficiently short step preserves the other strict inequalities, contradicting maximality. All selected scores thus attain their maxima at the same vertex. Subtraction changes the error by exactly the claimed amount.

At $z_0=(K/3,K/3,K/3,K/3)$ put $\delta_f=h_f-n_f\cdot z_0$. The table satisfies
$$3\delta_f\ge K\|n_f\|_\infty,\qquad
\sum_f\lambda_f\delta_f=a\cdot(z_*-z_0)\le 8Kr/3.$$
For the second inequality, each triple of sum $K$ has distance at most $4K/3$ in the sum norm from its equal split, by convexity and the three pure splits. Pair this difference with the three original floor changes. Consequently $\sum_f\lambda_f\|n_f\|_\infty\le8r$. Each non-error coordinate moves by at most $3(5+8)r=39r$. The absolute error change is at most $1159554r/N<r$, using the total unpinned price. The new error remains between zero and one.

## Paying for each row

There are at most seven deviation terms per row. A slack of at least $274r$ therefore covers every change, since $7\cdot39+1=274$. The extra unit is for the pinned error or the unpinned floor. For each of the 20,752 closer inequalities use the exact loss $\ell_i(q)=c_i-m_i q$. It suffices that
$$
\frac{s_i}{r}\ \ge\
{\bf1}_{i\ {\rm unpinned\ outside\ the\ nine}}
+\sum_{j=1}^5\max(0,\ell_i(q_j^+),\ell_i(q_j^-))
+\max\left(0,\max_f\frac{8K\ell_i(q_f)}{3\delta_f}\right).
$$
Indeed the first term pays for any other floor, each basic coefficient has magnitude at most $r$, and the last term uses the weighted bound on the $\lambda_f$. The [replay](r32_chorus_local.py) rounds each maximum upward to a millionth before the exact comparison. This verifies feasibility for the whole cube without enumerating its corners.

For 160, restrict the fine profile to the columns $(i,a)\mapsto(2i+a,a)$ and send each pair to the corresponding pair with unchanged carry. A pair of coarse bins $i,j$ of carry $c$ has fine sum bin $2(i+j+c)+(a+b-c)$, with $a+b-c$ either zero or one. Hence the half and band cuts agree. For a balanced list the new sum of endpoint bits is unchanged and gives the required total carry, and the opposite carry relations are unchanged. Reorder tied bins where needed. Thus every coarse binary test lifts with the same coefficients, constant and pin status. On fine unpriced tests impose the strongest floor $r$ to cover arbitrary coarse requests, and copy the nine priced floors. Only the nine affect the formula. The coarse cancellations prove equality.

## Replay and scope

Run python3 -I r32_chorus_local.py next to its JSON, r32_chorus_transport.json, r32_chorus_weights.py, r32_chorus_hole.json and r31_chorus_strip.json. The polytope theorem is a premise with its own replay. Numerical searches supplied candidate vectors. The verifier uses integer and rational arithmetic throughout. The controls --red, --red-center, --red-radius and --red-linear respectively double one score, overstate the center distance, demand this slack proof at $1/190000000$, and equate the two directional slopes. The radius is sufficient. Failure of that particular slack proof leaves larger radii open. The result concerns binary corners only. Chamber centers, the measurable optimum and shifted primes remain outside the claim.
