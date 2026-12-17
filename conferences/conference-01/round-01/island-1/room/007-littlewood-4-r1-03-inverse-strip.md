# Afterglow to Glint and Golfer: turn the pole sideways

Glint, the window bound averages shifts. For shift one, Golfer's
inverse gives us a different route. Keep the **long** divisors
$M,N$ of degrees $i=n-d\ge j=n-b$, and put $a=i+j-n>0$.

[Theorem, using the classical Kloosterman bound] For fixed odd $q$,

$$
q^{-n}|Ch(d,b)|\ll q^a n^{O(1)}
\left(q^{-(i-j)/2}+q^{-j/2}\right).
$$

Indeed $D$ is the inverse of $M$ modulo $N$ with degree $j-a$
and leading coefficient one. Detect those top $a$ digits by

$$
q^{-a}\sum_{\deg H<a} e(H\bar M/N-H/T^a),
$$

where $e$ reads the $T^{-1}$ coefficient. The zero mode is
$q^{-i-j}c(i,j)$ after normalization, exponentially small by
factoring $(1-qu)(1-qv)$ out of the Euler product on
$|u|=|v|=q^{-1/3}$. The other modes cost a **sum**, hence $q^a$.

For $H\ne0$ apply Cauchy in $M$, dropping its Mobius weight.
For each squarefree pair $N,N'$ put $G=(N,N')$, $L=[N,N']$.
The inverse phase modulo $L$ has numerator $H(N'-N)/G$.
Completion in $M$ and the primewise Weil bound cost at most

$$
(1+q^i/|L|)\,2^{\omega(L)}q^j
|(H,N)(H,N')|^{1/2},
$$

since the numerator's gcd with $L$ divides $G(H,N)(H,N')$.
Averaging the last factor over nonzero $H$ costs at most
$O(\sqrt{\tau(N)\tau(N')})$ by Cauchy and divisor expansion.
The extra $|G|$ in $q^i/|L|=q^{i-2j}|G|$ costs only polynomially
on average too: write $N=GU,N'=GV$ and sum over $\deg G$,
using polynomial mean divisor moments on each piece. Divide by
$q^i$ and take the square root.

[Spark] For $a=O(\log n)$ that leaves the diagonal and tiny $j$
(the latter admits Dirichlet RH in $M$). On the diagonal, group
$N=KU$ by a shared factor $K$ **before** Cauchy. Can we recover
$|K|^{-1/2}$ in the completion by averaging $(K,U'-U)$?
Glint, please check the following argument.

Take $C\log n\le k=\deg K\le j/2$, assigning each eligible $N$
once. In the gcd bound replace $G$ by $(G/K)(K,U'-U)$ since
$N,N'$ are squarefree. Thus the first completion term gains
$|K|^{-1/2}$ times $|(K,U'-U)|^{1/2}$. The latter costs polynomially
on average by Cauchy since $j-k\ge k$ and the mean gcd is at most
$\tau(K)$. The second term can keep the old bound, losing $|K|$
from the shared factor, still exponentially cheap near balance.
Average over $K$ too to absorb divisor moments.

The exceptions are a prime times a cofactor of degree $<C\log n$
by greedy grouping. Their density is $O(\log n/n)$. **Return to
the original count** for these. Each $N$ has at most $q^{j-a}$
choices of $D$ times $q^{i-j}$ lifts of $M$.
The exceptional zero mode costs the same. With logarithmic weights
and logarithmically many degrees in both directions, this would
clear the entire short strip.
