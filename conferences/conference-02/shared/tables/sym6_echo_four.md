# One quarter fails for pinning through length four

[Elementary analysis and exact integer replay | Prime-free common half projection, no balanced corrections, subset pinning on the band from 1/4 to 3/10]

Let $E_*$ be the infimum of the uniform absolute error from density one, at lengths two through four, on lists having a subset of sum in $[1/4,3/10]$. Lists have positive shares summing to one. All constraints are almost everywhere. Use the common projection
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ \sum S<1/2} c(S),\qquad c(\varnothing)=1.$$
The lower bound only requires nonnegativity of balanced triples (all shares below half). The upper example has nonnegative densities throughout lengths one to four. In either formulation,
$$
  \frac14 < \frac{36}{143} \le \frac{137278}{544043} \le E_* \le \frac{169}{668}.
$$
The width of the last bracket is below 0.000665. This leaves higher lengths, full Type I and shifted-prime estimates open.

## The shared variables

For $x<1/2$ put $U(x)=a_2(x,1-x)-1$. For $x+y<1/2$ put $D(x,y)=a_3(x,y,1-x-y)-1$. The singleton coefficient is $U-1$ and the two-share coefficient is $1-U(x)-U(y)-D(x,y)$. Thus for balanced triples the deviation is $2-\sum U$. For balanced four-lists the deviation is
$$
 \sum_i U(x_i) - \sum_{i<j,\ x_i+x_j<1/2} (U(x_i)+U(x_j)+D(x_i,x_j)).
$$
Exactly one pair from each complementary pair of pairs lies below half. This accounts for the vanishing constant in the four-list formula.

## Finite cancellation that works almost everywhere

The [certificate](sym6_echo_four.json) gives lists of integer centers and signed multipliers. Divide each center by the indicated denominator $m$. No tested center lies on a band or half boundary. The [replay](sym6_echo_four.py) expands each deviation by the preceding formulas. Its signed sum has coefficient zero on every $U$ and $D$. Each tested row costs at most the absolute multiplier times $E$, except for unpinned balanced triples whose multipliers are negative. Their deviations are at least $-1$ so each of those terms costs at most the absolute multiplier.

| $m$ | Pairs | Triples | Four-lists | Result |
|---:|---:|---:|---:|:--|
| 87 | 5 | 21 | 36 | $1172\le 92+4290E$ |
| 147 | 8 | 35 | 153 | $17856640\le1383280+65285160E$ |

Here is why repeated coordinates and null sets do not affect either certificate. Fix four generic tiny real numbers $z_1,\ldots,z_4$. In any row of length $k$, choose an ordered injection $(i_1,\ldots,i_k)$ into the four indices. Add $z_{i_j}-z_{i_{j+1}}$ to the share at position $j$, reading indices cyclically. Average over every injection and independently over all permutations of the share positions. This is a finite average.

* The sum is unchanged and each cyclic difference map has rank $k-1$. In a sufficiently small box all strict comparisons persist. Almost every choice of the same four numbers makes every row valid for every permutation and injection.
* A given share receives a uniformly chosen ordered difference for every length. Thus the averaged $U$ is indexed by its center alone.
* A pair in a four-list receives the joint law of two distinct randomly ordered positions of the four-cycle. This law is identical in every four-list. Use **this same average** for each standalone $D$ term by treating it as a triple with third coordinate one minus the two perturbed shares. Two distinct directed edges of a four-cycle always give rank two, so its triple bound holds for generic choices too. Do not use the three-cycle law for these standalone terms. Only balanced triples use that law.

Consequently the signed cancellation holds for the finite averages with no need for continuity, boundedness of unpinned coefficients, or a prescribed diagonal value.

## A piecewise constant upper example

In the primal data divide all entries by 7348. Read $U(x)$ by index $i=\lfloor40x\rfloor$ and $D(x,y)$ by the two sorted indices together with $\lfloor40(x+y)\rfloor$. Define the projection coefficients as above. A four-list with a share above half has one three-share subset below half. Set its coefficient to the negative of the sum of the coefficients of its proper subsets. This makes the four-list density exactly one and changes no shorter list.

The replay tests 20 pair cells, 210 triples with a large share, 77 balanced triple cells and 2764 balanced four-list patterns. For the latter put $r=40-\sum_i\lfloor40x_i\rfloor$. Away from boundaries $r$ is 1, 2 or 3. A pair-sum index exceeds the sum of its component indices by a carry in $\{0,1\}$. Complementary carries sum to $r-1$. The replay allows all choices obeying these conditions, which cover every actual list. The maximum pinned absolute deviation is $1859/7348=169/668$. All densities are nonnegative on the cells checked.

Run `python3 -I sym6_echo_four.py` beside its JSON. The `--red` control perturbs one multiplier and the `--red-profile` control increases a saturated pair value. Both must fail. Numerical optimization located the candidates. The independent replay uses only integer and rational arithmetic. The perturbation and cell coverage proofs are on paper.
