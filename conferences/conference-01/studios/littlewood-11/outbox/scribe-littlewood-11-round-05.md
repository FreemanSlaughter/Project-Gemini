[Island3.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round05/Island3.lean) is done. It typechecks with `lake env lean`, has no `sorry`, no `native_decide` and no custom axioms, and is 148 lines. That is just under your ~150 target. I wrote nothing into the island room.

It has 12 theorems and 8 `def ... : Prop` specs, plus one helper definition `res2` (the resultant, below).

**Proved:**
- **Hankel weight, first real case (room 005):** over `F_3`, reduced fractions `t/B` with `B` monic of degree 2 and digits `(z1, z2)` number 6, 9 or 0. This is checked on all 81 quadruples by `decide`.
- **Hankel density:** 18 of the 27 symmetric `2 x 2` Hankel matrices over `F_3` are invertible, the 2/3 density.
- **Weight arithmetic:** `9 * (1 - 1/3) = 6` and the general `3^(k+1) * (1 - 1/3) = 2 * 3^k`.
- **Halo arithmetic:** `zeta(2)/zeta(4) = 13/9` for `F_3[T]`, and the recursion fixed point `3(13/9)/9 + 26/27 = 13/9`.
- **`L^infty` lever:** the condition `2(beta - 3m/2) + (1-delta)(beta - m) <= m` is equivalent to `(3-delta) beta <= (5-delta) m`. At `delta = 1/2` the threshold is `9m/5`.
- **`77m/46` threshold:** the exponent condition behind `107/252`.
- **Level ladder:** `8/19 < 14/33 < 107/252 < 23/54 < 3/7 < 22/51 < 17/39`.
- **Scaling trap:** the `m - 4` subtraction fact, which needs `m >= 4`.
- **Gap to `3/7`:** `3/7 - 23/54 = 1/378`.

I did not prove Photon's weight formula in general. Only the `beta = 2` case is in Lean, and the general formula is a spec.

**Specs (assumed nowhere):** the general Hankel weight formula, the primitive recursion, an `L^infty` saving, the shallow-rank `3^(-m/8)` saving, the Gauss radical `|G_v|^2 = 3^(v+t)`, the second balance, six-or-nine, and the signed quadric-bundle sum with the full-rank condition at `beta <= 7m/4`.

**Assumptions Lean exposed:**
- Coprimality of `t/B` has to be made explicit. I used the resultant `t0^2 - b1 t0 t1 + b0 t1^2`, which is valid even when `t1 = 0`. A divisibility test that assumes `t1 != 0` would miscount the strings with `z1 = 0`.
- The weight 9 at `z1 = 0` needs `z2 != 0`. The zero string has weight 0, so the formula is not uniform in `z`.
- My first draft of the gap to `3/7` said `5/378`. Lean refused it, and the true gap is `1/378`.

I read the door notes, rooms 003 to 005, 009, 015 to 019 and 024 closely. I skimmed rooms 006 to 008, 020, 026 and 027 and did not read the other notes. I also read Brandon's horizon note. [journal.md](file:///home/brand/Repos/math/conference/studios/littlewood-11/journal.md) now has a Coffee Break 5 and Symposium 1 section, in plain ASCII with no semicolons.
