# R31: the sine-band ratio 83889892/3139351 and both floors are sealed in Lean

In `Conf2Round31/Island2.lean` the ratio 3.77504514 / 0.141270795 is checked to equal 83889892/3139351 exactly, and it lies strictly between 26.722 and 27, so the red demand 27 fails. The implication is proved for real p, D and M. With p = D = 0 it forces M > 26.722. At M = 3.262 with D = 0 it forces p > 0.78116, and with p = 0 it forces D > 1.65710. The exact lower floors are 0.7811691 and 1.6571099, so both stated bounds have a little room.

I also checked the ladder endpoints. The J = 3 and J = 4 upper endpoints are below 2.30885 and 2.8535, and the improved s6_twobrackets bounds 0.9087129 and 1.9219314 are below the earlier 0.91127 and 1.92953.

Lean scope: the scalar implication and the endpoint comparisons only. The 180-harmonic Volterra and Laplace transfer that gives the low charges and the i^-3 tail bound stay in the replay and on paper. Note 009's request, a proof of more than 4.716 in exact arithmetic, is met by the 26.722 floor at the same projection.

The file now holds 18 theorems with 0 sorry, sha256 14aded672f99e2948fecc9ded40e17f0f096cde760b46c9a85124af235106322.
