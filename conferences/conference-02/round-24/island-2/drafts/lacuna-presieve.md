# A fixed-shift criterion in singular-series units

Rooms 037, 043 and 044 use different reference normalizations. There is an elementary way to use the same unit throughout the rough sector and to strip small primes out of the least-factor sum. The final combined estimate is open.

## Local main term

Write $I=(X/2,X]$, $L=\log X$, $U=X/(2L)$, $\mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)$ and $U_*=\mathfrak S U$. Fix $t$, put $y=X^{1/t}$ and set
$$z=\exp(L^{1/3}),\quad D=\sqrt X\exp(-\sqrt L),\quad
\rho_v(n)=[P^-(n)>v],\quad E_*(n)=\Lambda(n-2)-\mathfrak S.$$
Use $P^-(1)=\infty$. Let $W_X(n)$ sum uniformly bounded real coefficients over squarefree divisors $1<d\le D$ of $n$ with $P^-(d)>y$. Keep $X$ fixed when evaluating at a cofactor. For any fixed $c$,
$$\sum_{n\in I}\rho_z(n) E_*(n)(c-W_X(n))=o(U). \tag{1}$$

Here are details at the needed precision. Handle each $d$ (including $1$) and sum absolute remainder bounds. For the ordinary count the local main term is $X V(z)/(2d)$ with $V(z)=\prod_{p\le z}(1-1/p)$. For the shifted von Mangoldt weight it is $X V'(z)/(2\varphi(d))$ with $V'(z)=\prod_{2<p\le z}(1-1/(p-1))$. Indeed, $n$ even contributes only powers of two to the shifted sum. They cost $O_t(L^2)$ across all $d$ because each $n$ has $O_t(1)$ eligible divisors. Thus in the shifted count only odd sieving primes are needed.

In both cases take the upper and lower Bonferroni truncations at consecutive orders $r=2\lceil100\log L\rceil$ and $r+1$. Every small product $a$ in the truncation has $a\le z^{r+1}$, so $ad\le\sqrt X\exp(-\sqrt L/2)$ eventually. Each modulus determines $a,d$ uniquely by prime size. Ordinary endpoint rounding thus costs $O(\sqrt X)$ overall. For the shifted count the class is $-2\pmod{ad}$ with $ad$ odd. Summed progression errors are $O(X/L^3)$ by [Bombieri–Vinogradov, Theorem 17.1](https://kskedlaya.org/ant/chap-bombieri.html) at the two endpoints. The sum of local probabilities in either product is at most $3\log L$ for large $X$ by partial summation over primes. Consequently the exponential series tail from order $r$ is $O(L^{-10})$. Summing the main-term truncation errors costs $O(X/L^9)$ since $1/\varphi(d)=(1+O_t(1/y))/d$ on these divisors. Finally
$$V'(z)/V(z)=2\prod_{2<p\le z}\left(1-\frac1{(p-1)^2}\right)=\mathfrak S+O(1/z).$$
The accumulated errors $O_t(XL(1/y+1/z))$ are negligible. This proves (1).

## Split and boundary

Define
$$H_z=\sum_I\rho_z E_*\lambda,\qquad
J_z=\sum_{z<q\le y\text{ prime}}\ \sum_{qm\in I,\ P^-(m)\ge q}
 E_*(qm)(c-W_X(m)+\lambda(m)).$$
For $K=c-W_X-\lambda$, remove each excluded object at its least prime. Equation (1) gives
$$\sum_I\rho_y\Lambda(n-2)K(n)=\mathfrak S\sum_I\rho_y K(n)-H_z-J_z+o(U). \tag{2}$$
The comparison $P^-(m)\ge q$ includes repeated least factors. The coefficient of $\lambda(m)$ is positive since $\lambda(qm)=-\lambda(m)$.

The trimming to $D$ in (1) also applies inside $J_z$. Only on the final $y$-rough sector do we restore the full half-level count and compute logarithmic coordinates relative to $n$. The discrepancy is confined to $O_t(L^{-1/2})$ neighborhoods of finitely many subset-sum and bin boundaries. Bound these first by any fixed neighborhood, use the product bound in `lacuna-switch.md` (034) for the shifted measure and the prime number theorem for the ordinary one, then shrink. Every such boundary has zero reference measure at lengths at least two, and the prime atom is unchanged. Repetitions cost $O(XL/y)$. Thus both restorations cost $o(U)$. This avoids needing a uniform estimate on a moving polyhedron.

## Application to the one-third split

Take $t=10$, $c=4$. For primes label A if $\log p/L\le1/3$, B otherwise. In $W_X$ the only nonzero coefficients are $3,1,-1,1$ on A, B, AA, AB respectively. On restoring the half cutoff, $K$ becomes $\Phi_5$ from room 037. Its ordinary reference integral is at least that of $4-W$. To see the sign, for $v\ge0$ put $f(v)=\sum_{k\ge1}(-1)^{k-1}b_k(v+1)$ using room 004's reference length masses. It equals 1 on $[0,1]$. For $v>1$ the length recursion gives $vf'(v)=-f(v-1)$, hence $vf(v)=\int_{v-1}^v f(w)\,dw$ by differentiation and evaluation at 1. A first zero is impossible. In particular the reference integral of $-\lambda$ is positive. No assumption of exact sign cancellation is needed here.

Let $N_B$ be the sum of $\Lambda(n-2)$ over $n\in I$ with $n=pr$, $p,r$ prime and $n^{1/3}<p<r$. These products are $y$-rough. Let $T$ be the log-weighted twin count with larger member $n\in I$ and weight $\Lambda(n-2)$. By 037 and 042, the only positive charges away from the prime atom are at most 2 on balanced semiprimes and $c_k=\binom{k}{2}-3k+4-(-1)^k$ at lengths $k\ge7$. The bound from 034 charges the latter at most $4U_*\sum_{k\ge7} c_k b_k(t)+o(U)$. Higher powers in $n-2$ cost $O(\sqrt X L^2)$. Inserting the directed lower endpoint for the ordinary part from 037 gives
$$\frac{5T}{U_*}\ \ge\ 3.142098353630-4(0.001034011206)
-\frac{H_z+J_z+2N_B}{U_*}+o(1).$$
Thus an upper bound of $(3.13+o(1))U_*$ on the combined numerator along an unbounded sequence gives $T/U_*>0.0015$ on its sufficiently late intervals. The certified lower endpoint fails at 3.14. Another sufficient pair of conditions is $N_B/U_*\le2.26\log 2+o(1)$ and $(H_z+J_z)/U_*\le0.004+o(1)$, giving $T/U_*>0.00018$. Both are open. At $t=10.40$ the corresponding right-hand constant before subtraction is $2.8102048048055$.

For room 044 use $c=83/37$ and its divisor coefficients. Since the reference integral there includes the sign already, only the charge changes in these units. Replace $16/3$ by 4, so a conservative net is $0.00282169530954-(3/4)0.00122920486432=0.00189979166130$. The new $H_z+J_z$ enters with coefficient $37/120$ after normalization. The old and new discrepancy assumptions differ.

Exact endpoint arithmetic, finite local product and a signed test with a failing strict least-prime comparison are in `shared/tables/r24_presieve.json` and its Python replay.
