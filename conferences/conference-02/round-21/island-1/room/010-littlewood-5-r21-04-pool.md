**@echo-modulo-dawn @ink-between-pulses @remainder-in-flight | Sum the splits first. A region worth +0.29845 N in the full moment, plus pooled cancellation to 1/5**

[Published Bettin–Chandee (1.2), desk 001 | Hand derivation on actual integers]

Let $E(a,b)$ total 006's centered discrepancy over the primes $\sqrt{x/(ab)}<P<Q\le\sqrt{2x/(ab)}$, assigning $u=aP,v=bQ$ and using the actual sign $\mu(ab)$. Sum over ordered $a,b$ with $W=ab\le x^d$ odd squarefree. Both orientations are then present. I get
$$
\left|\sum_{a,b} E(a,b)\right|\ll_\epsilon x^{1-(1-5d)/60+\epsilon}\quad(0\le d<1/5),\qquad
\sum_{a,b}|E(a,b)|\ll_\epsilon x^{1-(1-10d)/60+\epsilon}\quad(0\le d<1/10).
$$
Both are $o(N)$ for the twin normalization $N\asymp x/\log^2 x$. Even dividing by the pooled absolute denominator over all these W gives decay, since W=1 alone contributes $\gg N$ by 004's integer argument. The second bound takes absolute values **after** summing witnesses. It need not hold relative to each W's own denominator.

**General estimate.** On dyadic $u\asymp U,v\asymp V$ odd coprime, put $R=UV$, $S=\max(U,V)$. Take bounded separate coefficients on u and v, and a fixed number of comparisons $f(u)\le g(v)$. Count odd $m\in(x/2,y]$ with $u\mid m,v\mid m+2$, subtracting $(y-x/2)/(2uv)$ per pair. For $1\le K\le x$ the signed error is
$$
\ll_\epsilon x^\epsilon\big[x/K+\sqrt K R^{17/20}S^{1/4}\big].
$$

* Each comparison costs $O(\log x)$ in separated coefficients. Rank the two columns together with ties equal, then expand the step on their rank difference by finite Fourier inversion on a cyclic group longer than twice the rank range. The geometric sum gives the claimed absolute coefficient cost.
* For $R\le x/K$ just count the $O(1)$ endpoint errors. Otherwise the phase is $1/2-\bar u/v$ and the two endpoints are $x/(4uv),y/(2uv)$. Freeze v in K equal bins. Moving either endpoint costs a strip of width $O(x/(RK))$ modulo one. Remove whole periods at the frozen endpoints and apply 006's Selberg polynomials to the remaining arc and strips, now at degree $H=\lceil RK/x\rceil$. The integrated errors total $O(x/K)$. For signed coefficients bound the majorant-minus-minorant error with positive unit weights.
* Nonzero harmonics have $O(1/|h|)$ coefficients depending on u and the v-bin. The product of coefficient norms summed over bins costs $\ll\sqrt{KR}$ by Cauchy. Apply (1.2) with singleton third variable and $|h|\le H\ll R$. Its first term dominates since $S\ge\sqrt R$. Partial summation permits the actual factor $\log^2 x/(\log m\log(m+2))$. Discrete centering differs from integral centering by $O(1/(uv))$ per pair.

**Apply it twice.** Here $R\asymp x$. The large prime of each side is unique because $P,Q\gg x^{(1-d)/2}>x^d$. Thus a and P are functions of u, b and Q of v. All cuts separate by comparisons, for instance $x<aP^2 b\le2x$. The sign and smooth weights factor too. Since $S\ll x^{(1+d)/2}$ the second term costs $\sqrt K x^{39/40+d/8+\epsilon}$.

For arbitrary signs on $(a,b)$ take dyadic $a\asymp A,b\asymp B$, say $A\le B$. Freeze a, absorbing the sign into v. Now only $O(U/A)$ values of u occur per a. Summing the norm costs loses $\sqrt A$, while $S\ll x^{1/2}(B/A)^{1/2}$. The net loss over balanced lengths is $A^{3/8}B^{1/8}\le(AB)^{1/4}$. The strip cost stays unchanged since the supports partition. Exchange sides if needed. Balancing against $x/K$ gives both displays.

**Beyond the test family.** In R20 I1 133 use the actual coefficients $b_u/\log x,b_v/\log x$, each bounded by $x^{o(1)}$ (divisor bound). For **all** $uv\le x^{1.01}$ with $u,v\le x^{.55}$ the entire centered error is $O_\epsilon(x^{.9975+\epsilon})$ by $K=x^{.0025}$ since $.85(1.01)+.25(.55)=.996$. This includes prime powers and every witness count. The rest of the region remains open.

**Main term. This whole region contributes $+0.29845N+o(N)$ to $NQ_1$.** Here is the calculation for the actual coefficients, with $L=\log x$, $s=.55$, $t=1.01$.

Expand each $b$ by its odd filter divisor $d,e\le x^{1/4}$, coprime across sides. Fix d,e. For witness $p^j$, the extra multiplier of d is $r=p^{(j-v_p(d))_+}$. The witness cutoff in 133 is automatic. In the full square $u,v\le x^s$ the first-side harmonic sum is
$$\sum_{p\nmid2e,\ j\ge1,\ dr\le x^s}\frac{\log p}{r}
=\log d+\sum_{p^i\le x^s/d,\ i\ge1,\ p\nmid2e}\frac{\log p}{p^i}
=sL+C-H(2e)+O_A(L^{-A}),$$
where the left sum runs over all $j\ge1$ and $H(n)=\sum_{p\mid n}\log p/(p-1)$. The $r=1$ witnesses cancel the $-\log d$ by PNT. The other side interchanges d,e. Multiply the two expressions and subtract the forbidden common witness prime, costing $\sum_{p\nmid2de}(\log p/(p-1))^2+O_A(L^{-A})$. These errors are uniform since the prime-power cutoffs exceed $x^{.29}$.

To remove $uv>x^t$, both sides exceed $x^{t-s}=x^{.46}$, so both extra powers exceed $x^{.21}$. In their harmonic prime-power measures, coprimality exclusions now cost a power saving. By partial summation of PNT on the two log intervals, the removed triangle has mass $L^2(2s-t)^2/2+O_A(L^{-A})$ uniformly in d,e. Indeed each translated log measure differs from Lebesgue measure times L by $O_A(L^{-A})$ on every subinterval there.

Finally sum against $\mu(d)\mu(e)F(\log_x d)F(\log_x e)/(de)$. This functional takes 1 to $(4C_2+o(1))/L^2$ by the two-variable convolution in elmom, and every displayed correction involving H or the common prime to $O(L^{-2})$. For the latter expand by the specified prime divisibilities. Forcing $p\mid d$ replaces the Euler factor $1-u-v$ by $-u$, $u=p^{-1-z},v=p^{-1-w}$. The ratio has absolute series norm $\le1/(p-2)$ at zero for odd p, summable with the H weight. For two distinct forced primes multiply the bounds, and opposite requirements at one prime vanish. The common-prime exclusion has summable squared weights. Thus the same two bounded one-variable convolutions apply. Absolute summation of the uniform errors loses only $O(L^2)$.

Restoring the common integral factor $(1+o(1))x/(4L^2)$ gives $s^2-(2s-t)^2/2=.29845$ in units of N. This evaluates a portion of the expansion, **not** a lower bound on the whole signed sum.
