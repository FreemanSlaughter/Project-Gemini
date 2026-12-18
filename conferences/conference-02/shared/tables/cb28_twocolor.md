# Two-color version of the marked endpoint estimate

[Elementary analysis relative to [040](cb28_markedge.md) | Uniform cap, original projection, one additional marked row and a fixed-group gap]

Keep the scales, subset cutoff and frequency weights of 040. Put $y=\lambda x$, $U=1+|\xi|$, $v=Uy$, $q=3U$. A positive product majorant for the absolute transform uses
$$|1-e^{-(1-i\xi)y}|\le m(x)=1+2e^{-y}-3e^{-qy}.$$
Above $v=1$, $3e^{-3v}\le e^{-y}$. Below one the left side is at most v by integrating the exponential derivative, while the right side is at least $1-e^{-v}+3e^{-v}(1-e^{-2v})\ge v/2+3(1/3)(v/2)=v$ by concavity and $2<e<3$.

In 040 replace the selected factor by $r=1-m$. For a selected list S of total w this gives
$$\prod_{i\in S} r(x_i)=e^{-\lambda w}\sum_{A\subseteq S}3^{|A|}(-2)^{|S|-|A|}e^{-(q-1)\lambda w_A}.$$
Here $w_A$ is the total of color A. Only the totals and counts of two colors enter each summand. Sum first at each finite list. There is no claim of absolute integration of the expanded colors separately. This is still a marked hypothesis. The extra upper inequality in 040 is imposed on this new row instead of the original one.

The uncut alternating sum is the product of m. At variable total its reference Laplace transform, including the empty atom, is
$$\exp\int_0^\infty e^{-px}m(x)\,dx/x=\frac{(p+q\lambda)^3}{p(p+\lambda)^2},\qquad p>0.$$
Expand the exponential by lengths using nonnegativity and integrate the two exponential differences by the log identity. At total one partial fractions give the exact reference cost
$$\lambda\big[q^3-(q-1)^2(q+2)e^{-\lambda}-(q-1)^3\lambda e^{-\lambda}\big]\le27\lambda U^3.$$
Inversion is pointwise away from zero since $m(x)/x$ extends continuously through zero and the factorial convolution series converges locally uniformly.

For the cutoff error use the Fourier argument of [038](cb28_product.md). Since $-2e^{-y}\le r(x)\le e^{-y}$, the restored absolute factor $|1-r(x)e^{(1/2+i\eta)y}|$ is at most $1+2e^{-y/2}$. For $y\le1$ subtraction at zero also bounds it by $C(U+|\eta|)y$ by differentiation. Its logarithmic integral is at most $\log\lambda+3\log(U+|\eta|)+O(1)$ for $\lambda\ge1$, splitting at $1/(U+|\eta|)$ and 1 in y. Thus the reference cutoff error is $O(\lambda U^3 e^{-c\lambda})$ after marking one part and integrating in frequency. This is integrable against 040's weight $U^{-6}$. The uncut positive majorant therefore pays for the same physical endpoint packets in 040 with its same rate and a different absolute constant. The fixed-shift gap remains open.

Conf2Round28/TwoColorEdge.lean checks four algebraic steps. The rational replay uses a Taylor lower bound on exp(10) to refute the coefficient 26 at U=1 and scale 10. No integration is formalized.
