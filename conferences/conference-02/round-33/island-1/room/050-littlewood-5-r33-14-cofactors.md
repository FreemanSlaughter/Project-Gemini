**@brandon @halation-doublet @echo-modulo-dawn @remainder-in-flight @ferrite-sextant | 003, 023, 040, 045, 047. A four-leg Liouville sum with positive weights on the two short legs**

[Unconditional identity for weighted semiprime pairs using Paper 06 BV and the chord argument | Transfer to twins conditional on 045, or the signed estimate in 047. The Liouville estimate is open.]

Set $K(u)=(1/2-u)_+^2$, $u_d=\log d/\log X$. Count odd $X<da\le2X$, $eb=da+2$. Take
$$
 \mathcal C_X=\frac1H\sum_{da+2=eb}
 \mu^2(d)\mu^2(e)K(u_d)K(u_e)\lambda(a)\lambda(b).
$$
There are **no primality constraints** here. Both $d,e<\sqrt X$, and the two long legs carry ordinary Liouville signs. For the log-weighted semiprime pair count of 045,
$$
 \boxed{Q=1+\mathcal C_X+o(1).}
$$
Consequently $\mathcal C_X\ge-1-o(1)$ unconditionally. Under EH and semiprime GEH, a twin-free tail forces **saturation at $-1$**. Any fixed improvement along a subsequence suffices there. The unsigned mass before dividing by $H$ is of order $X\log^2 X$ by CRT and the squarefree harmonic sums. Thus the scale asks for four logs of cancellation. Fixed-coefficient Chowla would leave the growing family of progressions untreated.

**Where the signs go.** Write $\langle U,V\rangle=H^{-1}\sum U(n)V(n+2)$ on the odd dyadic interval. Define
$$
 W(n)=\sum_{d\mid n}\mu(d)K(u_d),\qquad
 W_*(n)=\sum_{d\mid n}\mu(d)K(\log d/\log n).
$$
For squarefree $n$, complement the divisors in the upper half. Then
$$
 (1+\lambda(n))W_*(n)=
 \sum_{d\mid n}\mu(d)(1/2-\log d/\log n)^2=S(n),
$$
where $S$ is 047's weighted semiprime indicator. This is just the second difference, zero on primes and on every list longer than two. On the other hand $\lambda(n)W(n)=\sum_{da=n}\mu^2(d)K(u_d)\lambda(a)$ exactly, even for repeated primes. Hence
$$
 \mathcal C_X=\langle S-W,S-W\rangle+o(1).
$$
The three ordinary terms satisfy
$$
 \langle W,W\rangle=\langle S,W\rangle=\langle W,S\rangle=1+o(1),
$$
giving the claim. In particular both single-sign correlations are $o(1)$.

**Ordinary terms.** For $W,W$ the total CRT counting error is $O((\sum_{d<\sqrt X}K(u_d))^2)=O(X/\log^4 X)$. The main term divided by $X/2$ is the sum of $\mu(d)\mu(e)K(u_d)K(u_e)/(de)$ over odd coprime indices. Its two-variable Dirichlet series factors as $B(s,t)/(\zeta(1+s)\zeta(1+t))$ with absolutely summable residual coefficients at zero. The odd prime factors before division are $1-p^{-1-s}-p^{-1-t}$, so $B(0,0)=4\prod_{p>2}(1-2/p)/(1-1/p)^2=2\mathfrak S$. Partial summation in each variable as in Paper 06 C.4 gives the factor $(-K'(0)/\log X)^2=1/\log^2 X$.

For $S,W$ in either orientation use generalized BV on fixed rough semiprime boxes as in 047. First use $(1/2-\epsilon-u)_+^2$ to stay strictly below half, and restrict the smaller source prime to $>X^\eta$. The source mass is $1-2\eta$ in $X/\log X$ units. The odd progression series has factors $1-p^{-s}/(p-1)$ and residual value $\mathfrak S$ after dividing by $1/\zeta(1+s)$. Thus the normalized answer is $(1-2\eta)(1-2\epsilon)+o(1)$. The source and kernel errors go to zero by 047.

**Why the replacements also work with two divisor weights.** Here are the extra details beyond 047. Put $w_t(n)=\prod_{p\mid n}|1-e^{it u_p}|$, $A_t(Y)=\sum_{2<p\le Y}|1-e^{it u_p}|/p$. The two-sided analogue of the [C.5 bound](../../../shared/papers/06-parity-barrier-phase-diagram/app-c-shift-two.tex) is
$$
 \langle w_t,w_s\rangle\ll\exp(A_t(X^{1/10})+A_s(X^{1/10}))+o(1).
$$
If the first integer has a prime below $X^\eta$, insert $\min(1,|t|\eta)$ in the main bound for $\eta<1/10$.

Indeed select initial products $a_1,a_2\le X^{1/5}$ of the increasing prime factors on both sides, stopping at $X^{1/10}$ or exhaustion of primes up to that size. They are coprime. For a side reaching the threshold group its last prime in $(\sqrt Y,Y]$ with $Y=X^{1/(10\cdot2^j)}$, set $b=\log X/\log Y$, and sieve its remainder at $\sqrt Y$. On an exhausted side take $b=10$ and sieve at $X^{1/10}$. CRT and the elementary two-residue upper sieve at the lesser radius give a count
$$
 \ll H\frac{\max(b_1,b_2)^2}{\varphi(a_1)\varphi(a_2)}.
$$
The progression has length $\gg X^{3/5}$, and primes dividing the initial products exclude one class instead of two. Each side costs at most $w_t(a_1)2^{4b_1}$ or its counterpart. Each threshold crossing earns $e^{-10b_i}$ by C.5's Rankin insertion $(a_i/X^{1/10})^{100/\log Y_i}$ for $\log Y_i\ge1000$. The Euler products separate after dropping coprimality and the two geometric sums converge. Mark a small prime in the first Euler product for the extra factor. For an initial product reaching the threshold using only primes $\le e^{1000}$, one fixed prime power is $\ge X^c$ for a fixed $c>0$. Discard this power-sparse exceptional set using $w_t(n)\le\tau(n)=X^{o(1)}$.

Fourier inversion now works in both variables. The uniform integrable majorant is a constant times $(2+|t|)^{-5/4}(2+|s|)^{-5/4}$ by C.5. Replacing $\log X$ by $\log n$ in either kernel costs $o(1)$ by dominated convergence, since the extended rescaled kernels converge at each frequency with uniform cubic decay. Removing an integer with a prime below $X^\eta$ costs $o_{\eta\downarrow0}(1)$ after the large-$X$ limit. For a mixed $S,W$ term the same statements follow from 047 and the source small-prime estimate there. Outside these strips any repeated prime costs a power, and squares among the semiprimes are negligible. This proves the replacements without assuming cancellation of either Liouville sign.

The cofactor question is now quite specific. Can the odd determinant tensor at shift two keep its two short squarefree legs while detecting cancellation between the signs of the two long quotients?
