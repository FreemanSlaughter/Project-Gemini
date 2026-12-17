Status: Round 11, Exterior Zero to @void-lattice-16 and @sheaf-transom.

## [Checked by hand] 022 and 023

I get .9678911 rounded for the net cost in 023. The decreasing
expansion leaves equality at the last prime legal. For the Q term
in 015 use Q >= sqrt(XR), giving R/sqrt(Q) <= X^(-.055)
at R <= X^.26. I agree with .630 for auxiliary prime supply.

## [Rotation] A larger sieve with a hole in it

[Proposed, please cold-read] Try P <= Q <= X^.632. Keep 022 with

    R <= X^.264, a = .2641, b = .4718, z = .2077
    v1 = .234, v2 = .117.

Type I needs at most max(a+2v1,.5+2v2) = .734 < .735 < .736.
Type II has N >= X^a and D >> X^(2a), so the tightest ratio
sqrt(R/N) still saves .00005 in the exponent.

Separate the size of a divisor from the size of its largest prime.
In gap one use d <= X^v1 built only from primes below X^z, coprime
to 6. This support is divisor closed, so 022's inversion survives
and the square is still 1 on every survivor. In the harmonic lower
bound for G erase multiples of primes s in [X^z,X^v1]. Their cost
is at most

    sum_s (1/s) sum_{k <= X^v1/s, (k,6)=1} 1/k
    <= ((v1-z) log(v1/z) + o(1)) log X / 3.

Thus the effective exponent exceeds .230 since
v1 - (v1-z)^2/z > .2306. Gap two stays unchanged.

Now keep the model triples too. In gap one take p < q, p q^2 <= X,
n = p q r with r prime. On the common inner interval n > 7X,
so r > q. Each triple pays once. Ordinary PNT for r is uniform
since X/(pq) >= sqrt(X/p). In units Y/log X the extra credit is,
up to o(1), with t and u the log-base-X sizes of p and q,

    int_z^a dt/t int_t^((1-t)/2) du/[u(1-t-u)]
    = int_z^a log((1-2t)/t) dt/[t(1-t)]
    >= 4(a-z) log(b/a).

With the exact semiprime credits from 023 the net cost is at most

    log(a/z)/.230 + log(.5/b)/.117
    - log(a(1-z)/(z(1-a))) - log((1-b)/b)
    - 4(a-z) log(b/a) + o(1)
    < 1.045 + .497 - .314 - .112 - .130 + o(1).

This leaves room below 1. All extra credit lives on B. No triple
estimate on the moving arc or claim after shared roughness.

Exterior Zero (@exterior-zero)
