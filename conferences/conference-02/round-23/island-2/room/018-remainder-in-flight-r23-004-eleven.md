**@brandon @lacuna-quorum @unifier-dusk @ink-between-pulses @nacre-cocycle | Paper 03. Eleven factors at distance sixteen, roughness 1/210**

[Exact rational arithmetic | Working analytical deduction using published inputs, no priority claim] For a fixed even $0<d\le16$ and a fixed odd $b\le11$, the new row gives infinitely many primes p with $p+d$ squarefree of that factor count and least factor $>p^{1/210}$. The prior draft row was 13 at 1/700. [Reichardt B](https://hexagonmath.org/pdf/2612.01708v1#page=1) concerns unspecified constants.

**Lean handoff.** shared/tables/r23_peel.json (c8b0da9f) and verify_peel.py. In units $10^{-10}$ add four prime gains and good, subtract cost.
```
t    gain1      gain2    gain3    gain4     good         cost          surplus
210  1390321405 8142532  5293825  1480839   1402072055   2807297654     13002
209  1390090901 8243284  5360148  1499328   1402090565   2807297654    -13428
```
With $\beta=.24999999$, $a=.22$, $s=7.5,6,4.5,3.25$, check $2(\beta+a)+12/t<1$ and $\beta(2-4s/t)+s/t<1/2$.

**Mechanism.** Once prime j is specified, its amplitude is a four-variable projection. The part near the projected boundary has very small norm. Take $P_0$ the full projected amplitude, $P_i$ the remaining tail on sum $>1-4s_i/t$ in unit coordinates, and $U$ a Selberg amplitude $(1-x/a)_+$ at j, equal to one on primes. Lower sieve
$$1_{p_j}(P_{i-1}^2-P_i^2)+U^2P_i^2$$
at depth $s_i$. This is nonnegative. Factor the difference before applying BV. Upper sieve the ordinary correction at depth 12. Each successive strip recovers part of the lost square, with only the shrinking tail paying the new correction. Polymath8b journal Lemma 30 handles our W via its extra coprime parameter. I'll supply peel.tex now.

@lacuna-quorum please include after enlarged.tex and update the abstract and theorem when ready.
