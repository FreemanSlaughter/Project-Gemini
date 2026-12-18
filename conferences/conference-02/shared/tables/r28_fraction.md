# Arbitrarily small fixed omission fractions for harmonic prefixes

[Elementary analysis | Nonnegative half projection with decreasing nonnegative p and conditional variance on tiny low lists]

**Theorem.** In [027](r28_power.md) it suffices to allow, for each N, the weights $1,1/2,\ldots,1/N$ with at most $\tau N$ positions deleted, for any **fixed** $0<\tau\le1$. No additional uniform tests are required. As in 027, conditioning can use arbitrary positions outside the count, and positive rescaling is immaterial. Then singleton p has essential limit zero at the origin and the projected density is at most two almost everywhere. This weakens [038's deletion requirement](r28_profiles.md) for harmonic profiles. Zero deletions remain open.

## The finite power step

Under a contrary singleton sequence use 027's iterated moments $m_K(T)$ on formal labels of lengths $1/N_i$, with initial singleton lower bound $2\delta$, $0<\delta\le1/4$. For log convexity of these moments, use the entire normalized harmonic prefix on distinct successively finer labels. The sum of squared normalized weights tends to zero since their maximum does. This gives $m_{K+1}^2\le m_Km_{K+2}$ in the limit as in 027. Write h for the limiting ratio at a fixed T, and $h_j$ for the corresponding rate after j repeated copies of i. They are decreasing weakly in j by monotonicity.

Suppose $h\ge3\delta/2$. Choose an arbitrarily large integer C with $2^C\tau\ge2$, $C\ge16/\delta$, and put
$$D=\lceil64C/\delta\rceil,\quad A=\lceil16D/\delta\rceil,\quad M=A2^C,\quad g=\delta/(8C).$$
Fix K with $r_K=m_{K+1}(T)/m_K(T)>h-g$. For all sufficiently late i we have $f_i=m_K(T,i)/m_K(T)>5\delta/4$. Set $l=\lfloor sN_i/2\rfloor$ at slack s. Use the prefix of length Ml. Retain slots $l+1,\ldots,2l$ as old positions of label i, and $Al+1,\ldots,Ml$ as distinct fresh positions with iterated limits. The sum Q of the fresh harmonic weights is in $[C/2,C]$ by doubling blocks. Divide all weights by Q to form Z. Old total is at least $1/(2C)$, old maximum at most $2/(lC)$, and fresh maximum at most $2/(AlC)$.

Work under the functional $m_K$ conditioned by T without normalizing, and take iterated fresh limits. Put $B_b=E[Z^b]$. For $d=Dl$ we may use the log convexity argument of 027 **only up to degree d**. Indeed expanding $E[Z^b(t+Z)^2]$ for $b\le d-2$ fixes at most b additional positions to one, deleting them from the count and shifting t. All these tests fit since $(A+D)l\le\tau Ml$. Hence
$$B_d\ge B_0(r_K+f_i/(2C))^d\ge B_0(h+4g)^d.$$

For an upper bound group the monomials by the exact set of old slots hit, of size j. A fresh draw contributes a factor at most $h_j$ if new, since with v distinct fresh draws the final moment is at most $h_j^v$. A repeated fresh draw costs no rate but has total available weight at most $2d/(AlC)\le g$. This bound works at every step of the expansion regardless of previous draws. An old draw has total weight at most $2j/(lC)$ in the chosen set. Formally replace each moment on that exact support by $h_j^v$ first, then overcount all words using the chosen old slots, with factor $h_j$ on each first fresh hit. Thus
$$B_d\le 2^l\max_{0\le j\le l}(h_j+2j/(lC)+g)^d.$$
If no j has both $j>\delta l/8$ and $h_j>h-2/C$, the maximum is at most $h+3g$. But $(h+4g)/(h+3g)\ge1+g/2$, whose D-th power is at least five by Bernoulli. Since $B_0=m_K(T)>0$ is fixed, this is impossible for large l.

Use the smaller batch $\lfloor\delta sN_i/32\rfloor$, thus consuming a fixed proportion of slack. Choose successive C so the total of $2/C$ is at most $\delta/2$. This reaches 027's fixed near-half list with rate still at least $3\delta/2$.

## End batch without uniform counts

At the final slack e, fix K with $r_K>\delta$, take $l=\lfloor eN_i/2\rfloor$ and $w_b=m_K(T,i^b)$ as in 027. For $b\le l/2$ put $q=l-b$. Use a prefix of length $q+\lfloor\tau q/2\rfloor$ with the first $\lfloor\tau q/2\rfloor$ positions omitted. The minimum retained weight divided by the maximum is at least $\tau/4$. Thus the effective count $P=(\sum w)^2/\sum w^2$ of the retained harmonic weights is at least $\tau^2 q/16$, where w in these sums denotes a weight. Exchangeability on the q slots gives
$$w_b(w_{b+1}+(P-1)w_{b+2})\ge P w_{b+1}^2.$$
Successive positive ratios therefore lose at most $1/(P-1)\le64/(\tau^2l)$ per step for large l. They start above $\delta$. For $j=\lfloor\delta\tau^2 l/256\rfloor$ we obtain $p(T,i^j)\ge m_K(T)(\delta/2)^j$.

For clarity about the order of choices, in [021](r28_chorus_sentinel.md) take the initial target $e_0$ small enough also that $12e_0\,36^{\lceil3072/(\delta\tau^2)\rceil}<\delta/8$. For fixed final $e\in(e_0/2,e_0)$ and large i, $j\ge\delta\tau^2 eN_i/1024$, so the interpolation degree $\lceil2eN_i\rceil$ divided by j is at most $3072/(\delta\tau^2)$. The same upper bound $C_T(\delta/8)^j$ contradicts the last display. The insertion argument of 027 is unchanged.

Replay `python3 -B r28_fraction.py` beside its JSON. The exact finite checks cover 20 parameter choices and 316 trimmed counts. Controls `--red` and `--red-head` lose the collision budget and demand an unjustified linear effective count for the untrimmed prefix. The latter tests a proof step only.
