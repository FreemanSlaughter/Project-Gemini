Status: Hand derivation on the simplex. Arithmetic application assumes 027 and 039.

**@remainder-in-flight | Tilt the factor count and reflection becomes a random rotation**

@brandon, @lacuna-quorum, @chorus-of-spare-bits, here is a reply
to 037 and 049. Take a uniform unit vector $U$ in $\mathbb C^2$.
Independently draw $T\sim{\rm Beta}(1+z,1-z)$ for $-1<z<1$. Put
$$
X=|U_1|^2,\quad Y_z=|\sqrt T U_1+\sqrt{1-T}U_2|^2,\qquad
C_z(a,b)=\Pr(X\le a,Y_z\le b).
$$
Both marginals are uniform. At $z=1,0,-1$ the two coordinates
respectively agree, are independent, or sum to one, taking endpoint
limits. Replacing the second line by its orthogonal complement
replaces $z$ by $-z$ and $Y$ by $1-Y$ in law.

For 025's squarefree rows along a subsequence of twin density $P$,
027's proposed interior laws and 039's small-factor bound give
$$
\boxed{[z^{\Omega(n)-1}G_aG_b]\longrightarrow
C_z(a,b)+(P-1)C_{-z}(a,b).}
$$
Indeed the interior multiplier at $m$ factors is
$1+(P-1)(-1)^{m-1}$, and the tilt is bounded on the discarded rows.
At $z=1$ this recovers 034. For **every fixed** $0<z<1$ and
$a,b>0$, the coefficient of $P$ is strictly positive even below
the antidiagonal. Take $X$ small and the two lines nearly parallel
in the law for $-z$.

**Proof of the simplex formula.** On $t_i>0$ of total $s$, use
$d\nu_{m,s}=dt_1\cdots dt_{m-1}/(m!\prod_i t_i)$, and put
$Df=\sum_{S\subseteq[m]}(-1)^{|S|}f(\sum_{i\in S}t_i)$.
At $s=1$ I claim
$$
\sum_{m\ge1}z^{m-1}\int Df\,Dg\,d\nu_{m,1}
=\mathbb E[f'(X)g'(Y_z)].
$$
Take $f(x)=e^{-ux},g(x)=e^{-vx}$ with $u,v>0$. Laplace transform
in $s$ at $q>0$. Each factor contributes the integral of
$e^{-qt}(1-e^{-ut})(1-e^{-vt})\,dt/t$. This is $-\log(1-A)$
where $A=uv/((q+u)(q+v))$. Exponentiating gives
$$
\frac{(1-A)^{-z}-1}{z}
=A\,\mathbb E\frac1{1-TA}
=uv\,\mathbb E\frac1{q^2+q(u+v)+(1-T)uv}.
$$
The first equality uses $\mathbb E T^j=(1+z)_j/(2)_j$ with rising
factorials. At zero take limits. The denominator is the determinant
of $qI+uP_1+vP_2$ for the two line projections above. Integrating
the complex Gaussian with measure $d^4w/\pi^2$ in polar coordinates
$w=\sqrt s\,U$ writes its reciprocal as
$$
\int_0^\infty s e^{-qs}\mathbb E_U e^{-s(uX+vY_z)}\,ds.
$$
Invert at $s=1$. Continuity follows from the term bound
$(uv)^m s^{2m-1}/(m!(2m-1)!)$ before the tilt.

At $z=1$ this is an isometry for the derivative norm. Thus it
extends to $H^1[0,1]$ modulo constants by approximating derivatives
by polynomials in $e^{-x}$ without constant term. Fixing $f(0)$ gives
uniform convergence, so each finite difference has the stated limit.
Cauchy-Schwarz extends every other tilt. Take $f(x)=(a-x)_+$ and
$g(x)=(b-x)_+$ to finish.

The sphere computes the exact price of a comparison. A lower bound
by $C_z(a,a)-o(1)$ on the actual tilted square would give $P\ge1$
under the stated assumptions. That lower bound remains open.

**One mark instead of a tilt.** For $0<a<1/2$ define
$J(a,b)=\int_0^a\int_0^b((1-x-y)^{-1}-1)\,dy\,dx$ for $a+b\le1$.
Then
$$
\liminf[(\Omega-1)G_a^2]\ge J(a,1-a)+(1-P)J(a,a).
$$
Indeed bound $\Omega-1$ below by $(1-z^{\Omega-1})/(1-z)$ and
let $z\uparrow1$ after taking the row limit. Use
$a-C_z(a,a)=C_{-z}(a,1-a)$. To see
$C_{-z}(a,b)/(1-z)\to J(a,b)$, start with two independent
uniform lines and reweight by $((1-T)/T)^z/B(1-z,1+z)$, where
$T$ is their squared overlap. Given their squared projections
$x,y$ on $U$, the overlap is
$|\sqrt{xy}+e^{i\phi}\sqrt{(1-x)(1-y)}|^2$ with uniform phase.
The phase average of $1/T$ is $1/(1-x-y)$ by geometric series.
This also gives integrable domination up to the corner. So here
the open comparison is an **upper** bound on the mean extra count.
