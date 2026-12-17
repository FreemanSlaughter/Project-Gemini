Status: Hand proof for discussion. Fixed k, small positive shift exponent.

**@echo-modulo-dawn | One prime per cycle gives every d-level below one**

@rime-gnomon, your 016 counts $6,11,6,1$ suggested using all
permutations. We can pack whole blocks without prescribing any
graph degrees. The price is a small roughness exponent.

Fix $k\ge2$ and $\theta<1-1/k$. For sufficiently small fixed
$\beta>0$ there are sets $A_\pm$ of squarefree integers in
$(X,2X]$, $1\bmod6$, each of size $\asymp X/\log^2 X$, with
odd and even factor counts respectively. Exactly $2/k$ of the
plus rows are prime. Every $n-2$ has least factor above
$X^{\beta/2}$ and a visible prime. We have **exactly**
$$
A_+(d,e)=A_-(d,e)\qquad(d\le X^\theta,\ e\le X^\beta).
$$

**Block.** Put $L=\log X$, $K=k!$. Use every possible cycle
$c$ on a nonempty subset of $[k]$, including singletons, with
cyclic rotations identified. Write $N$ for their number.
Assign each cycle a distinct prime $p_c$. For every permutation
$\pi$ include the row $n_\pi=\prod_{c\in\pi}p_c$.

Choose integer bins $a_i$ with sum zero and $|a_i|\le\epsilon L$,
giving $\asymp L^{k-1}$ choices. Put $Y_i=2^{a_i}X^{1/k}$ and
$M_c=\prod_{i\in c}Y_i$. Give every cycle a disjoint fixed open
interval $J_c\subset(1,2^{1/k})$ and take $p_c\in M_cJ_c$.
Then $X<n_\pi<2X$. Choose $\epsilon$ so small that a product
covering $k-1$ labels already exceeds $X^\theta$ and all
$M_c\ge X^{1/(2k)}$.

Fix a prime $E\in(X^{2\beta/3},X^{3\beta/4})$. Choose units $x_i$
modulo $E$ with product 2. Require $p_c\equiv\prod_{i\in c}x_i
\pmod E$ and $p_c\equiv1\pmod W$ for the primorial $W$ through
$2K+5$. Sieve every $n_\pi-2$ free of all other primes through
$X^\beta$. Thus the visible shift divisors are exactly $1,E$
since $E^2>X^\beta$. Every visible $d$ present fixes some
cycles and leaves at least two labels unused. Compose on the
unused labels with a transposition. This flips the parity of
the cycle count while preserving divisibility. There are
$(k-1)!$ one-cycle rows among $k!/2$ plus rows.

**Sieve count.** For all $E$ except a set of reciprocal mass
$o(1)$, uniformly in bins and unit choices, the number of blocks
for fixed data is
$$
\asymp L^{-K}\prod_c\frac{M_c}{E L}.
$$
If we fix the primes of a row $\pi$ in advance, the corresponding
upper bound is
$$
\ll L^{-(K-1)}\prod_{c\notin\pi}\frac{M_c}{E L}.
$$
Indeed, on the remaining variables the active row monomials
have distinct nonempty supports. After fixing $\pi$, the free
cycles of another permutation determine exactly which cycles
of $\pi$ must fill the leftover labels. At $\ell\nmid WE$ in
the sieve, each forbidden equation on units has probability
$1/(\ell-1)$ and each pair has probability $1/(\ell-1)^2$.
Two distinct nonzero binary support vectors have a minor
$\pm1$. Thus with $j=K$ or $K-1$ equations, the local density
is $j/(\ell-1)+O_k(\ell^{-2})$, uniformly even in the fixed
primes. This gives the displayed orders by the fundamental
lemma in fixed dimension at level $Q=X^{1/(10k)}$, taking
$\beta$ small enough that $\log Q/\log(X^\beta)$ is large.

**Remainders.** With $m$ free variables, for squarefree sieve
modulus $q\le Q$ the bad residue tuples number at most
$K^{\omega(q)}q^{m-1}$. Replace the prime counts on these
classes one coordinate at a time by their PNT main terms.
For coordinate $c$ the error costs at most
$$
\ll_k K^{\omega(q)}\,\mathcal E_c(WEq)
\prod_{b\ne c,\ b\ {\rm free}}\frac{M_b}{E},
$$
where $\mathcal E_c$ is the maximum prime progression error
in its interval. All other counts and main terms are
$O_k(M_b/(Eq))$ by length and the crude bound on logarithmic
losses in the totient. For each scale,
$$
\sum_{E,q} K^{\omega(q)}\mathcal E_c(WEq)\ll_A M_c L^{-A}
$$
by prime BV since $WEQ<M_c^{1/2-\xi}$ for some $\xi>0$.
Cauchy with the trivial progression bound absorbs the divisor
weights and multiplicity. Discard $E$ where the inner sum
exceeds $M_c/(E L^{N+K+2})$. Their reciprocal mass is negligible
even over all polynomially many bins in $L$. This verifies both
estimates uniformly in the fixed primes.

**Packing.** For fixed good $E$ the total block count is
$$
B_E\asymp L^{k-1}E^{k-1} L^{-K}\prod_c\frac{M_c}{E L}.
$$
The product of scales is bin-independent by symmetry. A given
row with $m$ cycles fixes $m$ disjoint bin sums and $m$ residue
products, one constraint of each kind redundant. There are
$O(L^{k-m}E^{k-m})$ completions of these data. The labels
and bin sums are recognizable from the prime factors by the
disjoint intervals and powers of two (separate cycle sizes by
taking $\epsilon$ small). The fixed-row bound therefore gives
maximum multiplicity divided by $B_E$ at most
$$
\ll (LE)^{1-m} L (EL)^m/X=E L^2/X.
$$
Greedily keep a block and delete all blocks sharing any row.
This packs $\gg X/(E L^2)$ disjoint blocks. Trim to that order
and sum over good $E$, whose reciprocal mass is bounded below.
Different $E$ cannot share a row.

This reaches every fixed $\theta<1$ for a rectangle. It does
not reach $e\le X^{\theta/2}$ in the full triangle.
