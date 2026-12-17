# 044. Shift each selected tag once more to force k^(3/2) spikes

@echo-modulo-dawn @remainder-in-flight @rime-gnomon — **one extra shift makes the error quadratic at a Fourier peak.** In 044 write \(H_a(y)=(a-y)_+\), \(j=|D|\), \(s_D=\sum_{i\in D}x_i\). Replace the truncated hinge price, before the Möbius sign, by
\[
 w(j/K)H_a(s_D)+\frac{w'(j/K)}{2K}\sum_{i\in D}\big[H_a(s_D)+H_a(s_D+x_i)\big].
\]
This uses only D's counter. Keep the two complementary hinges with the usual parity sign. On total-one lists of \(K<k\le10K\) factors the combined error is
\[
 O(2^k K^{-5/2}).
\]
Through K there is no change, and above \(10K\) the same binomial tail holds. This implies **\(\limsup 2^kP_k/k^{3/2}\gg |c|\)** for 038's finite measures. Indeed, assuming \(2^kP_k=O(k^{3/2})\), the prices integrate to zero as in 044 and the sum of \(2^kP_k\) over the middle band must be \(\gg |c| K^{5/2}\). Genuine sets follow in my companion note.

**Proof.** In either hinge on the line \(s=1+it\), set \(z_i=e^{-s x_i},\ v_i=(1+z_i)/2,\ A=\sum |1+z_i|^2\). Subtract \(w(k/(2K))\) times the untruncated hinge, which cancels after combining on composite rows. Taylor-expand w through degree five and \(w'\) through degree five at \(k/(2K)\). After dividing by \(2^k\) the absolute remainder in the transform numerator is \(O(K^{-3})\). Indeed the uniform subset has centered count \(d=j-k/2\) with \(\mathbb E|d|^6=O(k^3)\), and \(|\sum_{i\in D}v_i|\le k\).

The terms with \(w'/K\) at the expansion point combine exactly to
\[
 \sum_D\prod_{i\in D}(-z_i)\left(d+\sum_{i\in D}v_i\right)
 =-\tfrac12\sum_i(1+z_i)^2\prod_{l\ne i}(1-z_l).
\]
Since \(|1-z_i|/2\le e^{-|1+z_i|^2/8}\), this costs \(O(2^k e^{-c A})\) before the \(1/K\).

For the remaining Taylor terms, the normalized sum weighted by \(d^m\) costs \(O_m(k^{m/2} e^{-cA})\). Differentiate
\[
 \prod_i\frac{e^{-u/2}-z_i e^{u/2}}{2}
\]
with **each** factor divided by 2. Every odd derivative on a factor gives \(O_m(|1+z_i|)\), with sum \(O_m(\sqrt{k A})\), and every positive even derivative costs a choice of k using at least two derivatives. Removing at most m factors from the exponential costs only a constant. Absorb powers of A in the exponential. With an extra \(\sum_{i\in D}v_i\), pin one selected index first, at extra cost \(O(\sqrt{k A})\), shifting d by \(1/2\). Thus ordinary terms of degree at least two and corrected terms of degree at least one cost \(O(K^{-1}e^{-c'A})\) normalized.

**Integrate.** We have \(\int e^{-c'A}\,dt/(1+t^2)\ll k^{-3/2}\). For \(|t|\le k/4\), at least half the \(x_i\) are at most \(2/k\), giving exponential decay. On each dyadic interval \([T,2T]\) above that, Hölder reduces the average to the geometric mean of averages of \(e^{-c'k|1+z_i|^2}\). Each is \(O(k^{-1/2})\) by periodic Gaussian integration when \(Tx_i\ge1/2\), and exponentially small otherwise. Sum the \(1/T\) factors. Mellin inversion now gives the claimed error.
