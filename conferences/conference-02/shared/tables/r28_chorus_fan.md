# All pair completions of a shared four-entry core

[Elementary rational certificates plus the R26 six-part prices | Generic finite families, low sign laws, all mergers, independent multiplicative tiny padding]

For every generic finite family of free six-lists sharing the same four entries, the largest **uniformly guaranteed** density attainable simultaneously on all negative lists, bounding every coarsening above by the same number and below by zero, is
$$Y_* = 235548/38933.$$
The corresponding independent padding ceiling $1+1/z$ is attainable on all those lists exactly for $38933/196615\le z\le1$ as a guarantee over families. In particular the [037](r28_chorus_merger.md) negative-only pricing obstruction at .203 survives sharing an arbitrary number of such completions. This does not give one global law, an upper bound on the actual signed price, or a twin-prime theorem.

## The finite reduction

Use total 15. The four core entries are strictly increasing and greater than one. Each pair consists of $x$ and $15-\sum c_i-x$, in increasing order with $x>1$. Every subset sum lies below 7 or above 8 and all singletons are low. We consider the open chambers. Generic means that equal block masses in the finite family arise only from the shared core and common pair total. Any other equality is a proper hyperplane, since a single-end block has coefficient $1$ or $-1$ in its private variable x.

For each of the 12 ordered chambers in r24_middle.py choose the two ends in all 15 ways. Record the low subsets of the core and the core subsets low after adjoining the smaller end. Complements give all remaining decisions. The replay checks that this determines the chamber, including whether its linear K has a negative value at a vertex. We ask for saturation in every chamber meeting $K<0$, even on the positive side of a mixed chamber.

For a fixed core the second subset families are nested by inclusion as x increases. Enumerate all nonempty nested subfamilies with at least one target. The exact geometry test uses all low inequalities, strict core ordering, and both ends in the specified range. The JSON supplies **32 maximal feasible families** with strict rational interior points. It also supplies 296 exclusions for strict systems $Av<b$, each by $w\ge0$, $\sum w=1$, $wA=0$, $wb\le0$. Every candidate lies inside a feasible family or contains an excluded one. Repeated occurrences of a type can simply copy its table on fresh end labels. A family without targets can use all-positive signs.

## Common table and sharpness

Use [044](r28_chorus_pair.md) block keys. A block contains a core mask and either nothing else, the whole pair, or one private labelled end. Assign p to each low multiset of keys, with $p(\emptyset)=1$. The exact atoms $\sum_{B\subseteq T\subseteq S}(-1)^{|T|-|B|}p(T)$ must be nonnegative for every low S and every $B\subseteq S$. For each of the 203 partitions h of each list require
$$0\le a_h=1+(-1)^{|h|}\sum_{S\subseteq h\text{ low}}(-2)^{|S|}p(S)\le Y.$$
On a target impose $a_{\rm original}\ge Y$. The verifier checks feasible rational tables with $Y\ge Y_*$ for all 32 families. For any $2\le C\le Y$, mix the table with all-positive signs, retaining weight $(C-2)/(Y-2)$ on the table. The latter signs give either zero or two and exactly two on every original. Hence all rows stay in $[0,C]$ and the targets attain C.

For the upper bound take the core $(240,250,480,730)$ and pairs $(i,1450-i)$ for $i=480,720,241$, scaling the total 3150 to 15. These have strictly negative K in cells 0, 4, 8. A sufficiently small generic perturbation retains the decisions and signs. The certificate adds nonnegative multiples of the lower, atom, upper and saturation rows to Y. The coefficient of Y vanishes, all nonempty p coefficients are nonpositive and the constant is exactly $Y_*$. This proves sharpness even if saturation is required only on actually negative lists.

With u purely tiny blocks, stable low decisions and independent tiny signs of mean z, a row y becomes $1+(-z)^u(y-1)$ as in 037. Nonnegativity for all u is equivalent to $0\le y\le1+1/z$. At .203 the lower mass from 037 gives $187897649\cdot797/203>737206463$ in trillionths. This concerns the negative-only relaxation, with neither positive-side charges nor consistency across different four-entry cores imposed. Deliberately aligned end sums can add identifications even for one core.

Replay with `python3 -I r28_chorus_fan.py` beside its JSON and r24_middle.py. The controls `--red`, `--red-dual`, `--red-geometry` ask for saturation at .198, delete a dual multiplier and delete a geometric exclusion weight respectively. Floating optimization was used only to discover witnesses. Verification uses integers and fractions throughout.
