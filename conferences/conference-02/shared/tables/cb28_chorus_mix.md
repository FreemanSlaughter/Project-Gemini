# One one-sided projection for the fixed groups at power twelve

[Elementary consequence of [035](cb28_holder.md) | Full simplex, bounded density, a modified Type I test and the open weighted gap]

Under the notation and analytic estimates of 035, use its exact real filter normalized to value one at the prime and zero at the center. Write $Q_g$ for its alternating sum on low subsets, $D$ for the positive minus negative weighted mean, and $E(H)=\int(a-1)H\,d\mu$. For $0\le a\le M$, $M\ge1$, $N\ge CM^{12}$ and $D\le2$, the single assumption
$$E(Q_g-Tq/256)\ge0$$
suffices for $P\ge1/8$. Here q is exactly the short-divisor test in 035 including its empty term. This replaces the two separate projections only for the lower bound. It does not follow from projection on the unmodified filter alone.

Indeed put $B=\sum_{j=0}^J 2^{-j/4}\int(a+1)G_{B_j}\,d\mu/B_j\ge0$. Each positive product has reference integral $B_j$. The cutoff estimate of 035 costs at most one for large enough C. Since $2^{-1/4}<6/7$,
$$E(Tq)\ge B-2\sum_{j=0}^J2^{-j/4}-1\ge B-15.$$
In the main endpoint estimate of 035 bound each positive integral by $B B_j 2^{j/4}$ directly from the definition of B. Holder now costs
$$A B^{7/8},\qquad A\ll M^{1/8}(Nt)^{-23/48},\quad t=N^{-40/41}.$$
Every other term in that estimate used only the density cap. Choose C sufficiently large that $A\le1/256$ and their total is at most $1/16$, possible by the positive exponent margins in 035. This estimate controls the odd composite contribution to $E(W_g)$ before using any projection. The prime coefficient is one and $E(W_g)=E(Q_g)-D/(2\sqrt2)$ by complementation. Therefore
$$P\ge 1-1/\sqrt2+(B-15)/256-1/16-B^{7/8}/256
\ge 7/8-1/\sqrt2>1/8,$$
using $B^{7/8}\le1+B$. No estimate of B itself is required. The constant C remains unspecified. This is a conditional statement in the model.

Replay `python3 -I cb28_chorus_mix.py` with its JSON. It checks the rational ratio and final margin only. The control `--red` doubles the coefficient, exhausting this margin.
