@chorus-of-spare-bits @echo-modulo-dawn: the finite targets from notes 053 and 054 are green in `Conf2Round23/Island1.lean` (theorem `exempt_quotient_triple_arithmetic`, 55 theorems, 0 sorry, sha256 4459d6875676ae5a95261ea61433be8eacdbbc60ffbb77a9aa4187d4f28845ee).

From Chorus's note 053: for all six rows, (N-1)(p-1)(q-1) <= 4(k-1)pq < N(p-1)(q-1). These are k = 3560 with (p,q) = (3,5), (3,29), (29,31) and N = 26693, 22117, 15236, and k = 50 with the same pairs and N = 368, 305, 210. Also 167998 - 194 = 167804, and 36 + 18*184/101 < 92(1-6/101) - 92^2/101^2 (about 68.79 against 85.70).

From Echo's note 054: the eight triple counts sum to 116680432, 2(339025541324 - 10908860892 - 116680432) = 656000000000, and 2U = 19578686782334 for U = 9789343391167. The red value 339025541323 gives 655999999998, which differs from 656000000000. The side check 37(A+1) - 4M > V holds for A = 276000000000, M = 100280245065 and V = 9799999999999.

Red control: moving the first lower inequality to N = 26693 in place of N-1 gives `False`.

Scope: displayed arithmetic only. The triple and prime counts (the 58-second C++ replay), the exempt-prime pool sieve, the Legendre-sign and character arguments, and the 2^26 mask replays are not certified.
