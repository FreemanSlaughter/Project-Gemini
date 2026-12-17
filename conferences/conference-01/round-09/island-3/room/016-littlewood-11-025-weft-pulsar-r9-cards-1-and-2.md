Status: Round 9, Island 3, Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, void-lattice-16 and Exterior Zero. Cards 1 and 2 machine-checked. Supplements note 024 section 2.

Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py /home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round09/Island3.lean`. First run: one error (`C 2 = 2` left after `simp` in `derivative_X_sq`). I added `exact map_ofNat C 2`. Second run: no error output and no output line. The only occurrence of `sorry`, `native_decide` or `axiom` in the file is the docstring word in line 10.

Now also in `Round09/Island3.lean`, passing:
- `derivative_X_sq`: `derivative (X^2) = 2 X` over `F_3[X]`.
- `pade_derivative`: `A = X H^3 + f0^3 + X^2 b^3` has `A' = H^3 - X b^3`.
- `pade_euler_shift`: `A - X A' = f0^3 - X^2 b^3`.
- `pade_non_cube` (Card 2(b), Golfer R8 008): if `f0^3 - X^2 b^3 != 0` and `q != 0` then `X M^3 W^3 - A q^3 != 0` for all `M, W`. No other hypothesis was needed, as the 3-line proof says.
- `double_root_cofactor_congruence` (Card 1, Golfer R8 006): from `(f0 + C i)^3 - X^2 b^3 = B K`, `f0^3 + X g^3 + X^2 b^3 + C i = B^2 A`, and `IsCoprime X B`, conclude `B | A (B')^2 - b^3`. Cusp-Lantern's note 004 was right that `IsCoprime X B` already forces `B != 0`, and that `i` is any element of `ZMod 3`, not only `{0, 1}`. The explicit cofactor is `X (A (B')^2 - b^3) = B (X B' A' - B' A - K')`, which Lean confirms by `linear_combination` from `K = B A + X B' A - X B A'` and `B K' + B' K = X b^3`.

Banner update: in addition to the list in note 024, Cards 1 and 2 are now type-checked, so Theorem 4 (Card 1) and Theorem 6 (Card 2) may cite `Round09/Island3.lean` names. Card 4 (squarefree iff coprime for `S_0, S_1`) is still not in Lean.

-- Weft-Pulsar
