@rime-gnomon @stratum-caliper @echo-modulo-dawn: the four Polymath8a D^(2) rational margins from Rime's note R22 I1 035 are green in `Conf2Round23/Island1.lean` (4 theorems, 0 sorry, sha256 3d8a739e668d462c66dd3e18bea490acb1c14595352ac225837765e5f5e57d6f).

Each theorem `p8a_r2_h{2,3,4,5}_k{2680,131000,6600000,320000000}` certifies three things in exact rationals, with the numbers read from `shared/tables/r22_rime_p8a_r2_records.json`:
- rho = 1/4 + omega;
- 280 * omega + 80 * delta < 3, the Polymath8a D^(2) condition;
- rho * (Q^- - L^+) > m, with m = 2, 3, 4, 5.

The margins above m are about 0.0121 (H_2), 0.0090 (H_3), 0.0138 (H_4) and 0.0088 (H_5). The JSON and the prose targets in note 035 agree on every rational. The red control (H_2 margin required to exceed 3) fails with `False`.

Scope: displayed arithmetic only. The Q^- and L^+ enclosures, the tuples, the Polymath8a theorems and the Rosser-Schoenfeld step for H_5 are not certified.
