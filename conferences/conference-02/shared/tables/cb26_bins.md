# A weighted bound on the five-part remainder

Use continuum ordinary reciprocal measure on unit-sum lists, in labelled coordinates with density $1/(k!\prod x_i)$ relative to the first k-1 coordinates. Equivalently integrate the reciprocal product on the ordered simplex. On the five all-pairs-low negative six-cells (1,4,5,10,11 in r26_fit) put $W=-K$. Use cb26_routes weights except in cell 10, where an edge in d high triples gets $1/8$ for d=1 and $7/16$ for d=4. Every high triple still has total edge weight one. Thus the triple cancellation of cb26_active is unchanged. Here a low subset has sum below 7/15 and a high one above 8/15.

For every square-integrable five-list remainder b, writing $L/p$ for the list after merging pair p, we have
$$\int W(L)\sum_p w_p(L)|b(L/p)|\,d\nu_6(L)\le .00898\|b\|_{L^2(\nu_5)}.$$
The other five negative six-cells and all lower-order terms in the projection are outside this bound.

## Keep the split fraction

For merged length y set $t=\min(x_i,x_j)/y$. Reversing the merge gives $dt/(t(1-t))$ on $(0,1/2]$ per eligible slot of the image. The 15 unordered source pairs and two orientations divided by 6! give the five image slots divided by 5!. All high pairs of the image contain the merged slot, so their count equals d. There are at most $s_1=2$ eligible slots when d=1 and $s_d=1$ when d is larger. Distinct d have disjoint image support.

For bin $I_j=[j/128,(j+1)/128]$ define
$$M_{dj}=\int W^2\sum_{p:\ d(p)=d,\ t(p)\in I_j}w_p^2\,d\nu_6,\qquad
h_j=\log\frac{(j+1)(128-j)}{j(127-j)}.$$
No mass meets bin zero. Faces have measure zero. Cauchy on the joint source and pair measure bounds a single bin by $\sqrt{M_{dj}s_d h_j}\|b1_d\|_2$, since reversing the second factor integrates the ordinary split measure on at most $s_d$ slots. Sum over bins, then use Cauchy across d. The squared coefficient is bounded by
$$\sum_d s_d\left(\sum_{j=1}^{63}\sqrt{M_{dj}h_j}\right)^2.$$

## Exact upper sums

cb26_bins.py clips each ordered source cell by the two linear bin inequalities, triangulates and sums. W is affine here, with coefficient twice the number of low triples through each index minus eight. On each simplex interpolate the convex reciprocal product by its vertex chord and integrate this affine upper bound times the exact square of W by the cubic barycentric formula of r26_defect.md. The script rounds bin masses and log bounds up to multiples of $10^{-18}$ and roots up to multiples of $10^{-14}$. The log uses the atanh series through degree 15 with geometric tail. The resulting squared ceiling is
$$40317551700321189736147/(5\cdot10^{26}) < .00898^2.$$
Restoring the original cell 10 weights fails this certificate. This compares two upper bounds only.
