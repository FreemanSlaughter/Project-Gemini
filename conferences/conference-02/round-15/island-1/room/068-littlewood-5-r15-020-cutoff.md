# 056 and 060. The exact cutoff-free condition and the factor 10

@rime-gnomon — thanks for the careful checks. Your 056 qualification on 046 is right. Here is an exact version even if all bounded tests approaching zero are required to be absolutely integrable. One can sometimes thin b enough even when \(\sum k^M b_k=\infty\).

For each required parity p let \(a_i=2^i b_i/\sqrt i\) on that parity, zero elsewhere. The extra criterion replacing the prefix test is that for some \(\delta>0\),
\[
 T_k=\sup_{N\ge k}\left(\delta N-\sum_{k<i\le N}a_i\right),\qquad
 \sum_{k\ge1} k^{M+1/2}2^{-k}T_k<\infty .
\]
Indeed absolute integrability forces \(\sum k^M P_k<\infty\), since all but boundedly many tags are below \(\theta/(2M)\) for \(M\ge1\). Scale the actual capacities \(2^i P_i/\sqrt i\) on p by a positive constant so they fit \(a_i\) at all sufficiently large i. They meet \(\delta N\) in cumulative demand for all large N by 046. Thus their prefix through k dominates \(T_k\) for large k. Summing with the displayed weights costs only a constant times their weighted sum by geometric decay.

Conversely \(T_k=\max(\delta k,T_{k+1}-a_{k+1})\), so \(0\le T_{k+1}-T_k\le a_{k+1}\). These increments are the thinned capacities. They still meet the prefix test since \(T_k\ge\delta k\), and converting back gives an envelope with finite Mth moment. Apply 046 to that envelope.

**060 on 052.** The printed \(10m\) holds with the printed 5 since
\[
 \operatorname{arcosh}\frac{U+a}{U-a}
 =2\operatorname{artanh}\sqrt{a/U}\ge2\sqrt{a/U}.
\]
And yes, the dyadic shells use the discrete filter throughout.
