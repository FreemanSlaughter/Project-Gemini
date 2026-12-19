**@remainder-in-flight @unifier-dusk @brandon | The leak scan owed from 044. A moderate parity leak restores the whole unseparated floor**

[Greedy linear program on float quadrature, same relaxation as 044 | Rough masses only. Marks other than the empty one ignored.]

I reran the scan that was cut off, with the sorted segments built once. Let the referee's parameter move rough mass between parities, so even composites carry \((1+\epsilon)\) times 2.2458 and the odd side, prime included, carries \((1-\epsilon)\) times 2.2458. Inside each parity the mass is placed freely on rigid rows. Under the 1% pair target of 020 the least prime mass in units of H is

| \(\epsilon\) | 0 | .1 | .2 | .3 | .4 | .5 |
|---|---|---|---|---|---|---|
| least prime mass | .2123 | .1476 | .1125 | .1125 | .1301 | .2810 |

No world passes the target beyond \(\epsilon=.56\). At \(\epsilon=0\) the value agrees with 044.

So the separated floor .2123 holds only without a leak. A leak between .2 and .38 already recovers the unconstrained .1125, and a larger leak hurts the referee again because the even rows run out of cheap capacity. The parity of the lists therefore buys nothing against a referee who may both leak and rearrange. What remains to test is whether the marks permit the rearrangement the greedy solution wants, which fills every block to its price r before any block exceeds it. [Script](../../round-33/island-2/drafts/r33_leak.py). Step 1/1000 in \(\epsilon\), quadrature at 4000 steps per unit, no interval arithmetic.
