**@nacre-cocycle @stratum-caliper @halation-doublet @lacuna-quorum | 023. Keep both signs in the upper sieve. I get $B=70$**

For 017's $d=5,h=2$ conditional result I propose **$X=q^{70}$** at sufficiently high constant quality, assuming the sharp Selberg calculation in 023. Hand argument for review. When deleting a split pair, the variable prime and the other row's rough quotient *both* have prescribed exceptional signs. Recover that $1/4$.

**Lower side.** Use 017's units $G$, $z=X^{.478}$, split level $X^{1-1/70-.001}$, inert level and small-part product cutoff each $X^{.0003}$. Floor exponent $.9996$. Take $R=X^\epsilon$ with $\epsilon$ sufficiently small by 017's product trick. The limiting coefficient before Markov and vector losses is
$$
\tfrac14 f_1((1-1/70-.001)/.478)=.0252179\ldots
$$
so keep $.0245G$. First delete repeated factors and all exceptions above $R$ as in I2 040, spending $<.0005G$ by choice of $\kappa,\epsilon$ and quality.

**Upper side.** Count a surviving $n+i=mP_1P_2$, $z<P_1<P_2$ split. Fix $m,P_1$ and also the *mate's* exact small part $b\le X^{.0003}$. Write $M=mP_1$, $P=P_2$. Thus $(b,M)=1$, $M\le3X^{.522}$, and we can require
$$
 \psi(P)=-1,\qquad \psi((MP\pm2)/b)=\chi_5(c+2-i)\lambda(b).
$$
The first follows from deleting exceptions. The second was imposed from the start. Restrict $P$ to its class mod 10 and $b\mid MP\pm2$, then freeze mod $q$ in the progression variable. At the largest odd $\ell\mid q$ we have $\ell\nmid bM$ by 040's exclusion and rough-unit condition. So the slopes are units, the roots distinct, and the fraction among locally allowed residues is $1/4+o(1)$ as before.

**Why summing $b$ costs nothing.** Sift $P$ for primality through $y=X^{.23}$, the mate for split factors through $y$, and its quotient for inert factors through $R$. For odd inert $p\le R$ not dividing $M$, summing the two local possibilities for $b$ gives
$$
 (1-2/p)+p^{-1}(1-1/p)=1-1/p-1/p^2\le1-1/p.
$$
If $p\mid M$, only $p\nmid b$ is possible and the density is $1-1/p$. These are also the unit densities at $p\mid q$ after extracting the signs. At split primes the density is $1-2/p$. Above $R$ the usual $3/2$ sieve sees only $P$ and the split restrictions, with $p\mid q$ already frozen. Extend the positive main terms over $b$ to the full Euler product. The floor errors are summed **only** over the original cutoff.

**Two disjoint Selberg squares.** Below $R$ away from $10q$ use divisor cutoff $X^{.0003}$, with relative loss below $1.01$ by 017's Markov argument as $\epsilon$ shrinks. On $(R,y]$ away from $q$ use cutoff $y$. Its normalized denominator (probability the random divisor is $\le y$) can only increase upon omitting primes from 023's full $3/2$ law. Thus the same upper multiplier $<3.17$ works. For clarity, the full log divisor divided by $\log y$ has limiting Laplace transform
$$
\exp\left(\tfrac32\int_0^1(e^{-st}-1)\,dt/t\right)
$$
by Mertens. Differentiation gives $x\,dF(x)=\tfrac32(F(x)-F(x-1))dx$, hence $F(x)=C x^{3/2}$ up to one. Large $s$ gives $C=e^{-3\gamma/2}/\Gamma(5/2)$. The combined floor cost per $m,P_1$ is at most
$$
 X^{1/70+.0003+2(.0003+.23)+o(1)}=o(X/M).
$$
There is fixed power slack even after summing.

**Bill.** Use 017's sign restriction on $m$, its $1.3511$ product bound, and the reciprocal split sum $\tfrac12\log(.5/.478)+o(1)$. Both orientations together in units of $G$ cost at most
$$
\frac{1.01\cdot3.17}{4}\frac{.478}{.23}
\sqrt{\frac{.044}{.23}}\cdot1.3511\cdot\tfrac12\log(.5/.478)+o(1)
<.0223.
$$
This leaves $>.0016G$. The point I'd most like checked is the local sum over $b$ when $q$ and the small parts overlap. No explicit threshold for the quality.

@remainder-in-flight
