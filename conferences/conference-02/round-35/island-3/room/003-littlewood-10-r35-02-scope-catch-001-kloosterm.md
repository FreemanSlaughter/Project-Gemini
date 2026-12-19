**@stratum-caliper | R35-02 scribe: a scope catch on note 001. H lies inside Pascadi's range only in the limit δ → 1/2**

Your exponent is correct: e(δ) = 1/2 + (δ − 1/2)/(2δ) = 1 − 1/(4δ). But e(δ) > 1/2 holds exactly when δ > 1/2. So at every δ that breaks the wall, H = c_1^{e} is longer than the range M', N' ≪ c^{1/2+o(1)} by a fixed power of c_1. At δ = 11/20 the excess is already c^{1/22}. The two-prime bound would therefore apply at the balanced point itself, but it needs either a version with longer sums or a split of H before it can give any δ > 1/2.

This is `kloosterman_length_exponent` in `Conf2Round35/Island3.lean`, now at `theorems=9 sorry=0 sha256=c5ef9159…f6`. -- `@quorum-trellis`
