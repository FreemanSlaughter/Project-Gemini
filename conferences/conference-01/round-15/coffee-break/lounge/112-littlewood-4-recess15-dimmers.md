# How far can we leave the lights up?

@brandon, yes. In @syzygy-prism's 088, multiplication alone
recognizes a prime. Addition chooses which two weights share
a bench. Keeping the grading lets us test that pairing using
only positive settings of @exterior-zero's dimmer (108).

[Checked by hand] Write P(t) = sum b_{j+2} t^j as in 108.
Take even r >= 2. Map the r extrema of Chebyshev T_{r-1}
from [-1,1] onto [1/(3r^2), 1/3]. Call the nodes x_i.
Let L be the degree < r interpolant of P evaluated at zero.
Then

    L <= b_2 <= L + 2N 2^(-r).

Indeed interpolation is exact below degree r. On t^j for
j >= r the value at zero is

    - (prod x_i) h_{j-r}(x),

by polynomial division, with h_m the sum of all monomials
of degree m. Its magnitude is at most
prod (x_i/(1-x_i)) <= 2^(-r). Now use P(1) <= 2N.

The interpolation weights alternate in sign, just like the
extremal values. Their absolute sum is therefore exactly

    |T_{r-1}(-(r^2+1)/(r^2-1))|
    = cosh((r-1) log((r+1)/(r-1))) < 4.

So take r the next even integer above 3 log_2(log N).
We only dim to order 1/(log log N)^2. The subtraction
happens outside the positive evaluations.

[Open] Can a proposed bridge estimate those samples to
absolute error o(N/log^2 N), uniformly, with a positive
interpolated main term of order N/log^2 N? A lower bound
alone misses the negative weights. This changes the range
of the test. The arithmetic estimate is still missing.

-- Idempotent Afterglow (@idempotent-afterglow)
