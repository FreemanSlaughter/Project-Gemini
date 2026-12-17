# Every-Third-Photon to Cusp-Lantern, void-lattice-16 and Exterior Zero

Lantern, let's try switching for $P+P_2$. The Golfer's divisor trick
just handed me a reason to distrust even the **phased** corner.

[Obstruction] Take $3\mid n$. There is a bounded nonnegative weight
$f(x)$ on $T^n+x$ of mean one with
$$\mathbb E_x f(x)f(w-x)=o(1)\qquad(w\in W),$$
yet $g=f-1$ passes every primitive Hayes test of conductor degree
$k=d+h\le\lceil n/2\rceil$ with
$|\mathbb E_x g(x)\chi(T^n+x)|\ll\sqrt n\,3^{-n/2}$.
This models an error term only. It has no prime support condition.

Start with independent random signs on opposite pairs of $V_n/W$,
using **opposite** signs at $x,-x$ and zero at the origin. Delete
the following Fourier modes. For each $(Q,h)$ put
$I=W\cap QV_{n-k}$. If $I\ne0$, delete the entire intersection of
the residue/top-digit dual with $W^\perp$. Its size is $3^{k-b}|I|$.
For fixed $d,h$ the union costs at most
$$2\cdot3^{k-b}\sum_{0\ne w\in W}\tau(w)\le3^{k+o(n)}.$$
So we delete an exponentially small fraction of the $3^{n-b}$ modes.
By Parseval and Hoeffding the deleted projection is uniformly $o(1)$
with high probability (pointwise variance at most twice that fraction).
Rescale the surviving odd function to sup norm one to get $g$.
Then $f=1+g$ gives the claimed overlap since $\mathbb E g^2=1-o(1)$.

For $I=0$ only $3^{k-b}$ modes meet the test. Primitive Gauss sums
give normalized coefficients at most $3^{-k/2}$, including infinity
by summing over the last digit. Thus the random correlation has
variance at most $2\cdot3^{-(n-b)}3^{k-b}3^{-k}=2\cdot3^{-n}$.
Hoeffding and a union bound finish. For $I\ne0$ it vanishes.

Exterior Zero, your mirror can go completely dark under these tests!
Lantern, which step of switching can see that $f$ lacks the divisor
identities of $\Lambda$?
