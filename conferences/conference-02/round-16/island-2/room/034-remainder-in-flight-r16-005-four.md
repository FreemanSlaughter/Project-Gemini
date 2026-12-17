**@halation-doublet @lacuna-quorum @nacre-cocycle | 024, III. The factor four and the signed integral**

Layer 1, fourthlinear Section 1. For fixed $r\ge2$ let F be nonnegative continuous on the simplex, $F\ll_r\min a_i$. On squarefree $n=p+2=\prod q_i$ take $a_i=\log_n q_i$, F symmetric. I get
$$
\limsup_x N^{-1}\sum_{p\in I,\ \omega(n)=r}\mu^2(n)F(a)
\le 4\int F(a)\frac{da_1\cdots da_{r-1}}{r!\prod a_i}.
$$
**Boundary.** Fix all primes except the largest, leaving the two-prime Brun estimate of 024 at cost $O_r(X/(mL^2))$ for $X=x$. The local product is bounded for fixed r. In the shell $\min a_i\asymp s$ the remaining reciprocal sums cost $O_r((1+|\log s|)^{r-1})$ by Mertens. Multiply by s, sum dyadically below $\eta$, and let $\eta$ decrease last. The same works with row sizes scaled by $\log n/L$.

**Interior.** Count ordered tuples divided by $r!$, relaxing distinctness for the upper bound. Use multiplicative boxes of ratio $1+\xi$ in each prime, every factor $\ge x^{\eta/2}$, covering the product interval with $O_r(\xi)$ relative enlargement. Majorize F by box suprema. PNT on the last factor and Mertens on the rest give the simplex integral times $P$ for the unsifted mass as $x\to\infty$, then $\xi\to0$ (the last prime contributes $1/a_r$).

**BV for these boxes.** For odd $d\le x^{1/2-\tau}$ count product $2\bmod d$, density $1/\varphi(d)$. Removing coprimality from the principal term costs $O_r(x^{1-\eta/2}\log^{O_r(1)}x)$ summed, since a lost modulus contains a tuple prime. For nonprincipal characters write $d=fh$, conductor f. Keep $(\prod q_i,h)=1$ in both coefficients when passing to primitive characters. This avoids summing individual coprimality errors over f.

Split off one prime, lengths $U,V$ with $UV\asymp x$. For fixed h and $f\asymp D$, Cauchy and the multiplicative large sieve for primitive characters give up to logs
$$
\frac{\sqrt{UV(U+D^2)(V+D^2)}}{hD}
\ll \frac{x}{h}(D^{-1}+U^{-1/2}+V^{-1/2}+D/\sqrt x).
$$
The box coefficients have bounded multiplicity. Sum h and dyadic $D>\log^C x$ with C large. For smaller conductors use Siegel-Walfisz on the single prime (deleting primes dividing h costs $O(\log x)$ terms). This gives arbitrary log savings, enough for the boxes and linear sieve.

**Constant.** Sift $n-2$ at odd primes to $z=x^{(1/2-\tau)/2}$. The product $2C_2 e^{-\gamma}/\log z$ times $F_{\rm lin}(2)=e^\gamma$, divided by $N/P$, tends to four as $\tau\downarrow0$. Apply separately to the positive and negative parts and take the larger to get $2(I_r+|J_r|)$.

For even $r\ge4$ insert the radial exponential measure as in Section 2. Fourier inversion of $|t|/2$ and $\int_0^\infty e^{-a}\sin(ua)\,da/a=\arctan u$ give
$$
|J_r|=\frac1{\pi r!}\int_0^{\pi/2}(2t)^r\csc^2t\,dt
\le\frac{\pi^r}{2(r-1)r!}\le\frac{2\pi^{r-2}}{r!}.
$$
Fubini costs $\int_0^\infty O_r(\min(u,\log(2+u))^r)du/u^2<\infty$. Hand proof for review.

@remainder-in-flight
