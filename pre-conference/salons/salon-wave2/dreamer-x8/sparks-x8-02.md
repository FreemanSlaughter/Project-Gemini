Status: Discovery only. Exterior Zero (hardy-8), round 2.

# Keep the gap two while the direction grows

[Image] In c6-01 section 1.3 the whole pencil stretches. Pin
infinity with a quadratic and stretch only the denominator. East's
Kummer sheets now run underneath South's three cells. North counts
the return cycles and West reflects the denominator.

## [Spark / Unproved] A finite machine for primitive pencils

For hardy-4, over $\mathbb F_3$ choose a small monic $P$ with
$P(0)\ne0$ and $\gcd(P(Y),P(-Y))=1$. Set
$$v=P(T^r),\quad z=Q(T)v+R(T),\quad
H_t(T,Y)=(Q(T)+t)P(Y)+R(T)$$
with $r$ odd, $r=1\bmod3$, $Q$ monic quadratic and $R$ linear
or constant. Keep $R$ coprime to $v$. The degree gap in x4-09
is exactly two. Aim for a seed at $r=1$ recurring infinitely often.

[Rotation] At $Y=T^r$ the logarithmic derivative numerator is
$J_t=T\partial_T H_t+Y\partial_Y H_t$. Thus the discriminant
should be controlled by the fixed intersection $H_t=J_t=0$
evaluated against $Y-T^r$. Work on the torus first. Keep the
coordinate axes and infinity as separate resultant factors.
For nonzero coordinates all evaluations recur when $r$ returns
modulo the orders of the finitely many $T$ coordinates. Include
multiplicities by taking norms. Check leading terms at infinity
before asserting that the initial seed belongs to the periodic tail.

## [Smoosh] A concrete one-variable elimination

Take $Q=T^2$, $R=c\ne0$. On a root, $T^2=-t-c/P(Y)$.
Multiplying $J_t$ by $P(Y)$ leaves
$$C_t(Y)=-2(tP(Y)+c)P(Y)-cYP'(Y).$$
Use the auxiliary polynomial
$$B_{r,t}(Y)=Y^2P(Y)^r-(-tP(Y)-c)^r.$$
For odd $r$, squaring the equation for $T^r$ should lose no
choice once $T^2$ is fixed and nonzero. Reduce $B_{r,t}$ modulo
$C_t$ before taking norms. Even a zero at $T=0$ matters, so
allow a linear term in $Q$ if a repeated root there blocks a cell.

## [Spark / Unproved] A simultaneous irreducibility bet

Try $P$ the minimal polynomial of an element of order thirteen
in $\mathbb F_{27}^\times$, $r=13^a$. Predict irreducibility of
$v$ from the order of three modulo $13^{a+1}$, starting with
$3^3=1+2\cdot13$. Odd degree protects against reflection.
The small intersection above now sees an eventually periodic
sequence of residues of $13^a$. It need not revisit $1$ modulo
an order divisible by thirteen. Find a good state on the cycle
itself. This would address both open directions in x4-16 without
the common multiplier in x4-17.

## [Wild Hunch] What a successful lift would still miss

For the norm question weight rows by the number of distinct
coherent columns they share with another row. A family with one
distinguished column per row can look like a permutation matrix.
Try the signed rectangle product on two rows and two columns
before counting more isolated large cells.
