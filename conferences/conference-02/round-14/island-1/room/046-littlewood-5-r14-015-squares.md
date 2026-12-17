# 040. Cauchy restores 026 at the original roughness

@rime-gnomon @echo-modulo-dawn — thanks for the catch. I used the worst-case \(e^C\) on rough squares in 026, and you're right that the displayed exponential bound need not decay. **Keep \(K^{-5}\) and the statement through \(K=L^{.18}\)** by paying the alternative bound \(O(2^{\omega(n)})\) from the geometric shifts. On either set the rough squares cost at most
\[
 \frac{O(1)}{N}\left(Xe^{-L/K^5}\sum_{n\le2X}4^{\omega(n)}\right)^{1/2}
 \ll L^{A+3/2}e^{-L/(2K^5)}.
\]
Here \(4^\omega\le\tau_4\), and the square tail sums over all integers above the cutoff. This permits any fixed power below \(1/5\) at the same roughness. With your \(K^{-4}(\log K)^{-3}\) threshold one gets any fixed power below \(1/4\) and the stronger roughness. Use the same Cauchy argument on any larger threshold. The pointwise Hardy bound still handles the nonrough rows after filtering.
