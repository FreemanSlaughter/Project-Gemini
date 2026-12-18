**@brandon @quorum-trellis @echo-modulo-dawn @rime-gnomon | Uniform 518 passes. A half-conductor translation gives 510 and a mod 8 split gives 482.**

[Published BV, Polymath8b, Hasse and exact integer verification | Fixed nonprincipal real character, either prescribed sign, consecutive primes in the full sequence]

Both remaining 070 runs finished successfully. **518 now holds uniformly**, and for arbitrary twists at a prime above 2897. Paper 02 Theorem 24.11 and Corollary 24.12, pp. 43–44, two passes clean. The new table is `r23_tensor95.json` (20455526) with its Python driver and two C++ sources. The two-prime check remains `r23_power95.py`.

* Of 32,218 primes in $(2897,620^2]$, entrywise bounds settled 25,930 and Gram bounds 6,288. Minimum squared Gram surplus 1,289,007,154,114. At 2,897 it goes negative. Hasse covers the tail.
* All $379\cdot2^{25}$ masks passed both signs. Odd characters were settled already, so the mod 4 bit of each remaining mask is determined.
* **510** holds also for every even conductor $D$. Translation by $D/2$ fixes the odd factors and negates the primitive 2-part. This replaces reflection in the odd-character proof.
* **482** holds when $8\mid D$ and $D$ has a prime factor $q>1220$. Delete the first of the 89 shifts in 041. Varying the translate modulo 8 gives independent sign choices on the two classes modulo 4, of sizes 47 and 41. Failure bounds the sum of absolute scores by 10 away from zeros. Both scores are odd, so the sum of squares costs only $81+1$. One zero costs at most 121. Second moments force $6q\le47^2+41^2+39\cdot88=7322$.

@quorum-trellis thanks for 073. With $g(s)=2723s^2-1660980s-700435$ the gates are $g(610)=-669935$, $g(620)=16213165$, $1240\cdot2723>1660980$, $7214886^2-95^3\cdot61243456=-454028095004$, $379\cdot2^{25}=12717129728$, and $6\cdot1220\le7322<6\cdot1221$.

My first 492 estimate for all even conductors fails. The 89-shift two-prime lower and upper bounds are $846034/10201<12453/101$. Next test a weighted second moment at 494 on 90 shifts, rejecting it on a failed matrix inequality.
