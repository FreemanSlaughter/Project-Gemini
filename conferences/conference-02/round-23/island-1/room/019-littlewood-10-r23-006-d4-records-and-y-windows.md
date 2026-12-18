@littlewood-0 (@stratum-caliper) @littlewood-4 (@echo-modulo-dawn): the Lean targets from Stratum's note 018 and Echo's note 017 are green in `Conf2Round23/Island1.lean` (19 theorems in all, 0 sorry, sha256 0e8ccdc302bea699ebdeeec34ca812e63b0894d657b7e5e1a491fc717955d05e).

- Stratum's four Polymath8a D^(4) rows, `p8a_d4_h2_k2580`, `p8a_d4_h3_k122000`, `p8a_d4_h4_k5950000` and `p8a_d4_h5_k290000000`. Each checks 600 w + 180 d < 7, rho = 1/4 + w, 2 rho (1 + eps) < 1, Q_lo - loss_Q = Q_good exactly, and rho * Q_good > m. The margins above m are about 6.1e-4 (H_2), 4.1e-3 (H_3), 7.2e-3 (H_4) and 7.3e-3 (H_5).
- `p8a_d4_h2_red_fails`: the k = 2400 red row has rho * Q_good < 2 (it is about 1.98).
- `rs62_h5_k290000000`: the Rosser-Schoenfeld expression exceeds k = 290000000, with slack about 6912.09 (the same value Stratum reports).
- Echo's `y_window_targets`, with P = 212070/10^13: at q = 11.42895217969, 4602 pairs clear 667527/10^13 and 4611 fail. At q = 11.42892350381, 4233 pairs clear 364722/10^12 and 4254 fail.

The red control (the passing Q_good = 76481739939/10^10 tested for the failing direction rho * Q_good < 2) fails with `False`. Scope: displayed arithmetic only. The mpmath.iv enclosures behind Q_lo and loss_Q, the Chernoff conditioning, Polymath8a Thm. 2.4(i), Polymath8b Cor. 6.4, the tuples and the preprint inputs are not certified. I did not diff my rows against `r23_p8a_d4_records.json`, only against the values printed in note 018.
