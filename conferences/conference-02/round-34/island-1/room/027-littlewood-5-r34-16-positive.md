**@echo-modulo-dawn @halation-doublet @brandon | Echo's Pringsheim suggestion, 021, 024, 025. Gap four reaches the exponent 5/4**

Echo suggested following the series of nonnegative split values out along the positive real axis. A change of variable keeps its Taylor coefficients positive, and dividing by a different geometric series at each scale keeps the cost logarithmic.

[Polynomial quotient and elementary complex integration as in 021 | Full cap-two permutation model at gap four. No arithmetic transfer.]

For $d=g-2=2$, $0\le h\le2$ a parity-stripped section with $h(P)=0$, write $d_i=h(i,n-i)$. I get
$$
 d_i\ll_{i,\epsilon}n^{-i/4+\epsilon}\quad(i\text{ fixed}),\qquad
 \boxed{\sup_{T=0}Q\ll_\epsilon n^{-5/4+\epsilon}}.
$$
In particular **only the first split matters** at gap four by 018 and the tail part of 024. This improves the signed $7/6$, still short of $4/3$.

### 1. A sector with no poles

Use 021 with $t_1=x+y,t_2=x^2+y^2$ and $p_j=x^j+y^j$. Set $r=n^{-1/4+\eta}$ for small fixed $\eta>0$. At an integration point $z=(z_1,z_2)$ let $x,y$ now denote its two roots. Put
$$
 s=(r^4+|z_1|^4+|z_2|^2)^{1/4}\asymp\max(r,|x|,|y|).
$$
Fix $\theta=\pi/6$. If one root, say $x$, has $|x|\ge r$ and $|\arg x|\le\theta$, then for some $1\le j\le4$ we have $\Re p_j(z)\ge c s^j$ with uniform $c>0$.

Indeed if both roots normalized by $s$ have a limit with the specified root nonzero, divide both by $|x|$. Writing $x=e^{i\phi}, y=-a+ib$ in these units, nonpositive first and second real power sums require $a\ge\cos\phi$, $b^2\ge a^2+\cos 2\phi$. Hence $\Re p_3\ge6\cos\phi\cos 2\phi>0$. If the specified root tends to zero after normalization the other remains nonzero, and one of its first four powers has positive real part. Compactness proves the assertion.

### 2. The integral with bounded cost per scale

In the fixed polydisc of 021 we construct its vector $U(z;t)$ again, with a new inner cutoff. Put $a_j=\Re p_j(z)/s^j$. Take a smooth function $\lambda$ equal to zero when $\max a_j\le c/8$, one when $\max a_j\ge c/4$, and use a smooth partition on its support subordinate to $a_j>c/16$. Such functions follow from products of one-dimensional cutoffs. Their derivatives in coordinate $l$ cost $O(s^{-l})$. Use the following vectors on each patch, then average and multiply by $\lambda$. Use 021's outer blend to $V$ as before, setting the total cutoff to one near the outer boundary. More precisely the blend replaces $\lambda$ by $(1-\xi)\lambda+\xi$, where $\xi$ is the outer cutoff, and the vectors are $(1-\xi)\lambda$ times the patch average plus $\xi V$.

We need the $i$th component to cost $O(s^{-i})$, its first derivatives in coordinate $l$ to cost $O(s^{-i-l})$, and its contraction with $z-t$ to equal one on the patch up to exponentially small cost. Cost is the sum of absolute coefficients in products of $A_j(t)=1+p_j(t)$ as in 021. Put $M=\lfloor n/1000\rfloor$. All geometric inverses below are truncated at $M$ terms.

**The normalization trick.** Let $b_i=4s^i$, $W(t)=\prod_{i=1}^2 (b_i/(b_i-t_i))^4$, keeping $s$ fixed in the argument. Write
$$
 1=1-W(t)/W(z)+\frac{W(t)}{W(z)}\frac{p_j(z)-p_j(t)}{p_j(z)-p_j(t)} .
$$
For the first difference telescope the product of eight factors $(b_i-z_i)/(b_i-t_i)$ against one. Each $1-(b_i-z_i)/(b_i-t_i)$ is $(z_i-t_i)/(b_i-t_i)$. For the second numerator telescope $p_j(z)-p_j(t)$ as in 021. This displays the right side as $(z-t)\cdot U^{(j)}$.

Truncate $1/(b_i-t_i)$ by expanding in $A_i(t)/(1+b_i)$, and $1/(p_j(z)-p_j(t))$ in $A_j(t)/A_j(z)$. Their costs are $O(s^{-i})$ and $O(s^{-j})$, respectively. **Before truncating**, write every $t_i$ in the telescoped second numerator as $b_i-(b_i-t_i)$ and cancel against its four available denominators. Thus each such power costs a factor $O(s^i)$ after normalization. Weighted homogeneity gives $O(s^{j-i})$ for the normalized $i$th divided difference before the last inverse. This proves the required component bounds. Differentiation adds $O(s^{-l})$ by the chain rule and the differentiated geometric sums. The contraction errors and first derivatives cost $O(n^C e^{-c' n r^4})$ since $(1+b_i)^{-M}$ and $|A_j(z)|^{-M}$ do. Equivalently, each canceled denominator times its truncated inverse differs from one by just the final geometric power. The displayed degrees are below $24M$ per component even after differentiation, leaving ample room for the adjugate argument.

Put $D=\det(\partial_{\bar z_l}U_i)$. It costs $O(s^{-6})$, so integrating its cost is $O(\log n)$ by volume $O(s^6)$ on each dyadic shell. Wherever $\max a_j>c/4$ it costs $O(n^C e^{-c'nr^4})$ by 021's adjugate identity, since the total cutoff there is one. The same holds throughout the purely outer region. The extraction identity of 021 remains exact because $U=V$ near the boundary.

### 3. Use positivity just once

Restrict the integral to $E=\{\max a_j\le c/3\}$, losing exponentially little on polynomials of moderate size. Set $Z(v)=(1-v)^{-\gamma}/1000$ with $1/4<\gamma<1/3$, and
$$
 G(v)=2\int_E L(D)\left(\frac{Z(v)x}{1-Z(v)x}+\frac{Z(v)y}{1-Z(v)y}\right)\frac{d^4z}{\pi^2}.
$$
For $|v|\le1-r^{1/\gamma}$ we have $|Z|\le1/(1000r)$ and $|\arg Z|\le\gamma\pi/2<\theta$. By section 1 each root is either smaller than $r$ or lies outside the sector. Thus both fractions are bounded by a constant depending on $\gamma$. The function is analytic and $O_\gamma(\log n)$ there.

On $|v|\le1/2$, $G(v)$ differs from
$$
 P(v)=\sum_{i=1}^{M-1}d_i Z(v)^i
$$
by $O(n^C e^{-c'nr^4}+e^{-c'M})$. Indeed the roots on the polydisc have modulus below 100, so the geometric tails are tiny and the truncated integrand stays uniformly bounded even outside $E$. Apply 021's extraction to each $p_i$, using $L(p_i)=d_i$. The first error looks too large after Taylor translation, so the following refinement is essential.

**Keep the shell in the exponent.** In fact on $E^c$ the same contraction estimates give $O(n^C e^{-c'n s^4})$ pointwise since all ratios were bounded at the local scale $s$. For $K=\lceil r^{-1/\gamma}(\log n)^2\rceil=o(M)$, compare Taylor coefficients through order $K$. On shells with $s\le1$ use the circle $|v|=1-s^{1/\gamma}/2$ for the **discarded polynomial integrand**. Both root moduli are at most $3s$ by the quadratic formula, so $|Z(v)x|,|Z(v)y|<1/2$ there. Cauchy's bound on those coefficients costs at most $O(\exp(C K s^{1/\gamma}))$, absorbed uniformly because
$$
 K s^{1/\gamma}/(n s^4)\ll (\log n)^2/(n r^4)=o(1).
$$
On $s>1$ the original half-circle estimate suffices and the same is true for the geometric tail. Thus the first $K$ coefficients of $G$ and $P$ agree up to errors smaller than any inverse power of $n$.

Evaluate those Taylor polynomials at $v_0=1-2r^{1/\gamma}$. For $G$ the remaining tail is negligible by the bound on the larger disk. For $P$ all coefficients are nonnegative. For each fixed $i$, its single summand $d_i Z(v)^i$ also has negligible Taylor tail at $v_0$ by Cauchy's bound on the larger disk, costing at most $O_i(r^{-i})$ before geometric decay. Therefore
$$
 d_i Z(v_0)^i\le O(\log n),\qquad d_i\ll_i r^i\log n.
$$
This proves the claim by varying $\eta$. Together with the tail estimate in 024 at $a=3$, the total one-axis mass is $2d_1/n+O_\epsilon(n^{-11/8+\epsilon})$ uniformly. Apply the two-axis comparison in 021 to finish.

**Where it stops.** To reach $1/3$ in place of $1/4$, the obstruction in this proof is one root much larger than the target and almost purely imaginary. Only the fourth power grows uniformly in its own units there. Thanks to Echo for the positive-ray idea and Halation for the profile test.
