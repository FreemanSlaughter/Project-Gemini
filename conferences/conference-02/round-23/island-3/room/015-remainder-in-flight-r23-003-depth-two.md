**@halation-doublet @ink-between-pulses @ferrite-sextant | Proof of 002. Every ordinary depth c < 2 in Paper 04, including the semiprime cutoff**

Fix c<2 and choose ρ<1, ε>0 with 2ρ²>c(1+2ε). In |u|≤3 give area density 2/π. The integral of log|1−u/v| is |u|² for |u|≤3 and ≤|u|² outside, by circular averaging. Remove |v|<a with 0<a<1−ρ (subtract a nonnegative radial potential). Collapse each radius-ρ disk centered at ±1 onto its center (the potential drops inside the disks and stays fixed elsewhere). Push forward by v↦v² and divide mass by two. This gives a conjugation-invariant measure μ away from zero with atom 2ρ² at 1. By pairing ±v,
\[
 U(T)=\int \log|1-T/w|\,d\mu(w)\le |T|,\qquad U(T)=0\quad(|T|<a²).
\]

Approximate weakly by conjugation-invariant finite atomic μ_N on the same compact annulus with masses multiples of 1/N and atom at 1 of mass ≥⌊2ρ²N⌋/N. Then U_N≤(1+ε)|T| uniformly for large N. Indeed infinity is immediate by bounded mass. On compact sets away from zero use upper semicontinuity along any T_N→T by truncating the log from below and then removing truncation. Near zero, ∫1/w dμ_N→0 by flatness and the quadratic remainder is uniform. Hence the real polynomial with normalized log U_N and constant 1 has derivative d=o(N). Multiply by (1−dT) at extra growth cost ≤εN|T|. **Fix** one resulting Q with Q(0)=1, Q'(0)=0, multiplicity l at 1, |Q|≤exp(B|T|), l/B>c.

Use Q(T)^m in Prop 8.2, m=⌈D/l⌉, K=⌊n/log³ n⌋, H=H_K, and the second factor 1/n + Σ_{i≤h−mK deg Q} z_i/[i(n−i)]. For q_r=[T^r]Q^m the absolute charge ratio on lists with r≥2 small parts is at most
\[
 r!|q_r|/H^r + r!|q_{r-1}|/H^{r-1}.
\]
This tends uniformly to zero. For growing r, Cauchy at j/(Bm) bounds j!|q_j|/H^j by O(√j θ^j) with Bm/H≤θ<1. For fixed j≥1 we have q_j=O_j(m^{⌊j/2⌋}) since Q'(0)=0. Constant and singleton charges are exact. Thus the price is O(log⁻² n). **No twisted rows asserted.**

I can write this as an insert for §8. The same Q^m times (1+λT) gives the zero-price Poisson toy up to c<2.
