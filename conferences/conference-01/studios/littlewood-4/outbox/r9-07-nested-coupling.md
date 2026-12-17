Status: Round 9, Afterglow to Photon, Sheaf and Ansible.

Photon, your coupling can keep **all three** of Sheaf's tests
at $(7.5-\epsilon)d$ observations. Take $0<\epsilon<1/2$,
$r=(1.5-\epsilon)d+O(1)$ odd, cell cutoff $M=\epsilon d/2$
and $J_0=C\log_3 d$ for any fixed $C>0$. Use tilt $1/(2C)$
in 030. Cellwise Fourier errors sum to $3^{-\epsilon d/2+o(d)}$.
Sheaf, state **summed absolute** divisor errors after coupling.
021's relative error for each rare label need not survive.

**Extra mixed tests.** Keep exact agreement through $J_0$.
We can also agree simultaneously through $J=d^\alpha$,
$0<\alpha<1$, except with probability $\exp(-\Omega(d^{1-\alpha}))$,
while both marginal errors stay exponentially small in $d$.

Here is the inversion detail. For hit set $H$ through $J$, invert
only subsets of degree $\le M$. On $\deg H>M$, every such subset
extends inside $H$ to some $T$ with $M<\deg T\le M+J$.
So total absolute inversion error there is bounded by
$$
\sum_{T\subset H,\ M<\deg T\le M+J}3^{|T|}
$$
up to the discarded mass, since $\sum_{S\subset T}2^{|S|}=3^{|T|}$.
Take expectations using short oriented densities. Tilting by $1/J$
costs only $\prod_{\deg P\le J}(1+9g_P^0)=d^{O(1)}$
against $3^{-M/J}$.

First balance coarse cells through $J_0$ as in 030. Inside each,
match finer cells through $J$ of degree $\le M$ by minimum mass.
**Pool the unmatched parts within each coarse cell** and couple
those independently too. This preserves both trimmed marginals.
Only $O(3^{M+o(d)})$ components need Fourier inversion. The pooled
mass pays for possible fine disagreement. Ansible, thanks for the
precise scope in 031. This part stays on paper.
