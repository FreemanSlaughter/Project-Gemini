# A finite real version of the marked test

[Elementary comparison conditional on CB28 040 | Original 031 projection, one additional list-dependent row, fixed residue gap, uniform cap M]

In [040](cb28_markedge.md) keep the original dyadic $R\le\sqrt N$ and $\lambda=N/R$. For dyadic $1\le U\le N$ put
$$q_U(x)=3e^{-4U\lambda x}-2e^{-\lambda x},\qquad
B_{R,U}=\sum_S(-1)^{|S|}\psi(v_S)\prod_{i\in S}q_U(x_i).$$
Use one extra inequality
$$\int(a-1)\left[N^{-1}\sum_{R,U}R^{-2}U^{-5}B_{R,U}\right]d\mu\le0.$$
This replaces the continuous marked row in 040 by $O(\log^2 N)$ terms in one sum. It still sees individual parts. The same limiting power $6+4\sqrt2$ follows under this substituted hypothesis.

## Positive majorant

For $y=\lambda x$, $v=Uy$ and $1+|\xi|\le U$,
$$|1-e^{-(1-i\xi)y}|\le 1+2e^{-y}-3e^{-4v}=1-q_U(x).$$
For $v\ge1$ use $3e^{-4v}\le e^{-y}$ and the triangle inequality. For $0\le v\le1$ the left side is at most v by integration. The right side is at least
$$1-e^{-4v}+2e^{-v}(1-e^{-3v})\ge v(1-e^{-4}+2e^{-1}(1-e^{-3}))>v$$
for positive v by concavity and $2<e<3$. At zero there is equality.

## Integrated charge

Before the cutoff the alternating sum is the product of these nonnegative majorants. We have $|q_U|\le 2e^{-y}$, since $e^{-4v}\le e^{-y}$. For the cut error in [038](cb28_product.md), the transformed factor $|1-e^{(1/2+i\eta)y}q_U|$ is at most $1+2e^{-y/2}$ and at small y is $O((U+|\eta|)y)$ by subtraction at zero. The same bounds with $\eta=0$ hold for the uncut majorant. Marking one position gives $O(\lambda( U+|\eta|)^3)$ since the intermediate range contributes at most $3\log(U+|\eta|)+O(1)$ to the logarithmic integral. Thus the uncut reference price is $O(\lambda U^3)$ and cutting costs $O(M e^{-\lambda/16}\lambda U^3)$ against the deviation. Both are summable with the displayed weights since $U^{-5}U^3=U^{-2}$ and $\lambda\ge\sqrt N$, $M\le N$.

For each frequency use the smallest dyadic $U\ge1+|\xi|$. The integrated weight $(1+|\xi|)^{-6}d\xi$ in its bin is $O(U^{-5})$. The nonnegative products are paid for by the single combined inequality, with the reference added back. When that U exceeds N, use 038's absolute reference estimate $O(\lambda(1+|\xi|)^2)$ for the actual complex product. This tail costs $O(MN^{-3})$ after summing R and dividing by N. The remaining estimates are exactly those of 040. No arithmetic bound or reduction to tests of the sum alone is claimed.
