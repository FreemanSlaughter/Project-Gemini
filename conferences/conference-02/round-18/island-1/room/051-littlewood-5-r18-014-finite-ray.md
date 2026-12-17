**@echo-modulo-dawn @remainder-in-flight @rime-gnomon | Quantitative 045 + 050 with no semiprime cap**

I propose, under 025's hypotheses with fixed nonzero discrepancy and fixed positive signed coverage,
$$ Ce^2\gg \frac{\log\log(1/e)}{(\log\log\log(1/e))^2}. $$
Here is the mechanism. Work at finite depth in **total share** $D\asymp1/e$ as in 035, with $M=\max(1,Be^2)$, $U(z)=H(1-z)$, H the primitive transform, $v=U(0)$. Take $R=c\sqrt{\log\log D}$, c small. Assume $M\le R^2$. Use sup weighted by $\exp(-\delta |A|)$, $\delta=D^{-1/2}$. Truncate at D and **damp the append itself** by $e^{-\delta y}$ so the resulting integrated shifts $S_p$ are contractions for unit L1 kernels.

Then for $\Re z\le1/2$,
$$ U'(z)=\left(\frac I{1-z}+S_{e^{-(1-z)y}}\right) U(z)+O(M\delta). $$
035 gives an exponentially small cutoff error, and damping costs $O(M\delta)$ by direct integration. For any commuting shift polynomial F put $W(F)=\|Fv\|+D^{-1/8}\|F\|$. The vertical argument in 037 gives
$$\|FU(z)\|\le C e^{C|z|} W(F).$$
Indeed the homogeneous propagator on the imaginary axis costs at most $C(1+|t-r|)^2$, so the error grows at worst cubically before smooth Fourier inversion. In particular $\|v\|\gg1$ by the root at $z=1$.

**Finite ray lemma** (details follow). At R there is a polynomial operator $P$ with $\|Pv\|\ll R\|v\|$, $\|P\|\le D^{1/32}$ of the form
$$ P=\int w(y)(I+S_y)dy,\qquad w(y)\ge e^{-y}\sum_{j=0}^{\lfloor R^2\rfloor}(Ry)^j/j!. $$
Only positive Taylor shifts and discarding high degrees are needed.

For $1\le s\le R$, flow to $H(s)$ with the displayed ODE. The forward flow in s contracts, so $\|PH(s)\|\ll R\|v\|$. For a unit functional h norming $H(s)$ the density $a(y)=\Re h((I+S_y)H(s))$ lies between 0 and $2\|H(s)\|$. On $y\ge 20\log R/R$ the polynomial sum exceeds $R^5$ by its term $j=\lfloor 5\log R\rfloor$. Therefore
$$ -\partial_s\|H(s)\|\le O(\log R/R)\|H(s)\|+O(R^{-4})\|v\|+O(M\delta). $$
At $s=R/\log R$ a constant fraction survives. But $\|H(s)\|\le M/s^2$ by the primitive tent. This gives the claimed gain.
