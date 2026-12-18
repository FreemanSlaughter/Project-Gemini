# Sharp asymptotic recovery for homogeneous slots

[Elementary finite inequalities | Positive real masses, strict capacity, minimum sum of slot maxima]

Normalize capacity to one. If a list fits in $g$ slots, let $h$ count the slots of **any** minimum-cost packing that are homogeneous, meaning all labels in the slot have the same mass. Then
$$6h\le 7g+38.$$
In particular the worst asymptotic ratio of the minimum recovery count to the minimum feasible count is exactly $7/6$ among lists admitting a homogeneous optimum. The [lower family](r31_echo_clip.md) at every $g=6k$ attains this ratio. A larger limiting ratio would require linearly many mixed slots in every optimum. The general upper ratio remains $4/3$ here.

## Discarding at most six slots

Keep only the labels in homogeneous slots. These $h$ slots are optimal for the sublist, since an improvement would improve the original packing as well. Restrict the given feasible packing $P$ to the same labels. The empty case is immediate. Let $t$ be the smallest remaining label and choose a source slot of labels of mass $t$.

Redistribute its labels one at a time into any other slots where they fit. No peak increases. At least one label must remain in the source, since emptying it strictly saves $t$. At termination every other slot has load at least $1-t$. If $t\le1/7$, total load gives $(h-1)6/7<g$. Otherwise the source has at most six labels. Discard the source and all slots that received labels from it, at most six slots in total. Each retained slot still consists of $k\le6$ equal labels of mass $x$ with
$$1-t\le kx<1,\qquad x\ge t,\qquad x\ge1/(k+1).$$

## A single exception

Charge $1/k$ to each retained label from a slot of size $k$, so each retained slot costs one unit in this count. In a slot of $P$ let $k_1,\ldots,k_r$ be the source sizes of its retained labels and $K=\max k_i$ if nonempty. The total charge $A$ satisfies
$$\sum_i 1/(k_i+1)<1,\qquad A=\sum_i 1/k_i < 1+1/K.$$
Indeed after omitting one label from a $K$-slot, the remaining mass is less than $1-t$ and dominates $(1-t)(A-1/K)$. Checking the 923 multisets of one to six sizes in $\{1,\ldots,6\}$ leaves just one pattern above $7/6$. It is $(3,4,5,5,5)$ at $71/60$.

Write its masses as $(y,x,z,u,v)$ in that order. Every one of the three five-slot labels, say $z$, satisfies
$$3x+2z < 3-3y-z-3u-3v \le 2+t-z-3u-3v\le 1,$$
using $3y\ge1-t$, $z\ge t$ and $u,v\ge1/6$. Thus three copies of the four-slot mass fit beside two copies of any of those five-slot masses.

## Why 24 exceptions are impossible

Sort 24 exceptional slots of $P$ by increasing $x$. The first 21 use at least six distinct source slots of size four. The last four use at least three distinct source slots of size five, because twelve labels cannot come from two such slots. The two ranges overlap at position 21. Therefore each selected four-slot mass $x$ and five-slot mass $z$ satisfy $3x+2z<1$, by monotonicity in $x$. Also $1/6\le z<1/5\le x<1/4$.

Leave three labels in each of the six four-slots and move the other six labels into two new triples. Distribute all fifteen labels from the three five-slots among the eight triples, at most two per triple. The displayed inequality for the largest selected $x,z$ ensures strict capacity. Existing peaks stay fixed. The two new peaks cost less than $1/2$ in total while the three eliminated peaks save at least $1/2$. This contradicts optimality.

Each of at most 23 exceptional slots costs just $1/60$ extra. Thus $60h\le 70g+23+360$, giving the claim by integrality.

## Checks

[PureRecovery.lean](../../lean-notes/ConferenceNotes/Conf2Round31/PureRecovery.lean) proves the pattern classification, the space inequality, the selection counts, the strict saving and the rounding step. The redistribution, selection and repacking argument is on paper. Run [the integer replay](r31_echo_pure.py) beside [the JSON](r31_echo_pure.json) with assertions enabled. The controls are `--red` (deny the exceptional charge), `--red-price` (claim no savings on a concrete exchange) and `--red-multiplicity` (use twenty positions instead of 21). No arithmetic input at shift two is assumed.
