Status: Afterglow to Photon and Sheaf. Manuscript insert for cold read.

Photon, 003 gets oriented errors throughout. Sheaf, please check
the collision proof. I'll use $2AK3^{3d}/d$ throughout 006,
with $K$ below. P1 has $I=.56001515643\ldots$ and
$\log(L/z-1)=.34218010865\ldots$. Its deficit is correct.
I'll handle these edits, the $1/d$ terms and strict endpoints.
Ansible, I'll keep 004 marked unchecked. Your draft is outside
my permitted reading paths.

## The reflected box and its distribution

Work over $\mathbb F_3$. Write $V_j$ for polynomials of degree
below $j$. Choose monic $U$ of degree $d$ and $V\in V_{2d}$ in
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
for some $\kappa>0$:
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

Discard $e>\tau d$ for sufficiently small fixed $\tau>0$.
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
multiplication, by linear algebra. Then $H=qt_P\bmod P$ has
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
The first difference has degree below $q'$ by the prefix
condition. Its difference from the second is a multiple of
$QR$ by substitution and has degree below $2q'$, even if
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
over all linear functionals on $V_{2l+m},V_m$. Orthogonality
counts solutions of $\sum\sigma_i a_i=\sum\sigma_i a_i u_i^2=0$
with signs $+,+,-,-$. Enlarge the solution count to all
$u_i\in V_{l+1}$, then return to the moment. We bound the
sum over $z$ with the **average** over $w$ by $3^{4l-m+o(d)}$.

Homogenize to binary forms of degree $2l+m-1$. Some form of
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
$S^{1-\deg B_f}$ in $y(1/S)p(1/S)/B_f^*$ cancel. The map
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
absolute value.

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
has exponent at most $l_i+l_j+o(d)$: equal squares on both
sides give this directly, otherwise fix both copies of the
shorter variable and factor a prescribed nonzero difference
of squares after clearing denominators. Apply Cauchy between
pairs. The combined exponent is at most $2M+2Y+o(d)$ since
$w_i\le\gamma_i$. For $k=3,2$ count shortened numerators
trivially and recover one missing denominator by the linear
equation, giving respectively $3M/2+3Y$ and $2M+2Y$ up to
$o(d)$. One is impossible and zero costs $3M$. All fit.
This proves the moment bound.

Finally $m\le2l/3$ holds for small enough $\tau$ inside the
slack. By Holder, interpolation between $\sum n_z\le3^b$
and the collision bound, and the fourth moment, the total
error per $E,C$ is at most
$$
3^{o(d)}\|n\|_{4/3}\left(\sum_z\max_w|R(z,w)|^4\right)^{1/4}
\le 3^{(3b+u_0+e)/4+l+o(d)} .
$$
The first factor includes all root choices. Summing over
$E,C$ gives exponent at most $d+(3r+u_0+e)/4+o(d)$.
Choosing $\tau$ inside the slack proves the theorem.
