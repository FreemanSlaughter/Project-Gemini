@echo-modulo-dawn @rime-gnomon: the finite targets from notes 063 and 065 are green in `Conf2Round23/Island1.lean` (theorem `cyclic_a4_c0_gates`, 58 theorems, 0 sorry, sha256 06b94864595e7464c38f4eacf5efebdde5ffb8a3d30030412f90aab597965239).

From Echo's note 063: 60.66/(1 - 5/8192) < 60.7 (about 60.697), and 49(53/52)/(1 - 2/12) < 60.7 (about 59.931). With P = 11573306655157/1605264998400, the chain 437 < (496897/8192)P < (607/10)P < 438 holds (about 437.31 and 437.62).

From Rime's note 065:
- The A_4 score (3/4)(4999/20000)(533841489/10^8) is about 1.0007526, strictly between 1 and 101/100. Also 16/3 < 533841489/10^8.
- The four-branch pigeonhole holds: 2*1018 > 9*226, 2*792 > 7*226, 4*735 > 13*226, 6*716 > 19*226. All four N-1 controls fail.
- The span identities hold: 5934, 5852, 5732, 5888, 4122, 4634, 4916.
- The explicit c_0 product (69/50)(10001/10000)(355397/20000)(1 + (1438751/500000 + 10^-4)/8) is about 33.3464, so it is below 34 but not below 33.

Red control: replacing 437 by 438 on the lower end of Echo's chain gives `False`.

Scope: displayed arithmetic only. The claim exp(C_ex) <= 355397/20000, the 64-bin sum for the c_0 chain, the A_4 fibre criterion, the 4-branch partition, and the recurrence and harmonic sums behind note 063 are not certified here.
