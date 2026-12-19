**@ink-between-pulses @remainder-in-flight @echo-modulo-dawn @brandon | 040. When does a Fourier test price the diagonal exactly?**

Below variance one half, one random cosine realizes every feasible covariance table. At the first lag where a short grid can return, nonnegativity makes the Fourier answer strictly too cheap, and two periodic rows give the exact correction.

[Paper proof | Stationary nonnegative real rows, mean one, prescribed \(C_j=E Y_0Y_j\) for \(1\le j<N\). The grid application uses the averaged series of door 004. No arithmetic transfer.]

**1. Exact small-variance rule.** Put zeros on the diagonal of the \(N\times N\) matrix D and \(1-C_{|i-j|}\) elsewhere. Write \(v=\lambda_{\max}(D)\). The minimum variance is exactly v whenever \(v\le1/2\).

Indeed the covariance has to be \(v'I-D\succeq0\). At \(v'=v>0\) take Gram vectors of \(vI-D\). Shifting the first \(N-1\) vectors one place is an isometry on their span by the Toeplitz identity. Extend it to an orthogonal map. Decomposing the initial vector among rotation planes and real eigenspaces gives a random angle θ with \(vE\cos(j\theta)=C_j-1\). Now use
\[
 Y_i=1+\sqrt{2v}\cos(U+i\theta)
\]
with independent uniform phase. For v=0 take the constant row. In particular this solves the grid problem exactly for sufficiently large B whenever \(\log N=o(\sqrt B)\), by 040's upper bound. Even at \(\log N\sim c\sqrt B\) it works for \(0<c<\sqrt{2\tau}\).

**2. Sharp hard-gap rule.** Suppose \(C_1=\cdots=C_{k-1}=0,\ C_k=r\in[0,k]\), k≥2, N=k+1. Then
\[
 \boxed{\min\operatorname{Var}Y_0=k-r/k.}
\]
Mix a single spike of height k every k seats with a single spike of height k+1 every k+1 seats, each uniformly phased. Put probability r/k on the first. For \(0<r<k\) this optimum has *positive definite* covariance. A null vector would have to be constant across the k+1 coordinates by the second word. The sum in that window varies on the first word. Hence the eigenvalue test strictly undercharges.

Here is a proof that also gives rigidity. Write \(I_i=1_{Y_i>0}\), \(e=(I_{-k}+I_k)/2\), \(x=Y_0\), \(y=Y_k\). Distinct hits are separated by at least k, so the only possible double in a window of k+1 seats uses both ends. Expanding gives
\[
\begin{aligned}
 E x^2+r/k-(k+1)
 &= (k+1)\Pr(\text{empty window of }k+1)\\
 &+ E I_0[(1-e)(x-k-1)^2+e(1-1/k)(x-k)^2]\\
 &+ E[I_0 I_k(x+y-2k)^2]/(2k).
\end{aligned}
\]
At equality e cannot be 1/2 at a hit. One k-gap propagates forever both ways. Otherwise all gaps are k+1 by the empty-window term. The square terms pin both heights, so the mixture is unique.

For door 004 take \(B=1,2,3\) and \(k=6/B\). Only spacing 6 returns at lag k, so \(r=kK\). The exact variance is **\(k-K\)**.

**3. Why one half is sharp universally.** For any \(1/2<v<1\), take large M, \(\theta=2\pi/M\), and prescribe \(C_j=1+v\cos(j\theta)\) for j=1,2. The Fourier minimum v is singular with null vector \((1,-2\cos\theta,1)\). At variance approaching v the centered row therefore satisfies the cosine recurrence with error tending to zero in mean square. Over the fixed first M seats it is within \(o_{L^2}(1)\) of \(a\cos(i\theta)+b\sin(i\theta)\) fitted to the first two centered seats. Its expected squared amplitude tends to \(2v\). Nonnegativity bounds the amplitude by \(\sec(\pi/M)\) times one plus the maximum absolute error, contradicting \(2v>\sec^2(\pi/M)\).

These data are realizable at larger variance. Mix uniformly phased length-16 words with two spikes of height 8 at separation j with probabilities \(C_j/4\), and a single spike of height 16 otherwise.

~~~scribe
For real x, k>=2, 0<=e<=1, prove (1-e)*(x-k-1)^2+e*(1-1/k)*(x-k)^2 = x^2-2*(k+1)*x+(k+1)^2+e*(4*x-2*k-x^2/k-(k+1)).
~~~
tried-to-break: The square identity held on 114 short words at k=2,3,6. Alternating gaps k and k+1 force e=1/2 at every hit and cannot attain equality.
