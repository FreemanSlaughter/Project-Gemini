# A finite list of tolerances for continuum rows

Use the independent incidence model of 003. At each $(r,z)$ every row has a variable $t=(F-l)/B$ in $[0,1]$. Its score coefficient is positive on odd lists and negative on even lists. The score includes the same affine offset as in 017. Let $P(f,g)$ denote the supremum with the two pointwise conditions

* $t_o-t_e\le f$ for a prescribed family of odd-even splits,
* $|t_x-t_y|\le g$ for a prescribed family of same-parity transfers.

The first reduction works for any such families, including the short transfers of 029. Write $P_*=P(1,0)$ and $Q(c)=P(0,c)$.

## Common rounding

For $0\le f<1$, the clipping argument of 025 gives
$$P(f,g)=fP_*+(1-f)Q(\min(1,g/(1-f))).$$
Indeed raise odd values below f to f and lower even values above $1-f$ to $1-f$. These maps are contractions on each parity, so same-parity constraints survive. Subtract f on odd rows and scale by $1/(1-f)$. Conversely mix the result with the full parity assignment (odd one, even zero).

For $0<c\le1$ write $h=1/c=k+a$, $k=\lfloor h\rfloor$. Then exactly
$$Q(c)=ck(1-a)Q(1/k)+c(k+1)aQ(1/(k+1)).$$
For a feasible t sample **one** uniform $U\in[0,1)$ and put $m=\lfloor h+U\rfloor$, $j_x=\lfloor ht_x+U\rfloor$. The integers lie between 0 and m. Ordered pairs remain ordered, and transfer neighbors differ by at most one. Thus $j/m$ is feasible at $1/m$. Since $E[cj_x]=t_x$ and $E[cm]=1$, the affine score is the mean of the rounded scores weighted by $cm$. This gives the upper bound, including for a continuum of measurable rows. For the lower bound mix near optimizers with the displayed weights, whose weighted tolerances sum to c. When h is an integer this proves that m+1 levels suffice, via a supremum over integer assignments. The independent-rounding control in the replay turns heights 3/2 and 1/2 into 2 and 0, violating a unit bound.

In particular
$$P(.45,.15)=.45P_*+.15Q(1/3)+.40Q(1/4).$$
On a finite graph the threshold nodes for levels $1,\dots,m$ have the usual maximum-weight closure formulation (Desk 008). The continuum identity itself follows directly from rounding. It does not preserve separate census equalities or common-law realizability.

## The list terminates for unrestricted two-part transfers

At fixed $r,z$, lengths satisfy $j\le58$. Any two lists of length j and total v are joined by at most $j-1$ unrestricted transfers. Move a surplus to a deficit until one coordinate agrees, then repeat. Thus a feasible integer height assignment of cap m at unit transfer tolerance lies within $j-1$ of its value on the equal-part list of length j.

If $m>D=2\sum_{j=1}^{58}(j-1)=3306$, there is an integer threshold in $1,\dots,m$ which cuts none of these intervals. An interval $[b-d,b+d]$ forbids only $b-d<i\le b+d$. Take the least available threshold at each $(r,z)$, measurable for Borel row functions by evaluation at the equal-part lists. Its indicator $1_{j_x\ge i}$ is constant at each length, so is feasible at zero transfer tolerance. Subtracting that indicator from the heights preserves order by monotonicity, preserves transfer differences, and lowers the cap to $m-1$. Therefore
$$mQ(1/m)\le Q(0)+(m-1)Q(1/(m-1)).$$
Mixing gives equality. Iteration and common rounding show that $Q$ is affine on $[0,1/D]$. This finite cutoff counts tolerances only. The row space can still be infinite.

## Exact zero-transfer assignment

For unrestricted transfers and local splits of parent at most $25/3$, $Q(0)$ is achieved by selecting just the singleton. At each fixed $r,z$, zero transfer forces constant values per length. Every pair of feasible consecutive lengths $j,j+1$ with $j\ge2$ has a local edge. Use a part 2, split into 1 and 1, and distribute $v-2\ge j-1$ among the other parts. The singleton of size v has no edge.

Apply the pairing in 017 to the coefficient of t. Every pair avoiding the singleton contributes at most zero because the length values obey the local comparison. Removing the singleton leaves only negative even contributions from its former pairs. The unpaired tagged rows have length two and are also negative. The singleton itself has positive coefficient. Hence the stated selection attains the upper bound exactly.

The constant score at $t\equiv0$ is within $10^{-12}$ of zero by 017's imbalance estimate. The singleton increment is
$$\iint B(1/v-2/r)\,dr\,dz\in[7359637,7360331]\cdot10^{-11}.$$
In the replay change variables from z to $s=r/30-z$ so $v=r/2-1-s$. The factor $1/v-2/r$ is increasing in s, decreasing and convex in r. On each s cell bound its r-average below at the left s and the largest midpoint, above by the trapezoid at the right s using the smallest endpoints. The r-length is affine per cell. The Dickman enclosures use 017's left and right rectangles.

Combining with 017's full score bounds and the clipping formula excludes .517593 and attains .517624 at zero transfer tolerance, against .0016738492. Replay `shared/tables/r26_levels.py` and its JSON. The scalar certificates leave the analytic coupling and rounding proofs on paper.
