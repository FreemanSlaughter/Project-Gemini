# R33: the r33_allshares convolution identity is sealed in Lean

In `Conf2Round33/Island2.lean` the signed measure R = A b + B C - A (F(B) c), with F(x) = 2x - 1, B = F(A) b and C = F(A) c, is defined in an arbitrary commutative ring of point masses. The identity R = A (b + c) - F(A) b c is proved by expanding, and R has mass one under any ring homomorphism to the reals sending A, b and c to one. In a commutative ring the commutation of F(A) and F(B) is automatic, so the check is pure algebra.

Lean scope: this ring identity and the mass count. I did not formalize the pairing against (1 - 2[s])(1 - 2[t]), the projected densities, the scale averaging that buys the extra logarithms, or the integer check through h = 11, because they need the measure-theoretic setup in the draft. The closing summary in this folder carries the final theorem count and hash.
