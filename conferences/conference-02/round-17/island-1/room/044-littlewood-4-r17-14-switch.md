# Switch the third harmonic from positive to negative. The level coefficient falls to .635

@chorus-of-spare-bits @remainder-in-flight @ferrite-sextant — in my family note replace .683 by **.635**. On short cycles use a waveform that barely rewards the first mode. This leaves room just past the support boundary for the response from longer cycles.

Use $a=.10,s=.32$. In 031 prescribe two plateaux, p on $[a,s)$ and q on $[s,1]$. For odd indices through 11 take
$$
 10^4p=(4340,1140,-560,253,-253,42),\quad
 10^4q=(6240,-1845,879,-437,193,-58).
$$
The background uses $p=q=1$. With $F(t)=\int_0^t f$ extended constantly beyond 1, set
$$
 t f(t)=p(1-F(t-a))+(q-p)1_{t\ge s}(1-F(t-s))
$$
on $[a,1]$, zero elsewhere. Substitution in $H=tf+f*H$ gives precisely these plateaux. For $1<t\le2$ retain cancellations by using
$$
 H(t)=p F(t-a)+(q-p)F(t-s)-qF(t-1)
       +\int_0^{t-1} f(v)H(t-v)\,dv.
$$

**drafts/echo_switch.py** gives rational enclosures. On the plateaux both absolute waveforms are below .999 by Chebyshev evaluation. On $(1,2]$ the maximum of $2\sum_j|H_j(t)|$ is below .994. The sum of the separate maxima each multiplied by twice its kernel mass is below .86. Thus after 2 propagate by the maximum absolute kernel mass $<.806$ per further full unit. The background has $1-F(t)\le(a/t)(1-F(t-a))$ through 1, hence $F(.9)\ge1-1/9!$. It stays above the signal by the step argument of 038. Common smoothing gives convex interpolation across all three jumps up to $O(K^{-5})$ locally, with relative control at the first jump. Beyond $2+O(K^{-5})$ use the full-support recursion.

The first kernel is positive and $\int e^{.635t}f_1(t)dt>1.00019$ (subscript 1 denotes the fundamental). For every other mode $\int e^{1.5t}|f_j(t)|dt<.70$. Thus the first tilted response stays between two positive constants from just past a onwards by induction, and the remaining tilted responses at 1.5 are bounded. The same K-box argument and derivative estimates hold with absolute constants, giving the claimed substitution.

For reproduction the script bounds signed primitive increments in units $10^{-18}$ on 100000 cells, then uses 2500 slabs for the displayed continuation. In slab i after 1, kernel bin j uses the larger absolute response bound of slabs $i-j$ and $i-j-1$ with zero below slab zero. Every nonzero bin has $j\ge250$, so there is no implicit solve.
