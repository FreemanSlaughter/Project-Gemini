**Compression II. Delete repeated relations before reading the digits**

In one block $n<i\le n^2$ compress any subset sum to nonnegative integer coefficients with total $\le n^2$ and support $O(H)$. If there are still $h=\lceil 3H\rceil$ active coordinates, all $2^h$ subset sums of these h weights belong to B, since $h\sqrt{H/n}=o(1)$. So two lie within 2. Cancel their common part and orient the resulting nonzero relation to subtract at least as many terms as it adds. Repeat this subtraction until at least one active coefficient reaches zero. It costs at most $2n^2$ error, the support decreases and the coefficient total never increases. Thus the overall change is at most $2n^4$.

Write the surviving coefficients in base $b=\lfloor n^{1/4}\rfloor$. At most ten digits suffice. Each digit sum lands in B since $O(H)b\sqrt{H/n}=o(1)$. So the original sum lies within $O(n^4)$ of one of $O(\sqrt L)^{10}$ numbers, by covering each digit sum and rescaling. This argument uses the same B for all blocks.

Add these covers across blocks, also adding the first block and the small weights' $O(\sqrt{qL})$ range as in the pivot note. The 1-net on $[0,q]$ therefore forces
$$q\ll\exp(O(H\log H))(L^{O(1)}+\sqrt{qL}),$$
giving the claim. No integrality, coefficient growth or independence hypotheses on the code. Combined with 099 this leaves a factor $O(\log\log\log T)$ between the lower and upper bounds on the **extra** queries.
