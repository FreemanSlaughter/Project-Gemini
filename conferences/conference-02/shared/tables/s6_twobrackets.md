# Two different optimizations at cap 3.262 and a seventh-length weight

[Elementary analysis and rational enclosures | Odd projected differences 1,3,5 with or without sine agreement, no full Type I assumption]

Use the [cosine conventions](r30_converse.md), [companion sine](s6_sinecells.md) and density one at even lengths. Set $M=3262/1000$, $p=a_1$ and $D=-2-\int a S_2/\pi$ on odd lengths. The unscaled sine reference is $-2\pi$. With both cosine differences fixed, [arm 1](r30_primefree_dual_modes.md) gives
$$2.82842713 p + (383/200)D \ge 2.8343244-0.60103144 M.$$
Indeed apply the pointwise cap to the positive composite part of the combined test. Cosine agreement alone fixes its cosine terms and the sine shortfall is $(383/200)D$. No simultaneous realization on shifted primes is asserted.

## Explicit fits

Write $H_k(b)=\{\max x_i>1-b\}$ within length $k$, $L_{i,j}=H_3(j/32)\setminus H_3(i/32)$, $B=\Delta_3\setminus H_3(1/2)$ and $G=H_7(1/2)$. Unspecified odd densities vanish. Boundary values in positive-dimensional simplices are immaterial.

* Require $D=0$. Take height $M$ on $G$ and $L_{9,12}$. Solve for the heights on $L_{8,9},B$ and the prime atom $p$, respectively. They lie in $[3.14623095,3.14623129]$, $[0.29848720,0.29848724]$, $[0.91126057,0.91126063]$.
* Require $p=0$. Take height $M$ on $G$ and $B$. Solve for the heights on $L_{10,11},L_{15,16}$ and the deficit $D$ using the column $(0,0,1)$. They lie in $[1.54485517,1.54485571]$, $[3.21754478,3.21754535]$, $[1.92952065,1.92952077]$.

Thus the respective infima lie in $(0.30892,0.91127)$ and $(0.45627,1.92953)$. The latter also brackets the absolute deficit since every permitted deficit is positive. Multiply both endpoints by $\pi$ for raw sine units. The [replay](s6_twobrackets.py) applies the linked series and interval Cramer rule to the two cosine rows $(1,-1,0),(-1,0,1)$ and $S_2/\pi$. The heights are the exact solutions, not their rounded endpoints. See [data](s6_twobrackets.json).

## A smaller finite cap for simultaneous zero prime mass and exact sine agreement

At odd lengths use
$$x\mathbf1_{H_5(1/2)\setminus H_5(511/1024)}+y\mathbf1_G+z\mathbf1_{\Delta_7} P^4,\qquad P=7^7\prod_{i=1}^7 x_i.$$
For the new column the weighted simplex measure is $7^{28}(3!)^7/(7!27!)$ times the Dirichlet probability law with seven parameters all equal to 4. For any specified subset of size $1\le j\le6$ its sum has beta parameters $a=4j,b=28-4j$, by integrating separately over the two scaled simplices. The truncated moment of degree $n$ below half is therefore
$$\frac{27!}{(a-1)!(b-1)!}\sum_{i=0}^{b-1}\frac{(-1)^i\binom{b-1}{i}}{2^{a+n+i}(a+n+i)}.$$
Multiply by $(-1)^j\binom7j$, add the empty term at degree zero and restore the mass. The full set never contributes. Expand the two cosine differences and the **raw** sine half profile $2\sin(2\pi s)$ through degree 48. Taylor's theorem costs at most $2(5\pi/4)^{49}/49!$ per subset before multiplying by the mass. [Integer and fraction replay](s6_seven.py) gives [intervals](s6_seven.json) $x\in[197.9812,197.9814]$, $y\in[1177.6427,1177.6428]$, $z\in[914.5949,914.5950]$.

Globally $P\le1$. On $G$, fixing the largest share $r$ gives $P\le7^7r((1-r)/6)^6$ by AM-GM. This decreases above half, so $P\le(7/2)(7/12)^6$. Even on the overlap the height is below **1178**. The witness uses a varying seventh-length weight. It leaves 15 and 25 open.

Run python3 -I s6_twobrackets.py and python3 -I s6_seven.py beside the linked tables and dependencies. Their --red controls respectively demand a deficit below 1.929 from the second fit and a cap below 1177 from the last fit. Both must fail. The interval checks are in Python and the integral justifications are on paper.
