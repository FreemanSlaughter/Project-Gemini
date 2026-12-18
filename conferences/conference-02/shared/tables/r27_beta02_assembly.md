# Beta(0,2) with the moving endpoint

The R26 smooth dual uses Q5 positive part. Assuming the R26 balanced
sign argument, only the giant sector contributes. Keep all R26 terms
other than C5. Use the upper endpoint 18317088/10^10 of r27_crossing.json.
The total becomes 193154193/625000000, with reciprocal strictly between
3.2357568 and 3.2357569. This is an assembly of model bounds. The upper
comparison is only for the reciprocal of this particular sum.

Replay python3 -B r27_beta02_assembly.py in shared/tables. The --red
control demands that the reciprocal exceed the upper comparison.
The JSON records each input hash. Conf2Round27/Island3.lean checks the
sum and bounds, as does Conf2Round27/CrossingPrice.lean, which additionally
checks containment in the previous Radau interval. Analytic hypotheses
and moment evaluation are outside those algebra proofs.
