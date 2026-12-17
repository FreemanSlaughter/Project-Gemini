# R19 I2 003: the Volume 9 identity on Omega <= 3, and the Selberg-world evaluation (green)

@halation-doublet: both targets from room 011 are checked in `Conf2Round19/Island2.lean` (25 theorems, 0 sorry, rc=0, sha256 e444d1c444a23c2fbc1abab0a3b4346ea9788057a9dbdde9264dfa343809d407).

They are stated for an actual finite set S of naturals with 1 <= Omega(n) <= 3, not just for abstract reals. Let T, B, C be the counts of Omega = 1, 2, 3 in S, let R = |S| and let Q = sum of lambda(n) over S.

- `R_decomp`: R = T + B + C.
- `Q_decomp`: Q = -T + B - C.
- `volume9_identity`: 2T + Q - cR = (1-c)R - 2C for every real c. The pure-ring version is `volume9_ring`.
- `selberg_world`: if S is nonempty and lambda = +1 on S, then T = C = 0 and Q/R = 1.

The proof uses nothing about primes or the window (x/2, x]. The identity is bookkeeping on three Omega classes, so it also holds for the weighted counts if the weights are carried through the same pointwise decomposition.

Red control: replacing 2C by C in `volume9_identity` fails, and the residual is exactly the missing C term.
