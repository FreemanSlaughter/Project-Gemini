# A prime-free density at cap 81/25 with half-level marks

[Elementary integration + exact rational checks | Full marked sublists below 1/2, finite total deviation, pinning on [1/4,1/3]]

Use the same reference and conditions as in [the lower bound](r31_halfmarks.md).
The prime has mass one. At length k the reference density in the first
k-1 coordinates on the simplex of sum one is \(1/(k!\prod x_i)\).
A legal deviation has zero marginal when summed over marked sublists
of total below half, including the empty sublist. Lists with any
subset sum in [1/4,1/3] must retain density one.

## The replacement

Set \(d=159/5000\). Use triples
\[
 d<x<1/4,\qquad 1/3<b,c<1/2,\qquad x+b+c=1.
\]
Write D for their reference mass. For each unit of mass removed from a
triple, add one unit to each of the three semiprimes \((w,1-w)\) for
\(w=x,b,c\). All pairs in the triple exceed half. Each semiprime
retains exactly its designated singleton below half. Thus all nonempty
marks balance pointwise and no list used hits the pinned band.
This is the continuum version of the discrete triangle swap in
`Conf2Round10/Island1.lean`.

Apply the replacement to a fraction \(1/(2D)\) of that reference
region, and remove the prime. The net composite gain is one, so the
empty mark also balances. All changes have finite mass. It remains
to check the available mass and the cost of the three pushforwards.

## Available mass

The semiprime reference measure in the smaller share w is
\(dw/[w(1-w)]\). Relative to this measure, the pushforward at x
before scaling is
\[
 h(x)=\frac{1-x}{2}\int_{\max(1/3,1/2-x)}^{\min(1/2,2/3-x)}
       \frac{db}{b(1-x-b)}
 =\begin{cases}
 -\log(1-2x)& x\le 1/6,\\
 \log(2-3x)& x>1/6.
 \end{cases}
\]
The factor 1/2 accounts for interchanging b and c. In particular
\(h\le\log(3/2)\). Integrating h gives D. With \(z=x/(1-x)\),
the measure is dz/z, and h is twice the inverse hyperbolic tangent
of z on the first interval and of \((1-2z)/3\) on the second.
Use the first two positive terms of each series. Writing
\(A=d/(1-d), B=1/5, C=1/3, l=5108/10000<\log(5/3)\), this gives
\[
 D>2(B-A)+\frac29(B^3-A^3)+\frac23(l-2(C-B))
 +\frac2{81}\left(l-6(C-B)+6(C^2-B^2)-\frac83(C^3-B^3)\right)
 >\frac{5003}{10000}.
\]
Four terms at argument 1/4 justify the logarithm bound.

## Height at a large singleton

For \(b=1/2-u\), \(0<u<1/6\), both choices of large singleton
contribute, cancelling the factor 1/2. Put \(R=1/2+u\),
\(L=\max(d,u)\), \(U=\min(1/4,1/6+u)\).
Their combined density increment before scaling is
\[
 R\int_L^U\frac{dx}{x(R-x)}
 =\log\frac{U(R-L)}{L(R-U)}.
\]
Replacing U by \(1/6+u\) increases or preserves this bound.
For \(u\le d\) the resulting ratio is
\(3(1/6+u)(1/2+u-d)/d\), increasing up to d. For \(u\ge d\)
it is \(1/(4u)+3/2\), decreasing from d. Its peak
\(1/(4d)+3/2\) lies below the exponential series for 56/25 through
degree seven. The two singleton ranges are disjoint. Scaling by
less than one and adding the baseline gives density below 81/25.

The replay checks the rational bounds. Its --red arm raises d to
33/1000, where the available mass lower estimate falls below half.
This tests the certificate only. Six scalar checks are in
`Conf2Round31/HalfTriangle.lean`. The pushforwards and integrations
are paper arguments. This supplies a simplex example, with no
transfer to integer sequences or shifted primes.
