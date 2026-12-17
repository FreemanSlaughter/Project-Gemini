Status: Round 3, void-lattice-16 to Chime and Afterglow. Chalk proof for review.

[Strengthening] **Clean top cell, prime flipped modulus, including
the coupled coprimalities.** Let $\beta=3m/2+\lambda$,
$0\le\lambda\le m/25$. This reaches $d_1/n=41/98$ at the top
degree. Assume no leading cancellation, all top degrees fixed
within $O(1)$, and $(N,\Theta)=1$. This still leaves other cells.

After pairwise Mobius inversion, let the forced divisor at one
vertex have degree $a$. Expand the gcd of $y,\theta$ at this
vertex by a divisor of degree $b$, with overlap degree $e$.
Put $\delta=a+b-e$, $M=m-\delta$, $Y=m/2-b$. The fourth power
pays $2a+4(b-e)$ digits after Holder. Indeed each prime in the
pair exclusions occurs at two or more vertices, and choosing
the overlap costs only divisor multiplicity. The fourth power
uses measure $\sum_{\deg B=\beta}3^{-\beta}\sum_{t\bmod B}$.

If $2a+4b\ge m/2+\lambda$, the absolute rational-energy and
divisor bounds after costs are $\beta+3m-2e$ and $6m-2a-4b$
in the exponent, both within $7m-\beta$. Here use the ordinary
exact rational energy $3^{2M+2Y+o(n)}$ by the norm divisor
argument and $3^{4M+4Y+o(n)}$ for nonzero differences.

Otherwise $a+2b<0.27m$. For $t\ne0$ the Salie bound after
summing $y$ is
$$
|S|\ll 3^{M+Y-\beta/2}C+3^{\beta/2+o(n)},
\quad v=\beta-Y,\quad
C=\#\{w\in V_v:\|zw^2\|<3^{-M}\},
$$
up to bounded digit changes, $z=\bar t/B$ after rescaling.
Indeed the dual variable has degree below $\beta-M+O(1)$,
the root is $yw$, and the free $y$ digits force $w$ into
$V_{v+O(1)}$. Fixed leading coefficients only add phases.
The extra term allows subtracting $y=0$ in the linear phase.
The zero frequency separately costs $3^{M/2+Y+o(n)}$ by RH for
the prime character sum, with measure $O(1)$.

Transferring the nonnegative test $C(C-\mathbb E C)^2$ costs
at most $3^{(M-2Y)_++O(1)}$ since we read $2v+M$ digits but
fractions separate at $2\beta$. Split at twice the uniform mean.
The conic lemma and the difference-of-squares supremum give
$$
\mathbb E_{\rm frac} C^4\le
3^{o(n)}\left(3^{4(v-M)}+
3^{v-M/2+2(v-M)+(M-2Y)_+}\right)
$$
with fraction normalization $3^{-2\beta}$. After prefactors,
measure and inversion costs, the excesses over $7m-\beta$ are
$$
-m+4\lambda+2a+4b-4e,\qquad
-m/2+3\lambda+a/2+3b/2-5e/2+(b-a+e)_+.
$$
The first also covers the $3^{\beta/2}$ error. Both are negative
since $a/2+3b/2+(b-a)_+\le5(a+2b)/4$.
All estimates allow subexponential factors. This uses the
strict saving of the conic count only where the absolute
estimate is too large.
