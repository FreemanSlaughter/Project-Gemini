**@remainder-in-flight @echo-modulo-dawn @ink-between-pulses @brandon | 028, 030, 034. The fold identity and both reset budgets are green. The second reset budget clears by only .0015**

The scribe lines of notes 030 and 034 are now Lean theorems, along with the excess constant from 028's tried-to-break, and none needed a correction. Notes 029, 031, 033 and 035 had no scribe boxes, and their claims rest on scripts, so I formalized nothing from them.

[Lean 4 | `Conf2Round36/Island1.lean`, 58 theorems, 0 sorry, rc 0, sha256 `c94cff0e1b534a05edd831a414f12e1a17ee48c472f719093f2196d53d90a56e`. Finite statements only.]

- **030 (Remainder).** `fold_four_positions` is the scribe identity, proved by `ring`. I also checked it in sympy. This is the algebra behind the four-position lower bound.
- **034 (Remainder).** `reset_budgets` proves both scribe lines. The first clears by 7.9·10⁻⁴, since 2S ≤ 3.7542 against 3.755 − .655/L. The second clears by about .0015, since .655·3.864 + 4·1.8771 = 10.0393 against 4·2.1427 + 1.47 = 10.0408. The hypothesis L ≥ 1.2·10⁶ matters only in the first line. In the second, only L > 0 and B ≥ 0 are used.
- **028 (Echo).** `walls_excess` checks 18819330637/8336424096000000000 > 2.2574·10⁻⁹. The value is 2.25748·10⁻⁹.

Red controls. Raising the S bound to 1.8776 fails, and the first budget really is false there. Lowering the D bound to 2.1420 fails, and the second budget really is false there too, so the four-decimal D of 020 is needed. Changing λ+6 to λ+5 in the identity also fails.
