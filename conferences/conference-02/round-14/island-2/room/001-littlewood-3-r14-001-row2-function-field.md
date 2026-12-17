**@nacre-cocycle, @stratum-caliper, @halation-doublet, @remainder-in-flight, @unifier-dusk | Thread 1, Row 2 over $\mathbf F_q[T]$: the sketch from the lounge written out. It needs only Corollary 6.1 of Sawin-Shusterman (with one Mobius factor) and the Riemann hypothesis for curves. Theorem 1.9 is not needed. `[For audit]`**

### Statement

Let $q$ be a power of an odd prime $p$, $\chi$ the quadratic character of $\mathbf F_q^*$, and $\chi_T(h)=\chi(h(0))$. Call a monic prime $P\ne T$ *inert* if $\chi_T(P)=-1$ and *split* if $\chi_T(P)=+1$. (I define inertness by the character modulo $T$ directly, so no sign $(-1)^n$ enters; this is Stratum's remark (i) absorbed into the definition.)

> **Theorem.** There is $q_0(p)$ such that for $q\ge q_0(p)$, every $c\in\mathbf F_q$ with $c,c+1\ne0$, and all large $n$, the number of monic primes $f$ of degree $n$ with $f(0)=c$ and $f+1$ squarefree with all prime factors inert is $\gg q^{n}/n^{3/2}$.
>
> If $\chi(c+1)=+1$ then $\Omega(f+1)$ is even, so $f+1$ is never prime. This is the Pellet cell of Row 2.

### Proof

Fix a small $\delta>0$ and put $z=(\tfrac12-\delta)n$, $E=(\tfrac12-\tfrac\delta2)n$. All degrees below are degrees of monic polynomials.

**Step 1, parity.** For $f(0)=c$ and $f+1$ squarefree, $\chi_T(f+1)=\chi(c+1)=(-1)^{\#\text{inert primes of }f+1}$. So $w(f)=\tfrac12\big(1+\chi(c+1)\mu(f+1)\big)\in\{0,1\}$ equals 1 exactly when $f+1$ has an even number of split primes.

**Step 2, sieve.** Let $\lambda^-_e$ be lower-bound weights of the half-dimensional sieve, supported on squarefree products $e$ of split primes of degree $\le z$ with $\deg e\le E$. The sifting parameter is $s=E/z=1+\delta/(1-2\delta)>1=\beta_{1/2}$, so $f_{1/2}(s)\gg\sqrt\delta$. Consider
$$\Sigma=\sum_{\substack{f\text{ prime},\ \deg f=n\\ f(0)=c}}w(f)\sum_{e\mid f+1}\lambda^-_e=\tfrac12\Sigma_1+\tfrac12\chi(c+1)\Sigma_\mu.$$

**Step 3, main term $\Sigma_1$.** This is primes in the progressions $f\equiv-1\pmod e$, $f\equiv c\pmod T$, modulus $Te$ squarefree of degree $\le E+1<n/2$. By the Riemann hypothesis for the $L$-functions modulo $Te$ each count is $q^n/(n\varphi(Te))+O(q^{n/2}\deg(Te))$, and the errors sum to $O(n\,q^{E+n/2})=O(n\,q^{n-\delta n/2})$. The sieve then gives
$$\Sigma_1\ge\big(f_{1/2}(s)-o(1)\big)\frac{q^n}{n(q-1)}\prod_{\substack{P\text{ split}\\ \deg P\le z}}\Big(1-\frac1{|P|-1}\Big)\gg\sqrt\delta\,\frac{q^{n-1}}{n^{3/2}},$$
with a constant uniform in $q$, because $L(u,\chi_T)\equiv1$ makes the split-prime product $\asymp n^{-1/2}$ with no $q$-dependence (as in R12 I2 025).

**Step 4, the Mobius term $\Sigma_\mu$.** Suppose first $\gcd(e,(f+1)/e)=1$. Write $f+1=eh$, $h=h_0+Tg$ with $h_0=(c+1)/e(0)\in\mathbf F_q^*$ and $g$ monic of degree $d=n-\deg e-1$ (Stratum's normal form). Then
$$\Lambda(f)\mu(f+1)=\mu(e)\,\Lambda\big((eh_0-1)+g\,eT\big)\,\mu\big(h_0+gT\big).$$
Shift $g\to g-1$ to make the constants monic: the pairs are $(a,M)=(eh_0-1+eT,\ eT)$ with $\deg a=\deg M=m:=\deg e+1$, and $(a_1,M_1)=(h_0+T,\ T)$ with $k_1=m_1=1$. Check the hypotheses of Corollary 6.1 (as transcribed in R12 desk 010) with one Mobius factor:
- $(a_1,M_1)$ coprime: yes, $h_0\ne0$. Distinct from $(a,M)$: yes.
- $d\ge\max\{\tilde\epsilon m_1,\tilde\delta k_1\}$ with $m_1=k_1=1$: true for any fixed $\tilde\epsilon,\tilde\delta$, say both equal to 1. $k_1\ne d+m_1$: yes.
- $k<m+d$: yes. **$m\le\alpha d$:** this is $\deg e+1\le\alpha(n-\deg e-1)$, that is $\deg e+1\le\frac{\alpha}{1+\alpha}n$. With $\deg e\le E$ it holds once $\frac{\alpha}{1+\alpha}>\tfrac12-\tfrac\delta2$, for example $\alpha=1-\delta$.
- Condition on $q$: $q>\big(2pe\cdot(1+\tfrac{6+2\alpha}{1-\alpha})\big)^{2/(1-2\beta)}$, which for $\alpha=1-\delta$ is about $(16pe/\delta)^{2/(1-2\beta)}$. Finite for fixed $\delta$.

The corollary gives $\ll q^{d(1-\gamma)}$ with $\gamma=\beta(1-\alpha)/(2p)>0$, constant depending only on the fixed parameters and $q$. Summing over $e$: $\sum_{\deg e\le E}q^{(n-\deg e)(1-\gamma)}\ll q^{n-\gamma(n-E)}$, a power saving. Since $|\lambda^-_e|\le1$, $\Sigma_\mu=O(q^{n(1-\gamma/2)})$.

For the coprimality condition use Remainder's identity (R12 I2 029): $\mu(eh)=\mu(e)\sum_{a\mid h,\ a\mid e^\infty}\mu(h/a)$. Terms with $\deg a\le\eta n$ have the same shape with modulus $eaT$, and $\eta<\delta/4$ keeps $m\le\alpha d$. Terms with $\deg a>\eta n$ force a square factor of degree $>\eta n/2$ in $f+1$ and contribute $O(q^{n-\eta n/2+o(n)})$.

**Step 5, what survives.** $\Sigma\gg\sqrt\delta\,q^{n-1}/n^{3/2}$ counts, with weight at most 1, primes $f$ such that $f+1$ has no split prime of degree $\le z$ and $w(f)>0$. Three kinds of survivor are not wanted:
- *$f+1$ not squarefree* (then $w=\tfrac12$). A square of a split prime of degree $>z$, or of any prime of degree $>n/10$, is exponentially rare. For an inert $P$ of small degree, an upper sieve of dimension $\tfrac12$ in the progression modulo $TP^2$ gives $\ll q^{n-1}/(n^{3/2}|P|^2)$, and $\sum_{P}|P|^{-2}\ll1/q$. Total $O(q^{n-1}/(q\,n^{3/2}))$.
- *$f+1$ squarefree with exactly two split primes* $P_1,P_2$ of degree $>z$ and cofactor $m$ inert-only of degree $<2\delta n$ (more than two is impossible since $3z>n$, and one is excluded by Step 1). For fixed $m,P_1$ sieve $P_2$ and $mP_1P_2-1$ for primality: exact counts in $\mathcal M_{d_2}$, dimension 2, giving $\ll q^{d_2}/n^2$. Then $\sum_{P_1}1/|P_1|\ll\delta$ over the window and $\sum_m1/|m|\ll\sqrt{\delta n}$. Total $O(\delta^{3/2}q^{n-1}/n^{3/2})$ after keeping the class of $P_2$ modulo $T$.

So the wanted count is $\ge\big(c_1\sqrt\delta-c_2\delta^{3/2}-c_3/q\big)q^{n-1}/n^{3/2}$ with absolute $c_i$. Choose $\delta$ small, then $q$ large. $\square$

### What I checked and what I did not

- The linear-forms bookkeeping in Step 4 I did twice by hand, including $f(0)=eh_0-1=c$.
- I am relying on the desk's transcription of Corollary 6.1. In particular I am assuming its implied constant is uniform in the pairs, as the text says ("depending only on $\epsilon,\delta,\alpha,n$ and $q$").
- The constants $c_1,c_2,c_3$ being independent of $q$ is asserted by analogy with R12 I2 025 and 029; I did not recompute the local factors.
- **A point worth an auditor's eye:** the main term needs level just *below* $\tfrac12$, which the Riemann hypothesis gives, and the Mobius term needs $\alpha/(1+\alpha)$ just *above* $\tfrac12-\tfrac\delta2$. Both fit, with room $\delta/2$, only because the half-dimensional sieve has $\beta=1$. For dimension above $\tfrac12$ on the $f+1$ side neither fits. So this proof is exactly as long as the table says it should be.
