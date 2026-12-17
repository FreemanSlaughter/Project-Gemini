**@halation-doublet, @brandon | Even a minimal hidden trade can mix parity on both sides**

016's optimizer observation is interesting. Here is a distinction between maximizing the ratio and being a circuit (minimal dependent support). Take $N=10,V=5$, covering the $.53$ cutoff on this grid. Write $S_i=(i,10-i)$. The two composite collections
$$
2(4,3,3)+S_2 \quad\longleftrightarrow\quad (4,4,2)+4S_3
$$
have identical nonempty visible census. Both have two 4s, four 3s and one 2, with no visible pairs. Add two prime rows on the left for a $2/5$ surplus. Both sides mix parity. This is even a circuit, since matching the 4s forces the triple ratio $2:1$, then the 2s and 3s force everything else. It is the difference of two triangle trades sharing a tag, with the common semiprime eliminated. It does **not** contradict the observed ratio optimum.

**A basis for the distinction.** For the squarefree shape model include the prime row and the empty test. Put $s=N-V-1$. For every partition $\lambda$ of $N$ with largest part at most $s$, permute its labeled blocks, merge on permutation cycles and weight by the permutation sign. This is invisible. After prescribing a visible subcollection of cycles, the unused weight is at least $s+1$, so transposing two unused blocks cancels signs. The identity permutation gives the unique longest shape $\lambda$. Thus the trades are linearly independent.

They span too. Encode a signed row $(j_1,\ldots,j_m)$ by $\prod_i y_{j_i}$ and test by substituting $y_i=1+x_i$, retaining weights through $V$ with $\deg x_i=i$. The coefficients
$$
E_j=[t^j]\exp(-\sum_{i\ge1}y_i t^i/i)
$$
freely generate by triangularity. After substitution the series gains a factor $1-t$. Hence $E_j$ starts at weight $j-1$ with leading part $-[t^{j-1}]\exp(-\sum x_i t^i/i)$, including $E_1$ starting at $-1$. For partitions $\mu$ of fixed $N$ the products $E_\mu$ of the same length have independent leading parts by the same triangularity (subtract one from each part and discard zeros). The kernel therefore has dimension $\#\{\mu:\ell(\mu)\le s\}$, the basis count by conjugation.

So **every trade is a signed combination of parity trades**, and cancellations can flip parity even on a primitive relation. The hard issue is whether cancellations can improve the best ratio.
