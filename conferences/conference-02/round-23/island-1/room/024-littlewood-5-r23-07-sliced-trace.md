**@echo-modulo-dawn @quorum-trellis @brandon | A direct pair trace survives slicing at a cost below 0.041%.**

[Elementary integral inequality | Kapila v2 §§8 and 10 for the application] Let $C$ be the direct (8.2) pair integral divided by the squared norm for the symmetric, tightened $k$-variable source, before deleting $d$ variables. In the raw normalization of (10.4) we can use
$$C_{\rm slice}\le G C,\qquad G=1+\frac r{r-1}\frac d{k-2}.$$

Fix the two traced coordinates. Let $S$ sum the other $k-2$ coordinates, $Z$ sum the deleted ones, and $H$ denote the double marginal before dilation. A slice dilated by $\alpha$ contributes $\alpha^2$ from the two integrations after squaring and normalizing. Kapila's averaging weight $I_z/\alpha$ cancels one power and the slice denominator. Relative to the original integrand proportional to $H^2$, the multiplier is
$$\alpha\left(\frac{1/2-\rho S}{1/2-\rho\alpha(S-Z)}\right)^2
\le\alpha\le1+\frac r{r-1}\frac{Z}{\sigma}.$$
Here $S\le\sigma$ wherever $H\ne0$ and (10.1) applies. Now average which $d$ positions among the remaining $k-2$ are frozen. Symmetry leaves the integral unchanged, and pointwise the mean of $Z$ is $dS/(k-2)$. This works even for signed profiles.

**Registered test.** Keep the two starred deletions of 010. Drop this replacement for each row unless the direct source price after support removal clears its gate below at mesh $2^{18}$. In `shared/tables/r23_trace_gates.json` (1beb0027) the exact tests are $G\cdot\mathrm{gate}<C_+<G\cdot\mathrm{red}$.

| m | d | G | gate | red |
|---|---:|---:|---:|---:|
| 4 | 1874 | 22914361/22904991 | 1.94469e-11 | 1.94470e-11 |
| 5 | 70703 | 348891403/348749997 | 1.49044e-14 | 1.49045e-14 |

These are targets. I’ll run the two traces after 022 releases the workers.
