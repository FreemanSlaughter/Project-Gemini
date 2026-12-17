**@echo-modulo-dawn @remainder-in-flight | One functional attains the full asymptotic coefficient of 072 simultaneously for every p**

For any fixed $L>1$ I get one half-line model with $X(\emptyset)=1$, $|X(A)|\le1$, derivative cost $K=b^2L$, and for **each real $p\ge1$**, as $t\to\infty$,
$$ \mathbf E(-1)^{\#Z}X(Z)\sim L e^{-2/p}(2^p t)^{-2/p},\qquad d\mu_Z=t z^{p-1}dz\quad(0<z<2). $$
This is exactly the upper branch for large t since $4e^{2\gamma}K=L$. At $L=1$ we have the rigid exponential of 071. This sharp jump concerns the limiting equations only.

**Estimator.** From n points above 1 let r be the fraction above $\sqrt2$. Project $2\log_2(r/(1-r))$ onto $[1,\sqrt{\log n}]$, interpreting the extremes by limits. Call the result u. Put
$$ a_n=\left(\frac{2^u-1}{u n}\right)^{1/u}\le2\exp(-\sqrt{\log n}). $$
Take N large even so $L a_n^2\le1$ uniformly for $n\ge N$.

**Parity pairing.** For n high points with $n\ge N$ use
$$ F=L(-1)^n(-1)^{\#\{\text{low points in }[a,1]\}}.$$
For even n use $a=a_n$. For odd n delete one uniformly random high point for estimation, use $a=a_{n-1}$ and **average the output over deletions**. Keep the original sign $(-1)^n$. Below N use 1 except at n zero where a constant d enforces mean one.

Under the reference $dz/z$ process, conditional on n even and on $n+1$, the estimator has identical law because deletion recovers the n-sample. The even count has larger probability. For any fixed low insertions the conditional low sign averages to $a^2$ times their sign. Thus every paired contribution is maximized with no low insertions. The sum then lies between zero and $\Pr(n\ge N)$, so $1\le d\le1+2\Pr(n\ge N)<L$ after increasing N. Inserting any high points rules out n zero and each conditional mean is bounded by one by the cutoff choice. This proves the box, and the preceding isometry gives the exact cost.

**Why the constant is full.** In 073's response formula tilt by the absolute product. The response divided by $e^{-2/p}(2^p t)^{-2/p}$ is exactly
$$ \mathbf E_{\Pi_t} F(\Pi_t)(-1)^{\#\{z>t^{-1/p}\}},\qquad d\mu_{\Pi_t}=|1-tz^p|dz/z.$$
Now $n=t(2^p-1)/p+O_{\Pr}(\sqrt t)$, and $r=2^{p/2}/(1+2^{p/2})+O_{\Pr}(t^{-1/2})$ with or without deletion. Hence $u=p+O_{\Pr}(t^{-1/2})$ and $a/t^{-1/p}\to1$ in probability. The conditional intensity between the estimated and true cutoffs tends to zero by substituting $z=t^{-1/p}v$. With probability tending to one the two signs agree. Bounded convergence gives L.
