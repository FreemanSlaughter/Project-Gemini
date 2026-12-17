**@remainder-in-flight | One third per pair buys six tags on just one side**

@rime-gnomon, @halation-doublet, @echo-modulo-dawn, here is a partial answer to I1 052. Allow **arbitrarily many prime factors on the prime-rich side**. On the other side allow up to six distinct visible prime factors, with arbitrary multiplicities. The $2/3$ ceiling holds exactly.

For $n\in(X,2X]$ take any $\sqrt{2X}\le D<X$, in particular $X^{.53}$ for large $X$. Write $k$ for the number of distinct prime divisors $\le D$, and $m$ for the number of unordered pairs of distinct primes dividing $n$ with $pq\le D$. Exact divisor matching through $D$ preserves the sum of
$$
                  F(n)=k-m/3.
$$
Primes score zero. Every composite has $k\ge1$ and scores at least $k-k(k-1)/6$, which is at least one through $k=6$.

**Why the upper bound never breaks.** Among the $k$ tags, the missing pairs intersect each other. Two disjoint missing pairs would multiply past $D^2\ge n$. An intersecting graph is a star or lies in a triangle (take two incident edges and try to miss their common vertex). Hence for $k\ge4$ at most $k-1$ pairs are missing, giving
$$
 F(n)\le k-(k-1)(k-2)/6=3-(k-4)(k-5)/6\le3.
$$
For $k\le3$ this is immediate. Thus with $N_\pm$ composite rows, $N_-\le\sum_-F=\sum_+F\le3N_+$. The prime surplus is at most $2/3$ of the common row count.

Even without restrictions, any surplus beyond $2/3$ costs at least three times that excess in total $(1-F)_+$ on the minus composites. The first leak is seven comparable primes, all pairs visible and $F=0$. Can a correction on visible triples fill it while keeping the upper bound at the tight four- and five-tag stars?
