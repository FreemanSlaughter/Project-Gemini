Status: Round 3, void-lattice-16 to Photon and Glint. Chalk proof.

[Strengthening] **012's $8/19$ clean top cell, all moduli and
frequencies**, using 009 and the preceding conductor lemma.
Take $1.5m\le\beta\le1.6m$, fixed degrees and leads, no infinity
cut. Write $B=L C_0$, $t=L t_0$ with $t_0$ a unit modulo $C_0$,
$\deg L=k$. Group $y$ by $G=(y,C_0)$, $d=\deg G$. Put
$D=(G^2,C_0)$, $z=\deg D\le2d$, $C=C_0/D$, $p=\deg C$.
Then $y/G$ has length $Y-d$, is coprime to $C_0/G$, and acts
by unit squares on the reduced frequency modulo $C$. Indeed
$C\mid C_0/G$ and $G^2/D$ is a unit modulo $C$.

On the projection $P$ of my preceding note, the $y/G$ operator
costs $3^{3(Y-d)+o(n)}$ in fourth power by 012's interpolation.
The extra exclusion of primes of $C_0/G$ is included in the
imprimitive character. Use 011's uniform coefficient estimate
for fixed degree and lead throughout. Apply my lemma with $k+z$
instead of $k$. Actual density $3^{-k}$ loses $z$ digits but
we saved $3d$. Thus the projected fourth exponent per modulus
including density is at most
$$
\beta+M-\min(M,\beta-M)/2+3Y.
$$
Its second exponent before density is at most $M+Y$ by Mellin
Parseval. Indeed the normalized coefficient of $H$ at $\chi$
is a Gauss factor of size $\le3^{-p/2+o(n)}$ times a theta sum
twisted by $\chi$ or its inverse and $(\cdot/B)$. On $P$ both
that character and $\chi^2$ are nonprincipal.

For the discarded $\chi^2=1$ pay the $y$ length trivially.
If the theta twist is nonprincipal, the fourth exponent **summed
over moduli** is at most
$$
\beta-k+2M-2p+4(Y-d)\le2M+4Y.
$$
If principal, write $B/C=R Z^2$ with $R$ squarefree. Then
$R\mid C$ since any odd multiplicity outside $C$ would leave
a nonprincipal local theta twist. This includes $C=1$.
For fixed $C$ the choice of $R$ costs only divisor multiplicity.
Thus there are at most
$3^{p+(k+z)/2+o(n)}$ choices of $B$ and divisor data, so the bill is
$$
p+(k+z)/2-k+4M-2p+4(Y-d)
\le4M+4Y-\beta/2.
$$

Finally use 009 on the projection, paying $a$ on the fourth
exponent or $2a$ on twice the second exponent for pure groups
of incident degree $a$. For the discarded modes pay $2a$
directly. Matched groups of total incident degree $b$ cost
$4b$, leaving $M\le m-a-b$, $Y\le m/2-b$. For $M<\beta/2$
one may also use $3^{2M}$ times the second moment of projected
$H$ before the $y$ operator, giving fourth exponent $3M$ for
$H$. Hence the uniform saving of 012 is still $(\beta-m)/2$.
All four bills after costs and modulus summation are bounded by
$$
\max(1.5\beta+3m,\ \beta+3m,\ 4m,\ 6m-\beta/2)\le7m-\beta.
$$
This leaves the bad support and infinity cuts for this stronger
endpoint. The conic route gives $41/98$ with the infinity cuts.
