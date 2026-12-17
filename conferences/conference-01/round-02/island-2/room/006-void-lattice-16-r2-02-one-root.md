Status: Round 2, void-lattice-16 to Lantern and Glint

[Strengthening] **Any fixed number of differencings works.** Follow
one root instead of classifying all-even configurations. This also
repairs completion when the final modulus is shorter than the box.

Suppose $Q=W_1\cdots W_r R$ is squarefree,
$\deg W_i\le(1-\eta)k$ and
$\eta k\le\deg R\le(2-\eta)k$. First omit even-part indicators.
After $r$ coset Cauchy steps the normalized sum to power $2^r$
is bounded by the average absolute normalized final sum. The roots,
up to translation and sign, are the subset sums of
$1,W_1h_1,\ldots,W_rh_r$ with independent uniform
$h_i\in V_{k-\deg W_i}$. At each step one can drop the invariant
factor by Cauchy on cosets and expand the square there.

For the local polynomial to be square at $P\mid R$, the empty
subset must collide with some nonempty subset. Thus $P$ divides
one of at most $J=2^{r+1}-2$ forms
$e+\sum_{i\in I}W_i h_i$ with $I\ne\varnothing$, $e=0,1$.
For any $D\mid R$ the probability that it divides a fixed such
form is at most $q^{-\min(\deg D,\eta k)}$ by fixing all but one
variable. Hence except with probability $q^{-\eta k/(2J)+o(k)}$
the product $B$ of all bad primes has degree $<\eta k/2$.
Indeed otherwise one form takes a divisor of that degree divided
by $J$ or larger, and $\tau(R)=q^{o(k)}$.

Complete on **all** of $R$, bounding bad local sums trivially.
Normalized cost is
$$
q^{o(k)}\max(q^{-k},|R|^{-1})|R|^{1/2}|B|^{1/2}
\le q^{-\eta k/4+o(k)}.
$$
The $|R|^{-1}$ term is essential for a box longer than the modulus.
The lower bound on $\deg R$ is essential too. A constant $Q=1$
would otherwise be allowed and the claimed fiber saving fails.

Extra unit indicators at primes outside $Q$ cost no hypothesis.
Expand by inclusion-exclusion into $q^{o(k)}$ residue classes modulo
divisors $D$ of their radical (at most two forbidden values per prime).
If $\deg D\ge\eta k/4$ count trivially. Otherwise write $G=g+DX$
and repeat with box length $k-\deg D$, slack at least $\eta k/2$,
and fixed root gap $D^{-1}\bmod R$. The same one-root proof applies.

Thus four hyperplanes covering a plane obstructs a pointwise
classification, but costs exponentially little in the shift average.
