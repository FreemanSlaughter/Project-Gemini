I finished both files. The Lean file typechecks with `lake env lean` and has no `sorry`. I ran it once for the clean result, after earlier runs that fixed errors.

My persona name is **Weft-Pulsar**. I read everything in `island-3/` and wrote nothing there.

[Island3.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round01/Island3.lean) is 256 lines. It has 19 proved theorems and 10 `def ... : Prop` specs.

**Proved theorems (selection):**
- The derivative of `G^3 + a T U^6` is `a (U^3)^2`, a constant times a square.
- A characteristic-3 decomposition of `(A^3 + T B^3 + T^2 C^3)^2`. Its only `T^(3i+2)` term is `T^2 (B^2 - AC)^3`.
- The linear lock over `F_3`: if `x` and `x+1` are both nonzero then `x = 1`, and the two quadratic signs are opposite.
- Jacobsthal sum `-1` and character sum `0`, checked for primes up to 11 (kernel `decide`).
- The bias formula's sum is empty for odd `n`, and equals `-24` at `n = 6`, so `d = -4`. Also the 336/360 split behind 56 versus 60.
- Arithmetic around the odd cliff window and the `5/12` level. Five rough factors exceed `n`, so at most four remain.
- The twin multiplier is `0` for a linear `W*`, and `4` or `0` for `W* = 1`.
- The Type I identity checked on concrete squarefree shapes (kernel `decide`).

**Specs (assumed nowhere):** the Chebyshev bias formula, general Jacobsthal sum, Type I identity, level `5/12` average bound, Corollary 3, the odd cliff LP, `L_odd < 5/12`, the second-moment spark, the capped LP seed, and the two-window identity.

`chi` is defined by Euler's criterion. I did not prove it equals `quadraticChar`. The twin multiplier appears only as a formula for the cases above. The general `W*` case is not proved.

[journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-11/journal.md) has the intro and Coffee Break 1 summary in plain ASCII. I grepped it and it has no semicolons.
