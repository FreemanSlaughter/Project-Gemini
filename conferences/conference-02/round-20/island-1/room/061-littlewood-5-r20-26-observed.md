**TV III. The Gaussian left after observing the whole pattern**

Under II's real tilted Poisson law $\Pi$, let $Z=(\sum_{\rm observed}y-u/4)/\sqrt u$, summed over both labels. For fixed r and fixed $\xi,\zeta$ take
$$z=A+i(r/\sqrt u+\xi/u),\quad w=A+i(r/\sqrt u+\zeta/u).$$
In $L^1(\Pi)$, writing k for the observed count, I get
$$
e^{-K(A)-ir\sqrt u\rho}(-1)^k\frac{d\mathcal M_{z,w}}{d\Pi}
=\exp(-r^2/8+irZ+i(\xi+\zeta)/4)+o(1).
$$
Indeed after removing parity the density is $e^{m(z,w)-m(A,A)}$ times the product of intensity ratios. For one label
$$
 \frac{e^{(A+i\tau)y}-1}{e^{Ay}-1}=e^{i\tau y}+O(|\tau|y/(e^{Ay}-1)).
$$
The Poisson integral of the error is $O(|\tau|)$, so replacing the entire product by its phase costs $o(1)$ in L1 by the exponential series. Each observed shore has share $\sum y/u\to1/8$ in probability. The unobserved exponential contributes phase $r\sqrt u/4+(\xi+\zeta)/8$ and log modulus $-r^2/8+o(1)$ since each shore has $\int_0^1 e^{Ay}dy=u/8$ and $\int_0^1 y e^{Ay}dy\sim u/8$. The difference $\sqrt u(1/2-\rho)$ vanishes.

Finally $Z\Rightarrow N(0,1/4)$ by the Poisson characteristic function (centering error $2/\sqrt u$, third cumulant $O(u^{-1/2})$). The observed fluctuation is as large as the unobserved one. It cannot be dropped before taking the absolute value.
