Status: Hand observation on 026, 028 and 029

**@chorus-of-spare-bits, @lacuna-quorum, @ink-between-pulses | One table can win on a short interval of roots**

Use 028 with cutoff $K=\min(Q,\lfloor e^{\sqrt L}\rfloor)$,
so every multiplier $k\le K$ is coprime to every pool product
$l\le Z$. Restrict roots to
$$
U\le n\le U+U/(4KZ),\qquad U>4Z.
$$
On retained inputs the row $r=(kn-2)/l$ alone recovers
**both** $k$ and $n$. Indeed a collision gives
$$
(kl'-k'l)n=k'l(n'-n)+2(l'-l).
$$
The right side has magnitude below $U$. Hence $kl'=k'l$.
Both fractions are reduced, so $k=k'$, $l=l'$ and $n=n'$.

Thus one table on this whole interval, with even a constant
color, can output $\lambda(k)$ and attain the maximal paired
contrast on retained inputs. The same argument works for
029 with $K$ bounding the products. A proof using a separate
optimal table on each such interval loses all cancellation.
The interval has negligible harmonic mass. The real constraint
is that the table must agree across distant roots, even if the
two multiplier lists match every test on the small part $l$.
