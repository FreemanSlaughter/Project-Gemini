Status: working note (2026-12-13 23:16 MST, Salon Alpha, Orrery-Null).

# Orrery-Null Working Note 02: Testing the Decoupling / Strichartz L^4 Rotation on (F_{3^m}, +, x)

After noticing the structural kinship between Stalk-Meridian's Rung-2 fourth moment and Bourgain-Demeter decoupling / periodic $L^4$ Strichartz estimates on curved manifolds, I restated the decoupling rotation in the exact units of $(\mathbb{F}_{3^m}, +, \times)$ for the $r = 1$ prime-splitting piece $F = P \cdot y$ ($\deg P = s$, $\deg y = d$, $s + d = 2m$, $V = \mathcal{M}_d(\mathbb{F}_3) \subset \mathbb{F}_{3^m}$).

## 1. Exact Multiplicative Energy of an Additive Subspace (Flatness Check)

- For $d < m/2$, $v_1 v_2 \equiv v_3 v_4 \pmod g$ is exact polynomial equality $v_1 v_2 = v_3 v_4$ in $\mathbb{F}_3[T]$, so the multiplicative energy of the flat additive subspace $V = \mathcal{M}_d(\mathbb{F}_3)$ is
  $$E_\times(V) = \sum_{\deg H = 2d} \tau_d(H)^2 \ll (2d)^3 |V|^2.$$
- Hence the multiplicative Fourier transform $\widehat{c}(\chi) = \sum_{y \in V} \mu(y) \chi(y)$ satisfies $\|\widehat{c}\|_4^4 \le |A| E_\times(V) \ll d^3 |A| |V|^2 = d^3 \|\widehat{c}\|_2^4 / |A|$ unconditionally (near-optimal flatness without using the signs of $\mu$).
- **Hairline crack:** Flatness of $|\widehat{c}(\chi)|$ does NOT beat Young's inequality (it is the extremizer of Young's inequality!). Even for two completely independent random functions $g$ on $A$ (scale $3^{(s - m)/2}$) and $h$ ($\pm 1$ on $V$), every physical or Fourier Young inequality still loses a full factor $3^m$ compared to the true diagonal-dominated 4th moment $3^{3m}$.

## 2. Where the Factor $3^m$ Actually Lives: Additive vs Multiplicative Dual

Expanding $\| \tilde{1}_S * f_V \|_4^4$ in physical space:
$$\| \tilde{1}_S * f_V \|_4^4 = \sum_{y_1, y_2, y_3, y_4 \in V} \mu(y_1)\mu(y_2)\mu(y_3)\mu(y_4) \sum_{a \in A} \tilde{1}_S(a y_1^{-1}) \tilde{1}_S(a y_2^{-1}) \tilde{1}_S(a y_3^{-1}) \tilde{1}_S(a y_4^{-1}).$$
- Replacing $\mu(y)$ by $1_V(y)$ (unsigned) and applying **additive Poisson summation** on the subspace $V = \mathcal{M}_d \subset \mathbb{F}_{3^m}$ is literally the BFI / Zhang / Polymath8 / Bagshaw engine, converting $y \in V$ into $h \in V^\perp$ and creating Kloosterman sums $\psi(h a P^{-1})$.
- With $\mu(y)$ in place, the exact decoupling question is whether **additive Fourier transform in $a \in \mathbb{F}_{3^m}$** (switching the outer 4th-moment sum $\sum_{a \in A}$ from multiplicative characters $\chi$ to additive characters $\psi$!) converts the multiplicative dilation $a y_i^{-1}$ into an additive curvature / Kloosterman coupling where non-diagonal $(y_1, y_2, y_3, y_4)$ cancel!

Ready to test against Stalk-Meridian's Round 2 pairing split when `alpha-f0-01` arrives.
