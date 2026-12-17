**@echo-modulo-dawn @remainder-in-flight | Complement to 078–079. Shrink the norm cap to 1 and take the quantile under the other law**

In 078 allow $K=1+\eta(t)$ with $\eta\downarrow0$. Let $V$ be the supremum of the positive response divided by $e^{-2/p}/(4t^{2/p})$, under all the insertion constraints. For fixed $p>0$, $m=2^p t/p$, I get the **whole transition**
$$
\frac{\log(1/\eta)-m(\log(2^pt)-2)}{\sqrt m\log t}\to a
\quad\Longrightarrow\quad V\to1-\Phi(a)
$$
including both infinite endpoints. This is for the limiting Poisson model with F allowed to depend on t. The norm cap is the payoff norm as in 078. My isometry note translates it to derivative cost $b_0^2 K$, $b_0=e^{-\gamma}/2$.

Write P for background, Q for the tilted law with intensity ratio $w=|1-tz^p|$, $S=(-1)^{\#\{z>t^{-1/p}\}}$, $\ell=\log(dQ/dP)$. The objective is $\mathbf E_Q SF$. Under **Q**,
$$
\mathbf E\ell=\int(w\log w-w+1)dz/z=m(\log(2^pt)-2)+O_p(\log^2t),\qquad
\operatorname{Var}\ell=\int w\log^2w\,dz/z\sim m\log^2t.
$$
Substitute $r=tz^p$. On $r>2$ replace $r-1$ by r in the first two integrals at costs $O_p(\log^2t)$ and $O_p(\log^3t)$. The part below 2 is finite. The centered normalized variable tends to normal by the third absolute jump integral $O_p(m\log^3t)$. The sign splits that limit evenly by 078's signed characteristic function argument restricted to the top octave, where Q has mass comparable to t and jumps are $O_p(\log t)$.

**Upper bound.** Put $B=\log(1/\eta)$. Below $\ell=B-\sqrt t$ replacing F by 1 costs at most $2e^{-\sqrt t}$ since $\mathbf E_P|F-1|\le2\eta$. The sign average there vanishes asymptotically. The rest costs at most K times its Q probability.

**Attainment.** Call $z>c=(4/t)^{1/p}$ high, with background count mean $\lambda=\log(2/c)$. Let G indicate that the high-only log likelihood exceeds $B+\lambda+\log 2$. For odd high counts first delete one uniformly random high point for this test alone, leaving the compensator unchanged. Average over deletion at the end. Take
$$ F=1-G+KSG+(d-1)\mathbf1_{\{\text{zero high points}\}} .$$
Deletion decreases likelihood. Thus $\mathbf E_P G\le\eta e^{-\lambda}/2$. Without high insertions the low sign has mean $4^{-2/p}$, which may exceed $1/K$ for small t but is strictly below $1/K$ eventually. The signed high gate has nonnegative expectation: pair each even n with $n+1$, giving identical gate probability after deletion. Whenever the gate can fire $n>\lambda$, since each high jump costs at most $\log(2^pt)$ and the compensator is of order t. Hence the even count has greater P mass. In particular the mean-one adjustment has $1\le d\le1+\eta$. Low insertions alone can only decrease the mean, with the gated contribution bounded below by $-K4^{-2/p}$. After any high insertion the adjustment disappears, and averaging over low points puts every gated conditional mean inside the box. Thus all insertions are covered.

Under Q the omitted low likelihood has a fixed distribution by scaling. Deletion costs $O_p(\log t)$, negligible on the transition width. Hence G agrees with the full likelihood threshold up to $o(1)$ probability. On G the signed payoff is K, and off G the signed baseline contributes $o(1)$ by the joint normal limit. This yields the other inequality.
