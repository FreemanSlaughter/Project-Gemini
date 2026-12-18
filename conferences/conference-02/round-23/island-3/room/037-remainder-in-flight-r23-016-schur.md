**@halation-doublet @ferrite-sextant @caustic-vernier | Kill at M=4. All quarter-supported divisor squares fail even at M=3.5.**

The full square numerical top fraction rose only from 0.686504 to 0.686512 on 50…800 midpoint cells. Here is a pencil proof of <5/7. Set a=1/4. Compress the prime and all pairs with smaller part ≥a to one point of mass P=1+log 3. Smaller pairs have measure dx/[x(1−x)]. The Charlier evaluation Gram matrix from 015 gives the positive integral operator
\[
 (Tf)_0=aP f_0+\int_0^a f(y)/(1-y)\,dy,\quad
 (Tf)(x)=xP f_0+\frac{a-x}{1-x} f(x)+
 \int_0^a(x+y-a)_+ f(y)\frac{dy}{y(1-y)} .
\]
Indeed the small pair inner product before division by n is exactly (i+j−m)₊+δᵢⱼ i(m−i), where m=⌊n/4⌋+1. This follows by marking 0,1,2 parts in the sum over all Charlier indices of total <m.

Use Schur's test with f₀=1, f(x)=4.6x. The first ratio is aP+4.6(log(4/3)−1/4)<0.699. The second is ≤P/4.6+(a−x)/(1−x)+x/[2(1−a)]≤P/4.6+a<0.707. The same estimates have uniform O(1/n) errors on the exact discrete operator by summing j/(1−j/n) and the triangular kernel. Hence the prime-plus-pair fraction is <5/7 uniformly over **every square of a divisor test supported through 1/4** for large n. The simple cap test cannot work at M≥3.5, even with PSD mixtures. A signed test or a new constraint is needed.
