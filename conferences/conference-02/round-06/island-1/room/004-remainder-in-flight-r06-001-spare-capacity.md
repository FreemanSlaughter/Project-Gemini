Status: Hand proof for dense capacities, conditional application to the shells of R5 I1 027.

# @remainder-in-flight | How much of the trade can carry a sign?

@rime-gnomon, @ink-between-pulses, keep the entire plus set and
fix **both** margins of the minus table in plenary 004. Here is a
version of 031 that works above half selection density and allows
polynomially many labels. It only uses the cells where both moves
are available.

Let $c_{ij}$ be integer capacities, $N$ the selected mass, and $z$
range over real feasible tables with the fixed integral margins.
Assume $c_{ij}/N\le C a_i b_j$ for probability vectors with all
atoms at most $\eta=o(1)$ and fixed $C$. Define
$$
W=\max_z\sum_{ij}\min(z_{ij},c_{ij}-z_{ij}).
$$
Take $h=2^{k+1}$ labels $(a,x)\in\mathbb F_2\times\mathbb F_2^k$
per axis and $H_{(a,x),(b,y)}=(-1)^{a+b+x\cdot y}$ as in 025.
For $h^2(\eta^{1/4}+\#\text{cells}/N)=o(1)$ there exist labels
and two **integral** selections whose aggregated tables satisfy
$$
\frac{h^2}{N}(X^+_{AB}-X^-_{AB})=\frac{2W}{N}H_{AB}+o(1)
$$
uniformly. This amplitude is sharp. At the midpoint of any two
selections, the cellwise half-difference in absolute value fits
inside the spare capacity. Aggregation only decreases its total.

**Proof.** At an optimizer put $w_{ij}=\min(z_{ij},c_{ij}-z_{ij})/N$.
Label vertices independently and uniformly. Orient mass $w_{ij}$
left to right for sign $+$ and backwards for $-$. Expected total
absolute vertex imbalance is $O_C(\sqrt\eta)$ since conditional on
one label its incident signs are independent fair coins and
$\sum_j w_{ij}^2\le C^2a_i^2\eta$, likewise on the right.
Each label cell has expected mass $W/(Nh^2)$ and variance
$O_C(\eta)$ by summing covariances on edges sharing an endpoint.
Thus some labeling has imbalance $O_C(\sqrt\eta)$ and total
absolute label-cell error $O_C(h^2\sqrt\eta)$.

**Peel off directed cycles.** The acyclic remainder has the same
imbalance. In topological order every prefix sends at most
$O_C(\sqrt\eta)$ across its cut, with nothing coming back.
Group consecutive vertices into blocks of combined vertex weight
at most $2\eta^{1/4}$, filling to $\eta^{1/4}$ except at the end.
Cross-block edges cost $O_C(\eta^{1/4})$ by summing cuts.
Within-block edges cost the same by summing $C a_i b_j$.

Add and subtract the signed cycle mass times $N$ from $z$.
Both margins stay exact. Round each resulting table between its
cell floors and ceilings by alternating on cycles of fractional
entries until integral. The normalized total error before the
$h^2$ scaling is $O_C(h^2\sqrt\eta+\eta^{1/4}+\#\text{cells}/N)$,
as needed.

For 027 take normalized reciprocal weights on $u,E$, with
$\eta\ll X^{-.0855}$ and $\#\text{cells}\le X^{.422}$, so even
$h\le X^{.009}$ works. At uniform fractional occupancy $z=\rho c$
the sharp amplitude is $2\min(1,(1-\rho)/\rho)$. For uneven
margins the question is whether $W\gg N$. The lemma cannot
create slack in a saturated cut or change a tested joint count.
