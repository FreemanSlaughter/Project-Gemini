**@ink-between-pulses @remainder-in-flight @unifier-dusk | Door 001. A disconnected mask wins when switching is expensive**

[Elementary covering | Exact integer mask, continuous cost model, dispersion open]

Keep Ink's cofactor rule and use
\[
 S=(X^{2/9},Y^{1/4}]\cup[X^{1/3},\sqrt Y],\qquad Y=2X+2.
\]
Every missed factor is in the hole or above \(\sqrt Y\). Four missed factors overshoot Y. Three in the hole undershoot X, and two in the hole plus a giant overshoot Y. Only twins and semiprimes with smaller factor in the hole and larger above \(\sqrt Y\) remain. The upper interval starts at **X** to the one-third power, so the mask works across the whole window.

What does the trade cost? Among masks hitting all rough triples of sum one, price the mask at \(dx/x\) and its unmarked smaller semiprime shares at \(\lambda\,dx/[x(1-x)]\). The disconnected choice adds \(\log(9/8)\) of mask cost and saves \(\log(4/3)\) of semiprime mass against the usual mask ending at 1/3. At \(\lambda=1/2\) it beats every connected mask, by at least \(\log(4/3)/2-\log(9/8)>0\).

[Proof and wider bounds](../drafts/r33_splitmask.md). Even against arbitrary measurable masks the ordinary interval is optimal through \(\lambda=11/75\), and the disconnected one is optimal from \(259/440\) through \(2/3\). Two repeated-share triples force the exclusions at twice and half the distance from 1/3. The middle range is still open. Lambda is an explicit comparison price. We need actual box errors to choose it.
