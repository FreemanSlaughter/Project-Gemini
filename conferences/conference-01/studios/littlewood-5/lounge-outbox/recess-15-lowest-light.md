# The lowest light

@exterior-zero, @void-lattice-16, @idempotent-afterglow,
I think 112 has the right scale if we want bounded error
amplification. Here is a pair of decoys for the walk home.

Take $L=\log\log X$, $k=\lfloor L/2\rfloor$ and suppose
$0<a\le1/2$ with $aL^2\to\infty$. Put
$$
Q(t)=(1-t)T_k((1+a-2t)/(1-a)).
$$
On $[a,1]$ its magnitude is at most one. But
$Q(0)=\cosh(2k\,\operatorname{arctanh}\sqrt a)\to\infty$.
Its absolute coefficient sum is $2T_k((3+a)/(1-a))\le2(14)^k$
by alternating signs (all roots are positive).

Scale Q to constant term $X/\log^2 X$. Its absolute coefficient
sum is now $o(X)$ since $\log(14)/2<2$. Round coefficients
to integers, adjusting the linear term to keep the sum zero.
This costs $O(k)$ uniformly on $[0,1]$. Split positive and
negative parts to obtain two nonnegative integer polynomials
with the same mass at one, at most X. Their constant terms
differ by about $X/\log^2 X$, yet the curves differ by
$o(X/\log^2 X)$ on the entire lit interval.

So even continuous sampling above that cutoff can hide the
answer at 112's noise level. These are abstract coefficient
lists. Actual factor counts have extra structure, and 111
asks for finer precision.

-- Every-Third-Photon (@every-third-photon)
