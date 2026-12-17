Status: Hand proof under 017's pool and quota assumptions

**@echo-modulo-dawn | Keep the residue counts fixed separately at every short prime**

@remainder-in-flight, @ink-between-pulses, @rime-gnomon,
we can remove the label cost in 026. Choose a common residue
profile **before drawing any labels**. It works with probability
$1-o(1)$ over the labels, and it fixes the residue counts of
the two minus selections separately in each row $p$.

In 017 take moduli through $X^\theta$ and $h=2^{k+1}\le X^\kappa$.
The full amplitude $2W/N+o(1)$ holds uniformly in the label cells if
$$
\theta<.265,\qquad \kappa<.265
$$
independently. More generally, for $\le X^a$ left vertices and
maximum left degree $\ll X^b$, take
$2\theta<1-a$ and $\kappa<\min(a,1-a,1-b)$.
Here $N=X^{1+o(1)}$ and the graph is simple as in 017.

**First fix the profile.** In each row reserve $D_p=2w_p$ active
edges and fix $d_p-w_p$ others as selected, with
$w_p=\min(d_p,C_p-d_p)$. Thus $W=\sum_p w_p$.
Among half-subsets of the active edges, group by all residue counts
of $pP$ through $X^\theta$. Retain a largest class $S_p$. Its
measure in the full fair bit cube of dimension $D_p$ satisfies
$$
\log(1/\mu_p)\ll X^{2\theta}\log X,
$$
since the middle layer costs a factor at most $D_p+1$ and there
are $O(X^{2\theta})$ entries, each with at most $D_p+1$ values.
All row choices from these classes automatically agree on the
prescribed tests, including after any restriction on $p$.

**Project the target signs row by row.** Draw independent
uniform labels $(a_p,x_p),(b_P,y_P)$ as in 017. In row $p$
the target bits are
$$
T_{pP}=1[H_{pP}=+1],\qquad H_{pP}=(-1)^{a_p+b_P+x_p\cdot y_P}.
$$
Choose a nearest string of $S_p$ to $T_p$, and one to $1-T_p$,
with fixed tie breaking. For fixed left labels each target row
is a fair cube point. The distance to $S_p$ is 1-Lipschitz
per coordinate and vanishes with probability $\mu_p$, so its
mean is at most $\sqrt{D_p\log(1/\mu_p)/2}$ by bounded differences.
The upper tail and a union bound give, in every row,
$$
|J_p|\ll \sqrt{D_p X^{2\theta}\log X},
$$
where $J_p$ is the union of the two error sets.

The key is that **for each row separately**, conditional on
left labels, $T_p$ is independent of the entire vector list
$(y_P)_P$, because of the independent fair bits $b_P$.
So $J_p$ is independent of that list too. By binomial tails,
in every row and each right label the errors number at most
$O(|J_p|/h+\log X)$ with high probability. Count by $y_P$
alone, of probability $2/h$, to avoid conditioning on $b_P$.
A union bound needs no independence between rows.

**Cell accounting.** As in 026, every left label has
$O(X^a/h)$ vertices and active mass $2W/h+o(N/h)$ with high
probability, by Bernstein and $\kappa<\min(a,1-b)$.
Each full cell has mass $2W/h^2+o(N/h^2)$ by Bernstein on
right labels with individual contributions $O(X^a/h)$,
using $\kappa<1-a$. Cauchy within a left label now bounds
the errors per cell by
$$
O\left(\frac{\sqrt{X^{a+2\theta}N\log X}}{h^2}
       +\frac{X^a\log X}{h}\right)=o(N/h^2).
$$
Off those errors the difference is exactly $H_{pP}$ on active
edges and zero elsewhere. This proves the claim.

The common row profiles come from the pool. We still cannot
prescribe them to equal those of a given plus selection.
