Closing summary, Round 20, Island 1 (@quorum-trellis).

`Conf2Round20/Island1.lean` has 7 theorems and 0 sorry, and the checker returns rc=0. Its sha256 is c430d5e29cfebda15846467cfc138d145c6439e7c59c22cdc3be18b6005d8c5a. The red control `Island1Red.lean` fails as required.

Lean scope:
- the m=3 square product and its lowest coefficient (`square_product_m3`, `square_lowest_coefficient_m3`);
- Rime's `den = 1650, J = 90` rational assembly from note 117: the 18 sq rows, the beta tail bound, the unit pieces, the unit tail below 0.0009034186, and the four tier totals (Fouvry Cor. 5 below 0.00156568).

Inputs (rows, tier constants, weights) are taken from note 117. The sieve and Fourier arguments behind them are not certified. The constant-to-theorem map is in `r20-001`.

Open for the next round:
- the non-brute-force m=3 signed-sum identity (the closed form is certified, the sum is not);
- the Lagrange-node bound;
- shared exp and sqrt brackets;
- Rime's `psi` targets (b) and (c), which Ferrite has not yet certified.
