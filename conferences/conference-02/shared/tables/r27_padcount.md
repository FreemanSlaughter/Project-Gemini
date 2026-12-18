# The cost of padding without companion rows

[Elementary | Local parity projection with bounded giant data and finite degree in the tiny marks]

Use the model of r27_companion.md. On an open simplex patch of labelled lists L of
fixed length r and total one, exclude every subset sum of exactly one half.
For a low list U (sum below half) let c(U) be the inclusion-exclusion inverse
of bounded measurable giant data F, with F(empty)=1. Set c=0 on all high lists.
Write H(X) for the sum of c over all sublists counted by occurrences, and
take density $1+(-1)^{|X|}H(X)$ on lists of total one.

For tiny lengths j tending to zero, shorten coordinate one of L by tj and append
t copies of j. Require nonnegative density for the tested counts t on these
refinements, and that c vanishes on sublists with more than d of the tiny
marks, on original and shifted tuples. The count t is fixed before j tends to
zero. No sign bounds on separate giant completions or pairs are used.

Test with a smooth compactly supported probability density on the patch. Average
$(-1)^r H(L,j,\ldots,j)$ with t appended copies and **without shortening**,
calling the result Q(t). This is a polynomial of degree at most d because the
multiplicity of a term with k tiny positions is $\binom{t}{k}$. For each fixed
tested t the averaged difference from using shortened lists is o(1).
Indeed, group by the exact marked macro set I. High sets stay high on the compact
support for small j. Each low I is proper. If it contains coordinate one,
translate that coordinate down by tj and a coordinate outside I up by tj,
preserving simplex measure. The translated test differs in L1 by o(1), while
the finitely many terms are uniformly bounded by inversion. Other I need no
translation. This uses measurability on the slices in question.

Thus $(-1)^{t+1}Q(t)\le 1+o(1)$ and the original average is $1+Q(0)$.
Any finite upper bound from the exact scalar rows transfers by scaling away
the common error and taking the limit. Arbitrary tests yield the bound almost
everywhere. Scalar lower witnesses alone give no extension to a joint law.

## The cubic threshold

Write B(d,N) for the supremum of $1+Q(0)$ over degree at most d with
$(-1)^{t+1}Q(t)\le1$ at every integer from 1 to N. Interpolate at zero on
four nodes. The signs of the weights match the one-sided bounds.

| N | nodes | interpolation weights | B(3,N) | extremizer Q in ascending powers |
|---|---|---|---|---|
| 21 | 1,6,15,20 | (540,-190,76,-27)/399 | 176/57 | (1785,-1052,126,-4)/855 |
| 22 | 1,6,17,22 | (374,-119,42,-17)/280 | 104/35 | (2277,-1256,138,-4)/1155 |

The upper bounds use only the displayed nodes. Each witness satisfies every
row through N and attains the bound. Monotonicity gives first N below three
exactly 22. Replay r27_padcount.py with r27_padcount.json. The --red control
asks for strict success at 21. Conf2Round27/PadCount.lean checks the two
real bounds with translation tolerance and both integer witnesses.

## Quadratic scale for every positive degree

Let N(d) be the first N with B(d,N) below three. Then
$$1+2d^2<N(d)\le 1+7d^2.$$
For the lower bound use $Q(t)=T_d(1+2(1-t)/(N-1))$ at $N=1+2d^2$.
Here $T_0=1,T_1=x,T_{k+1}=2xT_k-T_{k-1}$, so $T_k(\cos u)=\cos(ku)$.
At $1+x$, $x\ge0$, consecutive differences increase by $2xT_k(1+x)$,
giving $T_d(1+x)\ge1+d^2x$ by induction.

For the upper bound interpolate on $t_j=1+mj^2$ for $0\le j\le d$, m odd
and at least seven. The weights $w_j=\prod_{k\ne j}t_k/(t_k-t_j)$ have
sign $(-1)^j$, as required. Cancelling the factors $k-j,k+j$ gives
$$w_0=\prod_{k=1}^d(1+1/(mk^2)),\qquad
|w_j|/w_0=\frac{2}{1+mj^2}\frac{(d!)^2}{(d-j)!(d+j)!}\quad (j>0).$$
The sum of reciprocal squares is below 5/3 by the first ten terms plus
1/10. Put $x=5/(3m)$. Then $w_0\le e^x\le1/(1-x)$ and the sum of the
positive-index ratios is at most 2x. Hence
$B(d,1+md^2)\le1+(1+2x)/(1-x)=2+15/(3m-5)$, at most 47/16.
In particular unlimited tests of bounded degree give density at most two.

## Leading constant far beyond the threshold

Uniformly as $N/d^2\to\infty$,
$$B(d,N)=2+(2+o(1))d^2/N.$$
The same Chebyshev witness gives the lower bound since
$T_d(1+2/(N-1))=\cosh(2d\,\operatorname{arsinh}(1/\sqrt{N-1}))$ by the
recurrence. For the upper bound take M equal to N or N-1 with parity d+1.
Round each $u_j=1+(M-1)\sin^2(j\pi/(2d))$ to the nearest integer of parity
j+1, calling it $t_j$. Endpoints are exact. Put $\epsilon=d^2/(M-1)$.
The sine difference product and the chord lower bound for sine on
$[0,\pi/2]$ give
$|u_k-u_j|\ge |k-j|^2/\epsilon$, since both $k+j$ and $2d-k-j$
are at least $|k-j|$. For small epsilon the rounded nodes are ordered.

For each index j compare the magnitude of its interpolation weight at zero
to the unrounded weight. The numerator ratio is at most
$\exp(\sum_{k\ge1}1/u_k)\le\exp(5\epsilon/3)$, as $u_0=t_0=1$.
The inverse denominator ratio is bounded by
$\prod_{k\ne j}(1-2/|u_k-u_j|)^{-1}=\exp(O(\epsilon))$
uniformly by summing inverse gaps. In either system the weights sum to one,
so the absolute sum minus one is twice the sum of magnitudes at odd indices.
For the unrounded system that excess equals $T_d(1+2/(M-1))-1$ exactly,
by interpolation of the alternating extrema. The rounded excess is at most
this times $\exp(O(\epsilon))$, proving the claim. These general-degree
arguments and the translation step are outside the finite Lean check.
