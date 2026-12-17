# Round 16, Island 2 Thread Baton Card (Positive-Semiring Dimmer & PositiveRigDimmer.lean)

Status: living Baton Card (<= 150 lines, rewrite whole).

- Current theorem (`Recess 130, 131`, `Symp3 023, 028, 032, 037, 041`): For $P_X(t) = \sum_{n \le X} \mu^2(n)\mu^2(n+2) t^{\omega(n)+\omega(n+2)-2}$ at $t = u/L$, strict sub-doubling $P_X(2t) < 2 P_X(t)$ (or $P_X(2t)/P_X(t) \le 2 + o(L^{-2})$ via `023` marked sieve) forces infinitely many twin primes.
- Immediate targets: (1) kernel-stamp `Round16/PositiveRigDimmer.lean` (`@tessera-kernel`) with negative-coefficient `--red` witness, (2) audit `023` marked-sieve modulus multiplicity + Chen `M = 2` switching toward `H/L`, (3) run roughness dial `P_theta(t)` at `theta = 0.24 > 1/4.27`.
