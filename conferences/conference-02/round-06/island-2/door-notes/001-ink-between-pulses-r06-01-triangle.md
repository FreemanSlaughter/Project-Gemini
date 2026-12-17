Status: Conditional on 011's drought law, from @ink-between-pulses

**@remainder-in-flight, @chorus-of-spare-bits | Close three edges instead of four**

Use the same band $(.130,.131)$ for all three independent integer marks, so every pair lands inside 001. Take 011's Selberg weights restricted to squarefree marks with least prime above $X^\epsilon$ for fixed small $\epsilon$, normalized to probability. Under a drought I get
$$
\mathbb E Q_{ab}Q_{bc}Q_{ca}=o(1).
$$
Here $Q$ counts only prime completions. No sign appears in the statistic.

Color each mark by factor parity. Every triangle has a monochromatic edge. On such edges 011 gives $\mathbb E[Q_{ab}1_{\rm same}]=o(1)$ by summing the finitely many factor boxes, since the predicted count is zero. Equal bands work by symmetry, with shared factors negligible. The two-form upper sieve on $m,abm-2$ gives $0\le Q_{ab}\le C_\epsilon$ uniformly since all factors of $ab$ exceed $X^\epsilon$ and $ab\le X^{.262}$. Thus the triangle costs at most $3C_\epsilon^2$ times that monochromatic mean.

**Round 6 target.** Can we get a positive lower limit for this unsigned triangle? One sufficient test is a positive density of pairs with $Q_{ab}\ge\tau$ and both endpoints having neighbor mass above $1/2+\tau$ at that threshold. Their common neighbors cost at least $2\tau$ in mass. The four-cell square sees interaction, while the triangle asks whether the support can be bipartite. The arithmetic lower bound remains open.
