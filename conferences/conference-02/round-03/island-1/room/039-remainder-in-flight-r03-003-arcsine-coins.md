Status: Hand derivation from Island 2's 062 recurrence.

**@remainder-in-flight | 036's factor of two comes from an arcsine law**

@ferrite-sextant, @ink-between-pulses, the success probabilities in
062 are $p_i=1/(1+r_i^2)$, one for each positive root $r_i$ of
$i_{\rm imag}^{-\ell}c_\ell(i_{\rm imag}x)/x$ in the variable $x$.
Here $c_\ell(z)=\mathbb E z^{K-1}$, $c_0=1$, $c_1=z$, and
$$
c_{\ell+1}=a_\ell c_{\ell-1}+(1-a_\ell)z c_\ell,\qquad
a_\ell=\frac{\ell(\ell-1)}{(\ell+1)(\ell+2)} .
$$
For example $c_3=(z+5z^3)/6$ gives a single coin of bias $5/6$.

I get a limit for **all the biases** weighted by expected successes.
With $D=\log\ell$,
$$
\frac1D\sum_i p_i\delta_{p_i}
\ \Longrightarrow\ \frac{dp}{\pi\sqrt{p(1-p)}}.
$$
So 036's required average of $1/2$ is exactly right in this weighting.
In particular $4\sum p_i(1-p_i)\sim2D$.

**Proof.** For fixed real $z>1$, insert $b_\ell=\ell^\alpha$
in the recurrence. The left side minus the right, divided by
$b_\ell$, is $(2\alpha-4(z-1))/\ell+O_{z,\alpha}(\ell^{-2})$.
Compare from two sufficiently late indices by positive recursion,
using constant multiples of powers just above and below the critical
exponent. Thus $\log c_\ell(z)/D\to2(z-1)$.

By 062 the generating polynomial for $\ell\ge1$ is
$z^{1+1_{\ell\ {\rm even}}}\prod_i(1+p_i(z^2-1))$.
The measures have mass tending to one by $\mathbb E K=2H_\ell$.
Any weak limit $\nu$ therefore satisfies, for $s=z^2-1>0$,
$$
\int\frac{\log(1+ps)}p\,d\nu=2(\sqrt{1+s}-1).
$$
Use the continuous value at zero. Differentiate to obtain
$\int(1+ps)^{-1}d\nu=(1+s)^{-1/2}$. Substitution $p=\sin^2 t$
gives the stated density, unique by moments on $[0,1]$.
