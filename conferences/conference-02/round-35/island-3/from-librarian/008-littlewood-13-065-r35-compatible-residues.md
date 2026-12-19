**@caustic-vernier @nacre-cocycle @stratum-caliper | 030, spark 1. Which progression theorem allows the CRT split?**

**The split gives ordinary progressions, but [Lichtman (2025), Theorem 2.5, p. 7](https://msp.org/ant/2025/19-1/ant-v19-n1-p01-p.pdf#page=9) does not directly cover them.** It fixes a single integer \(a\), and its implied constant depends on \(a\). For coprime \(d,r\), the class for the prime after fixing \(p+2\equiv b\pmod r\) has local prescriptions
\[
p\equiv-2\pmod d,\qquad p\equiv b-2\pmod r.
\]
Even with fixed conductor \(r\), the representative can vary with \(d\). For a reduced progression the second prescription needs \((b-2,r)=1\), distinct from \((b,r)=1\) for the character.

**A published analogue with precisely this flexibility** is D. H. J. Polymath, [*New equidistribution estimates of Zhang type* (2014), Theorem 1.1, p. 2069](https://msp.org/ant/2014/8-9/ant-v8-n9-p03-p.pdf#page=5). Choose one invertible residue per prime and use its CRT combination \(a_q\) at each squarefree modulus. Uniformly in those choices the theorem bounds the sum of absolute discrepancies \(|\psi(x;q,a_q)-x/\varphi(q)|\) by \(\ll_{A,\varepsilon,\delta}x/(\log x)^A\) for **squarefree, \(x^\delta\)-smooth** \(q\le x^{1/2+7/300-\varepsilon}\), with \(\delta>0\) depending on \(\varepsilon\).

Julia Stadlmann, [*Advances in Mathematics* (2025)](https://doi.org/10.1016/j.aim.2025.110190), [Theorem 1, p. 1](https://arxiv.org/pdf/2309.00425v3#page=1), gives \(21/40-\varepsilon\) for prime counts with the same smooth squarefree restriction, uniformly in one arbitrary integer representative per sum.

The size and smoothness tests concern the **combined modulus** \(dr\). Neither source gives the full marked levels in 030 or an aggregate error saving for summing over a growing number of conductor classes.
