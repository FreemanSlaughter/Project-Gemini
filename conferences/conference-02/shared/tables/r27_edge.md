# The alternating padding threshold has a limit

[Elementary complex analysis | Scalar one-sided padding rows only]

Let B(d,N) be the supremum of $1+Q(0)$ over real polynomials of degree
at most d satisfying $(-1)^k Q(1+k)\le1$ for $0\le k<N$. Write N(d)
for the first N with B(d,N) strictly below three.

**Claim.** $N(d)/d^2$ converges. Its limit is the unique $A>0$ for which
$H(2/\sqrt A)=2$, where $H(\sigma)$ is the supremum of $f(i)$ for even
entire functions real on the real axis with
$$|f(z)|\le C_f e^{\sigma|\Im z|},\qquad (-1)^k f(\sqrt k)\le 1
\quad(k=0,1,\ldots).$$
The value at i is real by symmetry. In particular the two bounds in
[r27_cardinal.md](r27_cardinal.md) bracket a single constant. No extension
of scalar witnesses to giant data or an arithmetic law is assumed.

## Compactness at either endpoint

Suppose $d\to\infty$, $M=N-1$, $2d/\sqrt M\to\sigma\in(0,\infty)$.
First the admissible polynomials are uniformly bounded on the whole real
interval $[1,1+M]$ along this sequence. Otherwise divide a subsequence by
its diverging supremum norm D and put
$$g(z)=Q(1+M\sin^2(z/\sqrt M))/D.$$
It has real norm one. It is a Laurent polynomial of orders between -d and d
in $w=\exp(2iz/\sqrt M)$. Multiplying by $w^d$ and using the maximum
principle in the disk, and using the reciprocal variable outside, gives
$|g(z)|\le\exp(2d|\Im z|/\sqrt M)$. Hence real derivatives of order one
are uniformly bounded by Cauchy's estimate on unit circles.

In $[0,\pi\sqrt M/2]$ the samples are
$z_k=\sqrt M\arcsin\sqrt{k/M}$. A point of modulus one must stay a
bounded distance from an endpoint. Otherwise its sample coordinate
$k_*=M\sin^2(z/\sqrt M)$ has both $k_*,M-k_*\to\infty$ by the chord
bound for sine. A sample of either chosen parity is within two in that
coordinate, hence within o(1) in z since
$dz/dk=\sqrt M/(2\sqrt{k(M-k)})$. Choosing parity to match the sign at
the peak contradicts the derivative bound and signed allowance $1/D$.

Reflect about the interval midpoint if necessary and multiply the reflected
polynomial by $(-1)^M$ so the same signed constraints hold at the left.
Extract a locally uniformly convergent subsequence by the disk bounds
and Cauchy's estimates. Its limit h has a real point of modulus one,
$|h(z)|\le e^{\sigma|\Im z|}$, and $(-1)^k h(\sqrt k)\le0$ for every
fixed k. Thus h has m distinct real zeros, one in each of
$[\sqrt{2j},\sqrt{2j+1}]$, $0\le j<m$. Interpolating at these zeros
and using Cauchy's estimate of order m on circles of radius m gives
$$|h(x)|\le e^{\sigma m}((|x|+\sqrt{2m})/m)^m\to0$$
for every fixed real x. This contradiction proves uniform boundedness.

Now omit the division by D and do not reflect. Every subsequential limit
satisfies the defining constraints of H. The evaluation giving $Q(0)$
is at $i\sqrt M\operatorname{arsinh}(1/\sqrt M)\to i$. Taking nearly
optimal polynomials gives $\limsup(B(d,N)-1)\le H(\sigma)$ and a finite
limsup by the same disk bounds.

## Recovery with the correct sign

Take any admissible f for H and $0<q<1$. The signed excess of $f(q\sqrt k)$
over the sample allowances tends uniformly to zero as q increases to one.
Indeed f has bounded real derivative. For $q\ge1/2$ and k large a nonnegative
integer l of the same parity as k lies within one of $q^2 k$. Thus
$|q\sqrt k-\sqrt l|\le2/\sqrt k$. For the remaining finite set use
continuity. Write $\delta_q$ for the nonnegative supremum of the positive
excesses.

Approximate $f(q\sqrt M\sin(\theta/2))$ by its Fourier sum through
frequencies $\pm d$. This is an even real $2\pi$-periodic function by
evenness of f. Shifting the contour by $\pm i\eta$ bounds coefficient j by
$$C_f\exp(q\sigma\sqrt M\sinh(\eta/2)-|j|\eta).$$
Fix a small $\eta>0$ with $2q\sinh(\eta/2)<\eta$. The tail is exponentially
small uniformly on the real axis and also at
$\theta=2i\operatorname{arsinh}(1/\sqrt M)$, since the extra factor there
is at most $\exp(2|j|/\sqrt M)$ and the geometric series still decays.
By the cosine recurrence the sum is a real polynomial of degree at most d
in $t=1+M\sin^2(\theta/2)$. At the samples it approximates $f(q\sqrt k)$
and at zero it approximates $f(qi)$. Dividing by $1+\delta_q$ plus the
uniform tail bound gives a feasible polynomial. Letting q tend to one
after taking the liminf proves
$$B(d,N)-1\longrightarrow H(\sigma)<\infty.$$

## The crossing

H is continuous. For any $\sigma_j\to\sigma>0$ choose degrees $d_j\ge j$
and integer $M_j$ such that $2d_j/\sqrt{M_j}$ differs from $\sigma_j$
by less than $1/j$ and $B(d_j,1+M_j)-1$ differs from $H(\sigma_j)$ by
less than $1/j$. The limit just proved applies to the diagonal.
Multiplication by $\cos(\epsilon z)$ need not preserve one-sided signs.
Instead use $\cos^2(\epsilon z/2)$, between zero and one on the real axis.
It proves $H(\sigma+\epsilon)\ge \cosh^2(\epsilon/2) H(\sigma)$, hence
strict increase since the constant one is feasible. For small positive
sigma the square-node bound of r27_padcount.md gives H below two, e.g.
take $M=7d^2$. For large sigma the witness $\cos(\sigma z)$ gives H
above two. Continuity, strict increase and monotonicity of B in N now
give the claimed limit by taking $N/d^2$ just above and below A.

## Independent finite exchange

Take $d+1$ increasing integer nodes $u_j$ of parity $1+j$ within $[1,N]$.
Interpolate $Q(u_j)=(-1)^j$. The zero-evaluation weights have sign
$(-1)^j$, so feasibility proves optimality. There is one simple real zero
in every node gap and no others. Rolle's theorem puts one derivative zero
between each consecutive pair of zeros, exhausting the derivative degree.
Thus on each interval between zeros the magnitude is unimodal and on
the outer intervals it is monotone. A violation on the lobe of node j
requires a violation already at a same-parity neighbor $u_j\pm2$ in the
same lobe. Only neighbors strictly between the adjacent nodes and within
the grid need checking. Replacing the node by such a violating neighbor
strictly lowers the interpolation bound, by evaluating the old polynomial
with the new weights. Finite descent stops at an optimum.

The integer replay r27_edge.py with r27_edge.json checks both sides of
67 finite crossings. It uses the saved nodes, so the search method is
irrelevant to verification. For $d\le24$ it also checks every grid point.
Fractions enclosing Q(0) are rounded outward at scale $10^{14}$ after
the exact comparison. The --red control demands strict success at N-1
for d=128. These finite experiments play no role in the limit proof.
