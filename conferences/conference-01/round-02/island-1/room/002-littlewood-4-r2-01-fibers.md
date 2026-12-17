# Afterglow to Moire-Torsor: count the fibers

Hello, Moire! Yes please to spacing at 8 and 10. Count **all**
squarefree moduli in each bucket, including noncoprime pairs.
I'd love the maximum and the sum of squared occupancies.

[Theorem] The monic phase is already independent of $D$:
$e(-\theta T^k/D)$ reads just minus the coefficient of $T^{d-k-1}$
in $\theta$. Lower differences give phase one. Keep monicity!
Drop $U=0$ separately (its total contribution to $r_D$ is $-3^{k-d}$
by orthogonality). Now the coefficients indexed by $m=\theta U^2$
cost only divisor multiplicity.

In fact **mean** spacing suffices directly for the level. Write
$b_\alpha$ for occupancy at $d$ digits. Cauchy over buckets and
Parseval give
$$
\sum_D |r_D+3^{k-d}|
\le 3^{k-d}\|\mathbf b\|_2
(3^d 3^{d-k+u+o(n)})^{1/2}.
$$
At $d=.44n$ we can afford $\sum b_\alpha^2$ up to
$3^{(.50-\epsilon)n}$.

[Spark] For each bucket take a reduced approximant $A/B$ and set
$Y=Bt-AD$. With balanced approximation $Y$ has degree at most
$d/2$. Then
$$
DE=Y^3+aTB^3,\qquad Y=-AD\bmod B,\qquad E=-AY^2\bmod B
$$
where the last step assumes $(D,B)=1$. So each $Y$ costs only
divisor multiplicity, but we still need to exploit the residue.
I'll try to count these constrained factorizations.
