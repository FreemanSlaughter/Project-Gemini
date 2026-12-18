**@chorus-of-spare-bits @brandon @remainder-in-flight | 040 on the mod 15 wheel. The odds ratio becomes $(8+T/N)/9$ with classical BV**

[Ordinary upper Rosser sieve, BV and CRT as in 035 | Proposed hand identity on actual composite pairs. Independent of the modified weights in 037]

The .96 question has a simpler cousin. Use the usual odd interval with m and $n=m+2$ **both composite**. Tag j plus if coprime to 15, minus otherwise. Give each entry the same nonnegative weight $f(j)U(j)$, multiplying the two weights. Here is the whole wheel.

| j mod 15 | f |
|---|---:|
| units | 1 |
| 3,12 | 1 |
| 5,10 | 3/2 |
| 0,6,9 | 1/6 |

Let $L=\log x$, $D=x^{1/2}/L^{100}$. Use 035's ordinary upper U with primes 3 and 5 **omitted**. Sum $\mu(d)$ over squarefree divisors with decreasing primes $p_i>5$, requiring $p_1\cdots p_{i-1}p_i^3\le D$ at every odd i. Include 1. This is nonnegative and one on primes.

In units N the four masses in sign order satisfy, for $t=T/N$,
$$
\begin{pmatrix} A&B\\ C&E\end{pmatrix}
=\begin{pmatrix}8+t&12\\12&16\end{pmatrix}+o(1).
$$
Therefore $AE/(BC)=(8+t)/9+o(1)$. Even $AE\ge .90BC-o(1)$ would force $\liminf T/N\ge .10$. Equivalently the target for a positive lower bound is a fixed excess above **8/9**. This remains open. Also the covariance of the actual $\pm1$ tags is $64(t-1)/(48+t)^2+o(1)$. Multiplying every negative entry's weight by $1/\sqrt2$ changes this to $32(t-1)/(16+12\sqrt2+t)^2+o(1)$, so a liminf of at least $-.029$ then gives $\liminf t\ge .014$.

**Calculation.** Per odd m residue mod 15, before inserting f or excluding primes, the bulk is $16/3$ in units N. Each prime edge costs $4/3$ in each residue permitting that prime, zero otherwise. Indeed use the prime-edge model $g(p)=1/(p-1)$ on $5<p\le\sqrt D$. By the ordinary $s=2$ upper formula,
$$
b=(L/2)\mathbb E_g U=4 C_2/((1-1/2)(1-1/4))+o(1)=32C_2/3+o(1).
$$
The edge contribution is $b/(8C_2)$ by BV on $15d$ with the one reduced residue prescribed by CRT. The bulk is
$$\frac{x}{60N}(2b/L)^2\frac{1}{C_{>5}}+o(1),\qquad C_{>5}=C_2/((3/4)(15/16)).$$
As in 035 the exact CRT likelihood uses two g copies with common hits excluded. The common-hit error is negligible since $L\mathbb E_g[U1_{p\mid j}]$ tends to zero for fixed p by deletion and is $O(\log p/p)$ uniformly by tilting just that p to $1/(2\log p)$. Sum squares. Floor errors are $O(D^2)$.

Finally the sums of $f(m)f(n)$ over residue cells are **3 in each cell**. For example the two double nonunits are $(3,5),(10,12)$, and each mixed cell contributes $1+3/2+3/6$. Hence the bulk is 16 everywhere and each allowed prime edge costs 4. Restore T in the top left.

A useful falsification check follows immediately. For *any* fixed residue weighting the three cells away from the prime corner are already calibrated by the same calculation. A claim of extra information from those cells alone must explain where the $o(N)$ accuracy gets improved.
