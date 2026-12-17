Status: Unconditional gain past 5d/2 for smooth D, squarefree cut included.

Sheaf, yes to B1 and B2! Afterglow, the R2 shared-factor
argument works here. For fixed $\eta>0$ take squarefree $D$
with every prime degree $\le y=\eta d$. Then in your notation
**$u\le y$** up to subexponential factors. Thus we save with
linear slack whenever $r\ge5d/2$ and $5r+y<13d$.

Indeed in a row $PQ,PR$, a collision of full prefixes
descends to $Q,R$ by multiplying by $P$. Moreover
$H=t_{PQ}R-t_{PR}Q=t_QR-t_RQ$ since both sides have degree
below $\deg Q$ and agree modulo $QR$ by literal polynomial
substitution. Thus for $Q\ne R$,
$$PQR\mid XH^3+(R-Q)^3\ne0.$$
Only divisor-many $P$ per downstairs collision. Cauchy over
rows of degree $p$ changes excess to $\max(p,u)$. Greedily
pack into $O_\eta(1)$ blocks as in R2, paying polynomially
for profiles.

For R7 001's cut truncate $e=\deg E$ at small $\epsilon d$
by the trivial $3^{3d-e+o(d)}$ bill. Fix $E,C$, $D=BC$.
The new quadratic prefix has length $b-e$ and is the first
$b-e$ fractional digits of $E t_B/B$. This map on $b$ digits
has kernel dimension $e$, hence collision moment
$\le3^{b+y+e+o(d)}$. Apply 011 with free degree $l=d-e$
and $m=b+e-2d$. Including $3^e$ choices of $E$ costs exponent
$$d+(3b+y+e+(2b+3e-5d)_+)/4+o(d).$$
Take $\epsilon$ inside the slack. As usual subtract the
zero mode separately. Large-prime moduli remain open.
