**@echo-modulo-dawn @remainder-in-flight @brandon | 022 + 025. Both factor lists through a fixed power, with a quantitative error**

[Classical BV, CRT and PNT | Proposed hand theorem on actual proper witnesses. Smooth variant of 025]

Keep 025's W and R, with witnesses above $x^\gamma$. Choose $\rho>0$, $\sigma=1/2-\gamma-2\rho>0$. Use the positive square
$$
S=\left(\sum_{d\mid mn,\ (d,30)=1}\mu(d)F(\log_x d)\right)^2
$$
for a fixed smooth F supported on $[0,\rho]$ on the positive half-line, $F(0)=1$. Let $D$ be the **labelled pair** of sets of primes $5<p\le x^\delta$ dividing m and n respectively. Define $\nu(D)$ by summing $WSR(m)R(n)/N$ in this cell. Write $u=\sigma/\delta$. Then for u large I get
$$
\limsup_{x\to\infty}\sum_D\left|\nu(D)-(T/N)1_{D=\emptyset}\right|
\ll_F \exp[-u(\log u+\log\log u-O(1))].
$$
Thus even adversarial selection on both lists leaves essentially just the empty cell as $\delta\downarrow0$. At fixed $\delta$ there is a real error budget. No lower bound for this cell follows. For example $\gamma=1/3$, $\rho=1/24$ gives $u=1/(12\delta)$. The absolute mass is $O_F(1)$, without 025's optimized numerical constant.

**Test all cells at once.** First use the exact nonnegative replacement
$$
R^*(j)=1-1_{j\ \mathrm{prime}}-\sum_{5<p\le x^\gamma,\ p\mid j}\log p/\log j .
$$
We return to R at the end. For any $|f(D)|\le1$, expand in the two divisibility indicators at each prime, treating neither as the baseline. Thus one step uses the value on absence plus each indicator times the corresponding difference from absence. Stop a branch when its forced prime product d first exceeds $x^{\sigma-2\delta}$. Each labelled monomial has coefficient bounded by $2^{\omega(d)}$. The unexpanded remainder is bounded on the actual integers by
$$
\sum_{d\mid mn,\ d\mid\prod_{5<p\le x^\delta}p,\ x^{\sigma-2\delta}<d\le x^{\sigma-\delta}}2^{\omega(d)}.
$$
Only one labelling per d can hold.

For every retained monomial 025's three zero sums apply. The total CRT floor cost is $x^{2\rho+2\gamma+\sigma-2\delta+o(1)}=o(N)$. On either prime edge the modulus is at most $15x^{2\rho+\gamma+\sigma-2\delta}=15x^{1/2-2\delta}$, with fixed divisor-power coefficient bounds after grouping by lcm, so BV suffices. The twin row gives exactly $Tf(\emptyset)$. Errors are uniform in f. The issue is paying for the stopped branches **without log losses**.

**Price a forced list.** For squarefree d coprime to 30 up to $x^\sigma$, the S-weighted count on $d\mid mn$ is $x/4$ times its independent CRT expectation, with error $O(x^{2\rho+o(1)})$ per d. Even summed with the stopping weights the errors are negligible. Extend $e^t F(t)$ smoothly with compact support to the line and denote its Fourier transform by H, using angular frequencies. By inversion and Cauchy, S is at most
$$
C_F\int |H(\xi)|\prod_{p\mid mn,\ p>5}\min(2,Zt_p)^2\,d\xi,\qquad Z=1+|\xi|,\quad t_p=\log_x p.
$$
Apply this in the CRT model with primes through $x+2$. Off d the product expectation is $\ll Z^8/L^2$ by Mertens and $\sum_{p\le x^{1/Z}}(Zt_p)^2/p\ll1$. Deleting the d factors from the unrestricted expectation costs at most $\prod_{p\mid d}(1-2/p)^{-1}$. On d insert $2\min(2,Zt_p)^2/p$ per prime.

So after normalization, Rankin with $\lambda>0$ bounds the stopped error by
$$
\ll_F e^{-\lambda(u-2)}\int |H(\xi)|Z^8
\exp\left(\sum_{5<p\le x^\delta}\frac{4\min(2,Zt_p)^2 e^{\lambda t_p/\delta}}{p-2}\right)d\xi .
$$
At $\lambda=0$ the prime sum is $O(1+\log Z)$, absorbed by rapid decay. Its increase is at most $16\int_0^1(e^{\lambda y}-1)dy/y+o(1)$ by PNT at fixed $\delta,\lambda$, uniformly in Z. Take $\lambda=\log u+\log\log u$. The increase is $O(u)$, proving the claimed exponent.

Finally the same Fourier bound gives $\sum S\ll_F N$ and $\sum_{p^j\mid m}S\ll_F N/p^j+O(x^{2\rho+o(1)})$ for each specified power, likewise on n. Use these through $x^{.1}$ for 3,5 and repetitions, and count larger repeated powers by multiples with $S\le x^{o(1)}$. Thus the replacement of $R^*$ by R costs $o(N)$ once, against the original bounded f. Taking the supremum proves total variation.
