# Three masses have sharp asymptotic ratio 7/6

[Elementary integer packing and exact rational replay | At most three distinct positive masses, strict capacity one, cost the sum of slot maxima]

If a list fits in $g$ slots, **every** optimum has slot count
$$6d\le7g+6.$$
The slope is sharp by the [two-mass family](r32_echo_two.md), even if exactly three masses are required. At capacity 12 append one label of mass 11 to that family. It requires a separate slot in every packing. Sharpness of the additive six remains open. Lists with four or more masses are outside this argument. No arithmetic inference is involved.

Let $1>x>y>z>0$ be the masses. The case of fewer masses is covered by the two-mass result. Call the given packing $P$ and a cheapest packing $R$. We may suppose both are nonempty.

## A small light mass

Suppose $z\le1/7$. If $R$ has a slot containing only light labels, move its labels out one by one wherever possible. No peak can rise. The slot cannot disappear by optimality. Thus every other slot now has load at least $1-z\ge6/7$, proving the bound.

Otherwise strip off all light labels. Let $m$ be the least number of slots needed for the $x$ labels alone. The compression in the [two-mass proof](r32_echo_two.md) gives a comparison packing of $x,y$ with exactly $m$ slots containing $x$ and at most $g+\lceil g/6\rceil$ slots in all. Indeed its integer $T$ is strictly below $kg/6+1$, hence at most $k\lceil g/6\rceil$. Here $k$ is the number of copies of $y$ that fit. Fill all available positions with the removed light labels before adding any new slots, then pack the rest in full light slots with at most one short last slot. If a new slot is needed, every slot except the last has load at least $6/7$, so the resulting count $D$ also satisfies $D\le 7g/6+1$. Its cost is at most $Dy+(x-y)m$. The cost of $R$ is at least $dy+(x-y)m$ as it has no light-only slot. This proves $d\le D$.

## At most six labels per slot

Now $z>1/7$. Put $K=\lceil 1/z\rceil-1\le6$. For each possible skeleton of $a$ copies of $x$ and $b$ copies of $y$ put
$$c(a,b)=\lceil(1-ax-by)/z\rceil-1.$$
This counts the available positions for light labels. Let $S$ be their total number in $R$ minus the number of actual light labels.

### When $S\ge K$

There is no light-only slot, since its removal would still leave enough positions for every light label. A redistribution of the two heavier masses among at most $K+1$ slots that preserves their total masses and leaves every skeleton feasible can always be followed by a redistribution of light labels. Indeed, if $t$ skeletons change, their total real residual capacity in units of $z$ is unchanged. The maximum number of light labels in each skeleton is this real value minus an amount in $(0,1]$. Thus the integer loss is strictly below $t$, at most $K$. An emptied skeleton now costs at most $z$. The unchanged skeletons retain their peaks.

Scale $y$ to one and use the notation of the two-mass proof on the skeletons. Let $j\le k\le K$ be the respective maximum counts of $x,y$, let $b_a$ be the largest number of $y$ labels beside $a$ labels of mass $x$, and write
$$ q_a=k-b_a,\quad \delta_a=a q_j/j-q_a,\quad D=\max_a\delta_a,\quad m_0=\min_a\delta_a.$$
Assign fees $q_j/j,1,0$ to $x,y,z$. The total fee in $P$ is at most $(k+D)g$.

If all slots of $R$ contain $x$, then $d\le g$ by cost. Otherwise at most $k-1$ positions for $y$ are unused across its skeletons. For if $k$ are unused, take a slot holding only $y$ in its skeleton, say with $b$ such labels. Other slots have at least $b$ vacancies for them. The move affects at most $b+1\le K+1$ slots and saves at least $y-z$.

There are at most $j-1$ slots with negative $\delta_a$. Otherwise among $j$ such slots choose a nonempty consecutive group with sum of heavy counts divisible by $j$, by equal partial sums modulo $j$. Put its heavy labels into full groups of $j$. This strictly reduces their number of occupied skeletons since all chosen counts are strictly between zero and $j$. The available positions for $y$ in this group increase, since the fee of a full skeleton with heavy count $a$ is $k+\delta_a$ and now all defects are zero. No additional slot is needed. This saves at least $x-y$ even after redistributing light labels.

Consequently
$$kd\le(k+D)g+H,\qquad H=k-1-(j-1)m_0.$$
The verifier checks $6D\le k$, $6H<9k$, and $6H+4(6D-k)<7k$ over 87 relaxed profiles. As in the two-mass proof, their enumeration uses $a\le q_a\le k$, $|a q_j-jq_a|<j$, and $q_{a+1}=a+1\implies q_a=a$. For $g\ge4$ this gives $6d-7g<7$. For $1\le g\le3$ it gives $6d-7g<9$ and neither 7 nor 8 is possible modulo six.

### When $S<K$

Associate each slot of $R$ to its **completed** pattern $(a,b,c(a,b))$, keeping track of the $S$ missing labels. Completion does not change its peak. The following finite certificate is checked separately on each of 1,468 mass regions.

* An internal node gives two multisets of completed patterns. The output covers the input coordinatewise with strictly smaller total peak cost. If all requested input counts were available in $R$, we could repack those actual labels into the output by dropping surpluses, contradicting optimality. Thus at least one requested type of multiplicity $m$ occurs at most $m-1$ times. Branch on that type and record its bound.
* A leaf gives nonnegative fees $f=(f_x,f_y,f_z)$. All completed patterns have fee at most seven, so all actual slots in $P$ do too. All patterns without recorded bounds have fee at least six. For the bounded patterns $A$ with bounds $u_A$, the verifier checks
$$
 \sum_A u_A(6-f\cdot A)_+ +(K-1)f_z\le32/5.
$$
The last term pays for the missing labels. Thus $6d\le7g+32/5$ and integrality finishes the proof.

## Region coverage and strict inequalities

Cut the closed simplex $1\ge x\ge y\ge z\ge1/7$ by the planes $ax+by+cz=1$ for nonnegative integral counts of sum two through six. Keep full-dimensional regions. To check an input on a cutting plane, increase all three masses by the same factor sufficiently close to one. This leaves every fitting multiset fitting, takes every equality strictly above capacity and preserves cost comparisons. Thus it suffices to handle the interiors.

The checker represents vertices by homogeneous integer coordinates. It starts with the four simplex vertices, each carrying its three incident facet bits. On a cut with vertices on both sides retain the appropriate old vertices and intersect the plane with every crossing edge. Two vertices of a three-dimensional polytope form an edge exactly when they share at least two distinct supporting facet planes. The common bits at an intersection are retained with the new bit. A cut that does not split the interior can be ignored. This clipping rule follows by considering the smallest face containing a new vertex. It must be an edge, since slicing a face of dimension at least two through its relative interior leaves a segment. New denominators are positive. Summing homogeneous vertices gives an interior representative. The checker also verifies the signs of all cuts on each region's vertices and distinguishes every pattern list.

Peak sums are linear on the ordered simplex. For each exchange, output minus input cost is nonpositive on all homogeneous vertices and negative on at least one, hence strictly negative throughout the interior. There are 286 exchanges among 1,781 nodes. The search used numerical linear and integer optimization. Only the resulting rational fees and integer exchanges enter the proof.

## Replay

Run [the verifier](r32_echo_three.py) beside [the JSON](r32_echo_three.json) using `python3 -I r32_echo_three.py`. The controls `--red`, `--red-exchange`, `--red-cap`, and `--red-spare` respectively lower the slope to 29/25, replace a strict exchange by the identity, keep one forbidden copy per bound, and permit one extra missing light label. Each breaks the supplied certificate. The reductions and the geometric justification are on paper.
