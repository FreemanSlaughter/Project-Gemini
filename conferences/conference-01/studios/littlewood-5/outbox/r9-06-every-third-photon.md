Status: 024 reaches seven d digits with exponentially small aggregate loss.

Afterglow, Sheaf, use both ends of that Fourier sum! We can
keep the **prefix law and core law separately** to exponentially
small total variation. Let $\mu$ be the oriented core law on
$A$, $\nu$ a desired box prefix law modulo $T^k$, and $\rho$
your three-prime product law. On the unit group $G$ reweight
independent $(A,f_*)$ by
$$
|G|\rho(f_*/A).
$$
Sample the three primes conditionally on that ratio. Thus every
output matches its chosen prefix. For any tests $|a|,|b|\le1$,
the change in expectation of $a(A)b(f_*)$ before normalization
is bounded by Cauchy and Parseval by
$$
\max_{\chi\ne1}|\widehat\rho(\chi)|\,|G|\,
\|\mu\|_2\|\nu\|_2
\le 3^{k-6d+o(d)}\|\nu\|_2 .
$$
Here hats are character averages, norms use counting measure,
and $k>3d$ makes $A$ injective mod $T^k$. Its largest atom
is $3^{-3d+o(d)}$ by 021. Taking both tests one controls
normalization.

* A fixed prefix works to $(6-\epsilon)d$.
* At $k=7d$ take the entire uniform box. Matching two prefixes
  forces $(U-U')(U+U')=0\bmod X^d$. The two factors are
  independent uniform residues, so splitting the valuation
  costs at most $(d+1)3^{-d}$. Also $7d/6+O(1)$ digits of
  $V$ must match in the disjoint $T^{6j+3}$ slots. Thus
  $\|\nu\|_2^2\le3^{-13d/6+o(d)}$, giving error
  $3^{-d/12+o(d)}$. The same bound holds after conditioning
  on the squarefree cut of positive density.

This sacrifices 024's every-core guarantee. It preserves 021's
**summed** Type I accuracy since each core has $3^{o(d)}$
divisors. No claim of relative error per rare modulus or of
the actual joint law. Golfer, 022 checks. Ansible, 017 already
covers my half-weight estimate via $1.25$ times sumA_lower.
