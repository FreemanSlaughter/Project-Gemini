# Four complementary triples on the five cells

R27 Island 1. Use CB26 030, 034 and 037, the weights from 026, and the original and fused squared coefficient sums D,E from cb26_pairs.json (bins). Keep the fitted intercept from 030. The pair contribution in absolute value is at most $0.023311992665\|u\|_2$ in ordinary giant measure. The size of that norm, the five-part remainder and the six-part defect are separate.

## Reverse multiplicities

Units total 15. For a visible low pair y,z let $G=15-y-z$. The remaining r original coordinates have total G with $r=4$ for an original pair and $r=3$ when one slot came from merging. They lie in [1,5] by the five-cell vertices. All original pairs are below 7 and all original triples miss [7,8]. After Cauchy the first factors are $\sqrt D,\sqrt E$. On the norm side in reciprocal measure, marking an unordered pair or marking a merge and a further singleton leaves $1/r!$ for the remaining ordered coordinates by symmetry. Dividing by the giant measure introduces G. Write it as the sum of the remaining coordinates, cancel each in turn and use symmetry. This yields $1/(r-1)!$ times the harmonic integral on the first $r-1$ coordinates, with the last one determined. All restrictions used before cancellation are symmetric.

In the fused case either visible slot can be the merged one. Assigning a specific slot cancels the factor of two between ordered and unordered pair measures when the two assignments are summed. Splitting y into unordered pieces above 1 costs at most $\int_1^{y/2} y\,dx/(x(y-x))=\log(y-1)$ for $y>2$, zero otherwise. Thus for $s=15-G$ the two costs sum to at most $\log\max(1,s-2,(s-2)^2/4)$ by AM-GM when both slots can split, and by the other slot being at least 1 otherwise. The verifier uses the upper endpoint for s. It bounds the log by the first 30 terms of twice the atanh series and a geometric tail. Here $8<G<12$ apart from null boundaries.

## Box test

For original pairs every remaining x obeys $2x<G-1$ since both $x+y,x+z<7$. Also $G-x$ misses [7,8]. These four exclusions are simultaneous. Use mesh $1/m$, let g and the free indices be floors in mesh units. Sort the free indices and restore all distinct permutations. The interval weight at i is bounded by $1/i$, rounded up to trillionths. Ignore null boundaries.

* For four remaining parts with free indices $i\le j\le k$ write $t=i+j+k$. Require $j+k<7m$, and discard $7m\le t\le8m-3$. The determined coordinate in [1,5], its pair with the largest free coordinate, and the two bounds on the largest free and determined coordinates give
$$\max(8m,t+m,2k+m)\le g<\min(13m,t+3+5m,7m+i+j+2,2t+6-m).$$
For each free index p retain only $g<7m+p+1$ or $g\ge8m+p$. These excluded intervals are ordered by p. Range additions sum their complement without enumeration of g per box.
* For three remaining parts put $t=i+j$, $i\le j$, $t<7m$. Retain $\max(8m,t+m)\le g<\min(12m,t+2+5m,7m+i+1)$.

Take the two maxima over g, including the split width on the fused term. Both peak in the first bin at m=80. Thus taking a common G alone gives no additional saving on these maxima. The sum of the two square roots rounded up to trillionths gives the stated bound. Replay r27_chorus_joint.py next to its JSON. The --red test uses m=20 and fails the .023312 threshold.
