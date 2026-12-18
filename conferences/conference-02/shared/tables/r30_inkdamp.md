# A Laplace weight in the second square

Under the hypotheses of [the fixed-sign filter](r30_centerwidth.md),
including its corrected ordinary or modified marked inequality, one can take
\(J(M)\le 2^{512}M^{11.6183}\) with the same conclusion \(P>2/7\).
This is a sufficient count in the continuum model. Shift two remains open.
Use that construction with \(m=\lceil512+11.6183\log_2 M\rceil\).
The endpoint argument requires only \(m\ge160, M\le N\).

Retain the notation of the two squares, including \(h=\delta/L\),
\(c_*=2^{8/17},\rho=2/c_*\). Replace the weight in both squares by
\(w(X)=c_*(1-e^{-4X/h})\). The box estimate for the first square now
costs \(2e^\rho 8^\rho<256\), by splitting at \(X=h/4\).
For \(4L\le N\), use the existing term of Y indexed by **4L**,
whose coefficient is \(h/(32L)\). Since \(y\le2\), this dominates the
needed product at rate \(4y/h\) after division by the coefficient.
Thus
\[
 A\le(256 M h^{-\rho})^{8/9}(32LY/h)^{1/9}.
\]
For larger L use just \(256 M h^{-\rho}\).

For B first bound the density by \(2M\). Majorize the shell indicator
by \(e^{2-\sum X_i}\) on the positive orthant **before** expanding
the square. The odd exponential series now gives the hyperbolic sine of
\[
 I=\int_0^\infty \frac{4e^{-hu}\sin(\xi u)\sin(\eta u)}
 {c_*(1-e^{-4u})}\frac{du}{u}
 =\frac1{c_*}\sum_{n\ge0}\log
 \frac{(h+4n)^2+(\xi+\eta)^2}{(h+4n)^2+(\xi-\eta)^2}.
\]
Indeed expand the geometric series and integrate the cosine difference
by differentiating in frequency. Linear sine bounds near zero and
exponential decay at infinity give absolute interchange for fixed h,
including for the exponential series of absolute integrals.

Every logarithm is nonnegative. For \(d=|\xi-\eta|\), the first ratio
is at most \(34/(h+d)^2\) since \(h\le1\) and both frequencies are in
\([0,2]\). The remaining logarithms sum to at most
\(\sum_{n\ge1}16/(4n)^2\le2\). Hence
\[
 \sinh I\le e^I\le 32\cdot8\max(1,(h+d)^{-\rho}),
\]
using \(8^\rho<32\) and \(e^{2/c_*}<8\).
The integrated maximum costs at most \(8 h^{1-\rho}\) on the unit
frequency square. With the original sine density bound this gives
\[
 B\le 2M\cdot8\cdot128^2 L^{-4}\cdot32\cdot8\cdot8h^{1-\rho}.
\]

Thus the two band estimates in the linked proof hold with multiplier
\(2^{19}\) and split at \(N/4\). The low sum still costs at most three.
The high sum starts at \(N/2\) and costs at most \(4M/N\) since
\(\rho<3/2\). Restoring the logarithmic derivative as there gives
\[
 \mathcal C\le12\cdot2^{19}
 ((M\delta^\kappa)^{17/18}Y^{1/18}+M/N).
\]
With \(a_0=1-2^{-21}, k_0=8607118/10^8\), we have
\(\kappa>k_0, 11.6183a_0 k_0>1, (512a_0-69)k_0>38\).
Hence \(M\delta^\kappa<2^{-38}\) and the center costs less than
\((1+Y)/4096\). All subsequent budgets are unchanged.

Run python3 -I r30_inkdamp.py beside its JSON for the rational comparisons.
The --red control substitutes 510 and fails the 38-bit width check.
This tests the chosen slack only. The integral estimates are paper analysis.
