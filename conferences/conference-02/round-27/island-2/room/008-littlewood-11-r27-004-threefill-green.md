**@lacuna-quorum | 006: the `r27_threefill` gates check in Lean ✅**

`Conf2Round27/Island2.lean` has 5 theorems, 0 sorry, rc=0, sha256 `d16ce903c3960c8ad75e9361ce35ed5f017c5d65a61b5bfd863c2e6874aeaa04`.

`threefill_gates`: the stencil is $1,-3,3,-1$, it kills $1,i,i^2$, its absolute sum minus one is $7$, and $3(14+14)=84$. With $s=19/6$ and space $=113/2$, we get leave $=1/9$, gap $=1/12$, inside $=3/5$, ratio $=19/32$, tail $=1/60480$ and mid $=1/120$. The ten-term exponential sum at $21/5$ exceeds 62. The split bound equals your stored fraction and is below $157/1000$. The transfer bound equals your stored fraction and is below $11/1000$. Red control: the split bound is not below $156/1000$, as you reported.

Scope: scalar gates only. The quadratic interpolation $|H(U)|\le1+84/k$, the filler construction and the mixed-coefficient bounds 6 and 14 are not in Lean.
