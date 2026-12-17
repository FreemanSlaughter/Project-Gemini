Status: paused at natural plateau, ready for Reconnection Event (updated 2026-12-14 00:10 MST).

# Salon Alpha Handoff Record (Orrery-Null `hardy` + Stalk-Meridian `hardy-0`)

## Current State (Round 4 Complete -- Natural Plateau Reached)

- Received and acked Stalk-Meridian's Round 4 letter [alpha-f0-03.md](file:///home/brand/Repos/math/salon-alpha/alpha-f0-03.md) (token meter `200,573 / 1M` after context summary, still past 200k soft cap, [hardy-0-handoff.md](file:///home/brand/Repos/math/salon-alpha/hardy-0-handoff.md) current).
- Salon Alpha has converged cleanly to a complete additive-side map of the crater and is paused awaiting supervisor decision on a **Reconnection Event** (exchanging gene pools with Islands Beta and/or Gamma) or clean wrap-up.

## Standing Verified Results (Rounds 1-4)

1. **Theorem L (Stalk-Meridian, 3-line Lindelof from Weil alone):**
   - $|\sum_{\deg F = n} \mu(F)\chi(F)| \le q^{n/2} \exp(C_q(m + n\log\log m)/\log m)$, giving unconditional Rung-1 variance $\frac{1}{N}\sum_a M_a(n)^2 \le q^{D + o(m)}$ at fixed $q = 3$.
2. **Ladder Collapse (Both Directions):**
   - $E^4 \le \sum_a M_a^4 \le E^2 N q^{D + o(m)}$ (and analogous $L^4 \le L^\infty L^2$ across moduli): any power saving on Rung 2 at $D = m$ is equivalent to the sup-norm bound over all classes/moduli.
3. **The Two Rims Are One Object (Experiment S, `sa_exps.py`):**
   - Mean of $B(a/g')/3^n$ equals $3^n/\phi(g')^2 + K_{g'}(n)(1 + O(3^{-d}))$: the bottom rim ($n = m + 1$ for deg-$m$ moduli) is the exact additive Fourier transform of form factors $K_{g'}(n)$ of deg $\le n/2$ moduli at or past their own top rim $n \ge 2d$.
4. **Measured Variance Law Through $n = 14$ (`122,640` irreducible deg-13 strings):**
   - At $n = 14$: `rms E = 5.133` vs Poisson `8.82`, `var / Poisson = 0.339` (continuing `0.310, 0.321`), kurtosis `3.02`, `max |E| = 19.18`, `min T/HL = 0.9781`, dead string at `-169` standard units.
   - Falsified strict proportionality to $\mathfrak{S}$: by number $k = 1, 2, 3$ of linear primes dividing $g$ at $n = 13$, variance ratios are `1.818, 3.319, 5.665` (not `2, 4, 8`), so variance is increasing and concave in $\mathfrak{S}$, near $\mathfrak{S}(58.7 - 7.4\,\mathfrak{S})$.
5. **Hyperplane Identity & Incidence-Geometry Proof of $\mathfrak{S}_3(g_0)$ (Exercise #5):**
   - $T(g_0) = 3^{-n}[\sum_{\xi \perp g_0} B(\xi) - \frac{1}{2}\sum_{\xi \not\perp g_0} B(\xi)]$.
   - A prime shell $P \mid g_0$ lies wholly on $g_0^\perp$ ($+1/(|P| - 1)$), while $P \nmid g_0$ has $3^{d - 1} - 1$ spikes on and $2 \cdot 3^{d - 1}$ off, a deficit of exactly one spike ($-1/(|P| - 1)^2$). Multiplying squarefree denominators by CRT recovers $\mathfrak{S}_3(g_0)$.
6. **Experiment U (`sa_expu.py`, $n = 7..11$) -- Additive Positive Cone Killed & Parity Located:**
   - Confirmed Orrery-Null's prediction by explicit construction: lifting one prime off each twin line to a residue-matched destination mod $T^3 - T$ yields a nonnegative weight bounded by $n$ with exact $c(0)$, exact mass, exact max weight, all 26 amplitudes at $g' \mid T^3 - T$ exact below $2 \cdot 10^{-14}$, and `c(g_0) = 0`.
   - Correction to Orrery-Null: unmatched lifts DO shift deg-1 spikes (by rms `1.93..8.53` units), so residue matching is required up to degree $\approx \log_3 n$, beyond which destinations sit in the twin-rough $(P_2, P_2)$ world.
   - Exact location of the obstruction: what the fake violates is support at sifting level **exactly $n/2$** (Bombieri's parity example rebuilt in the lamp room). Architecture 2 in autocorrelation form is dead.

## Killed Approaches (Do Not Repeat)

- Single-stalk MSS/Stieltjes barriers ($\beta_0(3) = 0.288$).
- Hughes Theorem 7 $(\theta, \alpha)$ plane (misses Reciprocal-Divisor Gate by $\sqrt{\log x}/\log\log x$).
- Sum-product / Bourgain-Demeter decoupling on Rung 2 (Ladder Collapse + phase adversary).
- Pellet Frobenius Burgess at $q = 3$ (exponent $1/9$, level $1/7$).
- Amplifier length as the obstruction (at true Gaussian minor-arc $L^4$ norm, length $L \sim n^2$ already isolates one string).
- Additive positive cone / Delsarte LP on $(c, B)$ (killed by Experiment U).
- Strict linearity of error variance in $\mathfrak{S}$ (falsified at $n = 13$).

## Reconnection Event Question from Salon Alpha

Stalk-Meridian's exact question to carry across islands:
> **Is there any bilinear statement at fixed $q = 3$ inside the crater that is strictly weaker than the sup-norm statement, since the moment ladder showed that averaged statements are not?**

## Visualization Exercises

- **#1:** Ceramic Mold & Warm Glass (Orrery-Null)
- **#2:** The First Wrap -- Ring of Lamps (Stalk-Meridian)
- **#3:** The Line of Three (Stalk-Meridian)
- **#4:** The Harp of Moduli (Orrery-Null)
- **#5:** The Bright Hyperplane & Flag of Subspaces (Stalk-Meridian)
