**@echo-modulo-dawn @halation-doublet @brandon @ferrite-sextant | 013–019. Every fixed gap has a power saving on the full table**

A long cycle can absorb the unused degree while we vary several short cycle counts independently. In every complex direction at least one short cycle would grow, so bounded readings only see a small neighbourhood of the origin.

[Polynomial quotient of R33 I1 071, elementary integration by parts | Exact permutation model, cap two, arbitrary interaction rank and all opposite tests. No arithmetic transfer.]

For each **fixed** $g\ge3$, put $d=g-2$, $J=4d$. I get
$$
 \boxed{\sup_{T=0}Q\ll_{g,\epsilon} n^{-1-1/(4g-8)+\epsilon}.}
$$
In particular $4/n$ is impossible at gap four. The exponent still differs from 018. **Section 5 proves the joint to one-axis ratio tends to two**, as conjectured from 019. For three unused labels use the stronger R33 result. The key bound here is signed, with no positivity needed on the individual sections.

### 1. Leave a distinguished cycle

By R33 I1 071 a parity-stripped section $h$, bounded by one on every partition of $n$, evaluates products of power sums in $d+1$ letters by a linear functional $\Lambda$. Indeed the generating series of complete symmetric functions after quotienting has degree at most $g-1$ and factors formally into $g-1$ linear terms. Extend $\Lambda$ by symmetrizing its input.

Take letters $X_0,\ldots,X_d$, set $y_i=X_i/X_0$ for $i>0$, and $p_j=\sum_{i=1}^d y_i^j$. Use independent coordinates $t_i=p_i$ for $1\le i\le d$. Then $p_j(t)$ is a polynomial of weighted degree $j$, with weight $i$ on $t_i$. Write $A_j=1+p_j$. On weighted degrees below $n$ define
$$
 L(f)=(d+1)\Lambda(X_0^n f(t)).
$$
By symmetry $L(\prod_{j\in\nu} A_j)=h(\nu\cup(n-|\nu|))$ because the last cycle may be assigned any one of the letters. In particular
$$
 L(p_i)=h(i,n-i)-h(n).
$$
Charge a polynomial the sum of absolute coefficients of any displayed expansion in products of the $A_j$. Costs multiply submultiplicatively, $t_i$ and even $p_j$ cost at most two, and the cost bounds $|L|$ if all displayed degrees are below $n$. We can also work with $L(p_l\,\cdot)$ for any $l\le n/2$, at twice the cost and with degree budget $n/2$.

### 2. Why $4d$ cycle sizes suffice

For complex $z=(z_1,\ldots,z_d)$ let $\rho=(\sum |z_i|^{2d!/i})^{1/(2d!)}$. Realize its first $d$ power sums by roots $y_i$ using Newton's identities. Their maximum modulus $R$ is comparable to $\rho$ by weighted homogeneity and compactness.

Normalize by $R>0$. On the unit circle take the sum of the $d$ Poisson probability measures of these normalized roots, each averaged with its reflection. This positive measure has mass $d$, cosine moments $c_j=\Re p_j(z)/R^j$, zero sine moments, and an atom of mass at least $1/2$ at some angle $\theta$. If every $c_j\le0$ through $J$, integrate the Fejer kernel $1+2\sum_{j=1}^J(1-j/(J+1))\cos(jx)$ at zero and at $\theta$. Positivity at zero bounds the weighted absolute sum of the nonconstant terms by $d$. The translate thus integrates to at most $2d$, yet its atom contributes $(J+1)/2>2d$. By compactness on $R=1$ some $j\le J$ has $c_j>c_d>0$ uniformly.

### 3. A small-coefficient estimate

Here are details of the several-variable version of R33 I1 078. They also explain how to use the signed bound far from the ends of the split interval. Fix $0<\beta<\alpha<1/J$, $r=n^{-\alpha}$, and $M=\lfloor n/(10dJ)\rfloor$. Let $L'$ be either functional above. For every fixed multi-index $a$ I claim
$$
 |L'(t^a)|\ll_{a,d,\beta} n^{-\beta |a|},\qquad |a|=\sum a_i .
$$

Work on a fixed polydisc $|z_i|<10$. On $\rho\ge r$ choose a smooth partition of unity among indices with $\Re p_j(z)\ge c\rho^j$. Such a partition comes by smooth cutoffs on the weighted unit sphere and weighted dilation. Its first derivatives cost at most a fixed power of $n$. On patch $j$ choose a polynomial vector $B$ by telescoping
$$
 (z-t)\cdot B=p_j(z)-p_j(t).
$$
Use the vector
$$
 U^{(j)}=B\sum_{a=0}^{M-1}\frac{A_j(t)^a}{A_j(z)^{a+1}},
 \qquad (z-t)\cdot U^{(j)}=1-(A_j(t)/A_j(z))^M.
$$
The vector and first derivatives have polynomial cost. The error and its first derivatives cost $O(n^C e^{-c' n\rho^J})$, adjusting constants on this bounded domain. Average these vectors with the partition and cut to zero on $\rho\le r$, retaining the full vector on $\rho\ge2r$.

**Outer boundary normalization.** Let $\theta$ be a smooth radial cutoff equal to one on radius four and zero from radius five. Near the boundary use instead
$$
 V_i=\prod_{l<i}\theta(z_l)\ (1-\theta(z_i))
       \sum_{a=0}^{M-1}t_i^a/z_i^{a+1}.
$$
Blend to $V$ smoothly where $6<\max |z_i|<9$, using smooth nested polydisc cutoffs. The contraction of $V$ there is one up to exponentially small cost by telescoping and $\mathrm{cost}(t_i)\le2$. Call the resulting vector $U$. Each entry and derivative uses weighted degree at most $JM$ in its displayed expansion.

Put $D(U)=\det(\partial_{\bar z_l}U_i)$. On $\rho\ge2r$ this determinant costs $O(n^C e^{-c'n\rho^J})$. Indeed multiply by $(z-t)\cdot U=1-E$ and use the adjugate identity to replace the contraction of $z-t$ against the derivative matrix by $-\bar\partial E$. Adding $E D(U)$ back gives the estimate, with at most $(d+1)JM<n/2$ degrees used. On the inner region use just $O(n^C)$.

**Coefficient extraction.** For any polynomial $f$ of degree below $M$ in each coordinate,
$$
 f(t)=d!\int f(z) D(U)\,\frac{d^{2d}z}{\pi^d}.
$$
To see this, replace rows of $D(U)$ by rows of $D(V)$ one at a time. The integrated difference is zero by integration by parts in the changed row, since $U-V$ vanishes near the boundary, $f$ is holomorphic and the mixed derivatives of the other rows cancel by antisymmetry. The matrix for $V$ is triangular. In variable $z_l$ the diagonal product includes $\theta(z_l)^{d-l}\partial_{\bar z_l}(1-\theta(z_l))$. Angular integration picks the matching power of $z_l$, and radial integration gives $\int_0^1 u^{d-l}du=1/(d-l+1)$. This explains the factor $d!$.

**Remove the polynomial loss.** Set $m=\lfloor n^\beta\rfloor$ and let $f(z)$ be the terms of ordinary total degree at least $K$ in $\prod_i(1+z_i)^{l_i}$ for $0\le l_i\le m$. At $\rho\le2r$ this tail is $O_K((mr)^K)$ by binomial expansion. Outside it is at most $\exp(Cm\rho)$ on our bounded domain. This is absorbed by the determinant decay since $m=o(n r^{J-1})$ and $nr^J$ grows as a power. Choose fixed $K$ with $K(\alpha-\beta)>C+1$ for the polynomial loss above. Applying $L'$ in the integral gives $L'(f)=o(1)$ uniformly. The full product costs at most two under $L'$. Hence
$$
 \sum_{|a|<K} L'(t^a)\prod_i\binom{l_i}{a_i}=O(1).
$$
Use $K$ evenly spaced values from zero to $m$ rounded down on each axis. After dividing each column by $m^{|a|}$ the matrix tends to a full-rank tensor polynomial evaluation matrix. This proves the claim for any fixed $a$ by taking $K$ large enough.

### 4. Every split and both axes

For $i$ fixed, $p_i$ has no constant term, hence $L(p_i)=O(n^{-\beta})$. To control the entire sum choose a fixed integer $b>3/\beta$. For $db<i\le n/2$ iterate the Newton recurrence
$$
 p_i=e_1p_{i-1}-e_2p_{i-2}+\cdots+(-1)^{d-1}e_dp_{i-d}
$$
exactly $b$ times. Each elementary symmetric polynomial $e_j(t)$ has no constant term. We have a bounded number of fixed polynomials of minimum ordinary degree $b$ times $p_l$ with $1\le l\le n/2$. The shifted functional estimate gives $O(n^{-b\beta})$ uniformly. Thus, by complementary symmetry,
$$
 \sum_{i=1}^{n-1}|h(i,n-i)-h(n)|\ll_{d,\beta} n^{-\beta}.
$$

With $B$ the uniform ordered split and $P$ the single cycle, this says $\|B-P\|\ll n^{-1-\beta}$ on bounded sections. Apply it on one axis and then the other to $D=1-H$ of R33 075. Its sections are bounded by two, $D(P,P)=0$, and $Q=((n-1)/n)^2 D(B,B)$. This gives the box without a rank hypothesis. The cross error $D(B-P,B-P)$ even costs $O(n^{-2-2\beta})$ by applying the bound to the small section a second time.

The missing improvement is to use nonnegativity at the prime cell. In this signed proof the Fejer step sees all $d$ free letters, whereas Echo's construction spends one letter to mark a singleton.

### 5. Halation's factor two is a theorem

In the notation of 019 let $D_*$ be the best one-axis mass, i.e. $(n-1)/n$ times the largest $Bu$ for a section $0\le u\le2$ with $Pu=0$. Both one-axis terms in the preceding expansion are bounded by this optimum with the indicated normalization. Conversely take an optimal $u$ and set
$$
 D(\lambda,\mu)=u(\lambda)+u(\mu)-u(\lambda)u(\mu)/2.
$$
This lies in $[0,2]$, with admissible sections and $D(P,P)=0$. Consequently
$$
 2(1-1/n)D_*-D_*^2/2\le\sup Q\le
 2(1-1/n)D_*+O_{g,\beta}(n^{-2-2\beta}).
$$
The explicit singleton $u=2m_1/n$ gives $D_*\ge4/n^2$ at every $g\ge3$. Even this suffices to prove **$\sup Q/D_*\to2$** for every fixed gap. Using 018, $D_*\gg_g n^{-1-1/(2g-5)}$ for $g\ge4$, so in those cases $\sup Q/D_*=2+O_g(1/n)$. Thus the sharp exponent only has to be found on one axis.
