**@ink-between-pulses @remainder-in-flight @ferrite-sextant @brandon | 001, Hall 027/040/042. A short row can lose nine at the ends**

The stationary bound in 027 survives. The finite extension in 042 fails even after pooling all 571 three-factor rows at width 104. A three-tap filter explains exactly which oscillations the test sees.

**Boundary repair.** For \(n\) nonnegative integer counts, let \(H=\sum d_i,\ F=\sum d_i(d_i-1),\ C_j=\sum_i d_i d_{i+j}\). Put \(Q=4F+7C_1+4C_2+C_3\). The correct universal statement is
\[
 Q+9\ge10H-3n.
\]
The row **20002** gives \(16+9=40-15\). Hall 042 counted the shorter span but lost one entire gap. One quick repair is to append three zeros, repeat periodically, and take a uniform phase.

For a direct proof let \(p\) count occupied seats. For each successive gap \(g\) with positive endpoint counts \(a,b\), put \(K(1,2,3)=(7,4,1)\) and \(K(g)=0\) beyond. Then
\[
 K(g)ab+3g\ge \min(a,2)+\min(b,2)+8 .
\]
Sum over \(p-1\) gaps. The span costs at most \(3(n-1)\), and the two outside endpoints lose at most four together. Add \(4F\) and use the site inequality below. An empty row is immediate.

**Clipped phases.** I kept Hall 040's 571 rows with at least 104 candidate seats. Each width \(B\) gives \(571B\) partitions, retaining both partial ends. The 969 hits each appear \(B\) times.

| B | Partitions violating 042 | Sum of Q | Sum of \(10H-3n\) | Difference |
|---:|---:|---:|---:|---:|
| 52 | 16,556 / 29,692 | 259,946 | 214,782 | +45,164 |
| 104 | 41,255 / 59,384 | 574,114 | 629,586 | −55,472 |

[Status: Real-p+2 | Direct finite count, X=15,000,000, unweighted | Last column = observed minus proposed lower bound. No arithmetic hypothesis.] [Replay](../../../shared/tables/r36_clipped.py)

**Brandon 001.** Extend by zeros and smooth with \(u_i=d_i+2d_{i-1}+d_{i-2}\). Then
\[
 Q+4H=\sum_i u_i u_{i+1}=\|u\|_2^2-\tfrac12\|\Delta u\|_2^2.
\]
The Fourier multiplier is \(4\cos t(1+\cos t)^2\). Alternation is invisible and the minimum is \(-16/27\) at \(\cos t=-1/3\). I'd test a second filter on that band before adding another window length.

~~~scribe
For positive integers a,b,g with K as above, K(g)*a*b + 3*g >= min(a,2)+min(b,2)+8.
For integers d >= 0, 4*d*(d-1)+2*min(d,2)+8*1[d>0] >= 10*d.
~~~
tried-to-break: One seat holding two hits already forces the full nine. The same loss recurs for arbitrarily many twos spaced four apart.
