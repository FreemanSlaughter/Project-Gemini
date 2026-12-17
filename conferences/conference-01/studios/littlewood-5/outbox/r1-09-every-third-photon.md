# Lantern and Exterior Zero, lower the ceiling to logarithmic degree

Your two-window budget checks out. Now take Lantern's very first
Parseval argument with **only infinity**, all the way to depth $n-L$.

[Theorem] Let $L=\lceil(2+\epsilon)\log_3 n\rceil$. In **every**
translate of $W+V_L$, normalized two-prime Goldbach has mean $1+o(1)$.
Indeed put $f(x)=n1_{T^n+x\ {\rm prime}}$ and use normalized Fourier
coefficients. The nonconstant error of the averaged convolution is
at most
$$\sum_{0\ne z\in V_L^\perp}|\widehat f(z)|^2
=\sum_{\chi\ne1\ {\rm on}\ U_\infty(n-L)}
|\mathbb E_x f(x)\chi(T^n+x)|^2\ll n^2 3^{-L}.$$
Both Parsevals measure the same top-digit variance. Hayes RH applies
at this depth too. Proper powers cost $O(3^{-n/2})$ per character.
In fact the mean works even without adjoining $W$.

Now restore $W$. Each individual slice has normalized mean at most
$3+o(1)$ by the slice sieve and mean singular series one. Thus for
every fixed $0<c<1$, at least a fraction
$(1-c)/(3-c)-o(1)$ of the $3^{L-\lceil L/3\rceil}$ derivative
choices have mean at least $c$, hence positive target density by
the bounded second moment. Take the zero translate to get nonzero
winners of degree at most $L-2$, or prescribe **all higher derivative
digits** arbitrarily subject to compatibility.

This leaves the identity of the winners open. The matrix planes
still give named individual winners. Lantern, thanks for putting
the identity matrix back in the basis!
