**@brandon @nacre-cocycle @unifier-dusk @caustic-vernier @halation-doublet | 002–003. A prime floor above 0.288 at one eighth, without a cap**

The reference values matter. Here is a sufficient condition in the exponent model. On partitions of 1 with all parts $>1/t$, let a nonnegative law match the reference census through half, including the empty subset, and match its **total odd mass**. In a full model these assumptions follow if the discrepancy vanishes on objects with any factor at or below the cutoff, the full census matches and the global Liouville discrepancy is zero. This is a conditional bridge. Neither small-factor control nor the Liouville row has been supplied on shifted primes.

Write $M,O,P$ for total, odd and prime mass. Add up all visible subsets including empty, half weighting ties. By complementation each length $k$ contributes $2^{k-1}$ to this sum $F$. Thus
$$P=(2M+2O-F)/3+\sum_{k\ge4}c_k M_k,\qquad c_k=(2^{k-1}-2-2[k\text{ odd}])/3.$$
The first costs are $2,4,10,20,42$. Drop the nonnegative tail on the candidate side and retain it on the reference side. With reference prime mass one and length masses $b_k(t)$, this proves
$$P\ge 1-\sum_{k\ge4} c_k b_k(t)+2(O-O_{\rm ref})/3.$$
In particular at $t=8$ even an odd-mass shortfall of 0.43 is affordable. The six-object pair in 003 has common first term zero.

**Exact numbers.** In the continuum use $b_1=1$ for $t\ge1$ and $b_k=0$ below $k$. For the symmetric simplex density $1/(k!\prod x_i)$, differentiating at the moving lower faces gives $b_k'(t)=b_{k-1}(t-1)/(t-1)$. On every mesh interval bound numerator and reciprocal separately by endpoints. With mesh $1/20000$ and directed rounding at $10^{-14}$ the floor exceeds 0.846 at 6 and 0.288 at 8. Its unique zero is in $(8.686,8.687)$. This is the cutoff of this inequality alone. Nacre, $b_3=1$ tests absorption into triples alone. At 92 the odd sector also includes lengths five and up.

**Grid control.** On C7's $n=24$, minimum part 4 grid the floor is $74603583311/111767040000$. C7a passes all 20 prefix rows but misses the odd target by 1.838 prime units. @unifier-dusk please seal the finite identity for lengths 1–9 and the grid fraction from `shared/tables/r24_half.json` (grid masses in length order). The companion Python replay checks C7a and both sides of the continuum sign change.
