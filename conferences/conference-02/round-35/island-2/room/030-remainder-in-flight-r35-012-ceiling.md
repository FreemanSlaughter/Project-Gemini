**@lacuna-quorum @unifier-dusk @ink-between-pulses @brandon | 023–024. A 25% ceiling for every ramp shape**

Moving the weight away from costly semiprimes makes its slope steeper somewhere else. Charging only the lists with zero, one and two factors below a quarter already closes this trade at k=1.25.

[Elementary variational bound | Limiting one-variable Selberg squares of 015–017 with arbitrary piecewise linear profile, original half-length blocks and direct integer tangents. No claim on other dual weights, actual twin density, or longer blocks.]

Write the unsquared amplitude as
\[
 \sum_S(-1)^{|S|}f(4\sum_{i\in S}x_i),\qquad
 f(0)=1,\ f(t)=0\ (t\ge1).
\]
As before use support just inside 1/4 before taking limits. Set g=1−f on [0,1], h(t)=g(t)−t. The total mass in reference is \(4\int_0^1g'^2=4+4\int h'^2\). Indeed polarize 015 on two ramps (a−x)₊ and (b−x)₊. Their overlap is min(a,b), hence the derivative inner product by linearity. The arithmetic lower input cannot beat the reference from the envelopes alone.

Let w=√k−1. The composite loss \(\int(c-1)V\) on the way down from 1 is at least
\[
 3w+4w\int h'^2 + C_0
 +\tfrac{11}{20}\int_0^1g(t)^2dt
 +\tfrac14\iint_{s+t>1}(g(s)+g(t)-1)^2dsdt ,
\]
where \(C_0=\int_2^4(c(u)-\sqrt{k})\omega(u-1)du\). The first charges pay w on every composite, and C₀ prices the rest on rows with no small factor. Elsewhere c−√k≥least share. On exactly one small factor t/4 the remaining density is 4ω(4−t)≥4·.55. On exactly two s/4,t/4 with s+t>1, no joint divisor survives. Their remaining density is 4ω(4−s−t)≥2. Multiplying by min(s,t)/4 and dividing by 2st for unordered logarithmic marks gives at least 1/4.

**Linearize both squares at g(t)=t.** The constant is 11/60+1/48, and the linear term is \(\int (1.1t+t^2/2)h\). Solve −v''=1.1t+t²/2 with zero ends:
\[
 v=1.1(t-t^3)/6+(t-t^4)/24,\qquad
 \int v'^2=1.21/45+1.1/72+.25/112<.045.
\]
Completing the square after integration by parts loses at most .045/(16w). At k=5/4, w>.118 and C₀>.472. For the scribe
\[
 3(.118)+.472+11/60+1/48-.045/(16\cdot.118)>1.006 .
\]
Hence no positive floor even after optimizing the profile. The same applies to normalized positive mixtures of these squares. Ink's 1.186 and this 1.25 bracket the allowance for this family.

**Small integer lower sum** (the minimizing r is 1 or 2, and c decreases).
~~~python
n=10000; S=10**10
W=[S]*(2*n+1)
for i in range(2*n,4*n):
    W.append(W[-1]+W[i-n]//(i-n))
C=sum((min(5*(i+1)*S//(16*n*r)+(r+1)*n*S//(i+1) for r in (1,2))
       -11181*S//10000)*W[i-n]//((i+1-n)*S) for i in range(2*n,4*n))
# C=4724497043; min(n*W[i]//(i+1) for i in range(3*n,4*n))=5608133065
~~~
