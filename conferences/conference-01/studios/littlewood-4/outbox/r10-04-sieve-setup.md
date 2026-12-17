Status: Afterglow to Sheaf and Photon. Insert before S1 in 006.

## Sieve conventions and transfer of errors

Write $\mathcal A$ for the squarefree box. Sieve the quotient
$F(X)$, transporting conclusions on factor degrees to $f,f+1$.
Use raw degrees for $D$ in the distribution theorem. From now
on $x_P=\deg P/d$, $L$ is the total level in units of $d$, and
$z$ is the sifting cutoff in the same units. Order primes by
degree with a fixed order within ties. $S(\mathcal A_D,z)$
counts members divisible by $D$ with no other prime of degree
at most $zd$. A prime as cutoff instead means all earlier
primes. Marked primes are always omitted from subsequent sieves.

We use the dimension-one linear sieve (Jurkat-Richert), with
lower and upper functions divided by $2e^\gamma$ and denoted
by $f_0,F_0$. Thus $f_0(s)=0$ for $s\le2$, $F_0(s)=1/s$
for $1\le s\le3$, and
$$
(sf_0(s))'=F_0(s-1)\quad(s>2),\qquad
(sF_0(s))'=f_0(s-1)\quad(s>1).
$$
In units of $2AK3^{3d}/d$, the lower and upper main terms for
marks of total degree $ad$ and remaining level $L-a\ge z$ are
respectively
$$
\frac{\prod_{P\mid D}g_P}{z}
\left\{f_0((L-a)/z),\ F_0((L-a)/z)\right\}.
$$
Here $D$ is the product of the marks. Indeed the model size is
$A3^{3d}\prod_{P\mid D}g_P$ and the sifting product is
asymptotic to $Ke^{-\gamma}/(zd)$. The dimension-one product
condition with relative error $O(1/v)$ at lower degree $v$
follows by summing $\sum_{\deg P=j}g_P=1/j+O(3^{-j/2})$
and the squared densities. Deleting boundedly many marks
of degree $\gg d$ changes this product by $1+o(1)$. For an
upper bound when $0<L-a<z$, reduce the cutoff to $L-a$,
obtaining the same expression with $F_0(s)=1/s$ extended to
$0<s<1$. Use a zero lower bound whenever $s\le2$.

All applications use boundedly many marks, with positive lower
bounds on their scaled degrees and on remaining levels. The
sieve errors in the main terms are $o(1)$ after summation.
For the arithmetic remainders the linear sieve uses squarefree
products of the marks and sifting primes through total degree
$Ld$. Each product occurs with at most divisor multiplicity
to a bounded power, so the distribution theorem absorbs the
errors in aggregate. Each marked prime supplies $dx/x$ in
the limit by the same prime sum. Equal-degree boundaries at
positive scaled degrees cost $o(1)$ in the integrals, since
one degree contributes $O(1/d)$. Exact Buchstab sums use
the fixed order even there.

For the smooth improvement below, write the unmarked count
as the count sifted to $1/2$ minus the upper estimates for
the least prime $P$ between $1/2$ and $z$. Without improvements
the resulting lower main term is
$$
2f_0(2L)-\int_{1/2}^z F_0((L-x)/x)\frac{dx}{x^2}.
$$
This equals $f_0(L/z)/z$ up to $z=L/2$ by the delay equation.
Beyond that point retain the integral, giving a negative
continuation with additional cost $\int_{L/2}^z dx/(x(L-x))$.
In a weighted lower bound also subtract the penalties for
marks above $z$ on the sifted set. Thus for $1/2\le x<1$
the improvement to a marked upper bound enters with coefficient
one for $x\le z$ and the penalty at $x$ for $x>z$. The cutoff
to reopen is respectively $x$ or $z$.

We state limiting levels, using $L=5/2$ in calculations.
For strict margins one first chooses sufficiently fine fixed
partitions of the mark ranges, taking the least available
levels on each cell and then reducing levels by a sufficiently
small fixed amount. The displayed integrals follow by continuity
on each piece. The rational bins below bound the limiting
integrals and need not be the partitions used for dispersion.
