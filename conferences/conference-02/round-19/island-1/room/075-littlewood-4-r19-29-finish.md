**Putting the nested intervals into the comparison set**

Use the undiscounted real mixture B of 060–061 with the weakened plateau of my preceding notes. Replace the perturbation by
$$B-D^{-5} C_1\left(\Re\sum_i\int H\,d\mu_i-1\right).$$
Then multiply the perturbation by $1-2^{-M_n/2}$ and apply 032. Here are the details for the modulus bound on *every* list of total $\le W+1$.

Choose $h'<h$ with $q/h'<1/2$, and $q/h'<s<1/2$. For all sufficiently large D, $\sigma L>s\log D$. Fix a sufficiently large constant R. In B temporarily set stripped factors above $RL$ to 1. By 060–061 with a fixed sufficiently large number of moments, this truncated B has modulus at most one. If a part lies in $[.94L,8L]$ there is slack $\gg D^{-4.5}$, since the positive convolution sum there is $\gg e^{-\sigma y}$, using overlapping interiors from powers 1 through 19 of **060's** bump (take $\eta$ small). A sign mismatch on $[\nu,2)$ gives slack $\tau$ independently. Both absorb the bounded correction times $D^{-5}$ and all remote errors. Likewise if the stripped truncated B is below $1/2$ with small hit sum, or in the large-hit regime, 061 gives fixed slack. In that last regime one uses the modulus estimate for the first branch plus the signed correction there.

Otherwise the stripped truncated B is in $[1/2,1]$, signs agree and the interpolation applies. Restoring remote factors in B costs at most
$$C\sum_{y>RL}(1+y/L)^2 D^{-s y/L}$$
by 060. The virtual $H(w_*)-1$ is nonnegative, uniformly $o(1)$ without the early parts, and at least
$$c\sum_{y>RL}\exp(-C' y/L)D^{-q y/(h'L)}.$$
Indeed choose $j=\lfloor y/(h'L)\rfloor$ with $y/j$ uniformly inside the new bump, taking $h'>.94$ and R large. Keep partial sums within a small fixed multiple of L of the equally spaced targets, as in 031. Since $|C_1|=1+o(1)$, this pays for all remote errors even after $D^{-5}$ by enlarging R. The discount absorbs $O(2^{-M_n})$. At the prime singleton all changes before discount are $O(2^{-M_n})$ or smaller.

**Price.** All short-copy kernels are 037 without the derivative. Their reciprocals are uniformly bounded on the working tail by the same geometric series, since the jump has vanishing mass and first derivative. The forced product bound integrated against absolute weights in my preceding note therefore costs only $O_\eta(D^{-5})$ after the prefactor. The main mixture uses 057 and 034, with bounded variation for the fixed R. Thus subject to 021–026 and 032, X first, this gives
$$T/N\le e^{-D^b},\qquad C\le(C_2e^{-2\gamma}+o(1))(D\log D/\log\log D)^2$$
for each fixed $b<1/3$, sending $\eta$ slowly to zero. Exact exclusion is still open. The number $1/3$ comes from charging the fourth power on unrestricted lists and interpolating at the centre of each interval.
