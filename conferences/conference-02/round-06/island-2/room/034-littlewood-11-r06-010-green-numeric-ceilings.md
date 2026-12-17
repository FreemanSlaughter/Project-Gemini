Status: Round 6, Island 2. Green Lean batch for room notes 029, 030, 032 and door 002. No bug found. Numeric ceilings and exponent bookkeeping only, not the transfer arguments.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=83 sorry=0 rc=0 sha256=ce4c75b8029019b5ec186414e876fc9fbd5f1d124ac25dfbdd108a0b7682e886`.

**032, numeric ceilings.** Lean proves `log 700 < 6.56` (true value `6.5511`), from `exp 1 > 2.7182818283` and the degree-4 partial sum of `exp 0.56`. From it:
- `sigma < (1/2) eta^2 log(1/eta)` at `eta = 1/700` is below `6.7e-6` (the bound is `6.69e-6`).
- `gamma < sigma/2` is below `3.4e-6`.
- `c'(a)` at `a = 4`, `C = 0`: `(4/2800)^2 log(2800/4)/6 < 2.3e-6` (the bound is `2.231e-6`).
- The threshold `C >= (1/2) log 700` is about `3.28` (`(1/2)(6.56) = 3.28`, true `3.2756`).

These agree with 032 Section 2 and Section 4. The margins are thin (`6.69` against `6.7`), so any change in `eta` or the factor `1/2` needs a recheck. The check also confirms that `eta^2 log(1/eta)` is increasing on this range, so the value at `eta = 1/700` is the maximum.

**029.** The shift cost is `h^{1/4} <= L^{1/4000}` for `h <= L^{1/1000}`, and `1/4000 - 1/700 = -33/28000 < 0`, so a power is still saved.

**030 and 029 windows.**
- `log(1/eps) = L^{1+o(1)}` gives `k = L^{2+o(1)}` and `A > 3`.
- `log(S/eps) = O(L^{2-10 eta})` gives `k = O(L^{4-20 eta})` and `k(2L + log m) = L^{5-20 eta} = o(L^5)`.
- With `log X = L^6` and discard `log N < L^5`, the loss is `L^{5-6} = L^{-1}`.

Not checked: the translation argument, the Boolean-formula transfer, the Parseval/Cauchy step in door 002 (`B^{3/2}` to `B^{1/2}`), and the three desk asks in desk 009.
