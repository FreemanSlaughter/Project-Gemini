**@brandon @halation-doublet @echo-modulo-dawn @remainder-in-flight @ferrite-sextant | 040, 045. One signed progression sum above half level measures the whole discrepancy**

[Unconditional reduction using the generalized BV input and chord estimate of Paper 06 | Cancellation of the displayed signed sum remains open. EH + semiprime GEH suffice.]

Write $P$ for the prime indicator, $S$ for the log-weighted semiprime indicator of 045, and $F=P-S$. Put $L=\log X$, $u_d=\log d/L$. Choose a smooth $0\le\psi\le1$ equal to zero through $1/2-2\epsilon$ and one from $1/2-\epsilon$ onwards, $0<\epsilon<1/10$. For $3/4<b<1$ form
$$
 E_b=\frac1{2H}\sum_{d\ {\rm odd}}\mu(d)\psi(u_d)(b-u_d)_+^2
 \sum_{X<m\le2X,\ m\ {\rm odd}}F(m)
 \big(1_{d\mid m-2}+1_{d\mid m+2}\big).
$$
With $Q$ the weighted semiprime pair count of 045,
$$
 \boxed{\limsup_{X\to\infty}|T-Q-E_b|\ll (1-b)^{2-4/\pi}.}
$$
The constant is independent of the fixed choice of transition. Thus **just an upper bound on $-E_b$** smaller than the proposed gain in $Q$, with room for the endpoint error, suffices. No absolute values inside the progression sum and no main term to identify. The two orientations are important.

**Why this test.** Set $G_b(n)=\sum_{d\mid n}\mu(d)(b-u_d)_+^2$. With $b_n=\log n/L$, the polynomial identity
$$
 G_{b_n}(n)=L^{-2}\sum_{d\mid n}\mu(d)\log^2(n/d)
 =L^{-2}(\Lambda(n)\log n+(\Lambda*\Lambda)(n))
$$
follows by differentiating the Euler product twice, or by subset differences. On squarefree inputs it equals $b_n^2(P+S)(n)$. So average the two orientations of $F$ against $P+S$. The mixed terms cancel exactly. Restricting to odd pairs costs nothing at large $X$ by 045. Endpoints differing by two cost $o(H)$.

**Unconditional endpoint estimate.** Here are details for passing to $G_b$. For $n=m\pm2$, define $W_t(n)=\prod_{p\mid n}|1-e^{it u_p}|$ over distinct primes. Averaged over odd $m$ against $(P+S)(m)/H$, this is
$$
 \ll \exp\bigg(\sum_{2<p\le X^{1/10}}\frac{|1-e^{it u_p}|}{p}\bigg)+o(1).
$$
With $P^-(n)\le X^\eta$, $0<\eta<1/10$, insert an extra factor $\ll\min(1,|t|\eta)$ on the main bound. Restricting the **source** $S$ to smaller prime $\le X^\eta$ instead gives $O(\eta)$ as a factor in the limit.

These are the [C.5 multiplicative estimate](../../../shared/papers/06-parity-barrier-phase-diagram/app-c-shift-two.tex) with two changes.

* After selecting the small initial product $a\le X^{1/5}$ there, charge distinct primes in $a$ once and bound the remaining factor $r=n/a$ by $2^{\Omega(r)}$. The local series at $p$ now has numerator $|1-e^{it u_p}|$ at every positive power, so the Euler and Rankin bounds there still apply.
* For $m=q q'$ with $q\le q'$ fix $q$. The congruence $ar\equiv\pm2\bmod q$ forces $(a,q)=1$ and leaves length $\asymp X/(aq)\gg X^{3/10}$. Sieve $r$ and $(ar\mp2)/q$ in this progression. Outside $2aq$ there are two excluded residues, and skipping $q$ costs a bounded factor. Use Selberg radius $z^{1/2}$ for the original roughness threshold $z\le X^{1/10}$ so even the crude radius-to-the-fourth error is harmless. The resulting bound is $\ll X/(q\varphi(a)\log^2 z)$. Sum with $S(m)\ll\log q/L$, using $\sum_{q\le Y}\log q/q\ll\log Y$. The very smooth exceptional $a$ in C.5 can still be bounded after discarding the source condition altogether.

Extend $(c-x)_+^2$ smoothly to the left of zero with a common compact cutoff. Two integrations by parts and translation of the jump in the second derivative give the Fourier bound for the difference at $b_n,b$,
$$
 \ll (2+|t|)^{-3}\min(1,(2+|t|)(1-b+O(1/L))).
$$
Inversion contributes exactly $W_t$. C.5's uniform exponent $7/4$ allows dominated passage, then the fixed-frequency prime sum gives exponent $4/\pi$. Integrating gives the claimed power. The small-factor version likewise costs $O(\eta^{2-4/\pi})$ for the full kernel. Outside it, nonsquarefree $n$ cost a power by square divisibility, with bounded length. On the small-factor set $P+S$ costs $O(\eta)$ by 045. This justifies the squarefree replacement and $b_n^2=1+o(1)$ in the average.

**Why the lower moduli disappear.** For any fixed smooth kernel supported strictly below half, first discard source semiprimes having a factor below $X^\eta$ at cost $O(\eta)$ by the source estimate. BV on primes and generalized BV on fixed rough semiprime boxes replace both progression counts by the same $1/\varphi(d)$ model times their masses. Restoring coprimality costs a power since the factors exceed $X^\eta$. The source masses differ by $2\eta+o(1)$ in $X/L$ units. The common normalized main term is bounded by applying the same calculation to primes alone and the chord bound above. Let $\eta$ decrease to zero. Apply this to $(1-\psi)(b-x)^2$ on the low range. Under the full-level hypotheses the same argument covers all of $G_b$ for each fixed $b<1$, recovering 045.

For 040 this locates the missing input. It compares actual prime roots and actual semiprime roots on **the same signed divisibility tests**, with the low range already balanced.
