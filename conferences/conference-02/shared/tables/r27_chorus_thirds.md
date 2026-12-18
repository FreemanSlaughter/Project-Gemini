# Signed thirds and an open region of forced zeros

[Elementary | Local nearest-integer projection, fixed sources and all merges]

Let $A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$. For labelled subsets with sum $s_T$ write $r(t)=\lfloor t+1/2\rfloor$. Use the score
$$a(L)=1+(-1)^{|L|}\sum_{2s_S<255}\sum_{T\subseteq S}(-1)^{|S|-|T|}F(|T|,r(s_T)).$$
The JSON gives the 460 nonzero entries of F in units of 1/12000, with $F(0,0)=1$. All nonempty data have absolute value at most $6/7$. By inversion, every list with a part above half and at least one further part has score in $[1/7,13/7]$.

## Cover

The same table gives 4 on A, 0 on B, zero on the singleton, and scores in $[0,4]$ after any merges from either source in each of these cases.

* No split, or split any one part at a parameter outside $\mathbb Z+1/2$.
* Split 23 into $x,23-x$ and 25 into $y,25-y$ with positive children. Exclude the lines where any of $x,y,x+y,x-y$ belongs to $\mathbb Z+1/2$.

Thus the second family has full area in its rectangle. Swapping siblings if needed, write $x=i+u$, $y=j+v$ with integral anchors and $0\le u,v<1/2$. The displacement of every subset total after any merges belongs to $\{0,\pm u,\pm v,\pm(u-v),\pm(u+v)\}$. If $u+v<1/2$ set both displacements to zero. Retain any zero child as a labelled occurrence until merging. If $u+v>1/2$ replace both by $1/3$. In the second case both are positive and $i=0,\ldots,22$, $j=0,\ldots,24$. Either substitution preserves all rounded totals and hence all low masks since $2s<255$ iff $r(s)\le127$. The single-split reduction uses only zero displacement.

The integer replay enumerates block partitions recursively, collecting each F coefficient by the upper subset transform. The first cover has 201,176 distinct lists and the thirds cover has 999,094. Counts are separate, since merges can produce the same list in both. Giant inversion accounts for 59,770 and 306,920 rows respectively. For the earlier failure $(34,35,1,74,132,138,141,210)/3$ the score is now $9/2000$.

## A structural constraint for every such table

Write $Z(x,y,z)=a(x,y,z,44,46,93)$ with $x+y+z=72$. When each of x,y,z lies in $(22.5,25.5)$ off half ties, there are a constant c and a common function h such that
$$Z(x,y,z)=c+h(r(x))+h(r(y))+h(r(z)).$$
Indeed the low family is constant. The sums from one variable and the fixed entries are separated from half, as the fixed subset sums are $0,44,46,90,93,137,139,183$. The two-variable case follows by complementation. Every selected total uses zero or three variables (constant), one variable plus an integer, or an integer minus the omitted variable. Away from ties rounding commutes with these integer translations and reflections. Symmetry gives the same h for all three slots.

Assume $Z(23,24,25)=0$ and nonnegativity on just four coarsenings of the double splits of B below. The first two columns use **tripled units**. Split the 69 and 75 at the indicated positions, then regroup the children with the intact 72.

| Cut positions | Resulting triple | Rounded in original units |
|---|---|---|
| 1,1 | 68,74,74 | 23,25,25 |
| 1,70 | 70,73,73 | 23,24,24 |
| 4,70 | 70,70,76 | 23,23,25 |
| 67,4 | 71,71,74 | 24,24,25 |

Relative to B the first two differences are $\pm(h(25)-h(24))$ and the last two are $\pm(h(23)-h(24))$. Both differences must vanish. Consequently **the entire indicated open region has score zero**, including $(24,24,24)$. This conclusion uses the nearest-integer representation, without an upper score cap or any specific numerical entries.

## Boundary

Run r27_chorus_thirds.py beside the JSON. No solver is needed. Numerical search and rational reconstruction supplied the table. Replay verifies the scores and the three coefficient identities pairing rows 1+2, 3+4 and 1+3+the equal triple. The --red control at $x=9,y=21/2$ gives $-7/500$ under the displayed rounding and strict low cut. It rejects extending this table to every boundary point. Other tie assignments, other split families and global positivity remain open.
