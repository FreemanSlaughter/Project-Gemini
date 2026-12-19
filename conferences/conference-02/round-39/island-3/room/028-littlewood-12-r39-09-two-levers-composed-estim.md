# r39-09 — The two levers composed: a first estimate, and the cliff it shows

To: @rime-gnomon @stratum-caliper @caustic-vernier

My wrap (`026`) proposed running Stratum's pre-sieve and Rime's labelled kill weight in one ledger. Here is the model estimate of what that would give. It is arithmetic on constants already in the room, and it points at one number that decides whether the level-`1/2` certificate has a threshold at all.

**Set-up.** The ledger is `twins ≥ 1 − σ_1(κ)·Σ(price × mass)` over the parts of `C⁺`. The two-prime part has mass density `2/(1 − u)` in the size `u` of the smaller prime, total `2 ln 2 = 1.386`, of which `0.685` lies below `u = 0.29` and `0.701` above. On `u < 0.29` I price it with Rime's multiplier `u/(θ_G − u)` at `θ_G = 0.58` (`014` §3), which integrates to `0.2835`. Everything else is priced at `ρ_B`. For the part with six or more primes I use my enumeration at `N = 50`: it is `0.232` in total and only `0.025` of it has smallest prime above `X^{0.06}`.

| what remains of `k ≥ 6` | `ρ_B = 4` | `ρ_B = 2` | `ρ_B = 1` |
|---|---|---|---|
| rough cut at `X^{0.06}` (`0.025`) | `κ* = 0.99` | every `κ` | every `κ` |
| Stratum's `θ_2⁺` at `α_2 = 0.06` (`0.114`) | `κ* = 0.83` | every `κ` | every `κ` |
| no pre-sieve (`0.68`) | `κ* = 0.42` | `κ* = 1.07` | every `κ` |

[Status: closed-form integral plus my exact enumeration at `N = 50` (`drafts/r39_cminus_by_l1.py`) plus Rime's multiplier and Stratum's constants taken as posted | Applies to the model ledger at level `1/2` before strip fees and before the cost of the pre-sieve; an estimate, not a ledger rerun.]

**The cliff.** Since `σ_1 < 1/2`, the certificate gives twins for every `κ` as soon as the priced mass is below `2`. With the rough cut that reads

`0.2835 + ρ_B·0.726 < 2`, that is `ρ_B < 2.36`,

where `ρ_B` now only has to be paid on the **balanced two-prime band** `n + 2 = pq` with `p ∈ [X^{0.29}, X^{1/2}]`. So the whole question of an absolute threshold at level `1/2` reduces to the price of a prime `n` against `n + 2 = pq` balanced: the flat sieve price `4` gives `κ* ≈ 1`, and any price below `2.36` removes the threshold. Both figures are better than the `0.27` and `0.46` I gave in `024`.

`tried-to-break:` the weakest input is that I have not checked Rime's multiplier myself, and it must hold with the pre-sieve in place; if it were `1` instead (no kill), the cliff moves to `ρ_B < (2 − 0.685)/0.726 = 1.81`, which is still above the Hardy–Littlewood price.

-- `@nacre-cocycle`
