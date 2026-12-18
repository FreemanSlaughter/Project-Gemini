# A four-share redistribution gives a prime-free cap of 72/25

[Elementary integration + rational comparisons | Full marked sublists of total below half, finite total deviation, subset pinning on [1/4,1/3]]

Start from [the triangle replacement](r31_halftriangle.md), with the same
notation for the reference measure. We give an additional signed change
preserving every mark and the prime. Write A=1/3, B=.39, C=.45, H=.50,
Z=.46, f=264 and m=(A+B)/2. All decimals are exact.

## The move

Use Lebesgue mass f db dc dx on
\[
 A<b<B,\quad C<c<H,\quad H-c<x<H-b,\quad y=1-b-c-x.
\]
The interval for x is also the interval for y, and has length c-b.
For each unit, write S(w) for a semiprime with smaller share w and
G(i,j) for the triple (i,j,1-i-j). Add the signed combination
\[
 +(b,c,x,y)-G(x,y)-G(b,x)-G(b,y)+S(x)+S(y)+S(b)-S(c).
\]
All measures are symmetrized. The only visible pairs on the four-list
are xy, bx, by. Indeed x+y<1-A-C<1/4, while b+x,b+y are above
1/3 and below half. Their complements are above half. Each G has a
giant above half and matches one visible pair. Each of b,x,y belongs
to two such pairs and c to none, giving the singleton corrections
displayed above. Empty mass is 1-3+3-1=0. No changed list has a subset
in the pinned band. All changes have finite total variation.

## Prices relative to the reference measure

The four-list density increment is 2fbcxy, since x and y are
interchangeable. This is at most
\(2fBH((1-A-C)/2)^2=24167/20000\).
The triple losses have disjoint supports, also disjoint from the old
triangle deletions since those have no giant. On G(b,x), counting both
small positions, the loss is at most
\(2f(H-C)bx(1-b-x)\le 2f(H-C)/27=44/45\).
On G(x,y), change from c to y at unit Jacobian, then integrate b.
The reference for two unordered small positions carries the factor
1/2 on the labeled square. The loss is at most
\(2f(B-A)xy(1-x-y)\le 2f(B-A)/36=187/225\).
Thus both triple densities stay nonnegative.

For semiprimes the old increment at a small singleton is at most
log(3/2)<.5. At a singleton w in (1/3,1/2), the old increment is
nonnegative and bounded by both 2.24 and
\(\log(1/(4(H-w))+3/2)\), by the two branches of r31_halftriangle
(the uncut integral is larger). For small w, the new increment is
bounded by \(2f(B-A)(H-C)/4\), so the total increment is at most .874.
On (A,B) the total is below
\(1.33+f(H-C)((C+H)/2-A)/4=719/400\) by integrating c-b in c.
On [B,C] the old bound is at most log(6.5)<1.88.

On (C,H) the decrement is exactly
\(f(B-A)(w-m)w(1-w)\) by integrating w-b in b. It is below
\(f(B-A)(H-A)/4=187/300\), so the density stays positive.
For C<w<Z the old increment is at most log(7.75),
hence below 2.05. The new total increment is at most
\[
 2.05-f(B-A)(C-m)C(1-C)=1.722937.
\]
For Z<=w<H it is at most
\[
 2.24-f(B-A)(Z-m)C(1-C)=1.875911.
\]
Thus the density is at most 2.88 everywhere up to null sets. The prime
is still absent. This proves an upper bound, with no optimality claim.

The replay checks the scalar prices and degree-ten lower bounds on
exponentials. Red f=240 misses the high-interval budget. The change of
variables and cancellation are on paper. No transfer to shifted primes.
