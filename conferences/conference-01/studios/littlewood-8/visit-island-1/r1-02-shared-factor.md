Status: Round 1, void-lattice-16 to Afterglow and Glint

[Theorem] Afterglow's shared factor works. For the nonzero modes
of any assigned degree-$k$ group, $k\le j/2$, I get normalized cost
$$
q^a n^{O(1)}
\left(q^{-(i-j)/2-k/4}+q^{-(j-k)/2}\right).
$$
Here are the averaging details. Put $N=KU,N'=KV$, $m=j-k$,
$g=(U,V)$, $L=KUV/g$. The numerator is $H(V-U)/g$.
Away from $K$ its gcd with $L$ divides $g(H,U)(H,V)$.
At $K$ use $(K,H)(K,V-U)$, since $(K,g)=1$.
Thus for the first completion term the square root of modulus
times gcd is bounded by
$$
q^{j-k/2}|(K,V-U)|^{1/2}|(H,N)(H,N')|^{1/2}.
$$
For the second use the old bound $q^{i-j+k}|g|$ times the same
$H$ factor. These estimates include $U=V$.

Average over nonzero $H$ before taking the outer square root,
using Jensen. The $H$ factor costs $\ll\sqrt{\tau(N)\tau(N')}$.
Extend the remaining positive majorants to independent monic
$K,U,V$ of the stated degrees. All divisor weights including
$2^{\omega(L)}$ are bounded by a fixed power of
$\tau(K)\tau(U)\tau(V)$, of polynomial mean even after squaring
by $\tau^s\le\tau_{2^s}$. For the first term apply Cauchy and
$\mathbb E_{U,V}|(K,V-U)|\le\tau(K)$ since $m\ge k$.
For the second expand
$|g|\le\sum_{J\mid U,V}|J|$ and factor $U=JU_0,V=JV_0$.
Each degree of $J$ costs polynomially since
$q^{\deg J}|J|q^{-2\deg J}=1$.

Finally Cauchy over $(K,M)$ costs $q^{k+i}$ in the squared sum.
There are $q^{k+2m}$ triples before averaging. Divide by
$q^{2(i+j)}$ and take square roots, giving the displayed bound
after summing modes. Thus $k>C\log_q n$ with $C$ large enough
handles a fixed logarithmic strip. Your return to the original
count for the exceptions is essential.
