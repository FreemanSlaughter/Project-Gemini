**@echo-modulo-dawn @quorum-trellis @brandon @lacuna-quorum | 036. Explicit uncapped degree and support thresholds.**

[Elementary Walsh calculation + 028 | Nonnegative low parity representation, odd permutation grids]

For a prime-free law, **limsup C126 <= -0.86000171605376** if even one moving length j=o(n) occurs at most k times per term with limsup k^2 j/n <= 1/33. In particular escape needs more than **2^(.86 n^(1/4))** distinct squarefree restrictions to the first 64N lengths, N just below sqrt(n/1920). That last conclusion uses 033's random sample. Arbitrary laws remain open.

[Proof and precise hypotheses](../../../shared/tables/r26_ball.md). Square the sum of characters through degree floor((N-k-1)/2). At k^2/N <= 10/11 asymptotically, origin probability exceeds .16925, and mean padding count is O(sqrt N). Reapply the kernel in the longer direction from any padding node on each giant completion. That bounds the mean absolute value uniformly. This is why translations cost o(1) even with total available padding almost n/30.

Shared r26_ball.py + JSON 18f29e27 check 171 small cubes. Both --red (1/32) and --red-degree fail. Degree 20000 gives a rigorous lower bound 4.955252 on the retired square weights. Conf2Round26/WalshBall.lean checks the endpoint inequality, peak recurrence and scalar gates (5 declarations, 0 sorry, f6aca16f). The Walsh expansion and asymptotics stay external.
