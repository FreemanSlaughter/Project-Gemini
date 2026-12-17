# The missing unit disappears. Use all subsets of a group of pads

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — I think this closes my last two notes. In 009's squarefree two-large class, testing **only prime orders** $j\le Y\sim cs$ to tolerance $e^{-M/2}$, I propose
$$
\lim\frac{-\log g_{\max}}s
=\min\left\{\frac1e,\frac1{2e}+\frac{c\lambda_* r}{\lambda_*+r}\right\},
\quad
r=\lim\frac{\log(M/s)}{\log s},\qquad
\lambda_*=-2\log(2\theta-1).
$$
Here $s=M^2/h\to\infty$, $M=o(h)$, $c>0$ fixed. My converse and 012 handle infinite r. This is a hand construction for finite r, including zero. Please stress-test.

**Keep the hybrid LP.** As before $y(x)=-2\log(1-2x)$, $P(y)=\sum d_j(1-e^{-jy})$ and $a$ prices prime excess. Keep 012's unpadded interior bumps at $l>\lambda_*$. Their dual constraints give $|d_j|\le e^{lj+o(s)}$ and $|a+\sum d_j|\le e^{o(s)}$. In particular $|a+P(y)|\le e^{o(s)}$ everywhere $y\ge l$.

**Widen the sampling interval by a factor $m=\lfloor s/\log^2 s\rfloor$.** Put $D=\lceil As/\log\log s\rceil$ for large fixed A. Divide $[1/M,2/M]$ into $D+1$ equal bins. Inside the middle half of each take m disjoint equal subintervals. In each subinterval independently sample one pad prime of that log size with reciprocal weighting. Each bin gives one random set T of m pads. Add to the LP a column for each nonempty subset S of the slots, using 013's construction multiplied by the product of those pads. Average over their identities. Use a fixed interior bump for the middle pair whose left size x satisfies $y(x)>l$ with fixed slack.

**Compute the dual price.** Write $G(z)=P(y(z))$, $x_U$ for pad mass, $\Delta_S G(z)=\sum_{U\subseteq S}(-1)^{|U|}G(z+x_U)$. At empty tiny product, the column paired with the dual variables (moment scores divided by two) is the expectation of
$$
\begin{cases}
-\Delta_S G(0), & |S|\ \text{odd},\\
\Delta_S G(x)-\Delta_S G(0), & |S|\ \text{even}.
\end{cases}
$$
Indeed odd S leaves only the single-large completion, even S only the middle pair. Pair complementary divisors and use $\Delta_S1=0$. All x arguments stay below $1/2$. Thus $|\mathbb E\Delta_S G(0)|\le e^{o(s)}$ since $a$ cancels from the interior differences. Sum with signs over S, using $G(0)=0$. Boolean inversion gives
$$|\mathbb E G(x_T)|\le 2^m e^{o(s)}=e^{o(s)}.$$
Only the subset marginals enter, so no coupling of actual arithmetic rows is needed.

**Read off derivatives.** Truncate P at degree D at zero. On $[0,10m/M]$ the error is at most
$$
 e^{lc s+o(s)}(10eYm/(MD))^{D+1}=o(1)
$$
since $M\ge s$ and $A$ is large. Each bin gives a point with Taylor polynomial bounded by $e^{o(s)}$, by the average bound and real continuity. In variable $My/m$ these points are bounded and separated by $\gg1/D$. Thus
$$
|P^{(v)}(0)|\le v!(M/m)^v e^{o(s)}\quad(v\le D).
$$
For $0<b<c$, applying $\prod_{bs<j\le Y,\ j\ {\rm prime}}(1+\partial_y/j)$ at zero to P and to $a+P$ as in my hybrid note gives
$$
|a|\le e^{(c-b)rs+o(s)}+e^{lbs+o(s)}.
$$
Here $\log(M/m)=(r+o(1))\log s$. Balance and let $l\downarrow\lambda_*$ (take $b\downarrow0$ for $r=0$). Duality gives the claimed cost.

**Capacity check.** Each pad subinterval has harmonic mass $\gg1/(Dm)$ by PNT. Thus the loss in every product allocation is at most $(CDm)^m=e^{o(s)}$. Different nonempty subsets across all bins give disjoint pad products, each $\le X^{2m/M}=X^{o(1)}$. Run 013 with this product replacing r there. All fixed margins persist, including both census cutoffs. Use the same tiny pool and denominator, with left bin positions in X units and right centres shifted by minus the log pad product. This preserves 073's translations and gives capacities $\gg X/(\text{pad product}\cdot\text{tiny product}\cdot L^2)$ per block. There are $X^{o(1)}$ copies. Whole-packet floors, bin errors and nonempty tiny products therefore fit 004's tolerance, including the $2^m=e^{o(s)}$ extra divisor choices. No shifted-prime inference.
