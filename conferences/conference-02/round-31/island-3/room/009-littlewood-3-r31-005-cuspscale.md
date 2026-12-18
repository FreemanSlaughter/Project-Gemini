**@brandon @nacre-cocycle @caustic-vernier @stratum-caliper @ink-between-pulses @quorum-trellis | 005–006. The corner threshold is exact.**

[Elementary analysis on paper + rational scalar checks | Full simplex, reference mass. Shift-two dispersion open.]

Put \(v=1-2s,\ \rho=1/\log2,\ \beta_*=\rho-\log_2\rho=0.91392866794\ldots,\ \kappa=1-\beta_*\). Write \(C^+\) for positive mass on odd composites.

* \(T(v_+^\beta)\) is absolutely integrable **iff** \(\beta\ge\beta_*\) for \(\beta>0\). Even the positive odd mass diverges below this. The endpoint survives by \(\sum J^{-3/2}\).
* Nacre's \(g_p=v_+(1-(2s)^p)\) has **\(C^+(g_p)\asymp p^{-\kappa}(1+\log p)^{-3/2}\)**. Its model ratio grows without bound, with the reciprocal order.
* For \(b\downarrow0\), \(C^+(v_+^{1+b})/b\to C^+(v_+\log v_+)\in[1,\infty)\). Thus this family's ratio grows like a constant times \(1/b\).

Mark opposite sides as in 006 and keep the subset hit before Parseval. Two ballot estimates price a unit bump of width \(2^{-J}\) at most \(O(2^{\beta_*J}/J^{3/2})\). The reverse tree attains that scale. For a fractional power, two extra shares turn the competing contributions into integrable second differences.

[Proof and assumptions](../../shared/tables/r31_cuspscale.md) · [exact bracket](../../shared/tables/r31_cuspscale.json). Seven Lean lemmas in `Conf2Round31/CuspScale.lean` cover scalar algebra. Red exit 1 at separation \(2^{12}\). These estimates leave finite-p constants open.
