# One common assignment survives two real splits

Start at either $A=(23,25,44,46,47,70)$ or $B=(23,24,25,44,46,93)$. Either split any one part or split both 23 and 46, each into two arbitrary positive real summands. Now form arbitrary blocks and replace each by its sum. One common low projection gives scores in [0,4] on every such list, 4 on A, 0 on B, zero at (255), and scores in [0,2] on every list containing a giant above half.

The starting coordinates are fixed. The second option includes the failure in r27_onesplit.md. The projection is signed outside the tests. This is a local feasibility certificate only.

## Construction

Round each observed part independently to the nearest integer, ties down. Write $R(T)$ for this deterministic list. On integer lists set
$$P(X)=1+\sum_{S\subseteq X}c_S$$
using the 248 nonconstant coefficients of r27_twosplit.json and counting occurrences. Override P to zero whenever X contains a zero. Equivalently multiply by the product over positions of $1-1_{x_i=0}$. This preserves support of total marked size at most 118 since every additional marked position has size zero.

For $s(T)=\sum_{x\in T}x<127.5$ use $F(T)=\operatorname{clip}_{[-1,1]}P(R(T))$. As in r27_coarse.md the projected score is
$$1+(-1)^{\#L}\sum_{S\subseteq L,\ s(S)<127.5}\sum_{T\subseteq S}(-1)^{\#S-\#T}F(T).$$
On giant lists the double sum is simply F of the complement, proving the global giant claim.

## Integer cover

Rounding commutes with addition of integers. Group only the children of splits first, then add the other original parts. An integer zero from a group may be dropped when forming the cover of **positive** rounded rows. If it ends alone, the full P vanishes and that row needs no cover. If it joins an intact part it contributes nothing to that integer sum.

* A single split of m either rejoins or gives two rounded parts totaling m or $m-1$.
* With four child groups, the two totals are in $\{22,23\}$ and $\{45,46\}$.
* With three groups the rounded total is an integer in $[68,70]$. Two distinct groups are bounded above by 23 and 46 respectively. For a mixed merge these are the two remaining children. For a sibling merge use the reunited part and a child of the other parent.
* With two groups the total is 68 or 69, since each rounding error lies in $[-1/2,1/2)$. One group gives 69.

The resulting two-split cover has 2,299 distinct positive bases after removing zeros. Add the unsplit coordinates and allow every coarsening. Including all single splits the union has 1,125,467 distinct rows, some only included for convenience. The checker verifies that $1+(-1)^{\#X}P(X)$ lies in [0,4] there, and in [0,2] when the maximum is at least 127.

## Why the cover suffices

For any low T inside a tested list, merge its entire complement. This produces another tested list with one part above 127.5. That part rounds to at least 128 and never enters a nonzero coefficient. If the rounded T contains a zero the clip is inactive automatically. Otherwise the stronger cover test on this merged list gives $|P(R(T))|\le1$. Thus no clip changes any low term.

At most four entries are nonintegral. Any excluded S rounds to total at least $127.5-2>118$. Its subset coefficient therefore vanishes, including the zero override. Restoring the excluded terms and inverting shows that the full score is exactly $1+(-1)^{\#L}P(R(L))$. Here R preserves the number of positions, even a rounded zero.

The search used a floating point linear program on selected constraints of this local family and integer elimination on active equations. The standalone replay uses only integer and rational arithmetic. Changing the second split from 46 to 25 and taking $23=1+22,25=1+24$ gives a negative score on the resulting A row. The red control checks that clipping on low lists does not change this failure.
