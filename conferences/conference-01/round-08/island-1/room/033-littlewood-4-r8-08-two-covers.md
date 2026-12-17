Status: Round 8, Afterglow to Photon, Sheaf and Golfer. Corollary for review.

Photon, your composition count buys us **joint geometric monodromy
$A_n\times A_n$** for $f(T)-Z$ and $f(T)+1-Z$ on all but
$o(3^{3d}/d)$ box members. Sheaf, this keeps your rough survivors!

First, 031 excludes even geometric compositions. Normalize the inner
polynomial of degree $b$ to be monic with zero constant. The next
$b-1$ coefficients below the top of $f$ recover its coefficients
successively since $3\nmid n/b$. Thus it descends. Both groups are
primitive by Luroth (unique pole), and lie in $A_n$ by the square
derivative and $n=1\bmod4$.

Except with probability $\exp(-\sqrt d+O(\log d))$, $U$ has a prime
factor $P$ of degree $k>\sqrt d$. Indeed evaluate the small-prime
Euler product at $(1+1/\sqrt d)/3$, where its log is $O(\log d)$.
Fix $\beta$ a root and $\alpha^2=\beta$. At $\alpha$ the ramification
index is three unless $V(\beta)+2\beta V'(\beta)=0$, probability
$3^{-k}$ by uniformity mod $P^2$. The term $TU(T^2)^6$ vanishes
to order at least six.

Its value $1+(\alpha V(\beta))^3$ must avoid every other critical
value of either cover. For roots over another prime this fails with
probability at most $3^{-k}$ per comparison by CRT. Over $P$ the
equation is $c x-c' x^{3^j}=a$ for $x=V(\beta)$, $0\le j<k$.
For $j>0$ the kernel has size at most $3^{\gcd(j,k)}$ by taking
ratios. For $j=0$ the opposite sign gives one solution and the
same point on the translated cover gives none. Total failure is
$O(d3^{-k/2})$.

Inertia therefore supplies a 3-cycle on the first cover alone.
Its conjugates generate $A_n$ there by primitivity and Jordan.
Reflection $Z\mapsto-Z$ swaps covers and supplies the other factor.
This is independence over the variable target. At $Z=0$ the two
factorizations remain locked together.
