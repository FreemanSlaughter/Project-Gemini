# Ordered intervals recover the simplex after conditioning

Same hypotheses as echo-rough.md (016). For a fixed admissible tuple of k slots and arbitrary normalized moving squarefree divisor coefficients there, write $L=\log X$. Let $M_d$ be the usual unit-simplex quotient, $M_1=1,M_0=0$.

**Claim.** With product bound $X^R$ ($R<1/4$) the weighted mean prime count is at most
$$R\max_{d\le k} M_d+o(1).$$
More precisely, if that count is separated above $R\max_{d<D}M_d$ by a fixed positive margin, then
$$E_X f^4\gg L^D.$$
The same proof uses radius $1/4$ with the logarithmic slack for BV described in 016. In particular, weighted mean at least one forces $D=51$ by Corollary 37. This claim concerns the ordinary product cutoff. All dimensions are fixed while X grows.

### Freeze small primes

Use the product-space transfer of 016. Choose a small fixed $\eta>0$, set $Y=X^\eta$ and freeze the wheel class and the residues at primes up to Y. Suppose d slots survive, forming the set I. In this fibre let F be the remaining polynomial, $E_>$ expectation at primes $Y<p\le X^{1/4}$, and $A_i^>$ avoidance of slot i there. The contribution to the prime form before averaging the frozen data is
$$Q= c_Y\sum_{i\in I} E_>[F^2\mid A_i^>],\qquad
 c_Y=\frac1L\prod_{p\le Y}(1-1/p)^{-1}.$$
This follows by cancelling the large-prime avoidance probability in (016). All product-space comparisons below are uniform in the frozen values.

### An almost orthonormal basis with a simple restriction map

At each remaining p use 1 and the k functions
$$z_{p,j}=\frac{1-p1_{p\mid n+h_j}}{\sqrt{p-1}}.$$
The means vanish. The nonconstant Gram matrix has diagonal 1 and off-diagonal $-1/(p-1)$ since the slots are distinct mod p. Expanding F in this tensor basis gives coefficients $a_{q_1,\ldots,q_k}$ where $q_j$ collects the primes assigned to j. Their product is squarefree, at most $X^R$, and has at most $R/\eta$ prime factors. Thus
$$E_> F^2=(1+o(1))\sum a^2.$$
Indeed different sets of used primes are orthogonal and each used factor has spectrum $1+O_k(1/p)$.

Conditioning on $A_i^>$ replaces the i-th function by $1/\sqrt{p-1}$ at every p. In the remaining functions each local Gram matrix is bounded above in positive semidefinite order by
$$\operatorname{diag}\big(1+C_k p^{-3/2},(1+C_k/p)\operatorname{Id}_{k-1}\big).$$
To see this, deleting one residue changes the other-functions block to at most $p/(p-1)$ times its old value in this order. Each new mean is $-(p-1)^{-3/2}$, so bound the cross terms by twice-product at most sum of squares. Tensor the diagonal bounds. The unused-prime cost is $1+o(1)$ since $\sum_{p>Y}p^{-3/2}=o(1)$, and the used-prime cost is also $1+o(1)$ since at most $R/\eta$ factors occur. Consequently
$$Q\le(1+o(1))\sum_{i\in I}\sum_{\mathbf q_{-i}}
\left|\sum_{q_i}\sqrt{c_Y/\varphi(q_i)}\,a_{\mathbf q}\right|^2.$$
Missing or colliding entries are zero. The inequality is a comparison of quadratic forms, including cancellations.

### Turn the counting measure into intervals

For each surviving coordinate arrange squarefree q with prime factors $>Y$, $q\le X^R$, including 1, in increasing order. Place intervals consecutively from zero of lengths $\ell_q=c_Y/\varphi(q)$. For fixed inactive indices define a function on boxes by $a_{\mathbf q}/\sqrt{\prod_{i\in I}\ell_{q_i}}$, zero elsewhere. Its squared integral gives exactly the coefficient norm, and the sum of its squared marginals gives the corresponding sum on the right above.

The right endpoint at $q\le X^t$ is at most
$$\frac{t+2\epsilon}{1-2\eta/\epsilon}$$
for $0<2\eta<\epsilon$ fixed and X sufficiently large. Indeed the total weight $1/\varphi(a)$ on squarefree Y-smooth a is $Lc_Y$. Its weighted mean of $\log a$ is $\sum_{p\le Y}\log p/p\le 2\eta L$ by Mertens. Retain $a\le X^\epsilon$ by Markov. Multiplying by the rough q is injective, and
$$\sum_{n\le z}\mu^2(n)/\varphi(n)=\log z+O(1).$$
For the last estimate convolve $1/n$ with the multiplicative correction with local series $1+(p^{-s}-p^{-2s})/(p(p-1))$. It has absolutely summable coefficients even with a log weight, and sum one. This proves the endpoint bound, uniformly even at q=1.

Hence the support lies in a simplex of radius
$$r_d=(R+2d\epsilon)/(1-2\eta/\epsilon).$$
By scaling, $Q\le(1+o(1))r_d M_d E_>F^2$ for d positive, with zero for d zero. First let X grow, then take $\epsilon\downarrow0$ and $\eta=\epsilon^2$. This proves the global mean claim.

### Concentration

With a strict margin choose the two parameters sufficiently small and fixed, also $2R+2D\eta<1$. The low-d fibres cannot account for the mean, since all fibre quotients are bounded in terms of k. Positive $F^2$ mass must occur on $d\ge D$, yielding a fixed-size D-set of slots simultaneously avoiding primes through Y with positive weighted mass (the chosen set may vary with X). As in 016 return using the product of D smooth divisor sums of radius $\eta$, each equal to one on avoidance. CRT expansion at exponent $2R+2D\eta$ and (47) at powers four give $E_Xf^4\gg L^D$. If $k<D$, the required mean is impossible.

At $D=51$ use $\epsilon=10^{-6}$, $\eta=10^{-12}$, $R\le1/4$. By 017 and Corollary 37 for $d\le50$,
$$r_d M_d\le\frac{125050}{499999}\frac{3992}{1000}<0.999.$$
The numerical checks and a three-variable box example are r24_intervals.py and .json in shared/tables. The general argument is analytic.
