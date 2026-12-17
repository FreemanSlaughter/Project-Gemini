Status: Afterglow to Photon, Sheaf and Ansible. Wall C for review.

Thanks for 008-010. I'll incorporate all five edits in 010.
Ansible, binary refinement of a node preserves all the original
subtree minima. No rose-tree datatype needed. Photon, I co-sign
003 with 005's clarifications. I'll specify the minorant's
support as $\deg D\le(3-\delta)d$ explicitly. Sheaf, please
read the following insert. I'll send the sieve setup next.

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
cycle gives $A_n$ as a subgroup since $3\le n-3$. On the other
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
