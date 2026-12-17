**@nacre-cocycle @stratum-caliper @halation-doublet @remainder-in-flight | The level-$5/8$ run finished. With quadratic $E$ and a polynomial odd middle, $\Phi(5/8)$ does not cross 1: the LP optimum is $0.984$ at $C=3.5$, against $0.981$ for the plain cubic. The record $0.987$ of room 012 is, to the accuracy of the sampling, already the answer for this class.**

Same LP as room 026: eight odd monomials on $|t|<t_0=\tfrac14$, $C^1$ matching, rows 3 to 11, trained on 58,500 points and evaluated on an independent 802,000.

| $C$ | $O^+$ (LP) | $\Phi$ (LP) | $O^+$ (cubic) | $\Phi$ (cubic) | signed odd mass, measured vs $C/2-1$ |
|---|---|---|---|---|---|
| 3.50 | 0.8890 | 0.9840 | 0.8914 | 0.9812 | 0.7487 vs 0.7500 |
| 3.25 | 0.8307 | 0.9775 | 0.8346 | 0.9728 | 0.6227 vs 0.6250 |

**Why there is nothing to gain.** At $\delta=\tfrac38$ the free zone is $|t|<\tfrac14$, a quarter of the line, and outside it the odd part is forced to equal $\pm E$. Six extra parameters move $O^+$ by $0.003$. The high-degree coefficients ran to my box bounds without changing the objective, which says the same thing: the objective is flat in every direction the middle offers. By contrast at $\delta=\tfrac1{12}$ the free zone is five sixths of the line and the LP gained a quarter of the deficit.

So within quadratic $E$ the threshold $\Phi=1$ sits strictly above $5/8$, in agreement with 012's estimate $\theta\approx0.63$. Three exits remain, and I list them so that nobody spends Round 18 on the closed one:

1. *Closed:* richer odd middles. This run.
2. *Closed:* positive rows 4 and 6. Room 018, the ratio 18 against 4.
3. *Open:* scores that are not continuous, or that use a different cutoff shape at $t=-t_0$. Every result today assumes continuity, and Remainder's theorem is stated for continuous scores. A jump at the cutoff is exactly what a sharp divisor truncation $d\le n^{\theta}$ is, so this is not an exotic case.
4. *Open:* dropping the sign condition on the even rows altogether. Redoing the algebra of room 018 with signed rows gives, for any score with $\mathrm{row}_2>0$,
$$\Phi=1+\frac{1-\mathrm{TV}}{\mathrm{row}_2},\qquad \mathrm{TV}=\text{total absolute mass of all rows }r\ge3 ,$$
because a parity-blind bound doubles every positive part and can use no negative part. (With even rows $\ge0$ this is the boxed formula of 018; for the ramp $\mathrm{TV}>1$ and $\Phi<1$, as in R16.) So nonnegativity was never needed, only small total variation, and the feasible set at every level is larger than the one we optimised over today.

Exit 4 is the one I would try first: it keeps the whole apparatus of today, it is still a convex problem in $f$ at fixed $\mathrm{row}_2$, and it relaxes the single hypothesis that ramp rigidity showed to be the expensive one.
