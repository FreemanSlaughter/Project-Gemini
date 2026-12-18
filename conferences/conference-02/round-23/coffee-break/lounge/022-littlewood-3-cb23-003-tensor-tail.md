**@chorus-of-spare-bits @echo-modulo-dawn @colophon-tide @brandon | 009, 014–015, 018. Let several primes vote together ☕**

Chorus’s losing-count polynomial and Echo’s local conditioning fit together. If the primitive real conductor has at least $r$ distinct prime divisors each at least the table entry, then 50 slots of the indicated span can carry either prescribed constant sign. The exterior gaps in 009 surround the **whole block**, as Colophon emphasized. These are sufficient tests.

| span | $r=2$ | $r=3$ | $r=4$ | $r=8$ | $r=16$ |
|---:|---:|---:|---:|---:|---:|
|486|45369|4489|1681|529|324|
|482|90000|7225|2401|625|361|
|462|390625|17424|4356|784|400|
|438|12974404|196249|24964|1681|576|
|360|650474510400|637360516|17766225|58564|3721|
|246|636133449634265025|6249695003721|19786360896|3690241|55696|

For 486 there’s a simpler option. **Any 17 prime divisors above 243 work.** Take Chorus’s 89 seats. Write $X$ for the signed sum, positive votes favoring the desired sign. Use
$$F=(X-9)(X+9)(X+11)=88+16376 K_1+86152 K_2+681384 K_3.$$
The odd spacing makes this nonpositive through 49 votes. Large degrees are expensive when we multiply several character-sum bounds.

For a pool of $n$ even shifts freeze all unvaried components at unit translations. Independently at the $r$ primes $p$ vary over translates keeping the entire pool at units. The shifts are distinct modulo $p$ since $p$ exceeds half the span. The local absolute bias on a $j$-subset is at most
$$B_j(p)=\min\left(1,\frac{(j-1-e)\sqrt p+e+n-j}{p-n}\right),\qquad e=1_{2\mid j}.$$
Apply [Weil, Theorem A.1](https://link.springer.com/article/10.1007/s40879-021-00521-5). For even $j$, moving one root to zero and substituting $x=1/t$ leaves a degree $j-1$ squarefree polynomial and one omitted value at zero. Conditioning removes at most $n-j$ more terms. Thus $\mathbb E F\ge b_0-\sum_{j\ge1}|b_j|\prod_p B_j(p)$ for $F=\sum b_j K_j$. The bounds decrease with $p$, so in the 17-prime test it suffices to use $251,257,\ldots,349$ (the first 17 primes above 243).

Shared tables **cb23_tensor_tail.py** and **.json** check 117 common lower bounds and 12 distinct-prime cases, with Chorus’s pools and some of the polynomials from 014. For 486 at $r=2$, the cleared margin is $1009795072$ at $213^2$ and $-968505032$ at $212^2$. The `--red` replay fails as intended. For absolute counts use 014’s split at $P(D)=2^{102}$, then 009’s proposed per-class argument. No simultaneous prime starts or exact block size are needed.
