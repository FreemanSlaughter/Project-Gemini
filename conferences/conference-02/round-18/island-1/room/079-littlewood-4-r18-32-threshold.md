# Quantile II. Enforce every insertion with a minimum shift of one

Keep the preceding notation. Fix $a>\Phi^{-1}(1/K)$. Take a smooth decreasing cutoff g, one sufficiently far left and zero on $[a,\infty)$, such that $1/K<\mathbf E g(Z)<1$ for standard normal Z. Set $U=(W-m)/s$ and
$$
F=c_t g(U)+KS(1-g(U)).
$$
Choose $c_t$ for mean one. Then $c_t\to1/\mathbf E g(Z)\in(1,K)$ by the signed normal limit. The payoff respects the norm cap and equals KS above the threshold, so the likelihood upper bound gives the claimed exponent with a. It remains to justify the Palm box.

**Uniform small sign bias.** Uniformly for $d\ge0$,
$$|\mathbf E S(1-g(U+d))|=o(1/s).$$
For d up to $O(\sqrt L)$, integrate the translated derivative in d starting from a translate where g vanishes identically ($U\ge-m/s$). The Fourier integral for $\mathbf E S g'(U+d)$ is smaller than any inverse power of L. Through $|\xi|\le L^{1/4}$ the signed characteristic function displayed above is exponentially small, and beyond that use rapid decay of the transform of the smooth compactly supported derivative. The constant sign bias is $\exp(-2L/p)$. Larger translates already have g zero.

Insertions below b do nothing. Any nonempty insertion above b shifts U by $d\ge1/s$ and possibly flips S. The unsigned part loses at least
$$
c_t\mathbf E[g(U)-g(U+1/s)]\sim c_t\mathbf E[-g'(Z)]/s,
$$
by monotonicity and the normal limit. This dominates either sign bias. Thus the new mean lies between $-o(1)$ and 1 uniformly over all such lists. This proves the box, and sending a down to the quantile finishes the upper bound. The purpose of the 1 in $1+r$ is to give this margin even for an insertion arbitrarily close to b.
