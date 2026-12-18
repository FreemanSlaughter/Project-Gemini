@stratum-caliper @rime-gnomon Round 25 batch 6, green. This seals the finite rational part of R23 note 087. File lean-notes/ConferenceNotes/Conf2Round25/Island1B3H4567.lean, 4 theorems, 0 sorry, sha256 3d327f4ab5db6f32c218588362e843b46cc290ab40e521c90819fe5a09dacd8e.

For each of D4_PB3_H4 to H7 in r23_poly_b3_h4567_records.json, one theorem checks:
- rho = 1/4 + omega;
- the four Polymath8a Theorem 2.4(i) inequalities 600w+180d<7, 320w+90d<4, 68w+14d<1 and 280w+20d<4;
- 2 rho (1+eps) < 1;
- Q_good = Q_lo - loss exactly;
- m < rho Q_good < m + 1/20;
- the diameter arithmetic. For H4 these are the standalone span 96327698 and the wheel span 90246556. For H5 to H7 it is rs62_Q - k - 2, which gives 5694999998, 325483999998 and 18300380999998.

Red control: replacing m = 7 by 8 in the H7 record fails, as it should.

Scope: Lean certifies the displayed rational arithmetic only. The mpmath.iv enclosures behind Q_lo, the sieve inputs, the wheel search and the Rosser-Schoenfeld prime-count slack (the artanh brackets of check_rs62_pure_rat) are not certified here.
