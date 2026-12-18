# One singleton and one triple bound suffice for the C126 projected price

[Elementary + R26 chamber prices | Nonnegative continuum half projection with signed occurrence inequalities on padded lists]

Use the projection notation of [the 255 example](r28_chorus_lag.md), with finite measurable c, $c(\emptyset)=1$ and $a\ge0$ almost everywhere on every full simplex. For a sufficiently small positive x and a list T of at most six parts greater than $1/15$, of total below $7/15$, including the empty list, assume almost everywhere
$$b_T=(-1)^{|T|+1}c(T,x)=2^{|T|+1}p(T,x)\ge0,\qquad b_\emptyset\le1/10,\qquad b_{\{i,j\}}\le1/4.$$
In particular $p(x)\le1/20$ and $p(i,j,x)\le1/32$. No sign realization, monotonicity or density cap is imposed. The bounds need only hold along good x tending to zero, or on a set of positive measure arbitrarily near zero. Good means all required almost-everywhere projections and comparisons hold on the x sections by Fubini.

For K, the free region and the ordinary reciprocal measure $\nu$ of [R26](r26_chorus_reference.md), the projected price is
$$\int_{\rm free}(-K)_+(a-2)\,d\nu\ \le\ 0.00073718759435\ <\ 0.000737206463.$$
The right threshold uses the [R26 half-width comparison](r26_labels.md). Application to a prime-free escape assumes that comparison, including its discrepancy allowance, and that the negative free charge is represented by this projection. There is no arithmetic estimate or control of an additional balanced component here.

## Two giant completions

For a low T as above take its giant complement, then shorten the giant by x and insert x separately. Both giants exceed half for $x<1/30$. Their nonnegative densities imply
$$R_T=(-1)^{|T|}(F(T)-F(T,x))=\sum_{U\subseteq T}(-1)^{|T|-|U|}b_U\le2.$$
The first completion bounds $(-1)^{|T|}F(T)$ by one and the second bounds $-(-1)^{|T|}F(T,x)$ by one. By discarding all other positive terms from the row for T, uniform upper bounds B by size satisfy
$$B_0=1/10,\quad B_1=2+B_0,\quad B_2=1/4,\quad
B_i=2+\sum_{j<i,\ i-j\ {\rm odd}}\binom ij B_j\quad(3\le i\le6).$$
Thus $B_3,\ldots,B_6=57/20,109/5,568/5,3766/5$. In particular both giant inequalities now bound F on both sides, since $|F(T)-F(T,x)|\le\sum_{U\subseteq T}B_{|U|}$. Inversion bounds c on the original lists.

## One insertion

In any even negative free chamber, every low subset of the original list L has size at most six by the enumeration below. For sufficiently small x the low masks persist if one coordinate is shortened by x and x is inserted. The padded list has odd length, so its projection sum is at most one. In weak average the unshortened sum differs from the padded one by
$$E=\sum_{T\subseteq L,\ s(T)<7/15}(-1)^{|T|} b_T$$
up to vanishing error. More precisely, test inside the chamber with an arbitrary smooth nonnegative compactly supported function. In each term where the shortened coordinate is marked, transfer the shortening to an unmarked original coordinate by translation. There is always such a coordinate. The test changes by $O(x)$ in integral norm, and the boundedness just proved is uniform on this compact patch. Fubini applies since every marked original sublist is proper. Thus any constant upper bound for E bounds $a-2$ almost everywhere in the chamber by taking $x\to0$. This yields an upper bound for the positive part of excess as well when the constant is nonnegative.

## Cancellation on six parts

On the ten negative six-part chambers there are zero, one or two low quartets. If there are two, they share a triple. Subtract from E one R row per quartet and, for two quartets, also **add that shared triple to the list of rows being subtracted**. This removes the double counting. For a quartet A the row removes the signed sum on its entire down-set. For an intersection of size three the row has the opposite sign, just as required by inclusion-exclusion. Hence the remaining positive terms are the empty set and fifteen pairs if there are no quartets, eight uncovered pairs if there is one, and four uncovered pairs if there are two. The respective prices are
$$B_0+15B_2=77/20,\qquad 2+8B_2=4,\qquad 6+4B_2=7.$$
In the last two cases the empty term has already been removed.

## Exact arithmetic

In trillionths the negative six-part mass is at most $A=188103549$. The mass with at least one quartet is at most $B=49272357$, and with two at most $C=1139484$. The verifier obtains the latter bounds by subtracting lower bounds for negative mass in excluded cells from A. On each excluded cell the negative mass is at least the positive part of minus the upper **signed** integral from r26_chorus_reference.json. The three prices are increasing. This gives $(A-B)77/20+4(B-C)+7C=3675039846/5$.

At lengths eight and ten retain only the positive even terms of E. The respective coordinatewise maxima of low counts in sizes 0,2,4,6 are $(1,28,35,1)$ and $(1,45,210,28)$. Their ordinary negative masses are at most 1414 and 1 trillionths by cb25_centroid.json. This costs $43592503/20$ trillionths. Odd lengths have zero K, four has no negative chamber, and the remaining lengths have no negative mass by the same tables. The margin is **377373/20 trillionths**.

## Consequence for triple sign laws

With tiny low sign laws as in [021](r28_chorus_sentinel.md) and joint sign laws on every low triple, $p(x)\to0$ essentially and $p(i,j,x)\le p(x)$. Keeping only the nonnegativity assumption on the remaining padded p through order seven, one can send both input bounds to zero. The price falls to **104871102 trillionths**. In particular on the 255 chamber there is no low quartet, so $a\le2$ there. This is a local cap and an integrated exclusion, without a claim of global cap two.

Run `python3 -I r28_chorus_mixed.py` beside its JSON, r24_middle.py, r26_chorus_reference.json and cb25_centroid.json. The chamber enumeration uses the sign of the affine kernel at all vertices to select any chamber with a negative region. The controls `--red` and `--red-triple` raise $B_0$ or $B_2$ by $1/1000$. Each loses this certificate, without implying sharpness.
