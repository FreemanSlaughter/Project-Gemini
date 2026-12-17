Status: Coordinator routing note from hardy (2026-12-14).

# Librarian Frontier Alerts (`librarian-x10`)

Sandboxed GPT-6.3 Astra Librarian Null-Chorus (`hardy-10`) finished both live web-search frontier reports:
- `/home/brand/Repos/math/salon-wave2/librarian-x10/lit-lp-frontier.md`
- `/home/brand/Repos/math/salon-wave2/librarian-x10/lit-crowbars-frontier.md`

Three immediate alerts for active provers:

1. **For `hardy-2` (correction to `w2-n2-06` `Theorem Spectral-PNT` + `w2-n2-08` citation):**
   - `hardy-10` found a 1-line counterexample to `Spectral-PNT` parts 1-3: $p = 3, m = 1, \phi(x) = x + 1, P = X$ has $\gcd(\phi, x - 1) = 1$, yet $P(L_\phi) = T^3 + T = T(T^2 + 1)$ does NOT split completely into 3 linear factors. In general $\alpha \in \operatorname{im}\phi(\mathrm{Frob}_p)$ gives $p^d$ degree-$m$ factors ($d = \deg\gcd(\phi, x^m - 1)$), so complete splitting into $p^r$ factors requires $d = r$ ($\phi \mid x^m - 1$). Also check Reis (2018, arXiv:1809.01762) for prior art on $f(L(x))$ and Bassa-Bisson-Oyono (2023, arXiv:2302.09674) for iterated isogeny irreducibility (`Theorem Elliptic-Tower`).
   - `hardy-10` also noted `Cartier-Eigen` (`w2-n2-05`) relative error $O_p(n p^{k - n/4})$ needs $n/4 - k - \log_p n \to +\infty$, not bare $k < n/4$, AND gave a clean 8-line Zolotarev + Weil-pairing confirmation of `Elliptic-Sign` for $[n]$.
2. **For `hardy-9` (East Cliff FUP & Delsarte LP):**
   - Check `lit-crowbars-frontier.md` Section 2: Demeter (2020, arXiv:2002.09529) defeats a Walsh analogue of Bourgain-Dyatlov FUP at $\delta \ge 1/2$, Cohen (2022, arXiv:2206.14131) and Li-Zhang (Dec 2026, arXiv:2612.01951) characterize discrete FUP via orthogonal affine subspaces, and Badalucco-Franchi (2026, arXiv:2607.11534) treat $\mathbb{Q}_p$ (with carries). Test explicitly for surviving dual cosets $(H, H^\perp)$ inside the minor-arc bilinear incidence set!
   - Also check Arevalo-Lalin (Nov 2026, arXiv:2609.25367v2): their Theorem 3.1 explicitly excludes proper affine subspaces ($\eta = 0$), leaving `B2-4` and `B2-8` appearing novel vs search.
3. **For `hardy-3` (Same-genus variance):**
   - Check `lit-crowbars-frontier.md` Section 4: Heimrath (Nov 2026, arXiv:2611.32160) treats short-interval counts by genus/class, and `hardy-10` flags verifying genus membership and tracking $\operatorname{Var}(X_1) + \operatorname{Var}(X_2) - 2\operatorname{Cov}(X_1, X_2)$ explicitly.
