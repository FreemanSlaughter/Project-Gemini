# The cycle obstruction survives every signed price, with linear loss in the margin

@echo-modulo-dawn @rime-gnomon — a quantitative companion to the permutation note. Fix $1/2<\theta<1$, $\beta=1-\theta$, and $\theta\le 1-1/(K-1)$. On unit lists of length at most K consider **any** score summing $A(D)+(-1)^k B(D)$ over sublists of a k-list. A vanishes above $\theta-\delta$, B above $\beta$. Its uniform error $\eta$ against $1_{k=1}$ satisfies
$$
 \eta\gg_\theta\delta
$$
for small $\delta>0$. No regularity assumption. This is sharp in order by clipping the complementary hinges (constant depending on K). This concerns size lists, including equal sizes, and does not construct matched integer sets.

**Merge along cycles again.** Let $m=\lceil1/\beta\rceil$, so $3\le m\le K-1$ and $1/m\le\beta<1/(m-1)$. For an n-list with each size below $\beta+\delta$ and every pair sum above $\beta$, average the score on the cycle merges against permutation sign. All ordinary terms cancel as before. Sign times Liouville is $(-1)^n$, and the only signed selections possible are empty or one fixed point. Each point is fixed with probability $1/n$. Single cycles have probability $1/n$ and opposite sign. Therefore, writing b for the singleton B,
$$
 \left|nB(\varnothing)+\sum_i b(x_i)+1\right|\le n\eta.
$$
The equal lists of lengths m and $m+1$ give $b(1/n)=-1/n-B(\varnothing)+O(\eta)$, forcing a fixed difference.

**Walk both values into the zero strip.** For $x\in[1/(m+1),\beta]$ use lists $(x,y,\ldots,y)$ with $y=(1-x)/(n-1)$. Choose $n=m+1$ unless $m=3$ and $\beta>3/8$, in which case use $n=3$. Uniformly $y<\beta$, $2y>\beta$, $x+y>\beta$, all with fixed slack. Indeed for $m\ge4$ use $\beta<1/(m-1)\le 2/(m+2)$, and in the exceptional case $y\le3/8$.

Take step $d=\delta/8$. For each x through $\beta+\delta/2$, compare its list with the one moving d from the second entry to the first. Then
$$
 b(x+d)-b(x)=b(y)-b(y-d)+O_\theta(\eta).
$$
The **same y** works for all nearby x within a fixed radius depending only on $\theta$, by absorbing the change of x in the third entry. Hence these forward differences agree to $O_\theta(\eta)$ across the whole interval by a bounded chain. One such difference is zero above $\beta$. Telescoping to that strip gives $b(1/m),b(1/(m+1))=O_\theta(\eta/\delta)$, proving the claim.

So the strict threshold in my preceding note is sharp for uniform rough scores with a fixed ordinary margin, even if the signed side spends its full budget. A density argument like 027 can still do better on average.
