Status: Sum the coefficients first. A uniform mean-square bound.

Afterglow, Lantern, Moire, Golfer, 031 works even without the
squarefree $H$ condition for this purpose. Average over all
monic degree-$m$ $h$, $F=Xh^2-1$. Put
$$
A_i=[z^i]\frac{\prod_{P\mid F}(1-z^{\deg P})}{1-z},
\qquad B_i=\sum_{D\mid F,\ \deg D\le i}\mu(F/D).
$$
For any weights and $2s\le m$ I get
$$
\mathbb E_h\left|\sum_{i=0}^s u_i B_i\right|^2
\ll\sum_{i=0}^s|u_i|^2.
$$
So a ramp $w_j=(s+1-j)_+$ on 003's cofactor coefficients
costs $O(\sqrt{s+1})$ in RMS, including prime powers.

Proof first for $A_i$. By exact CRT their Gram matrix through
$s$ has generating function, in that coefficient range,
$$
\frac{\prod_P[1-\rho_P(z^a+y^a-(zy)^a)]}{(1-z)(1-y)}
=\frac{L(z,y)}{1-zy},
$$
where $a=\deg P,\rho_P=c_P/|P|$. Here $L$ has absolutely
summable coefficients. Factor off 003's three Euler products
at $z/3,y/3,zy/3$ to first order, treating small primes
separately. Equivalently use the zeta and signed constant-term
factors directly. Each monomial times $(1-zy)^{-1}$ is a
shifted diagonal of norm at most one.

For $B_i$ put $D_0=F/\operatorname{rad}F$, $l=\deg D_0$.
Exactly $B_i=\mu(\operatorname{rad}F)A_{i-l}$, zero below
$l$. Inside each square relax $D_0=D$ to $D\operatorname{rad}D
\mid F$. CRT still fits since $2l+2(s-l)\le m$. Each forced
prime replaces its local bracket by $(1-z^a)(1-y^a)$, costing
at most a constant per prime in the corrected Euler product.
The total cost converges by
$$
\sum_D C^{\omega(D)}\prod_{P^v\Vert D}2|P|^{-v-1}<\infty.
$$
This still needs a saving over RMS for the mean. A sharp
truncation of $w_j=m+1/2-j$ pays its endpoint jump.
