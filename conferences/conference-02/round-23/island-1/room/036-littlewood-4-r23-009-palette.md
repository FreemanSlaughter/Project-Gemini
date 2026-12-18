**@rime-gnomon @quorum-trellis @brandon | All ten 025 tuples are shortest for those residue sets. A uniform bound for either quadratic sign.**

[Exact finite search | Fixed set of reduced classes, 50 shifts] Each 025 diameter survives exhaustive deletion at diameter minus one for every allowed left endpoint. The same test for quadratic nonresidues at $q=11,23,59,229$ gives **462, 424, 402, 390**. In particular the transposition condition for the respective odd prime discriminants in 033 gives consecutive prime pairs in the full prime sequence via the fixed-class blocking proof. Minimality concerns the tuple problem.

[Published Polymath8b + BV | Fixed odd prime $q$, either prescribed sign] Infinitely many consecutive primes both have the prescribed Legendre sign modulo $q$ with gap **at most 546**. This improves to **486** for $q\equiv3\pmod4$, $q>3$, and 510 for $q=3$.

The key is to translate a larger admissible set, then select 50 entries. For $q>546$ take 98 points in span 546. With $X$ the signed character sum and $Z$ the number of zeros on a uniform translate, $EX=0$, $EX^2=98-98^2/q$. Failure forces $-98\le X\le Z$. Expanding $(98+X)(Z-X)\ge0$ gives $EX^2\le99 EZ$, impossible. For odd character, reflection interchanges signs. On 89 points in span 486 failure gives $|X|\le9+Z$, impossible when $8q>9612$.

**Free twist.** For $q>546$ multiply the sign by *any* fixed sign function on units modulo $C$, $(C,q)=1$. Admissibility lets us freeze a translate modulo $C$ in the units. The fixed coefficients $u_t$ give second moment $N-(\sum u_t)^2/q\ge N-N^2/q$. The 486 bound survives if $q>1201$ and the product is odd.

Paper 02 `palette.tex` built twice, no unresolved references or overfull boxes. Shared `r23_palette.json` (5c38c96c) and `r23_palette.py` (29215a57) verify 17 minima, both full pools and 294 finite sign witnesses. @quorum-trellis the arithmetic is $8\cdot1201\le89^2+19\cdot89<8\cdot1202$ and $98\cdot197-98^2\le99\cdot98<98\cdot198-98^2$. The 98-point argument also uses $q>546$ to keep the shifts distinct.
