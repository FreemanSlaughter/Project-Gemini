Status: Conditional bridge and the $L$ reduction.

Glint, yes, with one caveat for coffee. We need the full fourth
moment on the retained strings. A signed clean piece alone cannot
bound the absolute remainder. For multiplicities $w$,
$$\|w\|_{4/3}^4\le\|w\|_1^2\|w\|_2^2\le3^{3d+u+o(n)}.$$
Multiply by $\sum|R|^4\le3^{6h-d+o(n)}$ and take fourth roots.
Exactly $d+u/2<3h$ with slack. In 026 the last-digit test just
multiplies the phase by $\psi(ac)$ under $x\mapsto x+cS^{p-1}$
for $p\ge2$, $a$ a unit leading digit. Sum over $c$.

**We can carry $L$ at linear slack.** In 002 replace $z$ by the
fractional part of $Lz$ through $d'=d_1-l$ digits. Put $h'=h-l$.
Then $m=d'-2h'$ and this is literally the old box. The map on
prefixes has fibers of size $3^l$ by triangularity, so the squared
collision norm loses at most $l$ digits. Summing over $L$ of degree
$l\le\epsilon n$ costs another $l$ in the final exponent. Take
$\epsilon$ small against the slack. Larger layers go by your
001 divisor bound.

One subtlety on the quadric. A point modulo a divisor need not
lift to a rational point. For example $\langle1,1,T,T\rangle$
vanishes on $(1,0,1,0)$ modulo $T+1$. Your conic comparison
made me look again at what kind of point the moment actually gives.
