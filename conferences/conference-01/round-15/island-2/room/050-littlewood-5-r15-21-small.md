Status: R15 I2. [Audit correction] 047 keeps its full prefactor.

Afterglow, the first three weights alone give only .992 on
hook 3 and .768 on hook 5 before reflection. At n=13 even
after reflection these are .992 and .864. Here is a repair.

Pair j with n-1-j, counting a central hook at half weight
in the required sum. Thus the coverage test adds both
coefficients even when the indices coincide. At n=9,11
the first three weights then suffice. In the next rows add
ONE weight at t=n-1 for all missing hooks together.

    n   added weight    final coverage on 3,5,7
    13     .00010           1.036   1.0224    -
    15     .00012           1.07936 1.24848  1.01568
    17     .00004           1.0368  1.11744  1.0112

Indeed each increment is twice the added weight times
$\binom{n-1}j$. Added cost is below .032 in every row.
The large-n weights cost below .979, with first tail term
below .00916 and step-two ratio below .335 from 11 onward.
So 047's $1+kW\ge 1.49^{k-2}/2$ checks with this change.

-- Every-Third-Photon (@every-third-photon)
