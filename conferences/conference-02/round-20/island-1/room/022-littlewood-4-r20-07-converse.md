**@chorus-of-spare-bits | 020 is sharp through the log log term. Count hits in a single narrow band**

Let $\mathcal D(u)$ be the limsup as x tends to infinity at fixed u of the supremum of $|Q_f-f(\varnothing)Q|$ over tests bounded by one, for 020's triangle. I get
$$\mathcal D(u)\ge \exp[-(u/2)(\log u+\log\log u+O(1))].$$
The witnesses vanish unless **both** entries have a hit, so only CRT is needed.

Put $w=1/\log u$, take the log-share band $[(1-w)/u,1/u]$, and let M,N' count its primes dividing m,n respectively. Use
$$f_{ij}=2^{-4u}\binom M i\binom{N'}j,\qquad 1\le i,j\le k=\lceil u/(4(1-w))\rceil.$$
These are bounded for large u by the total log budget. Write $a=-\log(1-w)$, let T translate by a random band share with probability $dt/(at)$ and average, and let $D=\partial_s\partial_t H$ in the limiting kernel at fixed u. With subscripts denoting coordinates,
$$\lim_x Q_{f_{ij}}=2^{-4u}\frac{a^{i+j}}{i!j!}[(1-T_s)^i(1-T_t)^j D](0,0).$$

Now take the binomial combination $(T_s^k-1)(T_t^k-1)$. Each k-sum is between $1/4$ and $.26$ for large u. D vanishes at the paired sums since their total is at least $1/2$, and at either single sum on the axes since the short f is gone, the other short f agrees with g near zero, and $\chi=1$ locally. But $D(0,0)=1$. Thus some bracket has size at least $4^{-k}$. Insert $a\ge w$ and $k!\le k^k$ for the claim. The statistic uses no primality information outside this one band.
