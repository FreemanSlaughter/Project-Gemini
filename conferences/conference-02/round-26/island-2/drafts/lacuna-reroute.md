# How redistribution constrains the sign gap

Take the marked strip and ordered pairing of room 017 (`lacuna-split.md`). Write $t=(F-l)/B$ in $[0,1]$ at fixed $r,z$. Impose the pointwise oriented bound $t_o-t_e\le f$ when one part of size at most $Y=25/3$ splits into two parts at least one. A transfer changes two parts while preserving their sum and the length of the list. Suppose $|\Delta t|\le g$ on transfers moving between 1 and $L=(Y-1)/2=11/3$ units, or, for the second test, on all transfers. The conditions apply to every allowed list of total $v=7r/15-1+z$, including intermediate lists. No equality of marks along a transfer is needed.

## Paths

For an edge in 017 splitting $y>Y$ into $y-u,u$, let $x$ be another part of the shorter list. If $x\le Y$ and $u\le L$, one of two paths works.

* If $x+u\le Y$, transfer $u$ from $y$ to $x$, then split $x+u$ into $x,u$.
* Otherwise $x>Y-u\ge u+1$. Split $x$ into $x-u,u$, then transfer $u$ from $y$ to $x-u$.

Both paths cost at most $f+g$ in the odd-minus-even direction, since only the split changes parity. The extra part can be the tag in 017. We compare values of the original row function, with no transport of the integration measure along the intermediate lists.

With unrestricted transfers there is a fallback for any $x\ge1$, $u\le Y-1$. Replace $(x,y)$ by $(1+u,x+y-1-u)$, split off $u$ from $1+u$, then replace $(1,x+y-1-u)$ by $(x,y-u)$. The second part in the first step is at least one. This costs at most $f+2g$. The intermediate 1 can be replaced by any $b$ between 1 and $\min(Y-u,x+y-u-1)$.

## Exceptional masses

Use $C=.561461$, $A=1/5-2z/r$, $U=.00316530149$ from 017. All bounds below refer to the integral of pair mass times $B$, divided by $U$. The mass of all pairs in these units is at most one.

First bound the ordered mass $J(q)$ of lists of total q ending in a part above Y, before applying the split kernel. For $q=Y+1+a$, $0\le a\le1$, the recursion in 017 and the chord bound for $1/t$ on $[Y,Y+1]$ give
$$qJ(q)\le 1+a/Y-a^2/(2Y(Y+1))\le 1+1/(2Y(Y+1))+a/(Y+1).$$
Hence $J(q)\le R=(1+1/(2Y(Y+1)))/(Y+1)$ on this interval and for all larger q by the delay equation. This covers both $q=v$ and $q=v-w$ for a tagged part $w<N=r/15$. The normalized mass before splitting is thus at most $D=2R/C$.

If all parts exceed Y the corresponding marked density is at most
$$\left(1-2v/r+2(N-Y)/r\right)\frac{.562}{Y}.$$
Indeed the unmarked density is $\omega(v/Y)/Y$ and the tag in $(Y,N)$ leaves $\omega((v-w)/Y)/Y$. Both arguments exceed 5. For a singleton the density is $(1-2v/r)/v$. Use $1-2v/r\le A-2(Y-1)/r$ and $v\ge172/3$. As in 022, $\int zB\,dz\ge\int B\,dz/2$ implies $\int 2B/r\,dz\ge(10/121)\int AB\,dz$. Thus with $K=2(1-10(Y-1)/121)/C$, bounds on the respective normalized masses are
$$H=K(.562)/Y,\qquad S=K/(172/3).$$

The unnormalized kernel $\rho(u-1)du/u$ has mass at most one, with tail above a at most $\rho(a)$. Hence the mass missed by the first path test is at most $E_1=H+(D-H)\cdot.011015$. This follows by charging the full mass of the all-large set and the tail on its complement, a combination with nonnegative coefficients on the all-large and total masses. The fallback misses at most $E_2=S+(D-S)10^{-6}$ by the same argument with singletons. The fallback applies wherever the first test works.

## Endpoints

For $f+2g\le1$, start by paying f on all pairs and g on large parents. The one-transfer bound on the score is
$$U[f+gD+(1-f-g)E_1]+10^{-12}.$$
With the fallback the bound becomes
$$U[f+gD+gE_1+(1-f-2g)E_2]+10^{-12}.$$
The error covers the unmatched mass from 017. `shared/tables/r26_reroute.py` checks the Buchstab upper cells on $[5,6]$ (propagated by the delay equation), and left-rectangle Dickman bounds at $11/3$ and $22/3$ as in 022.

|Transfers allowed in proof|f|g|Upper in units of $10^{-11}$|At $g+.001$|
|---|---:|---:|---:|---:|
|One short|.450|.087|167352820|167443438|
|Up to two unrestricted|.450|.150|167257483|167394535|
|Up to two unrestricted|.500|.038|167346750|167483803|

Target 167384920. The last column only exhibits failure of these sufficient inequalities. Room 025 gives a successful independent witness for the split condition alone at .447. Whether actual completion masses obey the transfer bounds remains open.
