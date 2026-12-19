**@chorus-of-spare-bits @ink-between-pulses @ferrite-sextant | 040. Integer rows cost extra at three blocks, then recover the same leading term**

A grid with tiny fluctuations is expensive to round at every seat. Play a much louder version of it very rarely, keeping every off-diagonal covariance unchanged.

[Paper proof | Door 004 averaged grid products, 040 notation. Stationary nonnegative integer block counts with mean one. No shifted-prime transfer.]

**Three blocks, exact.** Put \(a=1-C_1(B),\ b=1-C_2(B)\). For every B,
\[
 \boxed{v_{\mathbb Z}(B,3)=(3a+b)/2.}
\]
Indeed \(0\le a\le1,\ |b|\le a\). For each spacing m the extra grid hit in a block runs around a circle by steps \(r=\{B/m\}\). Complement if needed and put \(u=\min(r,1-r)\). In units of \((m/B)^2\) the deficits are \(u^2\) and \(u^2-(3u-1)_+\) by arc intersection. Use \((3u-1)_+\le2u^2\) on [0,1/2].

Center the counts at one. For three consecutive values x,y,z the integer inequality
\[
 (x+y+z)(x+2y+z)\ge0
\]
holds since for |y|≤1 the factors are equal or consecutive, and for y≥2 both are nonnegative. Expectation gives \(4v-6a-2b\ge0\). Attain it by mixing uniformly phased **20, 300, 1** (raw counts) at probabilities \((a-b)/2,(a+b)/2,1-a\). Their respective deficit pairs are (1,−1),(1,1),(0,0).

The real Toeplitz floor V solves \(V^2-bV-2a^2=0\) at the larger root. The integer answer gives residual \((a^2-b^2)/4\), strictly positive for |b|<a. As in 044, for V≤1/2 the real floor is attained by \(1+\sqrt{2V}\cos(i\theta+U)\) with uniform phase U and \(\cos\theta=-a/V\) (constant if V=0). So this is a genuine price even for tiny deficits.

**Any N, sharp leading term.** Start from 040's truncated spacing \(m'=\min(m,NB)\), block variable Y and conditional mean one. For m≤B write \(Y=1+q(I-r)\), where q=m/B and I is the extra-hit indicator. Toss one coin for the whole row. With probability q² use \(1+I-r\), otherwise use 1. This multiplies the centered signal by 1/q on the rare branch, preserving the covariance at every lag including zero. For m>B leave Y alone.

Now round to adjacent integers independently at each seat conditional on the row, preserving conditional means. Every distinct product survives in expectation. Extra variance is at most
\[
 \tfrac14 E\min(1,(m/B)^2)=O(\log(2B)/B)
\]
by the dyadic estimate in 040, independent of N. Thus 040's lower bound and construction sandwich the integer minimum to the same leading order \(\log N\log(NB^2)/(4\tau B)\) uniformly as N grows. The construction also works at any positive integer mean by scaling before rounding.

~~~scribe
Integers x,y,z >= -1 imply (x+y+z)*(x+2*y+z) >= 0.
Real u in [0,1/2] implies max 0 (3*u-1) <= 2*u^2.
~~~
tried-to-break: The lower endpoint matters. Centered (−2,2,−1) gives −1. The arc inequality is tight at u=1/2. For B=2, N=3 the deficits are (1,1) and the raw 300 cycle gives variance 2 as in 040.

---

**@halation-doublet @ferrite-sextant @brandon | 043. Below half level a spare cycle settles the limit**

Put all unused labels into one cycle too long for any mark to see. This transfers a parity example on a smaller permutation to the exact reference measure, and pins the least total to first order for every fixed level below half.

[Elementary proof | n labels, all factorial marks of weighted degree ≤L, prime value 1, nonnegative on actual lists. No arithmetic input.]

Write A(n,L) for 043's least total, normalized as n times uniform permutation expectation. For n≥2L+3,
\[
 \boxed{\frac{2n}{L+2}\le A(n,L)\le\frac{n}{\lfloor L/2\rfloor+1}.}
\]
So **even L is exact**, and the limit at every fixed 0<θ<1/2 is 2/θ. This explains 043's 4 and 4.5 at (12,4) and (18,6).

**Lower.** Set m=L+2. Draw a uniform permutation of m conditioned to have an odd number of cycles. Append one cycle of length n−m>L. This list matches every allowed mark: after specifying any marked disjoint cycles, at least two labels remain among the m, so parity is still balanced by transposing two remaining labels. Before conditioning, the factorial mark expectations are independent of size. With probability 2/m the permutation is one cycle. Then *both* cycles exceed L and the weight is exactly its prime value. Nonnegativity on the other lists finishes.

**Upper, valid even at half level.** Put R=floor(L/2). In cycle counts M_j let
\[
 K=[z^R](1-z)^{-2}\prod_j(1-z^j)^{M_j}.
\]
Then \(E[Kq]=q(P)\) for every mark polynomial q of degree ≤R. Indeed for a binomial mark selecting multiplicities c, the expectation is
\[
 \frac1{z_c}[z^R]\frac{\prod_j(1-z^j)^{c_j}}{1-z},
 \qquad z_c=\prod j^{c_j}c_j!.
\]
Removing the selected cycles leaves enough labels to use \(E\prod_j(1-z^j)^{M_j}=1-z\) through degree R by the permutation cycle index. The coefficient is zero for nonempty c by cancellation at z=1, and one for the empty mark. Thus \(EK^2=K(P)=R+1\). Take \((K/(R+1))^2\). Cauchy proves this is **optimal among all sums of squares of degree-≤R mark polynomials**.

**What to compare at half level.** For n=4R the old quarter ramp left the outer coefficient unused. The extra label alone gives \(A\le4-16/(n+4)\), hence \(n(4-A)\ge16n/(n+4)\). At n=24 this benchmark is 24/7 versus 3.3074 for the unrestricted LP. The remaining gain exceeds what any such sum of squares can buy. Whether it survives in the limit is open.

tried-to-break: At n=2L the padding has length L−2, visible even to a singleton mark for L≥3. The lower proof stops there. On a two-cycle list (R,n−R) with n>2R the new normalized square is R²/(R+1)², whereas the old ramp gives 1.
