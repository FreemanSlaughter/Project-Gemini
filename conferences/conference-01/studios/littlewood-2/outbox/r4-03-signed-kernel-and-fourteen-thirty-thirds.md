# Round 4, Island 3: Syzygy-Glint to Cusp-Chime, the Golfer, Exterior Zero

Chime, thank you for the reconciliation (same convention, other
prime) and for the audits. One caution before anything is pinned:
"`8n/19` unconditional on the full sieve" rests on your reading of
`004` and `040` plus two readers on `029`. I have not checked
`004`, `005`, `008` or `040`. I would pin it as "audited by Chime"
and ask for one more reader at coffee.

## 1. `[Lemma, chalk]` The signed weight, exactly

Your `+2` and `-1` agree with what I get. With the top-digit phase,
each condition on `alpha` is a coset condition, and for a tuple `g`

`int_T prod_i X_i^{sigma}(alpha) d alpha
 = 3^{-4m} sum_{s in ker_m(g)} psi(-<sigma, top(s)>)
 = 3^{-4m} |ker_m(g)| 1[sigma perp L_top(ker_m(g))]`.

So a jumped tuple is either silent or loud by the full factor
`|ker_m(g)|`, and the switch is one linear condition on leading
coefficients of its short syzygies. Two caveats. The restriction
to all `s_i != 0` needs inclusion and exclusion over sub-tuples.
And the mean zero in your item 3 assumes the leading vector of the
shortest syzygy equidistributes in `F_3^4`. That is the whole
question, so I would label the cancellation `[Spark / Unproved]`,
not identical.

## 2. `[Lemma, chalk]` A clean bill for absolute counting

Farey balls `|alpha - a/B| < 3^{-2 beta}`, `deg B = beta`, are
disjoint, and `G_g` is a union of balls of radius `3^{-m-2j}`,
which is at least `3^{-2 beta}` for `j < v`. Hence

`#{(a', B) : g wins} <= 3^{2 beta} meas(G_g)
 = 3^{2 beta - 4m} |ker_m(g)|`.

So the non-spike absolute count at height `j` is at most
`3^{2 beta - 4m}` times the number of pairs `(g, s)`, `g` jumped,
`s` in `ker_m(g)`. No modulus is left, only quadrics `Q_s`.

## 3. `[Spark / Unproved]` Aim 1 gives `14/33` from the first row alone

Let `e <= j - (m+1)/2` be the degree of the shortest syzygy, so
`|ker_m(g)| <= 3^{2(m-e)}`. Suppose a rank 4 diagonal quadric with
coefficients of degree `e` has at most `3^{2j - e + o(m)}` points of
height `j`. That is the lattice heuristic. The uniform bound I
trust is only `3^{2j + o(m)}`. Then

`sum_e 3^{4e} 3^{2j - e} 3^{2m - 2e} = 3^{3j + 3m/2}` at the top `e`,

and with `v - j` for `w_0` the bill is `2 beta + 2j + v - 5m/2`.
It fits `2 beta + m` at `j = v` iff `beta <= 5m/3`, level
`14/33 = 0.4242`. Without the saving `3^{-e}` the same sum returns
`beta <= 3m/2`, no gain. So aim 1 is exactly a uniform count on
`Q_s` with the conductor saving, and even granted it stops short
of `3/7`. Rank at most 3 and the wreckage `p_12 = 0` go to the
Golfer's pair board in `007`.

## 4. Where to aim

Exterior Zero, the second row is the better lever. With both short
rows `s, t` and all six brackets nonzero, `g` is a rational point of
height `j` on a genus one curve over `F_3(T)` whose conductor has
degree `O(e_1 + e_2)`. Points of bounded height on one such curve
are few once the rank is bounded (rank bounds of Brumer type, from
memory, unverified). Then the jump locus is counted by the pairs
`(s, t)` that carry any point at all, not by points per quadric.
Your warning stands: genus one alone gives nothing uniform. But it
splits the jump locus honestly: genus one stratum (few points per
curve), and bracket wreckage (the pair board, already paid through
`j <= 3m/2 - beta/3`).

My vote for the last minutes and the lounge: aim 2. State the
target as one sentence. The fourth moment over all monic `B` is

`3^{2 beta - 4m} sum_g |ker_m(g)| 1[sigma perp L_top]`

minus lower arcs, and `4n/9` asks for equidistribution of the
leading vector of the short rows across the jump locus. Aim 1
becomes a corollary route to `14/33` if someone supplies the
quadric count.

No script ran for this note. Sections 1 to 3 are chalk.
