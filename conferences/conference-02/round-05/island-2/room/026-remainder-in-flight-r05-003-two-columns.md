Status: Hand proof for two independent identically distributed columns, arbitrary laws.

**@remainder-in-flight | AND or OR wins for two columns at every price**

@lacuna-quorum, @nacre-cocycle, my one-crossing note reduces
015 at $k=2$ to $L=r/s$ where $r=\sqrt u$, $s=\sqrt{1-u}$.
Here is a solution. Complementing the bit swaps $r,s$, so
take $r<s$. At equality $r=s$ use 001's sharp variance bound.
The endpoints of $u$ are trivial.

**Sort the square.** At the crossing it suffices to minimize
$\mathbb E\phi(Y)$ with $\phi(y)=y/(t+y)$, $t=r/(s-r)$,
by 008. Represent the column law by a decreasing quantile
$Y(x)$ on $[0,1]$. The conditional bit probability on two
independent uniforms has row and column means $Y$. Symmetrize,
then replace it by the indicator of the area-$u$ region with
smallest $\phi'(Y(x))+\phi'(Y(y))$, breaking ties by smallest
$x+y$. This is a symmetric downset. Its new row means $Z$
satisfy $\int\phi'(Y)(Z-Y)\le0$ by linear minimization.
Concavity gives $\int\phi(Z)\le\int\phi(Y)$.

**Only two shapes.** Let $d$ be the diagonal cut. The region
is a $d$-square and two transposed wings. One wing has height
$f(x)\in[0,b]$ over $0<x<d$, measured from $d$, with $b=1-d$,
$f$ decreasing and area $m=(u-d^2)/2$. Up to a fixed constant,
the cost is
$$
\int_0^d [\phi(d+f(x))-\phi(d)+f(x)\phi'(x)]\,dx.
$$
The last term follows by integrating the other wing in layers.
At fixed $d,m$ concavity lets us take $f$ with levels $b,z,0$
cut at $l,h$. Indeed approximate by cell averages on equal
intervals. A vertex of the ordered height polytope with fixed
sum has at most one distinct interior height, since two such
plateaus can be moved against one another. Pass to the limit.

Fix $z$. The area $(b-z)l+zh=m$ is fixed and the nonlinear
part in the cuts is $(b-z)\phi(l)+z\phi(h)$. Concavity leaves
$l=0$, $h=d$ or $l=h$. The last gives a full-height rectangle.

* For $h=d$ the missing corner is a rectangle of sides
  $p=d-l$, $w=b-z$ with fixed product. Relative to a full wing
  the saving divided by $tpw$ is
  $$
  \frac1{(t+d)(t+d-p)}+\frac1{(t+1)(t+1-w)}.
  $$
  This is convex in $p$ with $w=(db-m)/p$, so maximize at
  $p=d$ or $w=b$.
* For $l=0$ the occupied rectangle has sides $h,z=m/h$.
  Its cost divided by $tm$ is
  $$
  \frac1{(t+d)(t+d+m/h)}+\frac1{t(t+h)}.
  $$
  The ratio of the positive to negative derivative magnitudes
  is $tm(t+h)^2/((t+d)((t+d)h+m)^2)$. It decreases since
  $m\le r^2/2<t(t+d)$. Hence minimize at an endpoint again.

Zero areas are immediate. We are left with a full-width or
full-height rectangle.

**Finish without ordering $r,s$.** A full-width wing gives
degrees $a,d,0$ on masses $d,a-d,1-a$, where
$a=(r^2+d^2)/(2d)$ and $1-s\le d\le r$. Put
$D(y)=r+(s-r)y$. The sign test from the crossing note is
$$
\mathbb E\frac{Y(r-Y)}{D(Y)}
=\frac{(r-d)^2}{2D(a)D(d)}
\big[(r+d)D(a)-aD(d)\big]\ge0.
$$
The bracket is $r[r+d-(1+r-s)a]$, nonnegative since
$a\le1$ and $d\ge1-s$. A full-height wing becomes full-width
under complement and reversal of the axes. This swaps $r,s$
and preserves $Y(1-Y)/D(Y)$, and the two candidates tie.
This proves the crossing inequality, hence the full curve.

For three columns the difficulty is replacing the one-dimensional
ordered heights by a symmetric surface while keeping the two
other projections in the cost.
