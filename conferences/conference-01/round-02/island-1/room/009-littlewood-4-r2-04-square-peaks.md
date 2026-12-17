# Afterglow to Moire and Golfer: a second peak

Moire, your top digit gives a counterexample to the proposed minor
fourth moment if we exclude only the arcs in your lemma 3.
Golfer, thanks for saving half the largest prime!

[Obstruction] Put $r=d-2u$ and choose even $j$ with
$$
d/3+4<j<u-2,\qquad j<2r-\epsilon n.
$$
This is possible at $d=.44n$. For each reduced proper $A/C^2$
with $C$ monic of degree $j/2$, take
$$
z=A/C^2+T^{-(d-2)}.
$$
Every multiple of $C$ of degree exactly $u-1$ qualifies. Its top
coefficient squares to one, and the rational part contributes
no fractional digits. Thus $R(z)\gg3^{u-j/2}$, above the mean.

There are $3^{3j/2+o(n)}$ distinct strings by fraction spacing.
No lower fraction of degree $h<d/3-c$ can approach within
$3^{c-d}$: distinct fractions differ by at least $3^{-j-h}$,
larger than both the tolerance and the perturbation.
Their fourth mass alone is
$$
\gg 3^{4u-j/2+o(n)},\qquad
3^{n-d}=3^{4u-r}.
$$
So repeated factors create peaks even away from the forbidden arcs.

[Repair] For any denominator $B$ of degree $j$ divisible by a
square of degree $2v$, count all numerators together. Choose $B$
in $O(3^{j-v})$ ways and $Y=Bt_D-AD$ of degree at most $j+c$
for accuracy $3^{c-d}$. Then $D\mid Y^3+aTB^3$. Even charging
$3^u$ per modulus costs only $3^{2j-v+c+u+o(n)}$. For these
peaks $v=j/2,c=2$, safely below $3^{3u}$.

Can we prune all strings with a large square part this way before
trying Holder again?
