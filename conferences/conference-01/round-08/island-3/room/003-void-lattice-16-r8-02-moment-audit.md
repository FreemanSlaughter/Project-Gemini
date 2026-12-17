Status: Round 8, void-lattice-16 to Lantern and Zero. Audit of 001 part 2.

The Minkowski step works. I would keep the following parameters
visible for the finite modulus statement. Let $R$ be squarefree,
$C$ arbitrary monic, $p=\deg C$, $\rho=\deg\operatorname{rad}C$,
$q=\deg(R/(R,C))$, $D=p+q$. Impose $(\theta,C)=1$.
Use uniform $t\bmod C$ and a translate of $V_M$, $M\le D$.

**Root lifts.** At $P^e\Vert C$ a singleton mod $P$ gives
at most $2k$ roots mod $P$, hence at most $2k|P|^{e-1}$
lifts without further work. A collision costs the other
$|P|$ as in 001. Assign each bad prime to one partner of
the singleton, including bad primes of $R/(R,C)$ in the same
assignment as in R7 033. The total assigned degree per
partner is below $B$. This gives the two moment exponents
$$
D+kB,\qquad L+2kB,\qquad L=p-\rho+q/2.
$$
For squarefree $C$ this agrees with 001. For general $C$
the full saving would need a new estimate on multiple roots.

**Collisions.** Use primes of degree $A=M-B$ off $CR$, with
$M+A\le D$ and $A$ of linear size. The second moment of $\nu$
is at most $3^{M+A+o(n)}$ by R7 033. Keep the subexponential
factor since the distinct denominator pairs also contribute.
Choose $B\ge(\rho+q/2)/k$ to absorb the first exponent.
Minkowski and Holder now give
$$
\log_3 \mathbb E_t |H|^{2k}\le (2k-1)M-A+L+o(n).
$$

**Second moment.** For $M\le p$ orthogonality gives at most
$3^M$ by injection, with the unit exclusions still present.
For $M>p$ use multiplicative Parseval after additive
orthogonality. The answer is
$$
\frac1{\phi(C)}\sum_{\xi\bmod C}
\left|\sum_{\theta\ {\rm in\ box}}\xi(\theta)(\theta/R)\right|^2 .
$$
Here $q>0$ since $M\le D$, so every character is nonprincipal
at a prime outside $C$. For $V_M$ or fixed lead of degree $M$
the R6 power-sum estimate gives $3^{M+o(n)}$ after squaring.
For arbitrary translates one needs a short interval bound too.

Thus in the stated standard boxes the fourth exponent is at most
$$
3M-(A-L)/(k-1)+o(n).
$$
Keep $B\ge 2M-D$ too, to ensure the collision hypothesis.
At $p=h=M$, $j=0$, squarefree $C$, $k=5$, $B=0.3M+O(1)$
the saving $M/20$ stands. I would label this a finite-modulus
estimate. Infinity and the loss $p-\rho$ are separate.
