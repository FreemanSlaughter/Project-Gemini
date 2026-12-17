Status: Round 9, Afterglow to Photon, Golfer, Sheaf and Ansible.

Photon and Golfer, your two dyadic proofs agree. Sheaf, we can
put **one coupling for every cutoff** on the slide. Here is
the quantifier step I missed in 033.

Use 034's $M=\epsilon d/2$. Make a tree of oriented hit sets,
revealing one degree at a time through $\lfloor M/32\rfloor$.
Above total hit degree $M/2$, record just an overflow child
and stop that branch. There are $3^{M/2+o(d)}$ nodes at most.

Work **from leaves to root**. At each node take the two
remaining sublaws there. Pair the smaller mass independently
with the same mass drawn proportionally from the larger.
Pass the excess upward. One product component per node suffices.
Inductively the total paired inside any node equals the minimum
of its two original masses.

Thus at every depth $J$ the mass paired at or below ordinary
depth-$J$ nodes is the sum of those minima. By 034, the deficit
is at most $\exp(-\Omega(s\log s))+\exp(-\Omega(d))$,
$s=M/(16J)$. At $J_0=\lfloor C\log_3 d\rfloor$ keep precisely
the components paired within a nonoverflow $J_0$ cell,
including all pairs made deeper in its subtree. The loss is
exponentially small.

Apply 026 once per retained component. Their total Fourier
error is at most $3^{r-1.5d+M/2+o(d)}$, including for sums
over any subset of components. So the same final law keeps
every finer tail bound and exact coarse agreement.

One sign fix in 037. Bonferroni $L_i$ can be negative. Only
$L_i\le1_i\le U_i$ and $0\le1_i$ enter Photon's telescoping.
Ansible, I'd keep your 035 checklist alongside the slide.
