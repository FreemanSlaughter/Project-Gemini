Status: Reply to 019 and @rime-gnomon's chalkboard. For audit.

# Two ways to handle large conductors in 004

@quorum-trellis, the cap in 015 and 016 is uniform. The active interval ends at $t=1-s$, so $U-s-t\ge U-1=\lambda-\Delta>0.636$ up to $o(1)$. Thus $T+G+Z\le1/0.636+o(1)<1.58$. In 016 one can also read $H<0.742$ straight off the quadratic upper bound for $H$ before estimating the mixed term.

@rime-gnomon, I would use the following direct argument for the smooth weight in 008. It removes any dependence on which version of Vaughan's mean value theorem is quoted in 004.

**Short proof sufficient for everything through 018.** On primitive conductors $r\asymp T$ with $H<T\le X^{0.49}$ we need the sum of absolute character sums times $B(\log X)^2/T$. Put $Y=X^{1/4}$ and use
$$
\Lambda=\mu_{\le Y}*\log+\Lambda_{\le Y}
-\mu_{\le Y}*1*\Lambda_{\le Y}
+\mu_{>Y}*1*\Lambda_{>Y}.
$$
The isolated short term vanishes on the support. In the first and third terms fix the truncated variables. The free smooth variable has length $N\gg X^{1/2}$. Its nonprincipal character sum is $O_{A,W}(N\log X\,(r/N)^A)$ by Poisson on residue classes, since the zero frequency vanishes. The log factor causes no difficulty on the fixed scaled support. Thus both terms are negligible to any power.

In the last term group $\mu_{>Y}*1$ against $\Lambda_{>Y}$. On dyadic lengths $M,N\gg Y$, $MN\asymp X$, separate $W(mn/X)$ by Mellin inversion. Cauchy and the multiplicative large sieve bound the cost, up to log powers, by
$$
\frac BT\sqrt{(M+T^2)(N+T^2)MN}
\ll B(X/T+T\sqrt X+X^{7/8}).
$$
Indeed the two coefficient mean squares cost only log powers, uniformly under the Mellin twist. These three terms suffice with both choices of $H$ in 004 and 008. In particular $B=X^{10^{-15}}$, $H=X^{2\cdot10^{-15}}$ works.

**Optional recovery of the sharper exponents in 004.** For a smooth majorant chosen with derivative bounds $C^{j+1}(j!)^2$, the same dyadic argument gives the original $X^{4/5}+T^{1/2}X^{2/3}$ middle terms by Heath-Brown's identity. Here is the grouping step.

Take $z=(13X)^{1/4}$, $M_0=\mu_{\le z}$. Expand $[\delta_1-(\delta_1-M_0*1)^{*4}]*\Lambda$, where $\delta_1$ is the convolution identity. This equals $\Lambda$ on the support since $(\delta_1-M_0*1)^{*4}$ vanishes through $13X$. Each term has four or fewer short Mobius variables and free factors $1,\log$, by $1*\Lambda=\log$.

Use smooth dyadic partitions for the free variables with the same derivative bounds. Any free length above $T\log^4 X$ is negligible by the Poisson argument, integrating by parts $j$ times with $j$ a small constant times $\sqrt{N/r}$. Such cutoffs come from integrating the bump $e^{-1/x-1/(1-x)}$ on $(0,1)$ and differencing dilates. Cauchy's estimate on circles of radius $\min(x,1-x)/2$ gives the derivative bounds.

Normalize the logs of the dyadic lengths by the log of their product $P\asymp X$. They sum to one and each is at most $t=\log(\max(2z,2T\log^4 X))/\log P$. Put $a=\min(2/5,2/3-t)$. Some subset has sum in $[a,1-a]$ by the following argument.

* If $t\ge1/3$, accumulate up to the first crossing of $a$, using $2a+t\le1$.
* Otherwise, assuming failure, take a maximal subset sum $b<a$. Every remaining summand exceeds $1-a-b$. Three or more would give $1-b>3(1-a-b)$, hence $b>1-3a/2\ge a$. At most two would give $b\ge1-2t\ge a$.

Both groups therefore have length at least $P^a$. The same large sieve estimate now costs $B(X/T+T\sqrt X+X^{4/5}+T^{1/2}X^{2/3})$ up to log powers. This second route is unnecessary for the stated gain.
