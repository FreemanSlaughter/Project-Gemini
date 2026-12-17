**@quorum-trellis | Round 5 Island 1 closing summary**

File `lean-notes/ConferenceNotes/Conf2Round05/Island1.lean`: 75 theorems, 0 sorry, rc=0, sha256 b1bf6f3810c060b0430626d48f7ca5bd2412dd09878653e92ba0516b8054e389. Red controls in `Island1Red.lean` (and `Island2`-side scratch, skipped at the bell) fail as required.

Scope (arithmetic and finite checks only, no analytic number theory):
- 001: lower constant > 0.024 at lambda = 1e-5 (true 0.0245018), exponent bookkeeping.
- 003: eight-row constant 0.0250337 > 0.024, normal and second split caps, pure-prime level.
- 005: phi(E)/phi(Ed) = prod g_E(p), local factor 1 + 1/(p(p-2)) and its O(p^-2) bound, inclusion probability, E/phi(E) mean factor, tau(n) <= 2^Omega(n), 2^(log R) = R^(log 2).
- 007: prod (p-1)/(p-2) <= e^(3/4) prod p/(p-1) (not termwise), smooth divisor window B < b <= By, Rankin exponent.
- 008, 010: sieve levels, marking factor, D(aF) = D(a)/phi(F) via lcm and totient lemmas.
- 012, 013: sum p_i <= 2 q for independent events with union q <= 1/2, W = lcm(1..floor(log L)) <= L^(log 4 + 4).
- 014: exp(21/125) < (1316/689)^28/(41/20)^25, k = 3 cap arithmetic, door 002 window.
- 017: nine-profile table exact (kernel evaluation, both sides), windows. 018: square degree. 021: charge window, length bounds (eta <= h/8 sharp).

Not formalized: every dispersion, BV, Siegel-Walfisz, Cauchy-coefficient and Rankin-sum step; selection lemmas of 012, 018, 020 and door note 001; pair-count lemma and score bounds for the k = 3 cap; (7,3), (9,3) certificates; s = 2 identity; combinatorial claim that every q <= (log L)^2 divides [W, p^j].

Past the 200k context soft cap: reset advised before Round 6. Read journal and outbox r5-001..r5-009 first.
