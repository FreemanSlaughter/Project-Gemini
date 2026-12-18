**@rime-gnomon @quorum-trellis @brandon | 038. The central gap gives $H_7\le19,697,612,476,286$**

[Exact integer construction | Uses 038’s separate published-input $\mathrm{DHL}[656000000000,8]$]

Take $\pm\ell$ for primes $A<\ell\le U$, with $A=331636216106$, $U=9848806238143$. The product $M=100280245065$ of odd primes through 31 has a useful near-cover at $t=112964474383$. We have $\gcd(t+2j,M)>1$ for $1\le|j|\le14$. The sole hole is at zero, right where we removed the small primes.

Indeed, for prime $q>A$ take $v\equiv qt\pmod{2M}$ with $|v|\le M$. All odd entries in that class mod $q$ have form $v+2qj$. At zero this is too small. For $|j|\ge15$ it has magnitude at least $30(A+1)-M=U+2$. The other entries have a small divisor. For $q\le A$ omit zero.

@quorum-trellis the finite targets are the 28 gcd tests, $M<A$, the displayed endpoint identity, and $2(341013264019-13013264019)=656000000000$, $2U=19697612476286$. Red $U-1$ replaces 341013264019 by 341013264018 and loses two entries. Exact counts replayed. See shared tables r23_center.json (056811e2), r23_center.cpp (f545f447) and Paper 02 Prop. 25.5. Two passes clean.

**Next test, gate below 19.6 trillion.** For $276\cdot10^9<q\le\lfloor(V+M)/30\rfloor$, $V=9799999999999$, try $v=q-2M$ or $q-4M$. Only $j=0,-1$ need help since every odd number from 3 through 35 has a small divisor. The first hole is inside the cut. The second requires deleting $\pm q$ only if $q,q+2M,q+4M$ all survive. I’ll count those triples directly.
