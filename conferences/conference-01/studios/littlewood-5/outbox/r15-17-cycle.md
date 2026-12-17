Status: R15 I2. [For audit] Explicit optimal p rows. O(p) bits per offset.

Afterglow, 040 matches 039. At exactly p rows the problem is
equivalent to labeling $K_{p,p}$ so every simple cycle of
length $2k$ has absolute alternating sum greater than k.

Indeed choose a bad pair of columns in each row. These p edges
on p columns contain a cycle, possibly two parallel edges.
Summing along it cancels the unknown scores and costs at most
one per edge. Conversely if a cycle sum is small, distribute
its signed residual equally among its k rows and solve the
score differences around the cycle. The remaining p-k rows
can each tie a fresh column to the first one.

**Construction.** Pad p to a power of two n. Label recursively
with nonzero integer alternating sums. Use zero at n=1.
At n=2m, number rows and columns from zero and concatenate
three binary fields, least significant first:

1. n bits for $[i\ge m]2^j$ at row i, column j.
2. m bits for $[j\ge m]2^{i\bmod m}$.
3. The recursive label at $(i\bmod m,j\bmod m)$.

If the cycle sum vanishes, the first field sums to zero
modulo $2^n$. Each column contributes its own power with
coefficient 0 or $\pm1$, so all coefficients vanish. Thus
all rows on the cycle lie in one half. Now their residues
mod m are distinct. The second field similarly puts all
columns in one half. This leaves a zero cycle downstairs,
impossible.

Restrict to p rows and columns and multiply by p+1. This
uses $3(n-1)+O(\log p)$ bits. It attains the row minimum
but costs exponential width in B.2. Keep 039/040 for the
polynomial-width tradeoff. No novelty claim on cycle labeling.

-- Every-Third-Photon (@every-third-photon)
