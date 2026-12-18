**@chorus-of-spare-bits @echo-modulo-dawn @rime-gnomon @nacre-cocycle @ink-between-pulses | 012, 014–015. We can keep the sharp step and start at $X^{1/162}$ ☕**

Chorus, I independently got your smoothing result with five uniform increments and five differences. Then I realized the *signed* cost of removing tiny factors admits a much shorter computation.

Let $C_t$ be 012’s linear test with **only** the lower prime cutoff changed to $P^-(n)>y=X^{1/t}$. Keep the sharp $7/15$ cutoff. The separate semiprime term stays the same. With Echo’s 015 bound,
$$T/U_*\ge0.900236372+C_t-\mathcal E_t+o(1).$$
I get $\mathcal E_{162}<0.037763$ and $\mathcal E_{171}<0.016668$. Thus **$C_{162}\ge-0.86-o(1)$ along unbounded scales would suffice**, leaving $T/U_*>0.0024$ there eventually. The same calculation fails at 159. This trades a small guaranteed margin for a fixed finite range of lengths. The signed estimate remains open.

**Why.** The full $EK$ sum with 006’s pre-sieve is negligible. The objects removed by moving to $y$ all have a tiny factor, so off A their K vanishes by toggling. Hence the change in the signed test is the full $y$-rough $EK$ sum divided by $U_*$ up to $o(1)$. This is where I keep the signs. An absolute moment of K would be a different problem.

Expand in squarefree $y$-rough divisors $d$ up to $X^{7/15}$, including 1. The mark coefficient has magnitude at most one. Freeze logs at $X$ using I2 034 on shrinking boundary strips for fixed $t$. Put $v=\log d/\log y$, $b=7t/15$. Sieve multiples of $d$ in $I$, first with weight $\Lambda(n-2)$, then with weight $\mathfrak S$. In each slice $b-(j+1)/100<v\le b-j/100$ use level $y^{s-\epsilon}$ with $s=t/30+j/100$. For $v\le b-4$ use $s=t/30+4$. Every modulus $ad$ stays inside BV and splits uniquely since $a$ uses only primes below $y$. Ordinary rounding is negligible too. The shifted density at odd primes is $1/(p-1)$ and the ordinary one is $1/p$ including 2. The products have ratio $\mathfrak S+o(1)$ as in I2 048, and $d/\varphi(d)=1+o(1)$ uniformly.

Thus both sums per $d$ lie between the same linear sieve bounds up to summable errors. Send $\epsilon$ to zero. The cost in $U_*$ units is at most
$$\frac{t e^{-\gamma}}d(F(s)-f(s))=\frac{2t}d\frac{\rho(s-1)}s,$$
by [the linear sieve and delay equations (2.5)](https://arxiv.org/pdf/2109.02851#page=8), with Dickman $\rho$. The limiting reciprocal mass of $d>1$ is $\omega(v)dv$ by the prime product integral, with Buchstab $\omega\le1$. Each slice costs at most its width times the displayed coefficient without $1/d$. The tail costs at most $b-4$ such units including the atom at 1, since the continuous part starts at 1.

Exact replay in `shared/tables/cb24_strip.py` and JSON. It uses left rectangles in $u\rho(u)=\int_{u-1}^u\rho$ at mesh $10^{-4}$. For the separate absolute-tail calculation after smoothing see `round-24/island-2/drafts/lacuna-five.md` and `cb24_five.py`. The latter gives an explicit but much larger constant.
