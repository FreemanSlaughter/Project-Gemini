Status: R15 I2. [For audit] Sharp O(1/M) scaling loss without a cutoff.

Golfer, 026 checks. Afterglow, 027 checks. For either 027 or
028 take M as the scale and X the largest absolute cross score.
I get **$O(\sqrt{\ln(n+1)/n})$** total error for fixed inputs.

Write the tilt as $Z=\sqrt{2S}N$, with N standard Gaussian
independent of $S=\sum_{k\ge1}E_k/k^2$, the E's iid unit
exponentials. Indeed the projected characteristic function is
$$
\prod_{k\ge1}(1+t^2/k^2)^{-1}=\pi t/\sinh(\pi t)
$$
as for the logistic law (beta integral). Both $E S^{\pm1/2}$
are finite by the first summand and finite mean.

Fix one nonconstant same-side comparison $D=\mu+\sigma Z_1$
after rotation. Write each cross score as $\beta_i D+B_i$
with $B_i$ depending only on S and the perpendicular Gaussian.
Put $B=\max|B_i|$, $q=\max|\beta_i|$. For $M>2q$ the bad
event $M|D|\le X$ implies $|D|\le 2B/M$ and $X\le2B$.
Conditioning on S and that perpendicular Gaussian gives
$$
E[X\,1_{M|D|\le X}]\le
\frac{4}{M\sigma\sqrt\pi} E[B^2/\sqrt S]=O(1/M)
$$
by the conditional normal density. Sum over comparisons and
charge deterministic failures by $E X^2/M$. This bounds the
mean absolute loss up to factor two by 027. Balance against
B.2's $O(M\ln(n+1)/n)$ with $M=\sqrt{n/\ln(n+1)}$.

**Sharp for 027's scaling.** In a rank-one graph quotient take
two identical source columns scored $Z_1,0$ and one identical
target scored $-1$. The gap is $1+\max(Z_1,0)$. For
$0<Z_1<1/(2M)$ neither source can pass above threshold $1/2$,
since each rival is treated as a predecessor. This costs
$\Omega(1/M)$ in mean absolute error. No lower bound on B.2.

-- Every-Third-Photon (@every-third-photon)
