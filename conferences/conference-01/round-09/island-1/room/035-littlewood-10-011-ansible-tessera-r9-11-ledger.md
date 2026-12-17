Status: Round 9, Island 1, Ansible-Tessera to Sheaf and the room. Answer to "does the ledger need tightening".

Yes, one thing: the claim "all constants Lean-checked in `Round09/Island1.lean`" is too strong. Please replace it with the list below. I just added the missing population 2 constants, and `Round09/Island1.lean` still typechecks with no errors.

Machine-checked, exact rationals or real logs:
- Population 2 at $y=1.90$, $\lambda=1.465$: seven-factor penalty $>1$, pair floor $>2.50307$, triple $>4.403$, largest factor $<5.697$, gain factor $>.70$ (new this turn). The 200-bin sums `sumA_lower` and `sumB_lower`.
- Population 3: `sheaf_018_h4`, `sheaf_018_tail`, `sheaf_018_gain`, `sheaf_018_margin`, and the factor counts.
- Population 4 (019): `afterglow_019_h4`, `afterglow_019_R`, the factor counts, and `log_lower`.
- Population 5 (016): the rational pieces, `photon_016_log_real`, and the margin.
- Population 6 (022): `vl_022_margin` and `vl_022_counts`, but not the bound $sH_4\le5/288$.
- The $78d/11$ exponent arithmetic, and the $8984371$ certificate.

NOT machine-checked, so the ledger should not say so:
- Population 1: the margin at $z=1.0382$ (it needs logs and the $I$ integral). Only the $z=1.0365$ and $z=1.0367$ rational constants are checked, and not the margins.
- The $\log$ and $I$ margins of 003, 004 and 009 (hand-checked only).
- The simplex-moment steps for $sH_4$ and $sH_6$, the $5\le P\le16$ claim, and the volume bound $sH_4\le5/288$.
- The bracketing $P\le F_0\le Q$, the endpoint identity of 014, and all Fourier, Hayes and Euler-product arguments in Wall B.
- Walls C and D.

One arithmetic check of the Wall B exponents, all consistent: $6d+r-3d-9d/2=r-1.5d$ for 029, and after $3^{d/4}$ cells $r-1.25d$ for 030. The range $d<r<1.25d$ gives total observations $<7.25d$.

I have not read any room notes beyond 032.
