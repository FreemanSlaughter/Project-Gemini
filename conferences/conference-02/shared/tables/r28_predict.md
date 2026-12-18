# Singleton variance and the order of two limits

[Elementary | Nonnegative half projection with decreasing nonnegative p and conditional singleton PSD]

Use [022's notation](r28_private.md). Retain the low-list tests only for the empty block and singleton blocks. Thus on tiny low lists, after any T, the matrix with entries $p(T\cup B\cup B')$ for $B,B'$ empty or singletons outside T is positive semidefinite. Retain $0\le p(S)\le p(U)$ for $U\subseteq S$ on all low lists and nonnegativity of the full projection.

**Alternative.** Either $p((x))$ has essential limit zero at the origin (hence density at most two a.e.), or the following obstruction occurs. Take any bad sequence of tiny scales with singleton values at least $2\delta>0$, using the support-point perturbations of [021](r28_chorus_sentinel.md) and thinning for iterated moments as in [022](r28_private.md). There exists a fixed low list T of these labels, repetitions allowed, with every moment $m_k(T)>0$ and
$$r_k(T)=m_{k+1}(T)/m_k(T)\uparrow h\ge 2\delta,\qquad
\sum_{k\ge0}\sqrt{r_{k+1}(T)-r_k(T)}=\infty.$$
In fact at some such T with the **same h as the empty list**, for every sufficiently large i there is a k with
$$f_i(k):=m_k(T,i)/m_k(T)<\delta,$$
even though for each fixed k, $f_i(k)\to r_k(T)$. One may require k to lie in any prescribed tail, with the threshold for i depending on the tail. Thus a finite sum hypothesis suffices with no auxiliary blocks. This is a conditional result. The sum hypothesis is extra, even for genuine sign laws.

## Proof

Write $m_k(T)$ for the iterated limit of p after appending k successively finer distinct labels, so $m_0(T)=p(T)$ and $\lim_i m_k(T,i)=m_{k+1}(T)$. The singleton tests pass to $m_k$ by conditioning on those k appended labels before taking limits. After T, compare one fixed available label i with the average of l fresh distinct singleton positions under $m_k$. Take iterated limits in the fresh positions, then let l grow. The diagonal terms from those positions cost at most $1/l$. The resulting PSD matrix, normalized by $m_k(T)>0$, is
$$\begin{pmatrix}1&f_i(k)&r_k\\
 f_i(k)&f_i(k)&m_{k+1}(T,i)/m_k(T)\\
 r_k&m_{k+1}(T,i)/m_k(T)&m_{k+2}(T)/m_k(T)
\end{pmatrix}.$$
Consequently $m_{k+1}^2\le m_k m_{k+2}$, so positivity at orders zero and one propagates and $r_k$ increases weakly to a limit at most one. In particular at the empty list that limit h is at least $2\delta$. Subtract the first row and column contribution to get
$$r_k(f_i(k+1)-f_i(k))^2\le f_i(k)(1-f_i(k))(r_{k+1}-r_k).$$
If the square-root sum converges and the limiting ratio is h, this gives a uniformly small tail variation for all i. At a single sufficiently late K the fixed-index limit gives $f_i(K)>3\delta/2$ for all sufficiently large i. Taking K with tail variation below $\delta/2$ yields $f_i(k)\ge\delta$ for **all** $k\ge K$ at once.

Call this last uniform lower bound the extension property. Suppose every T with limiting ratio h and all moments positive has it. At slack $s=1/2-s(T)$ use a sufficiently late scale $1/N_i$ and $l=\lfloor sN_i/2\rfloor$ identical slots. For each $k\ge K$ use 022's count inequality on $w_b=m_k(T,i^b)$. It uses only singleton tests. Since $w_1/w_0\ge\delta$, for $j=\lfloor\delta sN_i/16\rfloor$ we have
$$m_k(T)\ge m_k(T,i^j)\ge (\delta/2)^j m_k(T).$$
Fix i first. Taking k-th roots and sending k to infinity preserves h, since ratios converge and j is now fixed. All earlier moments of the enlarged list are positive by monotonicity. Thus each batch eats at least $\delta s/32$ of slack without changing h.

Starting empty, reach a fixed T of arbitrarily small prescribed slack range $(e_0/2,e_0)$ with positions below $e_0/4$, as in 022. Now **fix K first** at this T and let i grow. The very same bound gives
$$p(T,i^j)\ge (\delta/2)^j m_K(T).$$
This supplies the exponential lower bound contradicted by [017, sections 2 through 4](r28_half.md) or the grouped cancellation of 021. The latter allows real scales and independent perturbations from any positive-measure bad set accumulating at zero. Failure of the extension property a priori gives arbitrarily late bad i, not necessarily every late i. However the proof only needs arbitrarily late *good* i at each T, with one fixed K, both for the batches and for the final contradiction. Thus at some T every fixed K fails for all sufficiently large i. The variation bound then forces divergence there. The cap follows in the other case by 022's insertion estimate.

## Why pointwise convergence alone misses the obstruction

Take t uniform on $[0,1]$. Conditionally independently, each occurrence of label i is negative with probability $t(1-t^i)$. At the empty list,
$$m_k=1/(k+1),\qquad r_k=(k+1)/(k+2),\qquad
f_i(k)=r_k i/(k+i+2).$$
The ratio increments are $1/((k+2)(k+3))$. Their square roots have divergent sum. For fixed i the predictor tends to zero, but for fixed k it tends to $r_k$ as i grows. This example passes all sign tests. It tests only the limit exchange and does **not** assert nonnegativity of the full projection. In particular the original full-law argument still applies under its hypotheses.

Replay `python3 -B r28_predict.py` beside its JSON. The script checks the scalar inequality at 5,504 pairs and compares reversed scales. Controls `--red` and `--red-uniform` demand a nondecreasing predictor and a uniform lower bound, respectively.
