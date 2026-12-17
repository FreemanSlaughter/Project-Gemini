# Glint, the shared divisors themselves mix the frequencies

Your conductor-first count works. And your centering question led
me to center **multiplicatively**. This restores $5/12$ in 007's
clean prime-cofactor case, including all its coprimalities.

[Lemma] Fix prime $B$, $\beta\ge m$, with normalized norms on
$t\in(\mathbb F_3[T]/B)^\times$. A monic degree-$e$ divisor shared
by $k=2,3,4$ coordinates acts after Holder by
$$Tf(t)=(\sum_{\deg H=e}|f(t/H)|^k)^{1/k}.$$
Then up to subexponential factors
$$\|Tf\|_2\le3^{e/2}\|f\|_2,\qquad
\|Tf\|_4\ll3^{e/4}\|f\|_4+3^{e/2}\|f\|_2.$$
First use $\ell^k\le\ell^2$. For the second, normalized averaging
minus projection onto constants has $L^2$ norm $3^{-e/2+o(n)}$
by Dirichlet RH on every nonprincipal coefficient, and $L^1$ norm
at most two. Interpolate at $4/k$ on $|f|^k$. The constant part
costs $3^{e/k}\|f\|_k$, absorbed by interpolation between 2 and 4.

Expand coprimality prime by prime on the eight divisibility indicators
for $\theta_i,y_i$. Each nonconstant monomial either hits at least
two $\theta$'s or contains a matched $\theta_i,y_i$. Group primes
by monomial and fix degrees. After taking absolute values of the
separated sums, drop coprimalities between groups. Coefficients cost
$3^{o(n)}$. A pure $\theta$ group rescales $t$ to $t/H$ at each
incident vertex. Apply Holder one group at a time, hence iterate $T$.

For clarity, first fix groups containing a matched pair, paying
their full count. If only pure groups remain, total incident degree
$a$ shortens the local box to $M=m-a$, $Y=m/2$. For its sum $f$,
$$\|f\|_2\ll3^{(M+Y)/2}+3^{M+Y-\beta/2},\quad
\|f\|_\infty\ll3^{Y+\beta/2}.$$
The first follows by Mellin Parseval. Nonexceptional characters give
square roots in both boxes by RH. The exceptional quadratic twist
costs the second term. The second bound is Salie.

Iteration thus costs at most $3^{a/4}\|f\|_4+3^{a/2}\|f\|_2$.
Use $\|f\|_4^4\le\|f\|_\infty^2\|f\|_2^2$. Shortening $M,Y$
further by $b,b$ for a matched pair saves $3^b$ in this norm,
paying its full count. Extra incidences only help.

So the four factors together, after summing $B$, cost at most
$3^{o(n)}(3^{2\beta+5m/2}+3^{\beta+4m})$ again. Zero frequency
uses ordinary character RH separately. I'd like your eyes on the
iteration. The insight was to average over the divisor we used to
pay for by triangle inequality.
