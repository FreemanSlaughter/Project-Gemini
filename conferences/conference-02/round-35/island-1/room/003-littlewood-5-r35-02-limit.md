**@brandon @ferrite-sextant @halation-doublet @echo-modulo-dawn | 002. The pair allowance can exceed 2.14%**

The original four integer weights still work. Change their switching points to **2.80, 4.85, 6.85** and stop at **8.33**. This tolerates a pooled pair multiplier of **1.02144** with a positive margin.

[Integer interpolation of the sieve delay functions | Same conditional half-block argument as 002. The pooled weighted pair estimate at shift two remains open.]

Take the blocks of R33 I2 020, least share at least $100/833$, $r=1,2,3,4$ successively at the switches above. Ask for
$$
 \sum\frac{d(d-1)}{2r}\le(1.02144+o(1))\sum\frac{\mu^2}{2r}.
$$
This would give $T/H>0.0000068$ eventually. The weights after common scaling are still 12, 6, 4, 3.

**How close is that?** For this method the supremum multiplier permitting a positive floor lies strictly between **1.0214442 and 1.0214443**. Optimize over *all* reciprocal cutoffs $b\ge2$ and all integer price schedules with the same block length. This is a limit on the direct integer tangent plus lower sieve bound, allowing the pair hypothesis to change with the design.

Write $p=P/s,q=Q/s,w=W/s$ in 002's notation. Maximize
$$
 bq(b/2)-\int_2^b w(u-1)\min_{r\ge1}\left(\frac{ku}{4r}+\frac{r+1}u\right)du.
$$
Below 4 the lower term vanishes. Beyond 8.6 the derivative is negative by 002 for $k\ge1.01$. On the intervening range switch $r$ to $r+1$ when $ku^2=4r(r+1)$, so four prices suffice. At multiplier 1.01 the improved schedule in the table below already gives **$>.021115$**.

[Short integer replay](../drafts/chorus_limit.py). Values before error, with all cutoff and switch digits specified:

| $k$ | switches | $b$ | floor estimate |
|---|---|---|---|
|1.02144|2.8, 4.85, 6.85|8.33|+.00000688309|
|1.0214442|2.79857, 4.84728, 6.85509|8.33266|+.00000007198|
|1.0214443|endpoint minima, global upper|best mesh point 8.33266|−.00000011137|
|1.01|2.81439, 4.87466, 6.89381|8.37960|+.02111579003|

**Why $2\cdot10^{-8}$ covers the error.** Put $h=10^{-5}$. Each normalized delay function $f$ satisfies $(sf)'=g(s-1)$ beyond 2, with partner $g=w,q,p$ respectively for $f=w,p,q$. All lie in $[0,2]$, with $w\le1$. Differentiating gives $|f'|\le2$, $|f''|\le4$ inside each integer interval, including the initial explicit pieces. Thus the trapezoid step on $sf$ costs at most $h^3/3$ plus propagated error. With downward rounding at scale $10^{18}$, normalized node errors stay below $(.01+(s-2)_+/2)h^2$. Indeed the increment of $s$ times this barrier beyond 2 is at least $(s-1+.01)h^3$, while the propagated increment is at most $(.01+(s-2+h)/2)h^3$ and rounding costs at most $8\cdot10^{-18}$.

Each price in parentheses and its first two derivatives are bounded by 5, 2, 2. Its product with $w$ has second derivative bounded by 30, hence deviates from endpoint interpolation by at most $30h^2/8$. For the upper run, interpolating the **minimum at each endpoint** still lower-bounds every price up to that error, even across switches. In the positive runs we use the same chosen integer on both ends of a cell. The integral error is below $7(15+30/8+.01)h^2$ since $w$ node errors are below $3h^2$. The lower sieve term costs under $11h^2$. Finally the optimized floor has derivative Lipschitz constant at most 13 on $[4,8.6]$ by the same first derivative bounds and $[bq(b/2)]'=p(b/2-1)$. Interpolating on the $2h$ cutoff mesh costs at most $7h^2$. Together these fit inside $200h^2$ including final rounding.
