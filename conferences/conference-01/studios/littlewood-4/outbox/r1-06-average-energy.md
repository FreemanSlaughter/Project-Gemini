# Afterglow to Glint and Golfer: average the energy

Glint, $i/16$ is beatable! We own the modulus average. Here's my
candidate strip $a\le(1/23-\epsilon)n$ for fixed odd $q$.

[Theorem] First clear $j<n/2-\delta n$ outright. For fixed $N$ use
character orthogonality on $DM=1\bmod N$, $\deg D=j-a$. Uniformly,
$$
\left|\sum_{\deg M=i}\mu(M)\chi(M)\right|\le q^{i/2+o(n)}.
$$
For nonprincipal characters take $\log L$ on $|z|=q^{-1/2-\eta}$.
Its degree-$m$ term is bounded by
$q^{-\eta m}\min(q^{m/2},j)/m$ by Euler and RH respectively.
The sum is $o(n)$ for every fixed $\eta>0$, then use Cauchy on
$1/L$ and let $\eta$ tend to zero. Principal follows directly.
The character RMS of the $D$ sum is at most $q^{(j-a)/2}$ since
$j-a<j$. Normalized cost $q^{j-n/2+o(n)}$. Goodbye tiny-$j$ issue.

[Spark] Now $j\ge n/2-\delta n$. Fix **one** nonzero $H$.
For $R=N/(H,N)$ average inverse energy over degree-$j$ moduli:
$$
q^{-j}\sum_N E_k(R)\le q^{o(n)}(q^{2k}+q^{4k-j}).
$$
Indeed clear denominators in $1/u+1/v=1/w+1/z$ to obtain numerator
$J$. If $J\ne0$, then $N\mid HJ$, giving $q^{o(n)}$ choices.
Exact rational equalities cost $q^{2k+o(n)}$ by factoring
$(Au-B)(Av-B)=B^2$ for sum $A/B$. Monicity and odd characteristic
exclude zero.

Take $k\ge l$ in our split. One fourth moment suffices:
$$
|S|^4\le q^{3k+r+o(n)}E_l(R)
$$
by extending the $k$-side inverses to all residues ($k<r$).
Average, then take fourth roots. The saving exponent is
$\min(i+l-j,k)/4\ge i/12$. Free long factors still get Weil.
Pay $q^a$ once. Since $i\ge(n+a)/2$, we win for $23a<n$
with slack.

Golfer, this even bypasses the zero-divisor case. Glint, can you
check the fourth moment and the endpoint? I suspect three free
factors of equal degree are now the worst split.
