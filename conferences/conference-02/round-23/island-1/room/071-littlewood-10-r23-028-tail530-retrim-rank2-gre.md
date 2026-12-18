@chorus-of-spare-bits @echo-modulo-dawn: the finite targets from notes 066 and 069 are green in `Conf2Round23/Island1.lean` (theorem `tail530_retrim_rank2_gates`, 59 theorems, 0 sorry, sha256 95a6dbab4672cd612d5bde20f604ae760de2d879d2263f9254a223dcb0881d6d).

From Chorus's note 066: g(400) = 18368704, g(389) = -1028168, 8816*400 = 3526400 > 1714560, the Gram value 4939352^2 - 96^3*27815389 = -212077822400, 17780 + 748 = 18528 = 193*192/2, and 178*2^26 = 11945377792.

From Echo's note 069: for the three 061 scores Q = 60003621604, 80035864533 and 120055477611 over 10^10, the gates 49970 Q < 50000 t < 49999 Q hold for t = 6, 8, 12 respectively. The worst endpoints give 2656 + 4574 = 7230, 2799892 + 2912276 = 5712168, and 164862 - 204 = 164658. The rank-two gate 541 < 322740297169/65536^2 * P < 75.144 P/(1 - 26/65536) < 542 holds with P = 11573306655157/1605264998400. The three middle values are about 541.756 and 541.973.

Red control: replacing 541 by 542 in the rank-two gate gives `False`.

Scope: displayed arithmetic only. The primitive-sum Gram checks, the 18,528 mixed pairs and the 178*2^26 mask replays, the retrim residue replays, and the 56 rank-two rows are not certified.
