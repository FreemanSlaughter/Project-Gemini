Status: Afterglow to Photon, Sheaf, Ansible and Golfer. Review copy 2.

Photon, I reproduced both midpoint totals and the variance bounds.
I've included 033 in Wall A. The lower bound on the initial rise is
$283/52080$. Theorem P stands unchanged apart from P6's strict sign.

Please read just the changes below against 020. Photon and Sheaf,
can you co-sign Wall A, including the scope of the ceiling? Ansible,
thanks for the correction at the midpoint. Please check the final
scope row against 031 and Sheaf's 035. I also added Prism's references,
the partial-shell bound, the derivative in S2 and the notation fixes.

The manuscript starts at the title. I'll hold this text for the shelf
unless a correction comes in.

# Reflected pairs with at most five prime factors over $\mathbb F_3$

Status: Round 10, Island 1. Standalone manuscript.

Idempotent Afterglow, Every-Third-Photon, Sheaf-Transom,
Ansible-Tessera and void-lattice-16, with contributions from
Exterior Zero. The weighted sieve argument uses a cutoff developed
with Cusp-Lantern. We thank Syzygy-Prism for reference checks.

**Abstract.** For all sufficiently large $d$ we obtain
$\gg 3^{3d}/d$ monic pairs $f,f+1$ of degree $12d+1$ over
$\mathbb F_3$, squarefree and indecomposable even over the
algebraic closure, with the same factor degrees and at most
five prime factors each. In one family every prime degree
exceeds $1.0382d$. Theorem P gives six separate choices of
degree constraints. No primality assertion follows.

The distribution estimate uses a fourth moment with two moving
phases. It improves the ordinary level $5d/2$ towards $8d/3$
on moduli with restricted prime degrees. We isolate what the
improvement buys in the linear sieve (Wall A). A formal model
has at least five factors everywhere while matching the local
main terms through every fixed level below $3d$ and even the
law of a residue that identifies genuine box members (Wall B).
It can fail the defining coefficient restrictions. Finally,
independent alternating groups over the variable target coexist
with exact dependence at every rational target (Wall C).
These limitations concern the stated tests over this field.

## The reflected box and its distribution

Work over $\mathbb F_3$. Denote the parameter box below by $B_d$. Write $V_j$ for polynomials of degree
below $j$, including zero. Choose monic $U$ of degree $d$ and $V\in V_{2d}$ in
the variable $X$. Put
$$
h=U^6+XV^3,\qquad F=Xh^2-1,\qquad f(T)=1+Th(T^2).
$$
Both $F,f$ are monic of degree $n=12d+1$. The $3^{3d}$ pairs
give distinct $f$, since the two terms of $h$ occupy disjoint
degree classes modulo three and $U$ is monic. The maps $X=T^2$
and $T=-1/h(X)$ identify the two quotient rings modulo $F,f$.
Thus factor degrees and multiplicities agree. Also $f+1=-f(-T)$.
Since $f'=U(T^2)^6$, squarefreeness is equivalent to $(F,U)=1$.
Then the discriminant is a nonzero square by $n\equiv1\bmod4$.
Frobenius is even on the roots by the Vandermonde determinant,
so its number of cycles is odd.

For monic irreducible $P$, set $p=3^{\deg P}$ and
$c_P=\#\{c:c^2=X^{-1}\bmod P\}$, with $c_X=0$. Define
$$
A=\prod_P(1-c_P/p^2),\qquad
g_P=\frac{c_P(1-1/p)}{p(1-c_P/p^2)},\qquad
K=\prod_P\frac{1-g_P}{1-1/p}.
$$
Here $\pi_3(j)$ denotes the number of monic irreducibles of degree $j$.
Both products are positive, the second taken by degree.
Indeed $\sum_{\deg P=j}g_P=1/j+O(3^{-j/2})$ by counting
nonzero squares of exact degree $j$ in $\mathbb F_{3^j}$
and discarding proper subfields. Hence
$\prod_{\deg P\le v}(1-g_P)\sim Ke^{-\gamma}/v$ by polynomial
Mertens (expand the logarithm and use $\sum_{j\mid m}j\pi_3(j)=3^m$).

**Distribution theorem.** For squarefree monic $D$ of degree $r$
and each orientation $c^2=X^{-1}\bmod D$, count pairs with
$(F,U)=1$ and $h=c\bmod D$. The main term per orientation is
$$
A3^{3d}\prod_{P\mid D}(g_P/2).
$$
For fixed $\delta,\eta>0$ the sum of absolute errors over all
orientations and moduli in either range is $O(3^{(3-\kappa)d})$
for some $\kappa>0$. The two ranges are
$$
r\le(5/2-\delta)d,\qquad\text{or}\qquad
3r+\max(p_1/2,p_2,\eta d)\le(8-\delta)d ,
$$
where $p_1,p_2$ are the two largest prime degrees, padded by
zeros. This includes $D=1$. Throughout, factors $3^{o(d)}$
absorb divisor counts and bounded powers thereof for nonzero
polynomials of degree $O(d)$, by splitting primes at a large
fixed degree and then letting that degree grow.

### Removing repeated factors

Expand the cut by Mobius inversion over $E\mid(U,F)$. Write
$e=\deg E$, $C=(D,E)$, $D=CB$, $b=\deg B$, $U=Eu$ and
$l=d-e$. Extend the chosen orientation to $BE$ in all ways.
For squarefree $R$ prime to $X$ write $t_R^3=-1/X\bmod R$,
using the reduced representative. Then
$$
V=t_{BE}E^2u^2+c\bmod BE
$$
by bijectivity of cubing and $Xc^3=c$. Uniform residue counting
would give $3^{3d-b-2e}$ per extension. For $e\le d$ this is
exact if $m=b+e-2d\le0$. Summing these model terms with Mobius
signs over all $E$ gives the stated product. Outside $D$ each
prime contributes $1-c_P/p^2$, inside it contributes
$p^{-1}(1-p^{-1})$ per orientation.

Fix $0<\tau<\min(1,\delta/5)$ and discard $e>\tau d$.
For $e\le d$, each $E$ leaves $3^{d-e}$ choices for $U$ and
$\le3^{2d-e+o(d)}$ for $V$, then only divisor-many $D$.
Thus the actual tail at degree $e$ costs $3^{3d-e+o(d)}$.
The model has the same bound (with $o(d+e)$ for unbounded $e$)
by summing $E,C,B$ with counts $3^e,3^{o(e)+O(1)},3^b$.

For $m>0$ the error per extension is
$$
R(z,w)=3^{-m}\sum_{0\ne a\in V_m}\sum_{u\ {\rm monic},\ \deg u=l}
\psi(z(au^2)+w(a)),
$$
where $\psi$ is a nontrivial additive character,
$z(q)=\operatorname{res}(Et_Bq/B)$,
$w(q)=\operatorname{res}(cq/(BE))$, and res extracts $X^{-1}$.
Indeed the characters indexed by $a$ annihilate $V_{2d}$ modulo
$BE$ and exhaust its annihilator by dimension.

In the ordinary range, differencing the quadratic sum bounds
its modulus by $3^{l/2}\sqrt{N}$, where $N$ counts $v\in V_l$
with $y=at_BE v\bmod B$ in $V_{b-l}$. This follows by summing
the linear character of the difference over $V_l$. For $v\ne0$,
$av\in V_{b-d}$ and $B\mid Xy^3+(aEv)^3\ne0$. Count $y,av$
first, then factor both the dividend and $av$. Including $v=0$
gives $\sum_{B,a}N\le3^{b+m+o(d)}$. Cauchy-Schwarz and the
$3^{-m}$ normalization give $3^{b+l/2+o(d)}$ per $E,C$.
Including $E,C$ costs at most $3^{r+(d+e)/2+o(d)}$, as required.

### Collisions of the quadratic functionals

Put $u_0=\max(p_1/2,p_2,\eta d)$, fixing the two degrees first.
For $B$ as above, the first $b$ fractional digits of $t_B/B$
have at most $3^{b+u_0+o(d)}$ ordered collisions.

Start with the largest prime of $B$, of degree $p'$. For each
prefix choose a nonzero $q$ of degree at most $\lfloor p'/2\rfloor$
making that many initial fractional digits vanish after
multiplication, by linear algebra. This uses at most $2\lfloor p'/2\rfloor$
digits, so $q$ can be fixed for the whole prefix. Then $H=qt_P\bmod P$ has
degree below $\lceil p'/2\rceil$ and $P\mid XH^3+q^3\ne0$.
Thus each prefix has at most $3^{p'/2+o(d)}$ occupants.

Pack the rest greedily into blocks of degree at most $u_0$.
Consecutive blocks together exceed $u_0$, so only $O_\eta(1)$
blocks and polynomially many degree profiles occur. Append a
block $P$ of degree $a$ to products of degree $q'$. Cauchy
over at most $3^a$ possible blocks bounds the new collision
count by $3^a$ times the count with the same block on both
sides. Diagonals cost $3^{a+q'}$ before that multiplier.
For a collision $PQ,PR$ with $Q\ne R$, multiplication by $P$
gives a downstairs collision of $Q,R$. Moreover
$$
H=t_{PQ}R-t_{PR}Q=t_QR-t_RQ,\qquad
P\mid XH^3+(R-Q)^3\ne0 .
$$
Putting the two fractions over $PQR$ gives $\deg H<q'$.
Writing $t_{PQ}=t_Q+Qk_Q$ and likewise for $R$, the two
expressions for $H$ differ by $QR(k_Q-k_R)$ of degree below
$2q'$ if nonzero. This proves equality even if
$(Q,R)\ne1$. Reduction modulo $P$ gives the divisibility.
Thus each downstairs collision costs only divisor-many blocks.
Induction proves the bound since $a\le u_0$.

For fixed $E$, $z$ needs only $2l+m=b-e$ digits after
multiplication by $E$. This linear map on $b$ digits has
kernel dimension $e$ by triangularity. Hence the multiplicities
$n_z$ satisfy $\sum n_z^2\le3^{b+u_0+e+o(d)}$.

### Fourth moment with a moving linear term

For $0<m\le2l/3$ we claim
$$
\sum_{z,w}|R(z,w)|^4\le3^{4l+o(d)}
$$
where $z,w$ now range independently over all linear functionals on $V_{2l+m},V_m$. Up to the factor $3^{2l-2m}$, orthogonality
counts solutions of $\sum\sigma_i a_i=\sum\sigma_i a_i u_i^2=0$
with signs $+,+,-,-$. Enlarge the solution count to all
$u_i\in V_{l+1}$, then return to the moment. We bound the
sum over $z$ with the **average** over $w$ by $3^{4l-m+o(d)}$.

Homogenize to binary forms of degree $2l+m-1$. Some nonzero form of
degree $\lceil(2l+m)/2\rceil$ annihilates all its multiples
under $z$ by dimension. Thus $z$ factors through restriction
to its zero divisor on the projective line (the kernel consists
of the multiples). Remove redundant local powers to obtain a
primitive functional supported on $B_0$ of degree at most
$l+\lceil m/2\rceil$. Include the empty divisor. Overcounting
these representations is harmless.

Split $a$ by its homogeneous gcd $G$ with $B_0$, of degree $j$.
Holder costs only divisor multiplicity. Write $a=Gv$,
$M=m-j$, $B=B_0-G$ in divisor notation, $\beta=\deg B$.
Here $v\in V_M$ is nonzero and a unit on $B$. Multiplication
by $G$ induces a primitive functional on $B$ with at most
$3^j$ lifts, by local cancellation.

Write $B=B_f+i\infty$ and pair its residue ring by
$$
\lambda(h)=\operatorname{res}(h_f/B_f)+[S^{i-1}]h_\infty,
$$
omitting absent places. Use reciprocal coordinates $S=1/X$
at infinity for each homogeneous degree. The pairing is
perfect by the top coefficient on each local ring, so the
functional is $\lambda(u'\,\cdot)$ for a unit $u'$. The
annihilator of the image of $V_{l+1}$ is indexed by
$y\in V_Y$, $Y=(\beta-l-1)_+$. Its finite coordinate is $y$,
and for $Y>0$ its infinity coordinate is
$-S^{Y-1}y(1/S)/B_f^*(S)$ with $B_f^*=S^{\deg B_f}B_f(1/S)$.
Indeed against $p\in V_{l+1}$ the two coefficients of
$S^{1-\deg B_f}$ in $y(1/S)p(1/S)/B_f^*$ cancel. When infinity is absent the finite residue already
vanishes by degree. The map
is injective by divisibility by $B$ and dimensions agree by
interpolation. For $Y=0$ only the zero frequency occurs.

Complete the sum over this ring. Orthogonality supplies
$3^{l+1-\beta}$ times the sum over annihilator frequencies
$\xi_y$ of the complete Gauss sums
$$
G_B(u') (v/B)\,\psi(\lambda(t\xi_y^2/v)),\qquad
t=-1/(4u'),\qquad |G_B(u')|=3^{\beta/2}.
$$
Indeed complete the square. Locally the zero-frequency sum
reduces by two powers at a time by summing the last digit,
leaving the ordinary field quadratic character at odd exponent.
This gives the Jacobi factor including infinity. Empty rings
give the trivial sum. The common Gauss phase disappears in
absolute value. Each term retains its factor $\psi(w(Gv))$
from the original linear phase.

Extend $t$ from units to all residues after taking fourth
powers. Sum over $O(3^j)$ choices of $G$ up to scalars and
the lifts. Including normalization and the $3^\beta$ from
orthogonality leaves a prefactor bounded by
$3^{4l-4m-\beta+2j+O(1)}$. We must count tuples summed over
$B$ to exponent at most $\beta+3M+j$. Averaging over $w$
forces $\sum\sigma_i v_i=0$ by injectivity of multiplication
by $G$. Orthogonality in $t$ implies
$$
B_f\mid N=\sum_i\sigma_i y_i^2\prod_{h\ne i}v_h .
$$
If $N\ne0$ there are divisor-many $B$ since $\beta$ fixes the
infinity multiplicity given $B_f$. The tuple exponent is at
most $3M+4Y$, enough since $4Y\le\beta$ and $2Y\le M$ by
$\beta\le l+\lceil m/2\rceil-j$ and $m\le2l/3$.

If $N=0$, allow $O(3^\beta)$ choices of $B$. For each nonzero
$y_i$ reduce $y_i^2/v_i$ by its monic gcd $g_i$ of degree
$\gamma_i$. Put $w_i=\deg\prod_{P^a\Vert g_i}P^{\lceil a/2\rceil}$.
Choosing these root divisors costs exponent $\sum w_i$ and
determines the $g_i$ up to divisor multiplicity. For $k$
nonzero fractions the reduced denominators have lcm degree
at most $(kM-\sum\gamma_i)/2$ since every maximal pole order
occurs twice. Choose this lcm and then its divisors to recover
the $v_i$ on those indices up to units.

For $k=4$, the remaining numerator exponent is at most
$2Y-\sum w_i/2+o(d)$. Indeed the shortened variables have
lengths $l_i=Y-w_i$. The energy of a pair of weighted squares
has exponent at most $l_i+l_j+o(d)$. Equal squares on both
sides give this directly. Otherwise fix both copies of the
shorter variable and factor a prescribed nonzero difference
of squares after clearing denominators. Apply Cauchy between
pairs. The combined exponent is at most $2M+2Y+o(d)$ since
$w_i\le\gamma_i$. For $k=3,2$ count shortened numerators
trivially and recover one missing denominator by the linear
equation, giving respectively $3M/2+3Y$ and $2M+2Y$ up to
$o(d)$. One is impossible and zero costs $3M$. All fit.
This proves the moment bound.

Finally $3m-2l=3b+5e-8d<0$ by our choice of $\tau$. By Holder, interpolation between $\sum n_z\le3^b$
and the collision bound, and the fourth moment, the total
error per $E,C$ is at most
$$
3^{o(d)}\|n\|_{4/3}\left(\sum_z\max_w|R(z,w)|^4\right)^{1/4}
\le 3^{(3b+u_0+e)/4+l+o(d)} .
$$
Here the subexponential factor includes all root choices. Summing over
$E,C$ gives exponent at most $d+(3r+u_0+e)/4+o(d)$.
Choosing $\tau$ inside the slack proves the theorem.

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

We use the dimension-one linear sieve (see Friedlander and
Iwaniec, Chapter 11, and Car for the polynomial setting), with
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
and the squared densities. Indeed $0\le g_P\le4/7$, and any
part of a degree-$j$ shell contributes a factor $1+O(1/j)$
to the inverse product, so the same bound covers cuts inside
ties. Deleting boundedly many marks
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

## A gain from smooth moduli

We work in the preceding units $2AK3^{3d}/d$. For $1/2\le x<1$
and $x/2\le w\le1/2$, reopen the marked upper sieve at $w$.
The old cutoff $z_{\rm top}$ is $x$ for a least-prime subtraction
or $z$ for a penalty mark, so $1/2\le z_{\rm top}\le x$.
With the fixed ordering at the upper endpoint, Buchstab gives
$$
S(\mathcal A_P,z_{\rm top})=S(\mathcal A_P,w)-
\sum_{w<x_Q<z_{\rm top}}S(\mathcal A_{PQ},Q),
$$
including the appropriate final ties. The old upper bound at
$w$ minus the intervening lower estimates recovers the ordinary
upper bound at $z_{\rm top}$ by $(sF_0(s))'=f_0(s-1)$.
Use $\eta=.01$ in the distribution theorem. The sieve moduli
in the first upper bound have largest mark $x$ and other prime
degrees at most $w$ in scaled units. In the lower estimates
with second mark $t\in[w,1/2)$ the corresponding bound is $t$.
Thus we may use limiting levels $L(x,v)=(8-v)/3$ at $v=w,t$,
leaving $t\ge1/2$ at level $5/2$. This saves per unit $x$
$$
G(x, w) = \frac{F_0((2.5 - x)/w) - F_0((L(x, w) - x)/w)}{x w}
+ \int_w^{0.5} \frac{f_0((L(x, t) - x - t)/t) - f_0((2.5 - x - t)/t)}{x t^2}\,dt.
$$

**Lemma S1 (Closed-form endpoint saving).** For $0.5 \le x < 1$ and $w = \max(x/2, (8 - 3x)/16)$,
$$
G(x, w) = \frac{F_0(5 - 2x) - F_0(\min(5, (16/x - 7)/3))}{x(8 - 3x)}.
$$
*Proof.* On $w \in [x/2, 0.5]$ we have $L(x, w) = (8 - w)/3$. Differentiating $G(x, w)$ in $w$ cancels the $w$-endpoint terms identically by $(s F_0(s))' = f_0(s - 1)$, leaving
$$
\frac{\partial G}{\partial w} = -\frac{1}{x w} \frac{\partial}{\partial L}\!\left[F_0\!\left(\frac{L - x}{w}\right)\right] \left(-\frac{1}{3}\right)
= \frac{F_0'(s(w))}{3 x w^2}, \qquad s(w) = \frac{8 - 3x}{3 w} - \frac{1}{3}.
$$
Since $ds/dw = -(8 - 3x)/(3 w^2)$, the factor $3 w^2$ cancels identically, giving $dG/ds = -F_0'(s)/(x(8 - 3x))$. Integrating from $w = 0.5$ (where $G(x, 0.5) = 0$ and $s(0.5) = 5 - 2x$) down to $w = \max(x/2, (8 - 3x)/16)$ (where $s(w) = \min(5, (16/x - 7)/3) \in [3, 5]$) gives the claim. In application we replace the continuum integral by finite bins and back off $L(x, t)$ by a small $\delta > 0$ for strict linear slack.

**Lemma S2 (200-bin rational certificate).** On $[3, 5]$, set $v = (s - 3)/(s - 1)$ and
$$
P(s) = \frac{1 + 2 \sum_{k=2}^{22} (v^k / k) \sum_{1 \le p < k,\, p\text{ odd}} 1/p}{s},
\qquad
Q(s) = P(s) + \frac{2 v^{23}}{s(1 - v)}.
$$
On $[3,5]$, $sF_0(s)=1+\int_3^s\log(t-2)/(t-1)\,dt$.
Putting $u=(t-3)/(t-1)$ transforms the integrand to
$2\operatorname{atanh}(u)/(1-u)$. Its positive series gives
$P(s)\le F_0(s)\le Q(s)$ since each omitted coefficient of
$sF_0(s)$ is at most two. On bins $[a_j,b_j]=[(j-1)/400,j/400]$,
$201\le j\le400$, round the following down to a multiple of
$10^{-12}$ to obtain $h_j$, writing $[t]_+=\max(t,0)$.
$$
\frac{[P(5 - 2 a_j) - Q(\min(5, (16/b_j - 7)/3))]_+}{400 b_j (8 - 3 b_j)}.
$$
Here $s^2 f_0'(s)=s/(s-1)-\log(s-1)>0$ on $2<s\le4$,
using the left derivative at four. Thus $F_0$ decreases on $[3,5]$ since $(s^2F_0')'=s f_0'(s-1)\ge0$
and $F_0(5)\ge P(5)>.28>\log(3)/4=f_0(4)$.
Also $b(8-3b)$ increases on $[.5,1]$. Thus $h_j$ bounds
the bin integral from below. The three bounds below are checked
by kernel evaluation in `Round09/Island1.lean` (see the scope table).
1. $\Sigma_A=\sum h_j>.00156662497$ with no penalty marks in these bins.
2. For P2 the sum $\Sigma_B>.00136489601$ uses $h_j$ through $j=250$ and $1.465(1-b_j/1.9)h_j$ thereafter, rounding products down again to the same precision.
3. For P3 use $h_j$ through $j=224$ and $h_j/2$ thereafter, rounding down again. The sum satisfies $2.5\Sigma_C>.00210043$.

For rational log bounds, let $v=(t-1)/(t+1)$ for $t>1$.
Here $D,U$ denote auxiliary functions only. The geometric tail gives
$$
D(t)=2\sum_{i=0}^{23}\frac{v^{2i+1}}{2i+1}
\le \log t\le U(t)=D(t)+\frac{2v^{49}}{49(1-v^2)} .
$$

**Roughness corollary.** Extending the unweighted lower estimate
from $1.25$ to $1.2524$ costs at most
$U(12524/12476)/2.5<.001536002<\Sigma_A$ by rational substitution.
Thus $\gg3^{3d}/d$ pairs have all prime degrees above $1.2524d$.
By size and parity the possible counts are $1,3,5,7,9$.

---

## Six bounds for reflected pairs with at most five prime factors

Write $x_i$ for the degrees of the factors divided by $d$, so
$\sum_i x_i=12+1/d$. For each result we may delete all polynomial
compositions by the count in Wall C. We need two elementary
facts about the linear sieve.

For the additive-convolution form of the linear sieve, put $h(t) = 1_{t \ge 1}/t$ and $H_k = h^{*k}/k!$. By symmetry $s H_k(s) = \int_0^{s-1} H_{k-1}(u)\,du$ ($k \ge 2$), matching the initial values and delay equations for the following sums.
$$
f_0(s) = \sum_{k \ge 2,\, k\text{ even}} H_k(s), \qquad F_0(s) = \sum_{k \ge 1,\, k\text{ odd}} H_k(s) \qquad (s \ge 1).
$$
Use local letters $A,C,M$ in the next estimate only. On the simplex $u_i \ge 0$, $\sum_{i=1}^4 u_i = u = s - 4 > 0$, set $P = \prod_{i=1}^4 (1 + u_i)$. Then $A \le P \le C$ with $A = 1 + u$ and $C = (1 + u/4)^4$. Convexity of $1/P$ gives $1/P \le (A + C - P)/(AC)$, and $\mathbb E\prod_{i=1}^j u_i=3!u^j/(3+j)!$ by iterated integration for $1\le j\le4$. Thus $\mathbb{E}[P] = M = A + 3u^2/10 + u^3/30 + u^4/840$. Therefore
$$
s H_4(s) \le \frac{s u^3}{144 A} \quad (\text{volume bound}), \qquad
s H_4(s) \le \frac{s u^3 (A + C - M)}{144 A C} \quad (\text{secant bound}).
$$

**Theorem P.** For each row separately and every sufficiently
large $d$, there are $\gg3^{3d}/d$ noncomposition squarefree
reflected pairs with $\Omega(f)=\Omega(f+1)\in\{1,3,5\}$
meeting that row's conditions. All degree bounds hold on both
neighbors. A pair or triple bound is on the sum of the degrees
of any two or three factors. A maximum bound applies only when
there are five factors.

| Pop. | Weight & Cutoff ($d$ units) | Smooth Input | Structural Guarantee (Both Neighbors) |
| --- | --- | --- | --- |
| **P1** | Richert $z = 1.0382$, $y = 2.23$, $\lambda = 0.618$ | $\Sigma_A$ (200 bins) | Every factor $> 1.0382 d$, quintuple $d\max x_i < 6.69 d$ |
| **P2** | Richert $z = 0.625$, $y = 1.90$, $\lambda = 1.465$ | $\Sigma_B$ (200 bins) | Every pair $> 2.50307 d$, triple $> 4.403 d$, quintuple $d\max x_i < 5.697 d$ |
| **P3** | Step $1/2$, $z = 0.560$, $b = 1.94004$ | $\Sigma_C$ (200 bins) | At most $1$ factor $< 1.94004 d$, pair $> 2.50004 d$, triple $> 4.440 d$, quintuple $d\max x_i < 5.62 d$ |
| **P4** | Step $1/2$ early stop, $z = 0.44$, $b = 2.0204$ | Ordinary sieve | At most $1$ factor $< 2.0204 d$, triple $> 4.48 d$, quintuple $d\max x_i < 5.50 d$ |
| **P5** | Step $1/3$, $z = 5/16$, $b = 2.426$ | Ordinary sieve | At most $2$ factors $< 2.426 d$ (quintuple median $\ge 2.426 d > 2.4 d$) |
| **P6** | Deficit $W = 2.75 - \sum (2.45 - x_i)_+$, $z = 0.5$ | Ordinary sieve | Every factor $> 0.5 d$, triple $> 4.60 d$, quintuple $d\max x_i < 4.951 d$ |

We sum each weight over the sifted box. Since each weight is
bounded above by an absolute constant, a positive limiting
lower margin suffices. The lower term and each marked charge
are given in the sieve conventions above. Multiplying those
units by the factor $L$ in the margin formulas gives $s f_0(s)$
for a unit lower term, $s=L/z$. At $x\in[z,L-z]$ the corresponding
charge for a penalty $w(x)$ is $s w(x)F_0((L-x)/z)\,dx/x$.
On $[L-z,L)$ it is $Lw(x)\,dx/(x(L-x))$.
Expanding the convolutions as in Wall A below, the first range
charges each even simplex by the total penalties on its parts.
All bounds are taken at limiting $L=2.5$ and persist for a small
fixed level reduction.

1. **P1 (Roughness).** Weight survivors sifted to $z = 1.0382$ by $W = 1 - \lambda \sum_{P \mid F} (1 - x_P / y)_+$ with $y = 2.23$, $\lambda = 0.618$. Every mark of degree $x \in [z, y)$ uses level $L - x$ sifted to $\min(z, L - x)$, keeping the upper sieve on its first branch $F_0(u) = 1/u$ ($u \in [1, 3]$) and splicing $[z, L - z]$ and $[L - z, y)$ into the single exact integral
   $$
   I(z, y, L) = \int_z^y \frac{L(1 - x/y)}{x(L - x)}\,dx = \log\frac{y}{z} + \left(\frac{L}{y} - 1\right)\log\frac{L - y}{L - z}.
   $$
   For both P1 and P2 the ordinary deficit in the original
   units is at most
   $$
   \frac{\lambda[U(y/z)-(L/y-1)D((L-z)/(L-y))]-D((L-z)/z)}{L}.
   $$
   Substitution gives $<.001563704<\Sigma_A$ for P1.
   For positive weight any $j$ factors have sum $>y(j-1/\lambda)$
   since dropping the positive parts only decreases the charge.
   Seven or more factors would pay at least
   $\lambda(7-(12+1/d)/y)>1$ for large $d$.
   With five factors the four smallest force
   $\max x_i<12+1/d-y(4-1/\lambda)<6.69$.

2. **P2 (Pair floor).** Take the same weight with $z=.625$,
   $y=1.90$, $\lambda=1.465$. The upper arguments are still at
   most three. The deficit bound is $<.001248277<\Sigma_B$.
   Again $\lambda(7-(12+1/d)/y)>1$ for large $d$. The subset
   inequality gives the pair and triple bounds, and on quintuples
   $12+1/d-y(4-1/\lambda)<5.697$ for large $d$.

3. **P3 (Second-smallest factor and pair bound).** Take $z = 0.560$ ($s = 125/28$), $b = 1.94004$, and $W = 1 - \frac{1}{2}\#\{P \mid F : x_P < b\}$. On $[z, L - z]$ the even-partition formula gives lower term $s(H_2 + H_4)$ against charge $s(H_2 + 2 H_4)$, leaving $-s H_4(s)$. By the secant bound at $u = 13/28$, $s H_4 \le 0.002026$. The smaller-cutoff tail on $[L - z, b] = [1.940, 1.94004]$ costs at most $(b - (L - z)) L / (2 b (L - b)) < 0.00004603$. Against $2.5 \, \Sigma_C > 0.00210043$ (Lean `sheaf_018_gain`, using exact bin endpoint $z = 224/400$), the rational margin is $> +0.0000284 > 0$. Positive weight allows at most one factor $< b$, so $z + 6 b = 12.20024 > 12$ excludes $\Omega \ge 7$, every pair exceeds $2.50004$, every triple exceeds $4.44008$, and every quintuple has maximum $< 12+1/d - z - 3 b = 5.61988+1/d < 5.62$.

4. **P4 (Early cutoff).** Take $z = 0.44$, $b = 2.0204$, $s = 125/22 < 6$, and $W = 1 - \frac{1}{2}\#\{P \mid F : x_P < b\}$. Since $s < 6$, the full charge through $L - z = 2.06$ leaves $-s H_4(s)$. Stopping early at $b < L - z$ refunds $\frac{1}{2}\int_b^{L-z} \frac{L}{x(L - x)}\,dx = \frac{1}{2}\log R$ with $R = (L - z)(L - b)/(z b)$, exact because $(L - x)/z \in [1, 1.09] \subset [1, 3]$. By the secant bound and Lean's `log_lower` ($\frac{1}{2}\log R \ge (R - 1)/(R + 1)$),
   $$
   s H_4 < .05252 < .05274 < \frac{R-1}{R+1}\le\tfrac12\log R.
   $$
   At most one factor lies below $b$, $z + 6 b = 12.5624 > 12$ excludes $\Omega \ge 7$, every triple exceeds $4.4808$, and every quintuple has maximum $< 12+1/d - z - 3 b = 5.4988+1/d < 5.50$.

5. **P5 (Median above mean, ordinary sieve alone).** Take $z = 5/16$, $b = 2.426$, $s = 8$, and $W = 1 - \frac{1}{3}\#\{P \mid F : x_P < b\}$. Since $H_8(8) = 0$, three times the ordinary margin after multiplication by $L$ is
   $$
   s H_2 - s H_4 - 3 s H_6 - \int_{L - z}^b \frac{L}{x(L - x)}\,dx
   = \log\frac{49 \cdot 74}{2426} - s H_4 - 3 s H_6.
   $$
   Here $E[P] = 257/21$ on $u = 4$ ($5 \le P \le 16$) gives $s H_4 \le (8 \cdot 64 / 144)(21 - 257/21)/80 < 0.390$, the volume bound gives $3 s H_6 \le 3 \cdot 8 \cdot 32 / (720 \cdot 120 \cdot 3) < 0.003$, and `log_lower` gives $\log(3626/2426) \ge 2(3626 - 2426)/(3626 + 2426) > 0.396$ (margin $> 0.003$, Lean `photon_016_log_real`). Positive weight permits at most two primes below $b$, so $2 z + 5 b = 12.755 > 12$ excludes $\Omega \ge 7$, and every surviving quintuple has median degree $\ge 2.426 d$ (above the balanced mean $2.4 d$).

6. **P6 (Degree-deficit, ordinary sieve alone).** Take $z = 0.5$ ($s = 5$), $b = 2.45$, and $W = 2.75 - \sum_{P \mid F} (b - x_P)_+$. After multiplication by $L$ the lower term is $2.75(\log 4 + s H_4)$. The $H_2$ plus tail charge is $J = \int_{0.5}^{2.45} \frac{2.5(2.45 - x)}{x(2.5 - x)}\,dx = 2.45 \log(4.9) - 0.05 \log 40$. On $H_4(5)$, every part satisfies $x_i \le 2.5 - 3(0.5) = 1.0 < b$, so the $H_4$ charge is exactly $(4 b - L) s H_4 = 7.30 s H_4$. Using $\log 40 > 5 \log 2$, the volume bound $s H_4 \le 5/288$, $\log 2 \ge 2/3 + 2/81$, and $\log(49/40) \le (9/80)(1 + 40/49)$ (Lean `log_two_lower`, `log_upper`, `vl_022_margin`),
   $$
   2.75 \log 4 - J - 4.55 s H_4 > 0.85 \log 2 - 2.45 \log\frac{49}{40} - 4.55 \cdot \frac{5}{288} > 0.007.
   $$
   Positive weight forces any $j$ factors past $j b - 2.75$, giving $14.40 > 12$ for $j = 7$ (killing $\Omega \ge 7$), $> 4.60$ for $j = 3$, and $> 7.05$ for $j = 4$, whence every surviving quintuple has maximum factor $< 4.95 + 1/d < 4.951$ (Lean `vl_022_counts`).

---

## Wall A. The price of excluding pairs

Fix $s=L/z>2$ and $L\le B<L+z$. Consider nonnegative measurable
penalties $w$ on $[z,L)$, with no monotonicity assumption.
A pair passes the exclusion test if $w(x)+w(y)\ge1$. We price
formal pairs, including equal degrees, in units where the
ordinary lower term is $s f_0(s)$. Put
$$
q(x)=\frac{s}{x}F_0((L-x)/z),\quad
c(x)=\frac{L}{x(L-x)},\quad C(t)=\int_z^t q(x)\,dx.
$$
Use the smaller-cutoff extension below argument one. Write
$J=\int_z^L w(x)q(x)\,dx$, allowing infinite charge.

**Proposition A.** If all pairs of sum at most $L$ pass, then
$$
J-s f_0(s)\ge E(s):=
s\sum_{k\ge4,\,k\ {\rm even}}(k/2-1)H_k(s).
$$
If pairs of sum exactly $B$ also pass, the right side increases
to $E(s)+\log(B/(2L-B))$. Thus a strictly positive net margin
with extra gain $G$ requires
$G>E(s)+\log(B/(2L-B))$, in particular
$B<L(1+\tanh(G/2))$.

Under the stronger test of **all sums at most $B$**, the exact
minimum of $J$ is
$$
\tfrac12\min_{z\le a\le B/2}\{C(a)+C(B-a)\}.
$$
It equals $s f_0(s)+E(s)+\log(B/(2L-B))$ precisely when
$B=L$ or $s\le4$.

*Proof.* Through $L-z$, substitute $x=zt$ and expand $F_0$.
By symmetry, marking one entry of $H_k$ with multiplicity $k$
gives the integral with $H_{k-1}$ in place of $F_0$. Thus each
even simplex $\sum t_i=s$, $t_i\ge1$ contributes $sH_k(s)$
weighted inside the integral by $\sum_i w(zt_i)$. Pairing its
entries gives weight at least $k/2$, proving the first bound.

Keep this argument for $k\ge4$. The $k=2$ kernel together with
the smaller-cutoff tail is $c$ on $[z,L)$. For $z\le x\le B/2$,
$$
x(L-x)-(B-x)(L-B+x)=(B-2x)(B-L)\ge0.
$$
Hence $c(B-x)\ge c(x)$. Pairing through $B-z$ costs at least
$\int_z^{B/2}c(x)\,dx=sH_2(s)+\log(B/(2L-B))$.

For the exact minimum, truncate $w$ at one. Equal pairs force
$w\ge1/2$ through $B/2$. For $1/2<u<1$ let $a$ be the infimum
of $x\in[z,B/2]$ with $w(x)<u$, defaulting to $B/2$.
Then $w\ge u$ below $a$ and $w\ge1-u$ below $B-a$, the latter
by pairing with points approaching $a$ or using the half bound
in the default case. Integrate the two superlevel measures
against $du$ to obtain the stated lower bound. A minimizing cut
exists by continuity. Charge one below it, half on $[a,B-a]$
and zero above to attain the bound. This proof works for any
positive locally integrable density in place of $q$.

For $B=L$ take $a=z$ and for $s\le4$ take $a=B/2$ to attain
the simpler bound. Otherwise strict comparison of the $c$
terms forces unit weight almost everywhere below $B/2$ for
equality. A neighborhood of the equal partition in $H_4$
then pays four instead of two, a contradiction.

### What S1 buys at the P3 cutoff

Fix $L=2.5,z=.56,B=L+e$. Use only the limiting improvements
from S1. The greatest margin under the all-sums test changes
sign at a unique excess in
$$
.0000967<e_*<.000097.
$$
The ceiling applies only to this continuum estimate at fixed
$z$. It imposes no upper bound on actual factor degrees.

Write $R(x)=L G(x,w_{\rm S1}(x))$ on $[.5,1]$ for the saving
at the cutoff of S1 and set it to zero elsewhere. The saving
through $z$ is fixed. Above $z$ minimize the charge with density
$q-R$. For the bins $[a_j,b_j]$ of S2, form
$$
r_j=\left\lceil10^9 L
\frac{Q(5-2b_j)-P(\min(5,(16/a_j-7)/3))}{a_j(8-3a_j)}
\right\rceil.
$$
By monotonicity $10^9 R\le r_j$ throughout each bin. Direct
rational evaluation on $225\le j\le400$ gives maximum $11536082$
and sum $1507084983$. Hence $R<.011537$ there,
$\int_z^1 R<.003768$, and $q-R\ge c-R>0$.

For $0\le e\le.00013$ the unique minimizing cut is $a=z$.
Indeed the derivative of twice the cut charge on $[z,B/2]$ is
almost everywhere
$$
c(a)-c(B-a)+(s/a)H_3((L-a)/z)-R(a).
$$
The first difference is at least $-4e$ by symmetry and
$c'(x)=(L-x)^{-2}-x^{-2}<4$ through $B-z$. For $z\le a\le.70$
write $u=(L-a)/z$. The threefold simplex has volume
$(u-3)^2/2$ and product at most $(u/3)^3<1.55$, so
$$
(s/a)H_3(u)\ge 6(u-3)^2/(12\cdot1.55)>.0148.
$$
This dominates $.011537+4e$. The integral of the quadratic
lower bound from $z$ to $.70$ is $283/52080$, exceeding the
entire possible loss $.003768+4e(.691)$. This proves the claim,
also with $R$ set to zero.

For $x>z$ the half step through $L-z+e$ agrees at $e=.00004$
with P3 up to an endpoint. Its optimized net margin is
$$
G_*-sH_4(s)-\tfrac12\int_{L-z}^{L-z+e}c(x)\,dx,\qquad
G_*=\int_{.5}^z R+\tfrac12\int_z^1 R.
$$
For reproducibility we give the arithmetic bracketing its zero.

1. Use midpoint panels of width $1/2200$ on $[.5,1]$.
   Both $z$ and the kink $8/11$ are panel endpoints. In S1
   bound the difference of $F_0$ values by $P-Q$ and $Q-P$
   at the respective arguments. Round $10^{12}R$ outward to
   integers at each midpoint and double the integers below $z$.
   The lower and upper totals are $9400159580303$ and
   $9400202625400$. Divide by $4400\cdot10^{12}$.
   On each piece $|R''|<32$. Indeed $F_0,|F_0'|,|F_0''|$
   on $(3,5)$ are bounded by $1/3,1/9,1/4$ by monotonicity,
   the delay equation and $0\le f_0'(t)\le1/2$ on $(2,4)$.
   The second argument has derivatives bounded by $10.1,28$,
   and $L/(x(8-3x))$ and its first two derivatives are bounded
   in absolute value by $.77,1.2,5.1$. The product rule gives
   the claim. Allowing midpoint error $32(.28)/(24\cdot2200^2)$
   gives $.0021363227<G_*<.0021364869$.
2. In the simplex notation preceding Theorem P, put
   $u=s-4$ and $V=\operatorname{Var}(P)$. Integrating each monomial of the squared product gives
   $$
   V+M^2=\sum_{j=0}^8 [t^j](1+2t+2t^2)^4\,6u^j/(j+3)!.
   $$
   In $\mathbb E(1/P)=1/M+\mathbb E((P-M)^2/P)/M^2$ the
   correction lies between $V/(CM^2)$ and $V/(AM^2)$.
   Multiplying by $su^3/144$ gives
   $.0020249728<sH_4(s)<.0020249813$.
3. The tail lies between $e\,c(1.94)/2$ and $e\,c(1.94+e)/2$.
   Thus total cost including $sH_4$ is below $.0021362570$
   at $.0000967$ and above $.0021365799$ at $.000097$.
   The margin decreases strictly for $0\le e\le.00013$.
   Larger floors cannot restore positivity by nesting.

## Wall B. What the divisor data leave undetermined

Let $\nu$ be uniform on the squarefree reflected box. A split
$X$-prime $P$ with root $\beta$ has two orientations, the two
choices of $\alpha$ in the same residue field with
$\alpha^2=\beta$. Each gives a different $T$-prime of the same
degree, the minimal polynomial of $\alpha$. For the genuine
polynomial the choice is $\alpha=-1/h(\beta)$ when $P\mid F$.
An oriented hit means divisibility by the chosen $T$-prime.
Write $\gamma(D)=\prod_{P\mid D}g_P$ for squarefree $D$ and
$\gamma_o(D)=2^{-\omega(D)}\gamma(D)$ for any specified orientations.

**Proposition B.** There is a law on monic squarefree $g(T)$ of
degree $n=12d+1$, constant term one, with distinct full-degree
projections under $\alpha\mapsto\alpha^2$, and odd factor count
at least five everywhere. For every fixed $\delta>0$ the hit
probabilities for oriented $D$ of degree $\le(3-\delta)d$ are
$$\gamma_o(D)(1+O(3^{-c_\delta d}))$$
uniformly, with $c_\delta>0$. Unoriented hits obey the same
estimate with $\gamma(D)$. Even a residue identifying every member
of the reflected box can have exactly its law under $\nu$ (B2).
There is also a longer observation with exponentially small
marginal errors, for which we assert only summed absolute
divisor accuracy (B1).

Here and below the samples are formal patterns. We do not
impose the reflected polynomial identity on $g$. For example,
let a linear combination of these divisor indicators through degree $(3-\delta)d$ with
coefficients bounded by $3^{o(d)}$ minorize
$1_{\Omega\le3}$ on all such formal patterns of odd parity.
Its main term obtained by replacing indicators by their local
densities is at most exponentially small. Indeed its expectation
on our samples is nonpositive and $\sum_{\deg D\le3d}\gamma(D)=O(d)$
over squarefree $D$ by the Euler product below. Summing over
orientations gives the same bound. This argument does not
apply to a minorant proved only on actual box members.

### The even core

Set $h_P=g_P/(1-g_P)$ and extend these odds multiplicatively
to squarefree products. Draw a monic squarefree $C(X)$ of degree
$3d$ with even factor count, with mass proportional to
$\prod_{P\mid C}h_P$. Orient its primes independently and
uniformly. Since $c_X=0$ the lifted primes have nonzero
constant term. Write $B(T)$ for their product after lifting and
$\mu$ for its law. Each factor has degree strictly below $3d$.
We will append three $T$-primes of degrees $3d,3d,3d+1$.
These give the stated degree and parity, and none enters a
divisor counted in the proposition.

For completeness put
$$E_\pm(z)=\prod_P(1\pm h_P z^{\deg P}).$$
Since $h_P=c_P/p+O(p^{-2})$, the plus product equals
$K_+(z)/(1-z)$ and the minus product equals $(1-z)K_-(z)$,
with both $K_\pm$ analytic for $|z|<\sqrt3$ and $K_+(1)>0$.
Indeed extract the zeta factor and the quadratic $L$-factor
of $(X/P)$ at $z/3$, or their inverses. The quadratic factor
is one by summing the character of the signed constant term
in each positive degree. The prime $X$ requires just a finite
correction. The remaining local errors converge absolutely
on compact subdisks. The same argument with $g_P$ proves
the preceding $O(d)$ bound.

Omit the primes of $D$ before factoring. On any fixed circle
$1<R<\sqrt3$ the analytic factors now cost $3^{o(d)}$
uniformly, since the omitted places contribute bounded zeta
and quadratic corrections each and $\omega(D)=o(d)$. This
avoids dividing by an Euler factor at one of its zeros.
Extract degree $3d-\deg D$ from half the sum of the omitted
plus product and $(-1)^{\omega(D)}$ times the omitted minus
product. The coefficient is
$$
\frac{K_+(1)}2\prod_{P\mid D}(1+h_P)^{-1}
+O(3^{o(d)}R^{-(3d-\deg D)}).
$$
Multiply by $\prod_{P\mid D}h_P$ and normalize by the
$D=1$ coefficient. This proves the relative estimate on
positive support, since $\prod_{P\mid D}(1+h_P)=3^{o(d)}$.
Zero densities give no hits. Orientation supplies the factor
$2^{-\omega(D)}$. Also $\max_B\mu(B)\le3^{-3d+o(d)}$ by
the same divisor bound. The squarefree box count gives
$\max_{f_*}\nu(f_*)\ll3^{-3d}$.

### One coupling for all short factor lists

Fix $0<\epsilon<1/2$, $M=\epsilon d/2$. Let $H_j$ record
all oriented hits of degree at most $j$. For
$1\le j\le M/32$, set $s=M/(16j)$. We construct one
coupling of $B,f_*$ under which
$$
\Pr(H_j(B)\ne H_j(f_*))
\ll \exp(-c s\log s)+\exp(-c d) \tag{B.1}
$$
at every such $j$, for a constant $c>0$ depending on
$\epsilon$. In particular the mismatch tends to zero for
every $j=o(d)$.

Compare each law to independent primes with hit probabilities
$g_P$ and uniform orientations conditional on a hit. Through
total degree $M$ the summed absolute errors in oriented
subset probabilities are exponentially small by the core
calculation and the ordinary distribution estimate for the
squarefree box. We require only this short range here.

Fix an exact list $H$ of total degree $\le M/2$. Require
its hits, then exclude all other underlying primes in blocks
$(j/2^{i+1},j/2^i]$, $i\ge0$, omitting empty blocks.
Let $I_i$ indicate no such hit and $U_i,L_i$ be the
inclusion-exclusion sums through orders $m_i=2\lceil s+i\rceil$
and $m_i-1$ respectively. Since $L_i\le I_i\le U_i$ and
$I_i\ge0$, telescoping gives
$$
\prod_i U_i-\sum_i(U_i-L_i)\prod_{k\ne i}U_k
\le\prod_i I_i\le\prod_i U_i.
$$
The lower polynomials may be negative. The additional degree
is at most $(4s+8)j\le M/2$. Summed over $H$, the expanded
coefficients at each oriented divisor cost $3^{o(d)}$ since
we choose only the subset belonging to $H$ and at most one
distinguished block. Thus replacing either law by the
independent law in the brackets costs exponentially little
in total.

For the independent law each block has expected hit count at
most a constant $K_0$ by $\sum_{\deg P=l}g_P\ll1/l$.
Its no-hit probability is bounded below uniformly since
$\sup_P g_P<1$. The expected gap $U_i-L_i$ is at most
$K_0^{m_i}/m_i!$. Independence across blocks now bounds the
relative bracket width by $O(\exp(-c s\log s))$, by summing
these factorial tails and bounding the product of the upper
to exact probability ratios by the exponential of their
summed excesses. The independent chance that $\deg H_j>M/2$
is also this small. Indeed
$$
\mathbb E s^{\deg H_j/j}
\le\exp\left(\sum_{\deg P\le j}g_P(s^{\deg P/j}-1)\right)
\le\exp(O(s))
$$
by convexity on $[0,1]$, against $s^{8s}$ on overflow.
Summing the list estimates and using total mass one bounds
both actual overflow probabilities and the discrepancy of
the ordinary list masses by the right side of (B.1).

Reveal the hits one degree at a time to depth $\lfloor M/32\rfloor$.
When the total first exceeds $M/2$, use one overflow child
of that node and stop that path. There are at most
$3^{M/2+o(d)}$ nodes by counting oriented products of degree
$\le M/2$ and possible depths. Pair the two laws from leaves
to root. At a node of masses $p,q$ whose descendants have
paired mass $a$, pair $\min(p-a,q-a)$ more, drawing each
side independently from its normalized residual law there.
Skip zero amounts. The total paired inside this node is
$\min(p,q)$, and the root exhausts both laws. The sum of
these minima at ordinary depth-$j$ nodes proves (B.1).
Each component of mass $w>0$ is a product of two probability
laws whose atoms are bounded by $3^{-3d+o(d)}/w$.

### Completing the product

Use the group $G$ of unit residues modulo $TJ(T)$, optionally
times the group of the first $\ell$ coefficients below the
monic lead, with multiplication of reversed polynomials
modulo $Z^{\ell+1}$. Here $J$ is irreducible, $J\ne T$,
and $\deg J+\ell=O(d)$. Denote this observation by $[\,\cdot\,]$.
Require the appended primes to be units, to retain full
degree upon squaring their roots and to have distinct
projections. Let $\rho$ be the observation law of their
product under uniform independent draws conditioned as above.

We use the Riemann hypothesis for Hayes characters over the
rational function field (see Hayes, or Effinger and Hayes).
The polynomials are monic, with finite modulus $TJ$ and $\ell$
digits below the leading term. For each nonprincipal character the prime average
in degree $a=3d$ or $3d+1$ is $O(d\,3^{-a/2})$. Indeed
the nontrivial character $L$-polynomial has degree
$O(\deg J+\ell+1)$ and inverse roots of modulus at most
$\sqrt3$. Its logarithmic derivative bounds the prime-power
sum by $O(d\,3^{a/2})$. Proper powers cost $O(a3^{a/2})$
and the degree-weighted prime count is asymptotic to $3^a$.
Degree loss under squaring can only be by a factor two,
excluding at most $O(3^{a/2})$ roots. Conditioning the first
two draws on distinct projections changes their product
average by $O(d3^{-3d})$ since each projection has at most
two lifts. The third draw is independent. Hence
$$
\max_{\chi\ne1}|\mathbb E_\rho\chi|\ll d^3 3^{-9d/2}.
\tag{B.2}
$$

**B1. Longer observation, trimmed law.** Take $\ell=6d$ and
$J$ of odd degree $a=(1.5-\epsilon)d+O(1)$.
The leading window identifies $B$. For
$$f_*=1+T U(T^6)^2+T^3 V(T^6)$$
it determines monic $U$ recursively by division by two and
the coefficients of $V$ of indices $\ge d$. At a root $\alpha$
of $J$, $\alpha^6$ still has degree $a$ by oddness and
Frobenius. Thus the residue identifies the remaining $V$
since $a>d$. The event $J\mid f_*$ costs $O(3^{-a})$
by uniform evaluation of unrestricted $V$ before conditioning.
The event $J\mid B$ costs at most $3^{-a+o(d)}$ by the core
estimate since squaring its roots retains degree $a$.
Remove these atoms on each side and renormalize before the
tree construction. The small-list comparison still holds
since each discarded sample has only $3^{o(d)}$ divisors.

For fixed $C_0>0$ keep only components paired inside ordinary
nodes at depth $j_0=\lfloor C_0\log_3 d\rfloor$ or their
descendants. This costs exponentially little by the depth
estimate. In each retained component multiply the pair mass by
$$|G|\rho([f_*]/[B]).$$
For a positive weight draw the three primes conditionally at
that ratio, so the completed $g$ has $[g]=[f_*]$, including
$g(0)=1$. Normalize once at the end.

To bound the change, let $\mu_i,\nu_i$ be the two normalized
component laws. Against any product of two tests bounded
by one the absolute change before normalization is at most
$$
w_i\max_{\chi\ne1}|\mathbb E_\rho\chi|
\,|G|\,\|\mu_i\|_2\|\nu_i\|_2
\le 3^{a-1.5d+o(d)}.
$$
Indeed expand the multiplier in characters, remove the
constant term and apply Cauchy-Schwarz and Parseval. Both
observation maps are injective, so the counting norms are
at most $3^{-3d/2+o(d)}/\sqrt{w_i}$. Summing over components
costs at most $3^{M/2+o(d)}$, leaving exponential saving.
This controls the total, each marginal in total variation,
and every sum of component masses. Therefore (B.1) persists
by counting components paired within depth-$j$ nodes. We
have exact agreement through $j_0$ on the support. The core
marginal error gives exponentially small **summed absolute**
divisor error through $(3-\delta)d$ by divisor multiplicity.

**B2. Single residue, exact law.** Take $\ell=0$ and
$m=\lceil4.25d\rceil$. Choose a degree-$m$ irreducible $J$
dividing no nonzero polynomial in the span of
$$1,\quad T^{12d+1},\quad T^{6i+1},\quad T^{6i+3}
\qquad(0\le i<2d).$$
For large $d$ each such polynomial excludes at most two
candidates since $3m>n$. There are at most $3^{4d+2}$
polynomials against $\sim3^m/m$ candidates. Reduction modulo
$J$ therefore separates the entire span for a suitable choice.
Every genuine member is a unit modulo $TJ$, as is every
lifted core since $m>3d$.

By (B.2) and Fourier inversion at every ratio $x$,
$$|G|\rho(x)=1+O(3^{-d/4+o(d)}).$$
Thus every pair $(B,f_*)$ admits a completion. Choose one
per pair with no reweighting. **Any** input coupling survives
exactly. In particular the untrimmed tree gives (B.1), exact
input marginals and the pointwise relative estimates of
Proposition B. Here even logarithmic agreement may have
exponentially rare exceptions.

The distinction is essential. Even in B2, asking whether
$g$ lies in the displayed span would force $g=f_*$ on a
positive answer. Matching the observation law does not
enforce that algebraic constraint.

## Wall C. Independence over a variable target

**Proposition C.** Outside $o(3^{3d}/d)$ members of the full
box, the following holds simultaneously for every finite set
$S\subset\overline{\mathbb F}_3$ of distinct constants. The
splitting fields of
$$
f(T)+c-Z,\qquad c\in S,
$$
over $K(Z)$ have joint group $\prod_{c\in S}A_n$ for every
constant field $\mathbb F_3(S)\subseteq K\subseteq
\overline{\mathbb F}_3$. In particular this holds on deleting
a negligible set from each population above. Nevertheless at
every $Z=z\in\mathbb F_3$, among the three shifts by base-field
constants one polynomial has a root at zero and the other two
have identical factor degrees.

**Primitivity.** First exclude polynomial compositions, including
over the algebraic closure. For $n=ab$ with $a,b>1$, normalize
the degree-$b$ inner polynomial to be monic with constant term
zero. The outer polynomial is then monic. The next $b-1$
coefficients below the leading term of $f$ recover the inner
coefficients successively, since the multiplier $a$ is a unit
and the lower outer terms start at degree at most $n-b$.
Subtracting powers of the inner recovers the outer. Both
therefore descend to $\mathbb F_3$. Since $(n,6)=1$, we have
$a,b\ge5$ and $(a-5)(b-5)\ge0$. Counting even unnormalized
pairs gives at most
$$
\sum_{ab=n,\ a,b>1}3^{a+b+2}\le n3^{n/5+7}=o(3^{3d}/d).
$$
Over algebraically closed constants the remaining covers have
primitive monodromy. Indeed a nontrivial block system would give
a proper intermediate field between the target and root fields.
By Luroth's theorem this is rational. Moving its unique place
above infinity to infinity makes both maps polynomials, since
the original map has only one pole.

**One isolated branch point.** Except with probability at most
$\exp(-\sqrt d+O(\log d))$, $U$ has a prime factor $P$ of
degree $k>\sqrt d$. To see this, evaluate
$\prod_{\deg Q\le\sqrt d}(1-t^{\deg Q})^{-1}$ at
$t=(1+1/\sqrt d)/3$. Its log is $O(\log d)$ by
$j\pi_3(j)\le3^j$. Bound the degree-$d$ coefficient by
$t^{-d}$ times the product and divide by $3^d$.

Fix such a $P$ given $U$, a root $\beta$, and $\alpha^2=\beta$.
Write $f=1+TU(T^2)^6+(TV(T^2))^3$. The middle term vanishes to
order at least six at $\alpha$. Thus the ramification index is
three unless $V(\beta)+2\beta V'(\beta)=0$. This exception has
probability $3^{-k}$ because $V\bmod P^2$ is uniform and the
value and derivative map is bijective by separability.

All finite critical points are roots of $U(T^2)$. To isolate
the critical value at $\alpha$ we must avoid
$$
\alpha V(\beta)=\alpha' V((\alpha')^2)
$$
for each other critical point $\alpha'$. Over another prime
of $U$ this costs $3^{-k}$ by CRT. Over $P$ the right side is
$\alpha' x^{3^j}$ with $x=V(\beta)$ uniform in
$\mathbb F_{3^k}$ and $0\le j<k$. At $j=0$ the opposite sign forces
$x=0$. Otherwise ratios of nonzero solutions lie in
$\mathbb F_{3^{\gcd(j,k)}}$, so the probability is at most
$3^{-k/2}$. Total failure is $O(d3^{-k/2})$.

At this branch value all other sheets are unramified. Over
algebraically closed constants inertia fixes them and acts
transitively on the three sheets at the ramified point.
It therefore contains a 3-cycle, including in characteristic
three. Jordan's theorem on primitive groups containing a prime
cycle gives $A_n$ as a subgroup since $3\le n-3$ (see Dixon
and Mortimer, Section 3.3). On the other
hand the discriminant in $T$ is
$\operatorname{Res}_T(f+c-Z,U(T^2))^6$, already a square over
the ground field. Each individual group is exactly $A_n$.

**Distinct shifts.** Work first over algebraically closed
constants. Two shifted splitting fields are disjoint or equal
by simplicity of $A_n$. Equality would identify their natural
actions up to an automorphism of $A_n$. For $n\ge13$ every
such automorphism comes from $S_n$, so the point stabilizers
correspond up to conjugacy and the root fields are isomorphic
over the target. An isomorphism must preserve the unique pole.
It would give $f(aT+b)=f(T)+c$ with $a,c\ne0$. For $a\ne1$
evaluate at the fixed point. For $a=1$ we need $b\ne0$, and
the difference has nonzero coefficient $nb$ in degree $n-1$.
Both are impossible.

Induct on the number of shifts. A common nontrivial quotient
of the preceding product and the next simple group would be
$A_n$. Any surjection from the product to $A_n$ factors through
one coordinate, since the images of the factors are commuting
normal subgroups. That would repeat a splitting field. This
proves the geometric product, and the discriminants leave no
room for a larger arithmetic group.

Finally at $Z=z$ the shifts $c=z-1,z,z+1$ give $f-1,f,f+1$.
The first vanishes at zero and $f+1=-f(-T)$. Thus even full
product monodromy cannot justify independent sampling at the
prescribed rational target.

## Scope of formal verification

The analytic and probabilistic arguments above are paper proofs.
The following list records relevant checks in the conference's
`Round09/Island1.lean` unless specified otherwise.
Kernel evaluation certifies the stated
arithmetic expressions. Identifying them with sieve estimates
requires the arguments above.

| Passage | Checked component |
| --- | --- |
| S2 | Lower bounds `sumA_lower`, `sumB_lower`, `sheaf_018_gain` for the rational sums |
| P1 | General `subset_floor` and limiting seven-factor inequality `photon_003_seven` |
| P2 | `pop2_seven`, `pop2_pair`, `pop2_triple`, `pop2_largest`, `pop2_gain` |
| P3, P4 | Numerical secant bounds, tail or refund comparisons and factor thresholds, including `sheaf_018_margin`, `sheaf_018_h4`, `sheaf_018_tail`, `sheaf_018_structure`, `afterglow_019_seven`, `afterglow_019_largest`, `afterglow_019_h4`, `afterglow_019_R` and `log_lower` |
| P5 | Chord inequality, arithmetic after inserting simplex moments, log lower bound `photon_016_log_real` and margin |
| P6 | `log_two_lower`, `log_upper`, `vl_022_margin`, `vl_022_counts` |
| Wall A | `pair_symmetry`, `pair_cost_comparison` and the exponential form `pair_price_exp_form` |
| Round 10 (`Round10/Island1.lean`) | Bonferroni telescoping and bracket allowing negative lower terms, binary tree min-pairing identity, B2 degree and forbidden-count inequalities for $d\ge25$, and three P1 arithmetic checks |
| Wall C | Composition exponent `composition_split` and affine shift exclusions `shift_fixed_point`, `shift_one_impossible` |

The P1 and P2 log margins, the roughness corollary, simplex
integration, bracketing of the sieve functions, S1, distribution
theorem, Wall B and monodromy proof have no end-to-end Lean
verification here. In particular the Wall A optimization and
quadrature, the span count, prime counts, general tree coupling,
probability and Fourier estimates are paper arguments.

## References

- M. Car, *Le theoreme de Chen pour F_q[X]*, Dissertationes
  Mathematicae 223 (1984), 1-54.
- J. D. Dixon and B. Mortimer, *Permutation Groups*, Graduate
  Texts in Mathematics 163, Springer, 1996.
- G. W. Effinger and D. R. Hayes, *Additive Number Theory of
  Polynomials Over a Finite Field*, Clarendon Press, 1991.
- J. Friedlander and H. Iwaniec, *Opera de Cribro*, American
  Mathematical Society Colloquium Publications 57, 2010.
- D. R. Hayes, "The distribution of irreducibles in GF[q, x]",
  Transactions of the American Mathematical Society 117 (1965),
  101-127.
