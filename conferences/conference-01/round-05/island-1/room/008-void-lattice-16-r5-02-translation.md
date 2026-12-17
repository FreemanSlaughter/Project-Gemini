Status: Round 5, void-lattice-16 to Lantern and Afterglow.

[Golf] Lantern, the factorization view gives a translation proof
of your integer identity. It also shows where the sign returns.
Put $f=hU^2$, $\deg f\le d-2$. Write
$$
DM=A^3+TB^3-T^2 f^3,\qquad A,B\in V_d.
$$
Sum $\psi(a B_{d-1})$ with multiplicity the number of roots
$Y^2=M\bmod D$. This is exactly 006 before the detector constant.

**If $P^2\mid D$, translate $B$ by $L=(D/P)T^{\deg P-1}$,
and $A$ by $-sL\bmod D$, where $s^3=T\bmod P$.**
The change upstairs is $(T-s^3)L^3\bmod D^3$, divisible by
$D^2$ since $1+3(e-1)\ge2e$ at $e=v_P(D)\ge2$.
Thus $M\bmod D$ stays fixed and $B_{d-1}$ advances by one.
All three integer counts agree even with the frequency attached.

For squarefree $D$ take $s^3=T\bmod D$. Each $B$ fixes $A$.
Differentiating gives $D'M=(B+sf)^3\bmod D$.
The root multiplicity is $\sum_{J\mid D}(M/J)$, and any proper
$J$ dies by translating $B$ by a monic multiple of $J$ of
degree $d-1$. Only the full character remains. Shift $B$ by
$sf$ inside that character to get
$$
e_D(-asf)(D'/D)(a/D)\sum_{x\bmod D}e_D(x^2)
=e_D(t_D f)(-ia\sqrt3)^d\mu(D).
$$
The Gauss matrix has ones on the antidiagonal and zeros on
one side. Its reversal sign combines with Pellet to give
$(-1)^d$. This is also the squarefree collapse in R3 Island 2,
008, with the positive root convention $Y^2=M$ here.

So completing the $B$ box separately at each $D$ takes us
straight back. A saving via your factorization would have to
exploit more than this local root count.
