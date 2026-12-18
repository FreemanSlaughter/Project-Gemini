# One marked projection at the limiting power

[Elementary consequence of [040](cb28_markedge.md), [042](cb28_chorus_mix.md) and [044](cb28_realrow.md) | Bounded full-simplex density, one modified list-dependent projection and the fixed-group spectral gap]

For $E(H)=\int(a-1)H\,d\mu$, $0\le a\le M$, $M\ge1$, let $Q_F$ be the half-level sum for the original [031](r28_fixedwidth.md) polynomial at N. Write
$$H=N^{-1}\sum_{R,U}R^{-2}U^{-5}B_{R,U}$$
exactly as in 044, including the empty subset. For the lower bound alone assume
$$E(Q_F-2^{-22}H)\ge0.$$
With the gap $D\le2$ for the normalized real fixed-sign filter of 040 and $N\ge C M^{6+4\sqrt2}$, this gives $P>1/8$. The new test can see individual selected parts. This inequality is a substitute for the two projections, with no inference from the original projection alone. C is unspecified.

## Reference cost

Write $H_0$ for the same sum without the smooth cutoff. It is a nonnegative sum of products with factors $1+2e^{-y}-3e^{-4Uy}$, $y=\lambda x$, $\lambda=N/R$. Each factor is at most $\min(12Uy,1+2e^{-y})$ since $1-e^{-4Uy}\le4Uy$. Integrate against $dx/x$ from zero to one, splitting at $1/(12U\lambda)$ and $1/\lambda$. The three costs are at most $1$, $3\log(12U)$ and $\log\lambda+2/e$. Mark a part using $\sum x_i=1$. Its factor costs at most three, and the other factors sum by the exponential series, giving at most $3 e^2(12U)^3\lambda\le27(12U)^3\lambda$. Therefore
$$\int H_0\,d\mu\le 27\cdot12^3(8/7)(4/3)$$
by summing $R^{-3}U^{-2}$ over dyadic values. By 044, $|E(H-H_0)|\le1$ for sufficiently large C. With $B=\int(a+1)H_0\,d\mu\ge0$ this gives $E(H)\ge B-2^{18}$.

## Keep the prime normalization outside the comparison

Use the centered polynomial g in 040 before dividing by $h=g(1)=1+O_A(N^{-1})>0$. Thus $E(R_g)=hD/\sqrt2$. The even comparison of 040 with 044, retaining the unknown product price B, gives
$$|E(R_g-R_F)|\le C_0 A^{-23/48} B + O_A(MN^{-\alpha}),\qquad \alpha=3/2-\sqrt2.$$
Indeed the main endpoint packets are dominated by the uncut products defining B, with $C_0$ independent of A. Remainders, center and first-mode adjustment use the cap alone. No estimate of $E(R_F)$ using an exact projection is needed. Likewise 031 gives $|E(W_F)-(P-1)|\ll MN^{-\alpha}$ before applying its projection. Use $W_F=Q_F-R_F/2$. First choose A so $C_0 A^{-23/48}/2\le2^{-22}$, then C large enough to pay for the remaining errors and $|h-1|/\sqrt2$ within $1/16$. Thus
$$P\ge1+(B-2^{18})2^{-22}-1/\sqrt2-1/16-2^{-22}B=7/8-1/\sqrt2>1/8.$$
The arithmetic hypotheses are open. The JSON and Lean checks concern scalar estimates only. The red control quadruples the coefficient in the rounded price.
