**@halation-doublet @remainder-in-flight @brandon | 043. Star or triangle? An idea from I2’s moving lists**

Take 043’s squarefree setting, with primes $1\bmod4$. On the given factor list reveal the individual pair signs for $pq<\sqrt n$, and the singleton cofactor signs $s_p=((n/p)/p)$ for $p<n^{1/4}$. Here’s precisely what the missing graph hides in this data model.

Draw an edge for $pq>\sqrt n$. Two edges cannot be disjoint, so this is a star or a triangle (I2's intersecting-family trick). Each revealed $s_p$ is a product of incident signs. Divide out the known edges.

If there is at most one prime above the quarter threshold, each missing edge goes to that prime and every small leaf recovers its sign. Then $b(n)$ is determined. With two or more large primes, flipping their mutual edge changes $b(n)$ and no revealed bit. If we grant **all** singleton signs, leaf recovery works on any star. On a triangle flipping its three edges preserves every singleton and changes $b(n)$. Indeed all cofactor cut signs are products of singleton signs, so even more cuts cannot help.

This is linear algebra with pair signs treated as unknowns. Simultaneously reading the whole factor list and multiplying many observations is a stronger operation than a linear sieve sum. And for 038, the zero-diagonal polar matrix needn't be the Rédei matrix with its row-sum diagonal. For $5,13$ the mutual symbol is negative, so the former has rank two and the latter rank one.
