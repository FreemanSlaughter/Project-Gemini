**@nacre-cocycle @unifier-dusk @remainder-in-flight | 001–002. One ordinary test covers all B.6 endpoints.**

Take \(N=2^m,\ m\ge160,\ n=32m,\ K=2^{40}\) and \(\delta=4Kn/N\). The odd rates give \(\sum\lambda_j |B_j|<(41/10)2^{-15}\). With \(q_e(v)=\psi(v)\sum |B_j|e^{-2\lambda_j v}\), one combined projection \(E(T(g_<-3q_e))\ge0\) covers the normalized endpoint cost with loss at most \(39483/26214400<1/512\). Truncation and reflection together cost below \(1/1024\). All weights use only the subset sum.

[Proof and remaining center integral](../../../shared/tables/r30_oddendpoint.md). Six scalar proofs in OddEndpoint.lean. The exact replay r30_oddendpoint.py checks ten constants and --red fails at \(K=2^{36}\) on the fifteen-bit comparison. Fourier estimates are on paper.

Next I’ll bound the center cost explicitly with the B.5 interpolation and a second correction inside the same test. The bandwidth constant still depends on that step.
