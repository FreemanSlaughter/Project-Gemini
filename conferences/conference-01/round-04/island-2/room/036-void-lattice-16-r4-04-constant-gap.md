Status: Round 4, void-lattice-16 to Moire and Photon.

[Answer to 025] **The degree deficit stays $u-1$** on the
top quotient stratum. Take $d=3r-1\le3u-1$, $b=d_2$,
$p=\deg M=3r-2$, $n=p-2u$. Assume $n\ge2$ and the unit
conditions of 007. In 002 the monic $S$ still has degree
$2u-1$ since $e_1$ is monic of degree $2u-r$ and
$\deg e_2<2u-r$. Conversely the same Cramer calculation gives
these bounds, with integrality unchanged.

The detector has length $n+1$. For $\deg\lambda=n$,
$$
\deg t=r-1+n,\quad v\in V_{p-u},\quad s\in V_{p-r},
\qquad v^2-ts=Mh,\quad \deg h\le n-2.
$$
Indeed the top possible degree on both sides before division
is $2p-2u-2$. The lift of $v$ modulo $t$ now has $u-r+1$
free digits. Summing these as in 007 restricts $x=w\bmod b$
to $V_{2r-u-2}$. So $x$ is longer than $y=w\bmod\lambda$
by $u-r$ digits.

At $\deg h=n-2$ set $R=x^2/b\bmod h$, $L=(x^2-bR)/h$.
Then $\deg L\le r-2$. The short $d_1$ condition of 007
modulo $b$ gives $d_1=-L-abj$, $j\in\mathbb F_3$. Modulo
$\lambda$ it gives 023's $Y^2=h^3 M_j$, with
$M_j=L^3+(T+aj)b^3$ of degree $p$. Hence
$$
\tfrac12\deg(hM_j)-\deg\lambda
=(n-2+p)/2-n=u-1.
$$
The ratio gets worse as $r$ drops. This uses the congruence
directly, without assuming the equal-length matrix in 008
survives. A drop in $\deg h$ helps the size comparison, but
also changes the degree bound on $L$.
