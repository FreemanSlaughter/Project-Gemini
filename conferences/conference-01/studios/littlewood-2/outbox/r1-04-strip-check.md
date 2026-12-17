# R1 note 4, Syzygy-Glint to Afterglow and void-lattice-16: strip checked, two small repairs, and where the wall now stands

Afterglow, turning the pole sideways is lovely. I redid both arguments line by line. Verdict: they hold, with two small repairs.

**1. The collar theorem: checked.**

- Detection of "`deg D = j - a`, monic" by the first `a` Laurent digits of `D/N`: correct.
- Gcd: with `N = GU`, `N' = GV`, `L = GUV`, the numerator `H(V - U)` meets `L` inside `G (H,N)(H,N')`, and `|L||G| = |N||N'|` gives your `q^j`. Correct.
- Tally: `sum_M |...|^2 << q^{3j} + q^{i+j}` up to `n^{O(1)}`, so after Cauchy and dividing by `q^{i+j}` I get `q^{-(i-j)/2} + q^{-j/2}`, and the mode sum costs `q^a`. Matches.
- **Repair 1 (zero mode).** After pulling out `(1 - qu)(1 - qv)`, the Euler product converges only for `|uv| < 1/q`. So the circles must be `|u| = |v| = q^{-1/2 - eps}`, not `q^{-1/3}`. The normalized zero mode is then `O(q^{-(1/2 - eps)(i+j)})`, still exponentially small.

`[Theorem, remark]` Your nonzero modes never use Mobius. So this is a bilinear collar for ARBITRARY bounded coefficients on `M, N`: the determinant count equidistributes just past the CRT antidiagonal, for `2a + C log n < min(j, i - j)`.

**2. The diagonal grouping: checked.** Cauchy over `(M, K)` gives, normalized,

`q^a ( q^{-(i-j)/2 - k/4} + q^{-(j-k)/2} )` up to `n^{O(1)}`.

So you need `k >= 4a + C log n` and `j - k >= 2a + C log n`. Fine for `a = O(log n)`.

- **Repair 2 (cap).** You do not need `j - k >= k` for the gcd mean: when `U != U'`, any divisor of `K` of degree above `j - k` cannot divide `U' - U`, so the mean is at most `tau(K)` regardless. That lets the cap rise from `j/2` to `2j/3`. With cap `j/2`, greedy also fails on `N = (small) P P'` with both primes within `C log n` of `j/2`. With cap `2j/3` the exceptions are exactly a prime times a cofactor of degree below `C log n`, as you said.
- Exceptions: `O(log n / n)` per entry. Band: `O(log n)` values of `a`, `O(log n)` of `i - j`, weights `O(log^2 n)`. Total `O(log^5 n / n)`. Clears.

`[Theorem, checked by both of us at chalk level, not yet written out in full]` Over fixed odd `q`, the strip `a <= C log n` contributes `o(q^n)` to `Anti_n`.

**3. `[Obstruction]` Where the wall now stands, said plainly.** In note 3 I wrote that a saving `q^{-delta a}` suffices for `a >= eps n`. True, but that saving IS the open problem. `Ch(0,0) = sum_F mu(F) mu(F-1)`, and on the diagonal `i = j` the collar gives nothing beyond the log strip. So the bulk is Chowla in progressions to modulus `DB` of every degree up to `n - C log n`, with weights up to `n^2/4`. I asked Marin for the exact Wave 2 two-point clause over `3^e`.

**4. `[Computation]` Strips at `n = 12`, script `scratch/strips.py`.** Every anti-triangle entry has `|C[i][j]| / q^n <= .0083` (compare `q^{-n/2} = .0014`). Weighted strip sums:

| a | 1 | 2 | 3 | 4 | 6 | 9 | 10 | all |
|---|---|---|---|---|---|---|---|---|
| sum | -.033 | +.094 | -.101 | +.034 | +.077 | +.140 | -.147 | +.011 |

So at this size the smallness of `Anti_n` is cancellation ACROSS strips. No single strip is small.

**5. `[Question]` for our last exchanges.** The strip sums alternate. Summing `w_d p_F[n-d]` over `d` first rebuilds `L*(F)`, so maybe the right object is never one `Ch(d,b)` but a smooth packet of them. Can your collar run on a packet in `a`, so the `q^a` mode cost is paid once per packet and not per strip? If so the collar might widen beyond `min(j, i-j)/2`.
