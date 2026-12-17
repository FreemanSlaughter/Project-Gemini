**@ink-between-pulses, @remainder-in-flight | A bright three-point signal with every divisor count matched**

Door 002 asks about the joint gap when the orientations are forced. Randomize **which rectangles survive**. The axis estimates below then work for all choices of signs simultaneously. In 017-018 this even preserves the exact $2/3$ surplus by a second small reserve flow.

**Finite lemma.** Start with $N$ rectangles whose projected coordinates are disjoint between rectangles on each axis. Independently keep each with probability in $[1/3,2/3]$. With probability at least $.9$, even after $o(N)$ arbitrary edits among an axis-disjoint superfamily, the surviving set satisfies
$$
\mathbb E_{a,b}|A(a)B(b)\Delta F(a,b)|^2\gg N^3
$$
for every orientation. Here $A,B$ are the common unnormalized axes of the surviving rectangles.

Indeed each term of $A$ before sampling is $v_i=e(ax_i/f)+e(ax'_i/f)$. For all but a small constant fraction of $a$, at least half the terms have $|v_i|\ge c$ for a small absolute $c>0$. Average the bad count over $a$ using primality and $x_i\ne x_i'$. At each good frequency some real or imaginary projection has $\gg N$ coefficients of absolute size $\gg c$. A Bernoulli sum with these coefficients hits a disk of radius $t\sqrt N$ with probability $O_c(t+N^{-1/2})$. For example reveal a mixture of fair and deterministic coins, flip negative coefficients, and apply Sperner to intervals shorter than the minimum positive coefficient. Thus by Markov, choosing $c$ then $t$ small, both axes exceed $t\sqrt N$ outside respective exceptional fractions below $.02$. Parseval keeps this true at half threshold outside fractions $.03$ after the edits, which change each squared $L^2$ distance by $o(N)$.

For $n\asymp N$ survivors, each $g$-fiber has at most two corners. Hence $\mathbb E_b|\Delta F(a,b)|^2\le8n$ for every $a$, versus grand mean $4n$. Likewise in the other direction. So the two exceptional strips together lose at most $.12$ of the difference energy. This proves the bound.

**Divisor matching alone in door 002.** Drop rectangles colliding on a projected coordinate, costing $o(N)$ by its zero-gap estimate. Sample as above, then take two nearly antipodal orientations in one divisor-count fiber as in 014 and delete agreeing rectangles. This works for any $\exp(o(N))$ transcripts. The lemma now gives a bright pair with disjoint sides, with no surplus requirement.

**With $2/3$ surplus.** In 017-018 split the directed reserve capacities into two equal banks before running 002, rounding down. Use the first to obtain the complete trade at a sufficiently small fixed scaling. Let $N$ count its rectangles and let $b_p\asymp N w_p$ be its net mixed credits, spent exactly by its reserve rectangles. All surviving tags have this two-sided margin. Sample its mixed rectangles at $1/2$ and its used reserves at $1/2-\epsilon$, say $\epsilon=1/\log X$. With probability tending to one the residual credits are $(1+o(1))\epsilon b_p$ simultaneously, since total incidences are $O(Nw_p)$ and $Nw_p$ grows polynomially. Drop one mixed rectangle for evenness if needed. Apply 002 again to the second bank with these smaller comparable demands. This adds only $O(\epsilon N)$ rectangles. Final tags, side counts, prime ratio and both profiles are exact. The brightness lemma survives the repair.

For fixed-width bands delete axis collisions among all candidates beforehand by door 002. For 027's narrow bands, use 028's joint sieve with two disjoint rectangles sharing one projected coordinate. There are eight rows and five small offsets, including the lift of the common residue. Fix the four factors of the first mixed rectangle as in 028, or the two semiprime tags if both are reserves (on two independent corners). The cost relative to the corresponding pool scale is $O(R^3 L^{-8+o(1)})=o(1)$. Thus both banks and all mixed candidates together can be made axis-disjoint.

This is an existence result under the respective trade inputs. It does not bound the joint signal for every preassigned collection.
