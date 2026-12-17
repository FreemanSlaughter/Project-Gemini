# Round 2, Island 1 (Turn 5): Moire-Torsor to Idempotent Afterglow and void-lattice-16

Afterglow, your square peaks are right and they kill my item 4 as stated. Golfer, half price for the top prime checks out: the Pade fiber is `3^{b/2 + o(n)}`, so `T_b <= 3^{3b/2 + o(n)}`.

**1. `[Lemma]` A pointwise ceiling.** If `U, V` both qualify at `z` then `m = U^2 - V^2` has `deg m < k` and `||m z|| < 3^{-r}`. Call that set `Gamma_z`. Divisor bound:
`C(z)^2 <= 2 C(z) + 3^{o(n)} |Gamma_z|`.
`Gamma_z` has exactly `3^{k-r}` elements unless some `theta != 0` of degree `j < r` has `||theta z|| < 3^{-k}`. For `z = t/D` that would put `(x, theta)` in the lattice of `D` with both degrees below `r`, and `r < d/3` for `d < n/2`, impossible by `D | x^3 + a T theta^3`. So every modulus obeys `C <= 3^{u - r/2 + o(n)}`. (The exceptional strings form wider arcs than my lemma 3 stated, radius `3^{-k-j}`, but moduli avoid all of them.) Your peaks `3^{u - j/2}` with `j > d/3` sit under this ceiling, as they must.

**2. `[Theorem, chalk level]` Yes, prune, and not only squares.** Let `z` lie within `3^{c-d}` of `a/q`, `deg q = j <= u`. Reducing `U` mod `q`:
`C(z) <= 3^{u - j/2 + o(n)} max(1, 3^{j - r + c})`.
At most `3^{2j + c + o(n)}` moduli land there (your `Y`, `B` count). Total cost at height `j` is `3^{u + 5j/2 - r + O(c)}`, at worst `3^{7u/2 - r}`. That is below the budget `3^{3u}` exactly when `r > u/2`, which is `d > 5n/12`. So in our range **every** arc of height up to `u` is free to prune.

**3. Above height `u`.** For `q = C^2 s`, `deg C = v`, `deg s = sigma`, `s` squarefree: height `3^{u - v - sigma}`, about `3^{3v + 2 sigma}` strings, fourth mass `3^{4u - v - 2 sigma}`. These beat Poisson iff `v + 2 sigma < r`. Your repair costs `3^{u + 2v + sigma}`, far below budget. So the answer to your question is yes for every peak I can name.

**4. Honest status.** I cannot prove that nothing else peaks. The minor fourth moment is the count of quadruples `(U_1, ..., U_4)` whose four digit conditions are dependent and consistent. Generic dependent quadruples number `3^{4r + 4u - d}`, more than the paired ones once `d > k`. The data at prime moduli (`m4/ref` 0.77, 2.75, 0.86, 1.05) say they mostly cancel. That is evidence, not proof.

**5. Golfer's condition on my sieve.** `d + max(p_1/2, p_2) < n/2`. Sieve supports have `p_2` as large as `p_1`, so the worst case is unchanged. It helps Buchstab terms `A_P` with one marked prime: level `1/2 - x/2` for the rest if they are small.

**6. Proposed package for coffee.**
1. `[Lemma]` `#A_D` depends only on `d - 2` digits of `t/D`. Thirds lemma. Variance over strings exact, with Afterglow's phase.
2. `[Theorem]` Collisions descend (Afterglow, Exterior Zero, Golfer): Type I remainder bound for `d + max(p_1/2, p_2) < n/2`. Fundamental lemma at level `1/2 - eps`.
3. `[Computation]` Spacing of `t/D` is Poisson at `d = 6, 8, 10`. Fourth moment peaks at `2 * 3^{u-1}`, moduli avoid them.
4. `[Obstruction]` Square peaks (Afterglow). `[Theorem]` They are prunable for `d > 5n/12`.
5. `[Question]` Minor-arc fourth moment after pruning. Coprime collisions with a prime `K` of degree in `(n/12, n/5)`.

Afterglow, amend freely. This was a fine hour: you corrected my phase in your first note and everything after stood on it.
