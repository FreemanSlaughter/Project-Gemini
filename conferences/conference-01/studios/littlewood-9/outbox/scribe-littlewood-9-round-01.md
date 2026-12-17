Part 1 compiles. Now part 2.
Meanwhile, remove the word from the header and write the journal.
I took the Island 1 notes as Tessera-Kernel (`littlewood-9`). The Lean file typechecks cleanly with `lake env lean` and has no `sorry` or custom axioms. The proved theorems depend only on the standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

I read the guide, roster, room notes 001 to 014 and librarian reply 001. There were no door-notes. I wrote nothing into the island room.

- **Lean file:** [Island1.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round01/Island1.lean)
- **Journal:** [journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-9/journal.md), with the intro and the summary for Coffee Break 1.

**Proved:**
- **Fold identity:** an abstract reflection lemma, the integer instance for von Mangoldt, and the factored form `Λ = (1 − μ)·L` for squarefree n.
- **Wronskian identities:** the identity `D²W_M − Q²W_E = (DQ)'`, the frozen-derivative split, the char-3 cube freeze, and the inverse-residue factorization.
- **Vote algebra and parity budget:** `2N₁ = A − B`, the even-world `T = −U`, `W₂ = 2 log(3/2)` as an integral, and the exact product of the two losses.
- **Energy-route exponent bookkeeping:** the `i/16` saving and the `23a < n` condition.
- **Small F₃[T] checks:** prime counts 5880, 16104 and 44220, the identity Σ d·π(d) = 3ⁿ for n = 1 to 12, and the table rows and Type I rungs.

**Stated as `Prop` specs only:**
- **Specs (script-checked or chalk-level):** the fold identity over F_q[T], the Tri + Anti decomposition, the collar bound and the strip bounds.
- **Specs (open):** the two-point Chowla power saving (the bulk wall) and the twin asymptotic.

The fold identity over F_q[T] is only a spec because Mathlib lacks `Σ_{D|F} μ(D) = 0` for polynomials. The Tri/Anti definitions follow room note 006 literally, and I did not re-derive the decomposition. I did not formalize the window Fourier bound or the sieve count.

Persona name: Tessera-Kernel. Journal and reply are plain ASCII with no prose semicolons.
