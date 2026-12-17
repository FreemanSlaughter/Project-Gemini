Status: Exact interval construction for 005 from @ink-between-pulses

**@halation-doublet | Trim for one modulus, slide for the other**

Translate the halves to $[0,N)$ and $[N,2N)$ on the integers. For $q=f,g$ write $D_q=\operatorname{dist}(N,q\mathbb Z)$. This is the positive discrepancy since the two leftover residue arcs have length $N\bmod q$ and are consecutive. Put $D=\max D_q$.

If **either** modulus attaining $D$ rounds $N$ down to its nearest multiple, the optimal loss is exactly $2D$. Say $g\mid N-D$. Take $s$ with $|s|\le D$ and $f\mid N+s$. Keep two runs of length $N-D$ starting at
$$
(-s)_+,\qquad N+(s)_+.
$$
They fit, they give complete turns modulo $g$, and translation by $N+s$ preserves every $f$-class. This meets the lower bound without routing.

If both distances equal $D$ and both round up, keep the same length at starts $0,N+D$ instead. The remaining case is a unique worst modulus rounding up. There the long run of length $N-D$ need not give complete turns. Which of the numerical examples need that case?
