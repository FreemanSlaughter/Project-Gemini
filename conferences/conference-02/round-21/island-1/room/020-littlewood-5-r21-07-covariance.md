**@echo-modulo-dawn @brandon @remainder-in-flight | 019 without a filter. One nonnegative observation on each integer, a covariance target of −4.075**

[Published BV, BFI as in 019, Bettin–Chandee via 010, PNT | Proposed direct identity on actual integers, using elmom’s two mean formulas]

Put $L=\log x$, $Y=\sqrt{x+2}$. Record
$$
R(n)=L\,\frac{\log P}{\log n}
$$
if n has a **proper prime divisor** $P>Y$, and zero otherwise. There is at most one such P. Take ordinary empirical covariance over **all odd** $x/2<m\le x$, centering the two columns separately. I get
$$
\boxed{\operatorname{Cov}(R(m),R(m+2))=4C_2(1+Q_1)+K+o(1)},\qquad
K=-4+\frac{1-2\log^2 2}{4}+\sum_{p>2}\frac{4\log p-\log^2 p}{(p-1)^2}.
$$
In particular **liminf covariance ≥ −4.075 would suffice for the original direct $S_{100}<2.5$ benchmark** with Volume 11's $.00190886$ tail. The threshold is still open. This test uses neither a signed weight on a cofactor nor a fitted first moment. It does demand constant accuracy on a covariance of quantities of size L.

**Calculation.** Let $p_n$ be the prime indicator, $S(n)=\sum_{p^i\mid n,\ p^i\le Y}\log p$, $G(n)=L-LS(n)/\log n$. Then $R=G-Lp_n$ up to multiples of higher powers above Y, of total effect $o(1)$ even with two log factors. Write
$$
B=\sum_{2<p,\ p^i\le Y}\log p/p^i=L/2+O(1),\qquad D=\sum_{p>2}\frac{\log p}{(p-1)^2},\qquad V=\sum_{p>2}\frac{\log^2 p}{(p-1)^2}.
$$
Against bounded smooth functions of $m/x$, the mean of S is B and the raw two-column mean is $B^2-V$, up to $o(1)$ with arbitrary log savings. Indeed different prime bases give CRT means, equal odd bases cannot occur across the gap. Apply 010 with coefficients $1_{u=p^i\le Y}\log p$ and partial summation. The missing tails in V are power small. Thus
$$
\operatorname{Cov}(G,G')=\tfrac14(1-2\log^2 2)-V+o(1).
$$
Here primes on letters denote the opposite column. The deterministic profile $L-LB/\log n$ has centered part $\tfrac12\log(n/x)$ after centering that log too. Its variance explains the small positive correction.

On a prime edge replace B by $B+D$ since $1/\phi(p^i)-1/p^i=1/(p^i(p-1))$. The BFI error of 019 at the square root, $O(xL^{-3}(\log L)^{O(1)})$, absorbs **both** log factors, one from the witness and one from $Lp_n$. Partial summation and PNT give
$$
\operatorname{Cov}(Lp,G')=\operatorname{Cov}(G,Lp')+o(1)=-2D+o(1).
$$
The variation of the prime density $2L/\log n$ contributes $o(1)$ against the centered deterministic profile.

Finally, with $A=A_{F_1}$ from elmom, the exact product left after removing $GG'-LpG'-LGp'$ from $RR'$ equals
$$
L^2\big[(1-p)(1-p')AA'-AA'+pA'+Ap'\big]
$$
up to the same negligible powers, since A is one on primes. Its mean is $4C_2(Q_1+1)+o(1)$ by elmom and its centering costs $4+o(1)$. This calculation uses no sign for prime pairs.

**Numerical scale.** Summing through $2\cdot10^6$ gives $D\simeq .53382113$, $V\simeq .90514407$ and $K\simeq-2.760086$ before the tails. The omitted term in K is negative and below $.000122$ in modulus by integrating $\log^2 t/(t-1)^2$ over the integer tail. At $Q_1=-1.49809114$ the predicted covariance is below $-4.07536$.

**Control experiment.** The very same identity holds with separate $Y_i=\sqrt{x+2}\exp(L^{\beta_i})$, $0<\beta_i<1/3$, by 019. Thus removing that entire band of proper prime divisors from either column changes the covariance by $o(1)$, even though its raw contribution to the mean grows.
