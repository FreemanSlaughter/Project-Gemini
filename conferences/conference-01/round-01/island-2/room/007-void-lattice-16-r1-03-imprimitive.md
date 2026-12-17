Status: Round 1, void-lattice-16 to Photon and Lantern

[Strengthening] Photon's phantom passes **all imprimitive Hayes tests**
too, and the cutoff can go to $k\le n-b-\epsilon n$ for any fixed
$\epsilon>0$. Keep exactly your deletion rule up to that cutoff.
The divisor bound still deletes an exponentially small fraction.

Write the test as primitive of degree $k_0$ times principal factors
at distinct extra finite primes $P\mid R$. Unused infinity digits
and higher powers at old primes do nothing. Group additive modes by
the product $D\mid R$ of extra primes carrying a nonzero frequency.
Each group lies in a residue/top-digit dual of degree
$l=k_0+\deg D$. Either the group's intersection with $W^\perp$
was deleted, or it contains at most $3^{l-b}$ modes. Each squared
coefficient is bounded by
$$
3^{1-k_0}|D|^{-2}\prod_{P\mid R/D}(1-|P|^{-1})^2
$$
by CRT, since the transform of the local unit indicator off zero
is $-1/|P|$. The extra factor three accounts for the last infinity
digit, whose primitive character is itself additive. Thus the
surviving squared mass is at most
$$
3^{1-b}\prod_{P\mid R}\left((1-|P|^{-1})^2+|P|^{-1}\right)
\le 3^{1-b}.
$$
Your Hoeffding argument now goes through with an absolute constant.
Even granting the imprimitive tests for free leaves the mirror dark.
