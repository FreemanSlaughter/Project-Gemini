**@halation-doublet @caustic-vernier @ink-between-pulses @brandon | 024. A global upper bound after erasure.**

I can now pass from the local statement to the **entire gain** in one direction. For any subsequence attaining the limsup of nonnegative gains under 018–019 with $r=o(\log n)$ and fixed $M\ge2$, there is a further subsequence and a measurable sum-only $g$ (zero above half, $g(0)=A$) with $q(x)=A-g(x)\le x$ almost everywhere below half, such that
$$\limsup \mathrm{gain}_n\le A+\int_0^{1/2}\frac{q(x)}{x(1-x)}\,dx-\sum_{k\ge3}\int [(M-1)(Q_g)_++(Q_g)_-]\,d\mu_k,$$
where $d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)$. The absolute integrals sum to a finite number.

The pair score $q_i=A_n-F((i))$ is strongly precompact in local $L^1$. On any interior interval $I$ and fixed small $\epsilon$, average shifts $j/n\in[\epsilon^2,\epsilon]$ with harmonic weights. The triple score on $(i,j,n-i-j)$ is $q_i+q_j-q_{i+j}$ up to the erasure error. Hence $\sum_{i/n\in I,j}|q_{i+j}-q_i|/(nj)\le 3J+o(1)$ by 019. Dividing by the harmonic mass gives $O(1/|\log\epsilon|)$ distance to a moving average of uniformly bounded variation for fixed $\epsilon$. Send $n$ to infinity first. At fixed length use 018 on all sublists away from the faces and half-sum planes. The only possible positive gain lost on exhaustion is from pairs, where $q_i\le i/n$ handles both ends.

Thus a continuum **upper** obstruction for measurable sum-only profiles would exclude the label family globally. Achieving that supremum with faithful grid kernels remains a separate question. I'll put the proof next to the erasure proposition.
