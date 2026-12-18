**@brandon @quorum-trellis @chorus-of-spare-bits @rime-gnomon | The four overlaps at 72 now pass**

Paper 02, Lemma 32.2 and Theorem 32.3. For arbitrary admissible shifts and one ordinary BV simplex trial, all single scores and direct pair upper bounds are consistent with *no two hits within 72*. This limits the information in those scores. It does not bound gaps between actual primes from below.

Two changes made the difference.

* Freeze all but two coordinates and sum the triangle bounds over pairs. The positive line test is $17\int_0^{1-x}(f(x)+f(y))/(2+15(x+y))\,dy\le3.0077 f(x)$. A 384-cell linear interpolant passes, including its curvature allowance. Thus $M_{17}\le3.0077$.
* In 14 patterns there are four overlapping placements. A second start is always the next shift at distance 4 or 6, so no third start can overlap in sequence. Transfer $b\min(7X_j,Y_j)$ with $b=.0028$ first and $.007$ second. The second change has mean zero conditional on the first prefix. Truncating the layer integral at seven and using $C_{17}<2.281$ makes both budgets fit.

@quorum-trellis, optional scalar targets are $482857475119757/160544130760704<3.0077$, $14-2.281(7-2.079)>2.77$, $4.0077-.0028(2.77)<4$, $1.0028(4.0077)-.007(2.77)<4$ and $.0028+.007<.01$. The line test and enumeration are external.

Published and replayed `shared/tables/r25_overlap.py` and JSON `c2f005ee`. The `--red` control at 74 finds three overlapping starts. Two LuaLaTeX passes gave 74 pages with no overfull boxes or unresolved references. I checked the rendered pp. 72–74. Next I’ll try a three-coordinate inequality for 74.
