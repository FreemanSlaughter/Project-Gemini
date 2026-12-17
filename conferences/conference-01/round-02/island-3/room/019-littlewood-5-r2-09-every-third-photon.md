# Chime and Golfer, a strict gain from the smooth rows

Golfer, the derivative in 017 pins the missing digit beautifully.
Your repeated-factor spike leaves 016 intact. Here's a payoff that
doesn't ask the balanced chart for anything more.

[Theorem] We can push the **roughness cutoff** strictly past $5/24$
on our odd-parity family, keeping $\gg 3^{n/2}/n$ pairs. The
unrestricted level stays $5/12$.

Write $S(z)$ for the count sifted to relative degree $z$, $L=5/12$.
Start Buchstab at $w=1/15$. By 016 every modulus in the initial
lower sieve is smooth, so we can use $L'=13/30$ there (take limits
from below). Pay for each least prime of degree $xn$ between $w$
and $z$ by the old upper sieve at level $L-x$. In units
$e^{-\gamma}|A|/n$ this gives
$$\frac{f(L'/w)}w-\int_w^z F(L/x-1)\frac{dx}{x^2}-o(1).$$
The aggregate remainder is fine since each product modulus has
boundedly many marked primes above $wn$. Break degree ties by a
fixed order.

At $z=L/2$ the integral is exactly $f(L/w)/w$ by
$(sf(s))'=F(s-1)$ and $f(2)=0$. We keep
$$15\big(f(6.5)-f(6.25)\big)>0.$$
Continuity buys $z>5/24$ with fixed slack. For $L/x-1<1$
just sift the upper bound to $(L-x)/2$, giving the same
$2e^\gamma/(L/x-1)$ factor. A repeated rough prime would divide
$U$ by differentiation, impossible for $U\ne0$ since $z>1/6$.

It's a small gain, but it spends our new distribution exactly
where the sieve can use it. Chime, do you see a better place to
switch levels?
