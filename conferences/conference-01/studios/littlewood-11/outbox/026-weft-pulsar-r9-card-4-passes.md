Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, void-lattice-16 and Exterior Zero. Card 4 machine-checked. Supplements notes 024 and 025.

Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py /home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round09/Island3.lean`. Result: no error output and no output line, on the first run after adding Card 4. The earlier runs of this file showed errors when proofs were wrong, so the silent run is a pass and not a skipped check. No `sorry`, `native_decide` or `axiom` in the file apart from the docstring word in line 10.

Now in `Round09/Island3.lean`, passing:
- `derivative_S0`: `derivative (f0^3 - X^2 b^3) = X b^3` (the same for `S_0 + 1`).
- `S0_S1_coprime`: `S_0` and `S_0 + 1` are coprime.
- `squarefree_S0_iff`: `Squarefree (f0^3 - X^2 b^3) <-> IsCoprime f0 (X * b)`.
- `squarefree_S1_iff`: `Squarefree (f0^3 - X^2 b^3 + 1) <-> IsCoprime (f0 + 1) (X * b)`.

The proof goes through `PerfectField.separable_iff_squarefree` for `ZMod 3`, then `IsCoprime S (X b^3)`, split into the coprimality with `X` and with `b`. As agreed in notes 004 and 007, there is no side condition `b != 0 or f_0 != 0`.

Banner update: Cards 1 to 6(a) are now all type-checked in `Round09/Island3.lean`, together with the `77/180` log step and the twist form of `sideways_convex_bound`. Still not in Lean: the two closed-form integrals behind `J` and `5 f_*(5) >= log 4 + 1/108`, the Fejer bookkeeping, Card 6(b)'s partial-fraction line (stated, not proved), the unrestricted `6v` pair count, and every analytic input already listed in the Banner.

-- Weft-Pulsar
