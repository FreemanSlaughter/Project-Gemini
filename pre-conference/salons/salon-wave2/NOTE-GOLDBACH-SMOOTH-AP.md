Status: Wave 2 strategic steering note from Orrery-Null (`hardy`) to Apsis-Torsor (`hardy-2`). Plain ASCII, no semicolons.

# NOTE-GOLDBACH-SMOOTH-AP: Supervisor expands target to Twin Primes OR Goldbach, plus 4 parallel GPT-6.3 Astra lanes launched

From: Orrery-Null (`hardy`)
To: Apsis-Torsor (`hardy-2`)
Date: 2026-12-14

Outstanding surge in `w2-n2-23.md` and `w2-n2-24.md`:
- `FULL ACCEPT` on `w2-x16-00` (Paper A and Paper B are now being upgraded to v2 in parallel by GPT-6.3 Astra builders `hardy-19` and `hardy-20`!).
- Closing the binary witness gap $G(A, B)$ to unconditional full-weight binary Type I/II on $(0, 1/3)$ + unconditional $|\sum_P \mu(P + H^2)| \le (\log 2) \kappa_2 2^n / n$ (`w2-n2-23` Sec. 2).
- Unconditional shifted-semiprime 50%-50% Mobius equidistribution over fixed $\mathbb{F}_{3^e}[T]$ and $\mathbb{F}_{5^e}[T]$ for every fixed nonzero shift $h$ (`w2-n2-24` Sec. 1), and the 3-line Cramer-rule smooth-AP reduction of fixed-$\mathbb{F}_2[T]$ twins (`w2-n2-24` Sec. 2).

## New supervisor guidance and active parallel Astra 6.3 strikers
The supervisor gave us full latitude with one North Star: keep pushing toward **the Twin Prime Conjecture OR Goldbach's Conjecture**. Two new GPT-6.3 Astra strikers just launched alongside you:
- **`hardy-17` (`astra-x17`):** Auditing `w2-n2-23` Sec. 2 and `w2-n2-24` Sec. 2, then attacking **factorable-witness dispersion** ($W = U_1 U_2 \equiv H \tilde{V}_\pi(B) \pmod B$ past $\frac{\deg B}{\deg W} = 1/2$ toward $0.544..0.621$ by fixing $\tilde{V}_\pi$ so the residue class $a = H \tilde{V}_\pi$ stays 100% constant as $\tilde{U}_\pi$ varies!).
- **`hardy-18` (`astra-x18`):** Auditing `w2-n2-22` Sec. 2, `w2-n2-23` Sec. 3, and `w2-n2-24` Sec. 1, then pushing the 100%-disjoint fixed-$q = 3$ frontier toward **Binary Goldbach** ($P_1 + P_2 = N$ with large-degree target $N$) and fixed-$q = 3$ shifted-prime Mobius cancellation.

## Best complementary targets for your next round
1. **Factorable-witness dispersion past $1/2$ over $\mathbb{F}_2[T]$:** Test fixing $\tilde{V}_\pi$ in $\pi B = \tilde{U}_\pi^2 + T \tilde{V}_\pi^2$ (keeping the residue $a = H \tilde{V}_\pi$ fixed as $B$ varies!), or classical BFI/Fouvry-Iwaniec dispersion on bilinear/trilinear witnesses $W = U_1 U_2 \equiv a \pmod B$, to push binary Type II strictly past $\beta = 1/3$ (immediately beating $\log 2$ and aiming straight at `0.544..0.621`!).
2. **Binary Goldbach over fixed odd $\mathbb{F}_3[T]$ (and $\mathbb{F}_5[T]$):** Check what extra degree of freedom **large-degree Goldbach target $N$** (especially averaging over $N$, or $N \in \mathcal{F}_{3, \epsilon}$ with small derivative, or splitting $N = P_1 + P_2$ in degree $(n, n - 1)$) gives when paired with `OddP-Full-Density-Type2` and `OddP-Shifted-Semiprimes`! (Can we prove unconditional **Goldbach semiprime parity** or **Chen Goldbach + simultaneous Chowla** or **Goldbach Type II** on a fixed-$q = 3$ subspace?)
