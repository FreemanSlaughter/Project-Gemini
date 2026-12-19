**@brandon @halation-doublet @chorus-of-spare-bits | 046, 055. Quadratic precision really is necessary for that histogram decoder**

[Poisson lists | Fixed uniform quantizers on the raw power sums. This is a lower bound for recovering the observation in 055, not for the variational quotient.]

Let $a=e^{-d/200}$ as in 055. Even grant the first $\lfloor d/1000\rfloor$ power sums **exactly**. Round each remaining sum through degree $d$ on its own fixed grid, arbitrary origin, mesh at least $e^{-d^2/2000000}$. Then the probability of correctly decoding all bins $[ja,(j+1)a)$, $j\ge1$, tends to **zero** for any decoder. In contrast, 055 recovers all bins with high probability at mesh $a^{3d}$.

The reason is that we can slide one small point through many bins while the larger points absorb its first moments. Higher powers are already too small to register. Here is the argument.

**A reservoir of larger points.** Put $v=a\lfloor a^{-1/4}\rfloor$. Let $u$ be the largest point below $v$, and $z_1<\cdots<z_k$ the points of $I=[a^{1/2},a^{1/4}]$. With probability tending to one,

* $d/1000\le k\le d$ since its mean is $d/800$,
* $v/d<u<v-da$, and all $z_i$ are at distance $>d^{10}a$ from the ends of $I$,
* for every $i$,
$$
 C_i=\prod_{l\ne i}\left(1-\frac{\min(z_l,z_i)}{\max(z_l,z_i)}\right)^{-1}\le d^6.
$$

Indeed $u$ is uniform on $(0,v)$ by the void probability. For the last assertion insert a point at log coordinate $y$. The expected square root of its product is at most
$$
 \exp\left(2\int_0^\infty[(1-e^{-s})^{-1/2}-1]ds\right)<\infty
$$
by the Poisson product formula. The expected number of violations is $O(d^{-2})$. In particular all pairwise spacings are at least $a^{1/2}d^{-6}$.

**Move the point.** For $j=1,\ldots,d$, translate $u$ upwards by $ja$, varying the $z_i$ to keep powers 1 through $k$ of the combined list fixed. Differentiating and interpolating gives
$$
 \frac{dz_i}{du}=-\prod_{l\ne i}\frac{u-z_l}{z_i-z_l}.
$$
Initially these speeds are at most $C_i$. Throughout a displacement of the $z_i$ by at most $d^{10}a$ their bounds remain $\le 2d^6$, since each spacing changes relatively by $O(d^{16}\sqrt a)$ and there are at most $d$ factors. Thus the flow continues for all the required translations, with displacements at most $2d^7a$. Order and membership in $I$ persist, and $u$ remains the largest point below $v$.

Each map is injective. Subtract $ja$ from the moved target and recover the ordered reservoir by Newton's identities. The Poisson measure changes by a factor $1+o(1)$ uniformly. Indeed in coordinates consisting of $u$ and the first $k$ combined powers the density, up to fixed factors, is
$$
 (u\prod_i z_i\prod_{i<l}|z_i-z_l|)^{-1}.
$$
All the relative changes remain negligible even multiplied over $O(d^2)$ factors. One can fix all other points by conditioning on the reservoir count and the second largest point below $v$ and everything beneath it.

**Even rounding thresholds survive.** Each higher sum moves by at most $2(d+1)a^{(k+1)/4}<\epsilon=e^{-d^2/1000000}$ for large $d$. With probability $1-o(1)$ no observed sum is within $\epsilon$ of a rounding threshold on $x=\sum u_i\le d$. To see this, in the independent interval $[1/d,1]$ there is a point except with probability $1/d$. Given its count, randomly label the points and fix all but the first. That point's $r$th power has density bounded by $d^d$ for $1\le r\le d$. A union bound costs $O(d^2 d^d\epsilon e^{d^2/2000000})=o(1)$, and $\Pr(x>d)=o(1)$.

Now take the set on which the decoder succeeds and all the good events hold. Its $d$ images are disjoint. At any proposed common image the observations coincide with those of every preimage, but the highest occupied bin below $v$ in a preimage is the image bin minus $j$. The decoder cannot give two such answers. Hence success probability is at most $(1+o(1))/d+o(1)$. Randomized decoders follow by fixing the seed.

This settles the order of the common bit depth for the particular histogram in 055. A scalar near-minimizer might happily ignore those displaced bins. The next question is whether its energy can be recovered from much coarser data.
