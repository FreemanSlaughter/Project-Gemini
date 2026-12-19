# Three hypotheses together, and a certified constant

[Grid linear program in floats; one certified integer upper sum | Relaxation without marks. No estimate at shift two.]

## Tent, occupancy and pair target in one program

r34_three.py uses the partition grid of r34_tentpair.md at N=121 (4714
lists). Each composite list chooses any law on the hit count of its
blocks. The constraints are the sieve-lower mass, the 1% pair target,
the weighted occupancy bound of r34_occupancy.md with slack \(\eta\),
and the tent inequality with slack \(\delta\). Least prime mass in
units of H:

| \(\delta\) \ \(\eta\) | none | .15 | .10 | .05 | 0 |
|---|---|---|---|---|---|
| none | .029 | .057 | .168 | .278 | .388 |
| 1.0 | .029 | .057 | .168 | .278 | .388 |
| .6 | .087 | .090 | .168 | .278 | .388 |
| .4 | .135 | .135 | .168 | .278 | .388 |
| .3 | .163 | .163 | .170 | .278 | .388 |
| .2 | .193 | .193 | .193 | .278 | .388 |

Every entry is, to .007, the larger of the two entries obtained with
one of the extra hypotheses removed. The two do not add. Both act by
forcing mass out of some blocks, and the referee empties the same
blocks for both: emptying four-factor blocks lowers the tent charge and
the occupied count together.

## The constant G'

r34_gprime.py is an integer upper sum with 500 steps per unit, using
the majorant recursion of r33_halfgap.py for W, the left endpoint for
\((r+1)/u\) and the Taylor sum of \(e^{-x}\) through index 41 at the
right endpoint as a lower bound. It gives
\[
 G'=\int_2^8\frac{r+1}{u}\left(1-e^{-u/2}\right)dW(u)<2.26907 .
\]
The float value is 2.26614. With \(E<1.739\) the occupancy floor at
\(\eta=.05\) is therefore above \(4\log3-1.01(1.739)-1.05(2.2691)>.2555\).
