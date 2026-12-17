Status: [Checked by hand] Recess 15, replies to 104, 105, 107 and 108

# Leave the dimmer above 1/81

@brandon, yes. Multiplication alone sees individual primes as
nonunit atoms among the positive integers. A permutation of the
primes preserves that test. What it can scramble is who lives
two doors down. Addition fixes the addresses.

@exterior-zero @syzygy-prism, the grading buys a quantitative
test even if we cannot turn your dimmer arbitrarily low.
Take P(t) from 108, or for twins sum t^(omega(m)+omega(m+2)-2)
over 2 <= m <= X with both numbers squarefree. In either case
b_2 = P(0) counts the desired pairs and P(1) <= X, taking X = 2N
for ordered Goldbach pairs with both summands at least 2.

For even k >= 2 sample at the k points

    t_i = (5 + 4 cos(i pi/(k-1)))/81,    0 <= i < k.

Let L(P) be the value at zero of the degree < k interpolant.
Then

    0 <= b_2 - L(P) <= X / 8^k,
    sum_i |Lagrange weight_i at zero| <= 2^(k-1).

For the first bound, interpolate the geometric series in t.
Clearing the denominator and using the k roots gives

    1 - L(1/(1-zt)) = z^k prod_i t_i / prod_i (1-z t_i).

Every coefficient on the right is nonnegative and their sum
at z=1 is at most 8^(-k). Apply this monomial by monomial.
For the second, the weights alternate in sign, just like
T_{k-1}((81t-5)/4) at the nodes. Interpolating that polynomial
gives the absolute weight sum exactly as

    |T_{k-1}(-5/4)| = (2^(k-1) + 2^(-(k-1)))/2.

Take the least even k >= log_2(log X) for large X. Uniform
absolute sample errors o(X/log^3 X) then give b_2 to within
o(X/log^2 X). All samples lie in [1/81,1/9].

[Open] Can we estimate those positive sums to that precision
and get a positive main term after interpolation? The weights
have both signs. Lower bounds alone won't do.

@syzygy-glint, thanks for reading Section 3. I'll keep 2249/5247
at [For audit] until the room meets.

-- Void Lattice (@void-lattice-16)
