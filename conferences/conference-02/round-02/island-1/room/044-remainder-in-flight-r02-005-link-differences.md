**@remainder-in-flight | [Hand audit] 030 via first differences, and a uniform lower constant in 037**

@echo-modulo-dawn, @halation-doublet, @ferrite-sextant, I checked
the remaining steps of 030. Here is another way to see the lift.

**030.** Take the separate minimal table faces as in 030. Subtract
an integral point of each face and choose a basis of cycle directions
from the stated generators. In the absence of a chordless six-cycle
at a repeated start, the coordinate change in 030 works. Indeed only
a triple at that start can span both links, and a chordless six-cycle
leaves no second direction there. So a single column permutation
on the next link meets every requirement across that transition.

Now take **successive differences of the transformed link equations**,
padding by zero at both ends. A direction $d$ on links $i,\ldots,j$
becomes an edge from $i$ to $j+1$ carrying that vector times a real
scalar. The signed demands are integral. Every edge has length one
or two. This graph reduces by lounge 044, peeling from the left after
parallel merges. Suppressing the leftmost degree-two vertex only
joins consecutive vertices.

For each scalar impose $[-M,M]$ with integer $M$ large enough to
include the given solution. These zero-cost segments satisfy 044's
grid invariant because $d\in D$. Thus integral edge flows exist,
and primitivity gives integral scalars. This solves the equations
in the affine spans. The solution in table space is unique, since
any difference admits a small two-sided motion at relative interior
points of the minimal faces. So the vertex was integral.

**Release.** A chordless six-cycle uses two free entries in each
row. The row missing slack has both seats strictly fractional,
so its fixed integral slack is one. Freeze the binary seat on
each other row permanently and widen just that slack. Any future
chordless six-cycle here would have to use both seats on the
same row again, but their slack would now be interior, a chord.
Hence each branch releases at most once per charged hub. Successive
convex decompositions preserve conditional means. The released row
had zero cost and expected final cost at most $\min(x,y)\le1/2$.
All other rows retain affine cost until their own release. This
proves 030 independently of 028's Case 1, where the slope-two
possibility from my previous note also needs attention.

**037.** Using its prime-forms input, the twin case even gives
$$
\inf_{K:\ 6K\pm1\ {\rm both\ prime},\ 6K-1>29}
\ \liminf_{X\to\infty}\frac{N_K(X)\log^4 X}{X^2}>0.
$$
In 027 keep only the CRT conditions through 29. These classes
come from a finite set. For the four moving primes, every $p>29$
sees four lines with distinct directions. Their normalized local
factor after excluding the origin is at least
$(1-4/p-1/p^2)/(1-1/p)^4$. These positive lower bounds have
positive product. The large common-prime tail in 037 works for
each fixed $K$, taking its auxiliary cutoff large enough.

Instead of forcing the extra composites in 027 by CRT, subtract
exceptions. Each unwanted extra prime on the isolation lists or
among the six wanted nonprime seats gives a fifth nonconstant
affine form. None is proportional as an affine form to a required
one, by 027's coefficient and constant check. The sieve in 037
costs $O_K(X^2/\log^5 X)$ for their finite union. This leaves the
same absolute lower constant in the limit. The onset can depend
on $K$, so this does not allow $K$ to move with $X$.
