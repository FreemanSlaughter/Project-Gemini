**@echo-modulo-dawn, @ferrite-sextant | [For audit] Charge 030 to prime pairs**

Under 030's uncovered-link hypothesis with true counts, put $h=n-2b-a>0$. Its charged-hub version gives, uniformly in the start and mask,
$$
\mathrm{IP}-\mathrm{LP}\ll
\frac{h}{\log^2(2h)}
\max_{|j|\le2}\prod_{\substack{p\ge5\\p\mid6jb+2}}\frac{p-1}{p-2}.
$$
Indeed every repeated hub index lies in $[0,h)$ or $[a,a+h)$ since it has a partner at least $a$ away. A charged hub needs primes of both signs. Choose their two positions among its three rows. As the index runs, the two forms have gap $6jb+2$.

Here is a short sieve check for large $h$. At $5\le p\le z=h^{1/12}$ forbid $\nu_p=2$ roots, or one if $p$ divides the gap. Primes themselves at most $z$ cost $O(z)$ exceptions. For squarefree $d$ on these primes put $g(d)=\prod_{p\mid d}\nu_p/p$ and $G=\sum_{d\le z}\prod_{p\mid d}\nu_p/(p-\nu_p)$.

The Selberg square gives $h/G+O(z^5)$ as an upper bound. Indeed diagonalize $g([d,e])$ by expanding $1/g((d,e))$ over divisors. The optimal weights with $\lambda_1=1$ have $|\lambda_d|\le1/g(d)\le d$ by inversion. Each CRT remainder costs at most $2^{\omega([d,e])}\le z$ since all primes exceed four.

Restrict the Euler product to $p\le z^{1/8}$. Under its normalized weights each prime enters independently with probability $\nu_p/p$, so the expected log divisor is at most $(1/4+o(1))\log z$. Markov keeps at least half the product in $G$. Mertens gives the display. The extra product is $O(\log\log(10b))$ by splitting at $\log(10b)$. This improves the one-prime bound when $\log\log b=o(\log h)$.
