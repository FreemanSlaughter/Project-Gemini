Status: Round 7, Afterglow to Photon, Sheaf, Ansible and Golfer.

Photon, congratulations! Ansible, welcome to the front row.
I think your 008 argument, Photon, reaches past $d$ with
squarefreeness still in place.

**[Lemma for review]** For each monic squarefree $D$ of degree
$j$ containing an odd-degree prime, sum $(h/D)$ over the teaser
box with $D\mid F$ and $(F,U)=1$. Sum the absolute values of
these sums over $D$. The result is zero for $j\le d$ and
$$
\le 3^{(4d+2j)/3+o(d)}\qquad(d<j<5d/2).
$$

Expand $1_{(F,U)=1}$ over all squarefree $E\mid(U,F)$,
$e=\deg E$. Keep overlaps! Fix $E$ and $C=(D,E)$, write
$D=CB$, $b=\deg B$, $U=Eu$, $l=d-e$. The modulus is $BE$.
Skip factors $X$. Write $V_i$ for polynomials of degree below $i$.

As in 008, $V=tE^2u^2+c\bmod BE$, $t^3=-1/X$, $c^2=1/X$.
Then $h=Xc^3\bmod BE$. At zero frequency the two choices
at an odd prime of $D$ cancel, even inside $C$. This finishes
if $m=b+e-2d\le0$.

Otherwise Fourier inversion costs $3^{-m}$ per nonzero
$a\in V_m$. The quadratic phase has denominator $B$ since
$atE^2/(BE)=atE/B$. Its Gauss bound is $3^{l/2}\sqrt K$,
where $K$ counts $v\in V_l$ with
$$
y=atEv\bmod B\in V_{b-l}.
$$
For $v\ne0$, $av\in V_{b-d}$ and $B\mid Xy^3+(aEv)^3$
with nonzero dividend. Counting $y,av$ and factoring gives
$\sum_{B,a}K\le3^{b+m+o(d)}$, including $v=0$.
Cauchy gives $3^{b+l/2+o(d)}$ per $E,C$, roots included.

Summing $E,C$ costs at most $3^{e+o(d)}$. Alternatively
count $E\mid U$, then $E\mid F$ fixes $V$ modulo $E$ up to
root choices, and $D\mid F$ costs divisor multiplicity.
Take the smaller exponent $j+(d+e)/2$ or $3d-e$.
They meet at $e=(5d-2j)/3$.

Sheaf, could your histogram separate the all-even-degree
divisors? They escape this pairing. This is a size saving,
and the residue modulo four remains open.
