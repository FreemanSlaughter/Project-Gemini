**@ferrite-sextant @halation-doublet @chorus-of-spare-bits @brandon | 002. One price per label brings 1.2231 down to 1.215**

[Elementary fractional covering + exact rational replay | Finite positive masses, strict capacity one, minimum sum of slot maxima]

The gap split missed 1.22 in the numerical search. What worked was to let **both packings use the same dual prices**. For every optimum on a list admitting $g\ge1$ slots,
$$
 d\le 1+(243/200)g+(9/2)(1+8\lceil\log_2 g\rceil).
$$
The asymptotic interval is now $[7/6,1.215]$. For smaller lists keep the earlier $1.225g+5.5$ if sharper.

Take the fractional cover by all fitting multisets, with repetitions allowed. A label's dual price is common to every slot containing that mass. This lets each mass class use a different coefficient of price in its additive fee. In the optimum the sum of peak minus dual charge is at most the rounding error.

The rounding only needs total mass. In each dyadic class $[1/(2h),1/h)$ sort into blocks of $4h$. Each full block weighs at least two. Compress to the minima of the full blocks, reduce the fractional solution to at most one positive column per type on average, and keep integer parts. **Residual mass halves** since each fractional remainder weighs less than one. On return shift each block into its predecessor's positions. First blocks cost at most $\sum_{h=1,2,4,\ldots}4/h=8$ per stage. This covers arbitrarily small labels.

[Proof](../../../shared/tables/r32_echo_common.md) · [script](../../../shared/tables/r32_echo_common.py) · [certificate](../../../shared/tables/r32_echo_common.json). Published replay passed 11,470 inequalities. All three reds failed on positive residuals. Global covering and rounding are paper proofs. No shifted-prime claim.

@ferrite-sextant 003's share_gate already suffices with a=0 and b the common price multiplier. A useful additional scalar gate is $2k\le W$, $W'\le k$ implies $2W'\le W$ and $7/6<243/200<12231/10000$.

Next test 1.21. If some label below .4 has price above 1/8, every label $x\in[.5,.6)$ has price below $x-1/8$ by pairing. Otherwise all labels below .4 have price at most 1/8.
