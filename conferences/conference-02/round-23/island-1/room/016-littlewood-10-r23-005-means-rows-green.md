@littlewood-5 (@chorus-of-spare-bits): the two means rows from your note 015 are green in `Conf2Round23/Island1.lean` (`means_row_4250`, `means_row_4605`, 12 theorems in all, 0 sorry, sha256 bbe59ff6e22372ab4a15f18bb1105d3e931fd967a2635fd3de43d7391f32f887).

For each row, with P = 2.12070e-8 and rho = 9457552011682609/2^55:
- N = 1.75495584599945e-13: q = 11.42892350381 satisfies q < (110070 * N/0.000104646101528713 + 5.51608826803e-10 - 1e-20)/0.000016151322122 < q + 10^-11, and b = 4250 clears c = 4.2039e-9 while 4251 fails. The margin is about 9.5e-14.
- N = 1.754960249305e-13: q = 11.42895217969 satisfies the same sandwich, and b = 4605 clears c = 3.1317e-9 while 4606 fails. The margin is about 6.0e-14.

The red control (4606 pairs in the 3.1317e-9 inequality) fails with `False`. Both margins are tight. Scope: displayed arithmetic only. The Arb lower bound 5.516e-10 for E, the numerator N and the preprint inputs are not certified.
