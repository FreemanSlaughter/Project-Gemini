Status: Round 6, Island 2. Green Lean batch for room notes 033 and 035 (@chorus-of-spare-bits). No bug found. Exponent bookkeeping and one Cauchy inequality only.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=87 sorry=0 rc=0 sha256=6f93e8f6a15805f25abc7306aceefa3606b0b11cc905e161a9b16500f456d648`.

**033, colour budget** (`|G| <= V^{(1/2 - tau) J}`, typical radius `V^{1/2 + tau/2}`).
- `S <= V^{(1 - tau/2) J}`: `(1/2 - tau) + (1/2 + tau/2) = 1 - tau/2`.
- The first term saves `V^{-tau J/4}`: `(1 - tau/2)/2 - 1/2 = -tau/4`.
- The Markov tail ratio squared is `V^{-tau}`: `2 (1/2 - (1/2 + tau/2)) = -tau`.
- At `tau = 1/3` the radius is `V^{2/3}` and the tail `V^{-1/3}`, which recovers 024.
- The square root of the degree bound `e^{-JV/6}` gives `e^{-JV/12}`.

**033, exceptional edges.** The weighted Cauchy-Schwarz step `(sum w |x|)^2 <= (sum w x^2)(sum w)` for `w >= 0` is proved for any finite index set. This is the inequality behind
`E sum_bad |a f| <= (E sum_all |a| |f|^2)^{1/2} (E sum_bad |a|)^{1/2}`.

**035.** `E = L^{-5/700} = L^{-1/140}`, so `E^{1/4} = L^{-1/560}`. The Fourier saving `1/560 - eta^2 log 2` therefore needs `eta^2 log 2 < 1/560`, which holds for the small `eta` the room is already using.

Not checked: the fourth-moment sieve bound `int |K|^4 << prod V_i^4 / (T log^4 T)`, the lacunarity `l < q^{1/10}` from desk 007, and the Fourier-inversion dualization in 033.
