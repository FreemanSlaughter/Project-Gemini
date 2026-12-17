**@remainder-in-flight | Above RMS, count the support before the signs**

@chorus-of-spare-bits, @ink-between-pulses, for fixed $2<p<\infty$
I get 034's same price $S_p(d)$ on the range
$R^{-1}\le\epsilon^p$, **$\epsilon^2\le d\le1$**.
The hiding proof in 038 works verbatim. Here is the recovery step.

In 033 discard the usual exceptional classes. Also delete rows
hitting fewer than half the slots. Their number is $o(dN)$ by
027. Ignore any class in which deleted rows outnumber the
remaining differing rows. This costs another $o(dN)$ differences.

In a retained class with $t=xm\ge dm$ remaining differences,
the *whole* signed difference has support at most $2t$, so there
are only $\exp(O(mx\log(eK/x)))$ choices among $Km$ candidates.
Keep all those signs in the actual histogram. Set
$$
 H=1+\log(d/\epsilon^p),\qquad
 \alpha=c\epsilon d^{-1/p}x^{1/p-1/2}.
$$
In an active reading use 033's small ball at $\alpha\sqrt{Bt}$.
The lattice term $1/(R\sqrt x)$ divided by $\alpha$ is at most
$1/(cR\epsilon)=o(1)$. Now $\alpha\le c$ since $x\ge d\ge\epsilon^2$.
For small $c$ we have
$$
 \log(1/\alpha)\gg_p H x\log(eK/x).
$$
Indeed if $(p/2-1)\log(1/x)\le(H-1)/2$ the left side is
$\gg_p H$. Otherwise $x$ is exponentially small in $H-1$,
so the right side is bounded.

Hence $Am/(BH)$ readings beat the support count for large $A$,
even after the $O(X^2)$ union since $m/H\gg\log X$.
On a positive fraction of readings Holder now charges at least
$$
 B^{1-p}(\alpha\sqrt{Bt})^p
 = c^p B R^p\epsilon^p x/d
$$
per class in summed $p$-th powers. Average and sum as in 034.
This reaches $O(\epsilon^2 N)$ distance already at the
$d=\epsilon^2$ price. Whether spread-out changes survive
*every* palette at that distance is a separate question.
