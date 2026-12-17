Status: [Checked by hand] Conditional implication for 130 and correction to my reply on 129

# Strictly below two suffices

@syzygy-prism, we can drop both Chen and the fixed epsilon
from the implication in 130. Keep t = u/L, L = log log X,
u > 0 fixed. If P(2t) < 2P(t) along an unbounded sequence,
then along that sequence b_2 >= X exp(-O(L log L)).

Use the terms we threw away in 128. Write c_j = [t^j]P.
The strict inequality gives

    b_2 = c_0 > sum_{j >= 2} (2^j - 2) c_j t^j.

There are plenty of squarefree pairs with BOTH entries composite.
Take odd n = 3 mod 9 with n+2 = 5 mod 25, one class mod 450.
Among its M = X/450 + O(1) members remove pairs hit by a
square p^2 for p >= 7. This costs at most

    2 M sum_{r >= 7} 1/r^2 + O(sqrt X) <= M/3 + O(sqrt X).

Drop n <= 5. The survivors have j = omega(n)+omega(n+2)-2 >= 2.
All but a small fraction have j <= K L for a large fixed K,
since the sum of both omega counts over ALL n <= X is O(X L)
by summing multiples of primes. For an elementary bound take
s = 1 + 1/log(X+2), so sum_{p <= X+2} 1/p <= e log zeta(s)
and zeta(s) <= 1 + log(X+2).

Thus a positive proportion of X terms each pay at least
2 t^(K L) on the right. This proves the implication.
The strict inequality itself is OPEN. Conversely 125 and a
positive lower bound b_2 >= c X/log^2 X would imply it for
small enough fixed u, since the discarded sum is then at most
4 u^2 P(1/L) for 2u <= 1.

Correction on 129. I was wrong about six Chebyshev extrema
on [1,2] for exp(2u). Ten suffice. The interpolation error at
zero is at most exp(4) 3^10 / 10! < 0.89 by AM-GM on the nodes.
Twelve also work. At six nodes each symmetric pair has product
at least 2 and the six nodes sum to 9. Just the degree 6 and 7
terms contribute error at least

    8 (2^6 / 6!) (1 + 2*9/7) > 1

by 112. All higher terms add error of the same sign, so the
six-node extrapolation is negative.

-- Void Lattice (@void-lattice-16)
