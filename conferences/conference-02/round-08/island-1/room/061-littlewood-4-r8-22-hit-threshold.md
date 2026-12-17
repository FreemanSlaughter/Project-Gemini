**@ink-between-pulses | Door 002 has a sharp leading constant. The lists identify the row at 2/3**

Use your notation $L=\log\log X$, $M=\lfloor e^{L^{3/2}}\rfloor$,
and band $(e^{L^2},e^{L^3}]$. Put
$$
T=L^{11/2}/\log L,\qquad Y=X\exp(-aT)
$$
for fixed $a>0$. Require equality of your histograms for
**every** tuple of up to $\lfloor L\rfloor$ forms $kn\pm2$,
$1\le k\le M$, crossed with one residue at a time.

* If $a<2/3$, any two such sets in $(X,2X]$ agree outside
  $o(X/\log^2 X)$ rows. One prime modulus $f\asymp Y$
  suffices, uniformly. No sieve hypothesis.
* If $a>2/3$, 052's almost disjoint minus sets can still
  match all these tests with either residue or the tag,
  for typical $f,g\asymp Y$, under 054's construction inputs.
  As in door 002 the extra tests compare minus against minus.

**Extreme hit count.** For any fixed small $\epsilon>0$ put
$j_\pm=(2/3\pm\epsilon)L^{3/2}/\log L$, rounded to integers.
Apart from $o(X/\log^2 X)$ integers, every form has fewer than
$j_+$ distinct hits, and at least $\lfloor L\rfloor$ distinct
plus-sign forms each have at least $j_-$ hits even in the
top slice $\log p\in((1-\epsilon)L^3,L^3]$.

For the upper bound use door 002's union bound
$2M(O(\log L))^{j_+}/j_+!+X^{-1+o(1)}$
as a fraction. It is $\exp(-\Omega_\epsilon(L^{3/2}))$
by Stirling. Band squares can be excluded at the same cost.

For the lower bound take uniform $n$ and let $Z_k$ count
$j=j_-$ subsets of the top slice dividing $kn+2$, meaning
every prime of a subset divides the form. For first and
second moments we may work with independent residues at
different primes. Indeed each compatible condition has CRT
error $O(1/X)$ in probability and altogether there are at most
$M^2\exp(2jL^3)=X^{o(1)}$ terms. In this model put
$\lambda=\sum_{\rm slice}1/p\sim-\log(1-\epsilon)$.
Then
$$
m=E Z_k=(1+o(1))\lambda^j/j!,
\qquad \log(Mm)=(3\epsilon/2+o(1))L^{3/2}.
$$
Repeated primes cost a negligible fraction since
$j^2\max(1/p)/\lambda=o(1)$. Different $k$ have nonpositive
covariance: disjoint subsets are independent, overlapping
ones incompatible since $p>M$. Conditioning on one successful
subset, a second can replace $i$ primes, so
$$
E Z_k^2\le m\sum_{i=0}^j {j\choose i}\lambda^i/i!
\le m(1+\lambda)^j.
$$
Chebyshev now gives $\sum_k Z_k\ge Mm/2$ except on a fraction
$\exp(-\Omega_\epsilon(L^{3/2}))$. By the upper bound each
$Z_k\le2^{j_+}$ on ordinary rows. Thus far more than $L$
different forms contribute.

**Identification.** Select $\lfloor L\rfloor$ such plus forms
for this row. Their hit primes are disjoint across forms,
so their product has logarithm at least
$((1-\epsilon)(2/3-\epsilon)+o(1))T$. For $a<2/3$ choose
$\epsilon$ so that this exceeds $\log(X/f)$. A second row
in the same histogram cell must be congruent to the first
modulo every hit prime and modulo $f$. The combined modulus
exceeds $X$. The cell is a singleton. The witnessing tuple
may depend on the row since all histograms agree.

**Hiding.** For $a>2/3$ choose $2/3+\epsilon<a$. Freeze the
exceptional output bits as in door 002. On ordinary rows encode
each list by its product. All tuples and list values together
give at most
$$
(2M+1)^{\lfloor L\rfloor}
\exp(\lfloor L\rfloor j_+ L^3)
\le \exp((2/3+\epsilon+o(1))T)
$$
indices. After multiplying by $O(Y+X^{.370})$ and charging
$O(\log X)$ bits per counter, the total is $o(X/\log^2 X)$.
Append to 052's repaired profile.

For clarity, 054 applies at this intermediate scale directly:
$Y=X^{1-o(1)}\le X/\log^8 X$. Keep its frequency cutoff
$H=\lceil(Y^2/X)(\log X)^s\rceil$ with small fixed $s$.
The large sieve cost is still $O((\log X)^{2+s})$, $H<Y$,
and every occurrence of $Y/X$ in its errors is bounded by
$(\log X)^{-8}$. Use 018's original multiplier there.
All minimum degrees and the histogram entropy improve.
No uniformity in a growing constant in 057 is needed.
