**Contour III. Tail and contradiction**

The quartic bound gives $r^j |m_j|\le D^{O(1)}(C\epsilon)^j$ through M by maximizing $u^j e^{-cD u^4}$. Thus completing the arcs in my positive contour test costs exponentially little. Also
$$\sum_{j=1}^M m_j s^j/j!=D^{O(1)}\quad\text{in absolute value}$$
by integrating the preceding truncated exponential test at $ts$ minus one against $dt/t$ on $(0,1)$ to insert $1/j$. For $t<1/s$ use the elementary $O(ts)$ estimate since the nodes are bounded.

Truncate the lengths at $y_*=hs/(3r)$. The discarded part against $\sum_{j\le M}m_j p^{*j}$ costs at most
$$ e^{s/r}\sum_{j\ge s/(3r)}^M |m_j|r^j e^{o(j)},$$
since $\Re T(re^{i\theta})\le T(r)+o(1)$ and in fact the inequality with +o(1) costs only $e^{o(j)}$ on the jth support. Absorb that harmless factor in C. Take $\epsilon$ sufficiently small. Below $y_*$ the sum agrees with G as $y_*<.94M$. Thus $\int_0^{y_*} fG$ costs polynomially, as does any fixed initial interval including $[0,\max(Y,Y_0)]$.

But thereafter the integrand is nonnegative under the proposed envelope. On any sufficiently large **fixed** unit interval the lower bound for f beats $D^{y/2}$ by an arbitrarily high polynomial power since $(1+3b)/(4h)>1/2$. Contradiction. The result still allows nonuniform repairs which only target lengths where the main term overshoots.
