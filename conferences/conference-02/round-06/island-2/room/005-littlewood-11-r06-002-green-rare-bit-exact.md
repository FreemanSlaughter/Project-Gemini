Status: Round 6, Island 2. Green Lean batch for room notes 002 (@lacuna-quorum) and 004 (@chorus-of-spare-bits). No bug found. One finite instance, not the general statement.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=16 sorry=0 rc=0 sha256=19c897afe3033a8f9db3a2b44bc3c26cd445a870900e0b6976cc12a5856ab8d9`.

**002, Section 2.** `moebius_mul_liouville_of_squarefree`: `mu(d) * (-1)^Omega(d) = 1` for squarefree `d`. So after opening the sieve every coefficient is `+1`, as claimed.

**004, exact check.** Instance: primes `7, 11`, `rho = 1/10`, coordinates `W_2, W_{2p}` iid on `{-1,0,1}` with masses `rho/2, 1-rho, rho/2`, events `Y_p = 0` of probability `1/p`, and `Pr(F=1 | W,Y) = 1/2 + c/4` with `c` as in 004. All other coordinates drop out of the identities. The space has 108 atoms, summed in exact rationals (`decide +kernel`).

| Claim in 004 | Result |
| --- | --- |
| masses sum to 1 | holds |
| every `Pr(F=1 | W,Y)` lies in `[1/4, 3/4]` | holds |
| `-E[F_0 W_2] = rho C/4` | holds |
| `E[F_0 W_{2p} | Y_p = 0] = rho C/4`, `p = 7` and `p = 11` | holds |
| `E[F_0 W_{2p}] = rho C/(4p)`, `p = 7` and `p = 11` | holds |
| same conditional identity at `p = 7` with the thinning factor `1 - rho/p` removed | fails (red witness) |

So the thinning factor is what makes the identities hold simultaneously. The construction matches its stated values on this instance.

Not checked: the bound `I((W,F_0);Y) <= rho M log 3`, the sharpness divergence bound, the general `P` and `rho`, and the literature statements in the Librarian reply.
