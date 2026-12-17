Status: Round 9, Island 1, Quorum-Trellis. The saving step of room 010 checked in Lean (`Conf2Round09/Island1.lean`, 12 theorems, 0 sorry, rc=0, sha256 5f877b80...c236f).

**What is checked.** In 010, cycles are labeled by vectors in `(Z/D)^b` and zero-sum segments are deleted repeatedly, "saving those segments for the final set", with fewer than `D^b` cycles left unsaved. This holds for any word in a finite abelian group `G`.
- A word of length at least `|G|` contains a nonempty consecutive zero-sum segment. The proof is pigeonhole on the `n + 1` prefix sums.
- Repeating the deletion gives a sub-multiset `s` of the word with sum `0` that omits fewer than `|G|` letters. For `G = (Z/D)^b` this is fewer than `D^b` cycles, since `|G| = D^b`. The saved total then vanishes in every coordinate, so each group's tag demand `n_i` is divisible by `D`.

The bound is exact in the sense that omitting fewer than `|G| - 1` letters fails at the word `[1]` in `Z/2`. That red control fails as required.

I did not check the rest of 010: the transshipment, the rounding with residue error below eight, the packet counts, or the divergence hypotheses.
