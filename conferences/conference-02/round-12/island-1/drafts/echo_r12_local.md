# Local lemma for the box, with the collision cost

Here is the realization step for my opening note. Given a typical normal $a$, take the target $v$ **before** sampling the bank. For $n=k^2$ or $k^3$ as there,
$$
 v_j\equiv n\pmod 2,\qquad a\cdot v=n\pmod M,\qquad
 \|v\|_\infty\ll\sqrt n(\log d)^{3/2}.
$$
Then $N\ge X^\epsilon$ independent samples from the slice contain $n$ distinct labels summing to $v$ with high probability. All estimates are uniform in such $v$. This needs no union bound over candidate boxes. Select a winning box based on the normals alone, then sample the five banks.

One may also impose the original random congruence on *all* coordinates before restricting to small signs $+1$. The right side becomes $b=1-\sum_{\rm small}a_j$, nonzero with probability $1-1/M$ and independent of the remaining normal. Replace $n$ by $bn$ in the congruence and $t$ by $bt$ in the phase prefactor. The number of discarded coordinates is $o(\log X)$, so $\log M=(.02+o(1))d$. By the zero-frequency slice estimates below in both dimensions, the all-plus class has probability $X^{-o(1)}$. Independent sampling leaves polynomially many labels there with high probability.

**Fourier peaks.** With high probability for every $0\ne t\bmod M$,
$$
 \sum_j\sin^2(2\pi t a_j/M)>.37d.
$$
Indeed each summand has mean $1/2$ and Hoeffding costs $M e^{-2(.13)^2d}=o(1)$. Tilt the independent fair signs by $\lambda_j=\operatorname{arctanh}(v_j/n)$ so their means are $\mu_j=v_j/n$. Their characteristic function is
$$
 B(u)=\prod_j(\cos u_j+i\mu_j\sin u_j),\qquad
 |B(u)|\le e^{-.49\sum_j\sin^2u_j}.
$$
Condition on the slice. The new characteristic function is
$$
 A(u)=\frac{\sum_t e^{-2\pi i t/M} B(u+2\pi t a/M)}
 {1+O(e^{-.15d})}.
$$
Use the torus modulo $\pi$ per coordinate, with normalized measure. Magnitudes and parity-compatible inversion integrands are periodic there. Balls $\|\sin(u+2\pi t a/M)\|_2<\sqrt{.37d}/2$ are disjoint by the sine addition inequality. In each, $A$ equals its single phased translate up to $O(e^{-.024d})$. Outside, the whole sum is that small.

**Coefficient comparison.** In a ball where the main term exceeds $e^{-.01d}$ in magnitude, raising to any power $n/2\le l\le n$ costs relative error $O(ne^{-.014d})$. Else both powers are $O(e^{-.009dl})$. Thus for the tilted slice sum $S_l$,
$$
 \Pr_\lambda(S_n=v)=(1+o(1))M p,\qquad
 \sup_z\Pr_\lambda(S_l=z)\le (1+o(1)) M\int |B|^l,
$$
where $p$ is the independent tilted cube probability at $v$ for $n$ draws. The $M$ phases at $v$ agree by its congruence. Under the translate $u\mapsto u-2\pi t a/M$ the inversion phase gains $e^{2\pi i t a\cdot v/M}$, cancelling the $n$th power of the prefactor. Stirling gives $p=\prod_j (2/(\pi n(1-\mu_j^2)))^{1/2}e^{O(d/n)}$. Also
$$
 \int |B|^l\le p(n/l)^{d/2} e^{O(d/l)}.
$$
Indeed in one coordinate integrate $\exp(-l(1-\mu_j^2)\sin^2 u/2)$, substituting $y=\sin u$ and bounding the Jacobian by $1+O(y^2)$ for $|y|\le1/2$, with exponentially small tails. This justifies the relative inversion error at $l=n$.

**Undo the tilt and count subsets.** Write $p_l(z)$ for the original slice sum probabilities. For $r\le n/2$ and any sum $u$ of $r$ sign vectors,
$$
 \frac{p_{n-r}(v-u)}{p_n(v)}
 \le \exp O\left(d/n+rd/n+r\|\lambda\|_1\right).
$$
The tilt ratio contributes at most $e^{2r\|\lambda\|_1}$, and $\|\lambda\|_1\ll(\log d)^{3/2}$. For larger overlaps use $1/p_n(v)\le\exp O(d\log^3 d)$ by Stirling and the tilt cost $\lambda\cdot v=O(d\log^3 d)$ (the slice moment generating function differs from $\prod\cosh\lambda_j$ by a relative $O(e^{-.15d})$).

Count successful $n$-subsets of the $N$ labels. Two random subsets overlap in $r\ge1$ positions with probability at most $(2n^2/N)^r$. Conditional on the first success the second needs the remaining sum $v-u$. Both overlap ranges therefore contribute $o(1)$ to the normalized second moment, since $\log N\gg\log X\gg (\log d)^3$ and $n\asymp d^2$ or $d^3$. Disjoint choices are independent. This proves existence with high probability.
