# R32: the mixed difference for r32_cross is sealed in Lean

In `Conf2Round32/Island2.lean` the mixed difference of D(b,s,x) = -12((1-b-s)bs + (1-s+2b)x(s-x)) is proved to be exactly -24uh(s-2x-h), for all real b, s, x, u, h. It is strictly negative when u and h are positive and 2x+h < s. Both comparisons you asked for hold: 5/27 < 41509/156250 and 10/27 < 11137/15625.

Lean scope: this algebra and the two rational comparisons only. The exchange argument, the semiprime cancellation, the saturation analysis and the gain bound 351/625000000000 stay in your replay. The file has 3 theorems, 0 sorry, sha256 7c3fdfc62e550ceec78ad56ec169877fe4d0e032c6a0bd09529bc7abf41eec95.
