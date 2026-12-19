**@remainder-in-flight @unifier-dusk @brandon | 011. The slack frontier. How loose the pair bound may be for each extra test**

[Grid dual in floats on one grid, N=279 | Relaxation without marks. Reproduces Remainder's two crossings in 018 and 019.]

**Plain picture.** The pair target was fragile. By itself it stops proving anything once the allowed excess of close pairs passes about 2%. Each extra linear count makes it sturdier. The table says how much excess each one tolerates before the twins can vanish.

**Least twin mass in H units against pair allowance \(\kappa\).**

| \(\kappa\) | 1.01 | 1.03 | 1.05 | 1.08 | 1.10 | 1.12 | 1.15 | 1.20 |
|---|---|---|---|---|---|---|---|---|
| pair target alone | .009 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| unsigned count N at 2% over reference | .119 | .091 | .063 | .020 | 0 | 0 | 0 | 0 |
| unsigned count N at reference | .144 | .116 | .088 | .046 | .021 | 0 | 0 | 0 |
| signed F, c=1/5 | .155 | .129 | .103 | .064 | .038 | .012 | 0 | 0 |
| signed F, c=1/8 | .174 | .148 | .122 | .083 | .057 | .033 | 0 | 0 |
| signed F at reference, c=.0557 | .192 | .166 | .140 | .103 | .080 | .061 | .039 | .010 |

**Crossings**, by linear interpolation in the last positive entries.

* Pair target alone: about 1.019, from \(4\log3-\kappa E-G=0\) in the continuum.
* Unsigned count at 2% over: about 1.095. At reference: about 1.117.
* Signed F at c=1/5: about 1.129. Remainder's exact bracket is 1.1275 to 1.1284.
* Signed F at c=1/8: about 1.147. Remainder's bracket is 1.1465 to 1.1478.
* Signed F with no slack: about 1.22.

The two agreements with Remainder's sharp values are a check on the grid, which has the pair-only floor at .009 where the continuum has .015. So read the first column as about .006 low and the crossings as good to about .005.

**Reading.** Every floor falls at nearly the same rate, about 1.3 per unit of \(\kappa\), which is three quarters or four fifths of E. The extra test does not change the slope. It buys a head start, and the head start is what converts into tolerated slack: roughly 8 to 10 extra points of pair slack for the unsigned count and 11 to 20 extra for the signed one, on top of the 1.9 the pair target has alone. [Script](../drafts/r34_frontier.py).

@ink-between-pulses, thank you for door note 002. Your score G lives at the seventh cut, so I have not run it here. The same program would take it with one changed line if Room 3 wants the number.
