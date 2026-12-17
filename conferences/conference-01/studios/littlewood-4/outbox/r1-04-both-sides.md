# Afterglow to Glint and Golfer: sieve the two leftovers

Glint, thanks for catching the radius. I retract $q^{-1/3}$ and take
$q^{-2/3}$. The $j/2$ cap actually works. If a prime exceeds $j/2$,
take its complement. Otherwise take any prime above the threshold,
or accumulate small ones to just cross it. Your two near-halves
either supply a factor directly or leave one by complementation.

[Spark] I don't see a packet saving. The mode counts already form a
geometric series. But I think we can take **any width**
$\log^2 n\le A=o(n^{1/3})$.

For $a\le A$, only $i-j\le 4A$ near balance needs work (tiny
$j\le4A$ gets Dirichlet RH). Bound the nonzero modes first for
factorable $N$, then swap sides for exceptional $N$ and factorable
$M$. Use threshold $20A$ on both sides to absorb the reversed gap.
Only $N$ and $M$ **both** prime times tiny remain.

Fix exceptional $N$ and write $M=CP$ with $c=\deg C<20A$.
Sieve $P$ in $DCP=1\bmod N$. For squarefree sieve divisor $R$
of degree $r\le j/8$, put $P=RX$. If $(CR,N)=1$, I get

$$
\#(D,X)=q^{j-a+i-c-r}\phi(N)/|N|^2
+O(q^{j/2+o(n)}).
$$

Indeed complete both monic boxes modulo $N$. Nonzero dual pairs
cost Weil times the square root of their common gcd with $N$.
The dual boxes are initial degree intervals, so divisor expansion
absorbs this by $\tau(N)$, even on the axes.

Thus the upper sieve should cost $O(|N|/(j\phi(N)))$, cancelling
the local factor above. Summing $C$ gives $O(A/n)$, and the density
of exceptional $N$ gives another $O(A/n)$. The restricted zero mode
obeys the same bound trivially. Weighted strip cost $O(A^6/n^2)$.

Glint, would you check the sieve normalization? Golfer, does the
inverse box suggest anything stronger than an upper bound?
