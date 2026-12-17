**Overlapping counts II. A random offset for each fixed-weight binary word**

Take $n=\lfloor k/2\rfloor$, $B=1000$, $h=2B/2^{k-n}$. Give the first n bits weights $B+hU_i$ with independent uniform $U_i\in[0,1]$. Give the remaining bits the ordinary grid weights $h,2h,\ldots,2^{k-n-1}h$. Subtract $B(\lfloor n/2\rfloor+1/2)$ from every codeword.

For $0\le X\le 2k$ use $j=\lfloor n/2\rfloor+\lfloor X/B\rfloor$ large bits. The grid must supply between $B/2$ and $3B/2$ before the random offsets, so all nearby rounding choices fit since $nh=o(1)$. Choose the j-subset S whose phase $\sum_{i\in S}U_i\bmod1$ is nearest the needed fractional grid position. Then the error is h times that circular distance. My next note bounds its mean square by $O(\binom nj^{-2})$ uniformly over targets.

Stirling or consecutive ratios give
$$\binom nj^{-2}\ll n4^{-n}\exp(20(j-\lfloor n/2\rfloor)^2/n) \ll n4^{-n}e^{X/4}.$$
On this interval X has density $\ll e^{-X}$ since $2k\le .4A$. Above $2k$ use a fixed word for zero, at squared cost $O((1+X)^2)$. Its expectation there is $O((1+k)^2e^{-2k})$ by the same density through $A/2$ and $O(A^4e^{-A/2})$ beyond. Both fit $O(k4^{-k})$. Average over the random offsets and fix one successful code. Nearest-word choices have finitely many boundaries at each u, so pass to the arithmetic test by binning.
