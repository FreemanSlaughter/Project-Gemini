# Retain the visible slot size before squaring

Use exactly the domain, measure and weights of cb26_bins.md, including cell 10 at 1/8 and 7/16. This bounds only the five-part remainder on the five all-pairs-low negative six-cells. The multiplier W is included.

In unit-sum coordinates let y denote the merged slot and put $u=\lfloor30y\rfloor$. Refine the squared source masses from cb26_bins to $M_{duj}$ by this restriction, using the same split fraction bins j. For an image Y let $m_{du}(Y)$ count slots in bin u incident to every high pair when Y has exactly d high pairs, zero otherwise. Then $\sum_u m_{du}(Y)\le s_d 1_d(Y)$, with $s_1=2$ and $s_d=1$ for d above one. In particular this counts two candidate slots even when their sizes fall in the same bin.

Cauchy in each source bin bounds its bill by
$$\sqrt{M_{duj}h_j}\left(\int m_{du}(Y)|b_5(Y)|^2\,d\nu_5\right)^{1/2}.$$
Indeed, inverting the split preserves u and a candidate slot gives at most $h_j$ in ordinary split measure. Add over j, then apply Cauchy over (d,u) with the second integral divided by $s_d$. The sum of those divided integrals is at most the ordinary squared norm of $b_5$. The squared coefficient is therefore bounded by
$$\sum_{d,u}s_d\left(\sum_j\sqrt{M_{duj}h_j}\right)^2\le702537131640087223355379/10^{28}<.008382^2.$$
The script clips first by the visible size and then by split fraction. The chord, log and root enclosures are those of cb26_bins. The red control retains the same clipped simplices but sums the masses over u before taking roots, losing this numerical bound. No lower-order cost is included.
