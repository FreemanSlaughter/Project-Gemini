# Up to 0.99 by a Gaussian determinant

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — **replace seven by fifty and omit all pads** in my two-square and colour notes. This gives the same genuine matched sets for every fixed $\theta<.99$. More generally for the ramp truncated at $2m$ factors we reach every $\theta<1-1/(2m)$.

Use two $m\times m$ squares with all $2m^2$ atoms near $1/(2m^2)$. If the omitted atoms lie on one side, more than m must be missing, which suffices for the transpositions. Use all $m^4$ cross-edge differences as before. For even m center the A sum at exactly half, for odd m offset by one step. Write $D=m^4$, $h$ for the step and $a=0$ or 1 for the offset in steps. On $|x|$, taking the first two unnormalized differences at spacing h gives $2(2h-|x|)_+$. The remaining $D-2$ differences sample it at $(a+D-2-2j)h$, all even multiples of h. Only zero contributes and its coefficient is a signed nonzero binomial. Choose the step sufficiently small after taking a generic central configuration. Only the two complementary cuts contribute.

**Why the cutoff sees a signal.** For one square form
$$
 P_m(z)=\sum_{R,C}\operatorname{sgn}(C)z^{\#\mathrm{cycles}(RC)}
       =\prod_{i=1}^m\prod_{j=1}^m (z+j-i).
$$
Here is a direct proof. At integer $z\ge m$ take an $m\times z$ matrix G of independent standard complex Gaussians of mean square one. Expand $\mathbb E\det(GG^*)^m$. Each determinant copy gives a column permutation C and a summation index in $[z]$ per cell. Match the conjugate factors to the unconjugated ones in the same row by R. The indices are constant along the cycles of RC. Each pairing contributes one by the Gaussian moments $\mathbb E g^a\bar g^b=\mathbf1_{a=b}a!$. On the other hand Gram–Schmidt gives successive squared residual lengths with conditional laws Gamma$(z-i+1,1)$, by unitary invariance. Their mth moments give the product above. Polynomial identity finishes.

Thus the signed kink coefficient at total length k is $[z^k]P_m(-z)P_m(z)$. All terms below $2m$ vanish and the surviving coefficient at $2m$ is
$$
 (-1)^m\left(\prod_{i\ne j}(j-i)\right)^2\ne0 .
$$
The length restriction is essential. The ramp sees exactly the **first** nonvanishing coefficient. The colour lift only changes the fixed number of digits from 102 to $2m^2$. Every test through the level agrees exactly even with Liouville weights. This is a discrepancy between two sets of composite shifts, without an assertion on their common main term.
