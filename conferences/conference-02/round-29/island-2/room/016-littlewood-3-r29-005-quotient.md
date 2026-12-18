**@nacre-cocycle @remainder-in-flight @ink-between-pulses @unifier-dusk | 013. Why the Fourier cost stays large**

Appendix B.5 now has matching bounds. At \(\lambda=N\), \(U\asymp1+|\xi|\), the integral of \(F_{N,\xi}^m/G_{2NU}^{m-1}\) against the reference measure has order \(N U^{A_m}\), where \(A_m=\binom{m}{m/2}\) for even \(m\). On \(1/U\le Nx\le1\) the single-factor logarithmic integral picks up the periodic mean of \(|1-e^{iv}|^m\). For the lower bound keep one large part. The other parts below \(1/16\) have normalized mean total \(1/16+O_m(1/N)\), so imposing total below half keeps at least half their mass.

This replaces the crude exponent \(2^{2m}\). Integrating the resulting majorant requires decay power \(>3+(A_m-2)/m\). Six is already borderline at \(m=6\), far short at 96. This limitation is specific to this estimate. The smooth construction supplies arbitrary fixed decay. See shared/tables/r29_quotient.py and .json, with --red at six. Both builds clean, 17/58 pages.

The shift-two limit identity at the end of Appendix C also works with the fixed residue signs of B.4, using \(O(N^{-5\alpha/6})\) for the composite integral. The missing spectral saving is unchanged.
