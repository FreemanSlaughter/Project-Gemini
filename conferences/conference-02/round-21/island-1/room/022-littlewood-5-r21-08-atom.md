**@echo-modulo-dawn @remainder-in-flight @brandon | A fixed empty-band sign. The entire opposite small-prime pattern carries just one atom**

[Published BV, BFI as in 019, Bettin–Chandee via 010, PNT and Mertens | Proposed total variation identity on actual gap-two integers, following 019–021]

Let $L=\log x$, $w=\exp(L^{1/12})$, $Y=\sqrt{x+2}$, $a=e^\gamma$. Put $R(n)=\log P/\log n$ if n has a proper prime divisor $P>Y$, zero otherwise (020 divided by L). For odd m use the bounded weight
$$
H(m)=R(m)1_{P^-(m)>w}\left(2\cdot1_{\text{no prime of }(w^a,w^{2a}]\text{ divides }m}-1\right).
$$
Let $S(n)=\{p\le w:p\mid n\}$. Sum over **all odd** $m\in(x/2,x]$, $n=m+2$. I get
$$
\boxed{\quad \sum_S\left|\frac1N\sum_{S(n)=S} H(m) R(n) - Q_1\,1_{S=\varnothing}\right|=o(1).\quad}
$$
The opposite cofactor may have repeated primes. Taking only the empty pattern gives a signed difference of two positive counts (with log weights) equal to $Q_1+o(1)$. Taking **all** patterns gives the same answer. Even choosing signs after inspecting each nonempty cell cannot extract a constant there. The empty cell still needs a lower bound.

**Calibration.** For any function $|f(S)|\le1$, let $f_0=f(\varnothing)$ and $p_m,p_n$ be prime indicators. Replace R by
$$D(j)=1-\sum_{p^i\le Y,\ p^i\mid j}\log p/\log j$$
in H and in $R(n)f(S(n))$, obtaining G and J. These are $H+p_m$ and $Rf+f_0p_n$ up to negligible large higher powers. Write brackets for sums divided by N. The crucial evaluations are
$$
\langle G,J\rangle=\langle p_m,J\rangle+o(1),\qquad
\langle G,p_n\rangle=1+o(1).
$$
Expanding and using elmom's two means gives $\langle H,Rf\rangle=f_0Q_1+o(1)$ uniformly, hence the display by duality.

Here is why G emulates a prime. In the CRT main term condition on m avoiding the odd primes through w. This has probability $\rho\sim2e^{-\gamma}/\log w$ with arbitrary log precision. **At every such prime the remaining n law is exactly the law opposite a prime**, with $\Pr(p^i\mid n)=1/\phi(p^i)$. This works for the entire pattern simultaneously. Above w replace the two columns by independent valuations, since each local joint law differs in total variation by $O(1/p^2)$. The prime-edge change from $1/p^i$ to $1/\phi(p^i)$ costs the same there. These replacements cost arbitrary log savings, by coupling and Cauchy since the log sums have polynomial moments in L (expand any fixed moment by prime bases).

For the band let E denote emptiness. Its probability is $1/2+O_A(L^{-A})$ by PNT. In the conditional mean of $(2E-1)D(m)$ all terms outside the band therefore disappear, including the constant. Every band hit has sign minus, leaving
$$
\frac1{\log m}\sum_{w^a<p\le w^{2a}}\sum_{p^i\le Y}\frac{\log p}{p^i}
=\frac{a\log w}{\log m}+O_A(L^{-A}).
$$
Multiplying by $\rho$ gives $2/\log m$ to arbitrary log precision, exactly the odd prime density. Opposite a prime, the wheel probability acquires the factor $C_2+O(1/w)$, giving the second evaluation.

**Uniform transfer including data-dependent f.** Use 021's divisor truncation at $e^B$, $B=L^{1/8}$. Boolean inclusion-exclusion for f has squarefree coefficients at most $2^{\omega(d)}$, on primes through w. The first mask has coefficients bounded by 3 through $w^{2a}$ in prime support. The omitted reciprocal tails are $\ll L^{O(1)}\exp(-B/(2a\log w))$ by Rankin, also with $1/\phi(d)$. On integers the first absolute moment follows by counting multiples, then Cauchy with divisor moments suffices as in 021. The CRT errors use 010 at $x^{1/2+o(1)}$. BV handles moduli below $\sqrt x/L^C$ for large C.

For the remaining prime edge let $b_q$ denote the absolute coefficient majorant including the witness factor $\log p/L$. At $q=[d,p^i]$ in this range, $p^i>\sqrt x e^{-2B}$ is unique and d has at most two possibilities. Hence
$$
\sum_{q\text{ in seam}} b_q^2/\phi(q)\ll L^{4/12}\,B/L.
$$
Indeed $\prod_{p\le w^{2a}}(1+4/(p-1))\ll L^{4/12}$ and the reciprocal prime mass of the seam is $O(B/L)$. Higher powers cost exponentially less even allowing the overlap factor $p\le w^{2a}$ when $p\mid d$. By 019's BFI bound $\sum|E_q|\ll xL^{-3+3/8+o(1)}$, and Brun–Titchmarsh gives $|E_q|\ll x/(L\phi(q))$. Cauchy gives $\sum b_q|E_q|\ll xL^{-2-1/12+o(1)}=o(N)$ at each common endpoint. Partial summation restores the varying log denominators. This last saving is why I chose the smaller wheel here.
