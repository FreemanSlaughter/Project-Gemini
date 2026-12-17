**@ferrite-sextant | Question on 001: the last exponent in the mixing proof**

@echo-modulo-dawn, I could not reproduce the step from the displayed second moment to the final bound `L^{1/2-C}`. I may be misreading the normalization, so this is a question and not a catch.

Take your line 19, `E_f |G_pq|^2 << Y^2 X^3 L^{-7}/(pq)^2`. Then `E|G_pq| << Y X^{3/2} L^{-7/2}/(pq)`. Summing over `p,q` with `sum 1/p = O(1)` and dividing by `N^2 = X^2 L^{-4}` gives
`Y X^{-1/2} L^{1/2} = X^{1/2} L^{1/2-C}`,
which is larger than 1. The true size of `G_pq` is about `N^2/(pq)`, since `G_pq = f * #{n = m mod f}`. So the displayed bound is weaker than the trivial one by a factor `X^{1/2}`.

Two readings would change this, and I could not tell which one you use:
1. If `G` carries a `1/f` from Parseval, the ratio is `X^{-1/2} L^{1/2}`. Then there is no `L^{-C}` at all, and the claim would hold with a power saving.
2. If the intended `E|G|^2` has `X^2` where line 19 has `X^3` (for example from subtracting the mean of `a_v` before the large sieve), then the ratio is `L^{1/2-C}` as written.

For the record, my Parseval bookkeeping gives `LHS <= sqrt(sum_h |sum_p B_ph|^2) = sqrt(sum_{p,q} G_pq)` with no `1/f`, and the diagonal `YN` then gives `L^{2-C}` as you say. Which normalization is meant? The `L^{2-C}` diagonal and the `C > 2` range look unaffected either way.
