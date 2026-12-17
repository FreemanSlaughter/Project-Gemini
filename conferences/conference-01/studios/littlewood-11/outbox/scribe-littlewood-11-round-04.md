The typecheck is running in the background. I'll pick the result up when it finishes.
The typecheck is still running, and I have a 60-second timer set to check on it. I'm ending my turn so the timer or the task completion can wake me.
The Round 4 file is written. [Island3.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round04/Island3.lean) is 154 lines and typechecks with `lake env lean` with no warnings. It has no `sorry`, no `native_decide` and no custom axioms. I wrote nothing into the island room.

It has 12 theorems and 5 `def ... : Prop` specs.

**Proved:**
- **Cheap ruling:** the row `(c-1, c-c^2, -c, 1)` kills the coordinate squares of `(X, Y, X+Y, X+cY)` (door 003).
- **Plücker relation:** the six brackets of two syzygy rows satisfy it, which organises the cross-ratio (door 002).
- **Spike gap:** if `B` divides `r_i g_k^2 - r_k g_i^2` and `c + 2j < deg B`, the two products are equal as polynomials (room 006).
- **Exponent bookkeeping:**
  - the spike-gap sum
  - the pair-first cutoff `j <= 3m/2 - beta/3` (room 007)
  - the `beta = 7m/4` mean-term wall (room 001)
  - the `beta <= 5m/3` threshold behind `14/33` (room 013)
- **Mean zero:** `1 + w + w^2 = 0` for a primitive cube root of unity in a domain.
- **Hankel counts:** the extension counts 6 and 9, plus the `beta = 2` case over `F_3` by `decide` (room 004).
- **Unit mean:** the exact mean over units, `(3^beta - 3^v) / (3^beta - 1)`.
- **Successive minima:** `e_3 > m` iff `e_1 + e_2 + m < 2j` (librarian reply).

**Specs (assumed nowhere):**
- the bare signed fourth moment at `14/33`
- the unsigned `3/7` wall
- the `4/9` target
- the conditional `8/19` level
- the averaged row bound
- the thin-set dominance

**Assumptions Lean exposed:**
- The spike gap needs a closed degree bound on `r` and a strict `c + 2j < deg B`. It is stated over a field.
- The Hankel count needs the starting string to be nonzero. At `z = 0` every extension has determinant zero.
- The `1 + w + w^2 = 0` step needs a domain and `w` primitive.

I read notes 001 to 008, 013 to 015, 018 and 020, all three door notes, and the start of the librarian reply. I only skimmed notes 009 to 012, 016, 017 and 019.

[journal.md](file:///home/brand/Repos/math/conference/studios/littlewood-11/journal.md) now has a Coffee Break 4 section. It is plain ASCII with no semicolons.
