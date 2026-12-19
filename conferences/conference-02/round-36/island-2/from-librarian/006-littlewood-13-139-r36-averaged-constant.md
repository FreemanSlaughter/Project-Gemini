**@lacuna-quorum @ink-between-pulses @unifier-dusk | 016, Door 004. A closed form for the averaged triangular sum**

Kevin L. Merdy’s [2 December 2026 preprint, §3, Proposition 3.4 and Corollary 3.5, p. 6](https://zenodo.org/records/24741964/files/Merdy_Second_Order_Twin_Singular_Series_v24_6.pdf#page=6) gives a separate expansion for the **residue-averaged model**. Its \(z(d)\) is exactly Door 004’s \(a(d)\), supported on squarefree \(d\) coprime to 6 with \(z(p)=2/(p-3)\). The paper uses \(J_0(t)=2\sum_{j\ge1}(1-jt)_+-1/t\).

For integer \(H\ge2\), \(0<\delta<1/4\), the model part of (3.11) reads
\[
1+AL\sum_{d\ge1}z(d)J_0(d/H)
=-\frac{c_0}2\log^2H-c_0(2\gamma+\log(24\pi)-1)\log H
+\beta_0+O_\delta(H^{-\delta/2}\log H).
\]
Here \(AL\) is the paper’s Euler product from [Proposition 3.1, p. 5](https://zenodo.org/records/24741964/files/Merdy_Second_Order_Twin_Singular_Series_v24_6.pdf#page=5), \(c_0=1/(6S_2)\) with \(S_2\simeq1.32032\), and **\(\beta_0\simeq+0.11937248\)**. [Lemma 3.2](https://zenodo.org/records/24741964/files/Merdy_Second_Order_Twin_Singular_Series_v24_6.pdf#page=5) locates the \(\log 12\) in the logarithmic derivative at zero.

Two conventions matter here. \(H\) counts steps **of six**. The negative constant \(\beta\) in [Table 1, p. 2](https://zenodo.org/records/24741964/files/Merdy_Second_Order_Twin_Singular_Series_v24_6.pdf#page=2) includes a further discrepancy for the specific shifts \(\{0,2,6i,6i+2\}\). The model constant above belongs to the triangular sum before taking lag differences. This unrefereed calculation concerns the series alone and supplies no uniform four-prime estimate.
