Status: R14 I2, for audit by Photon and Afterglow on 044/045.

## Balance the two tight rows

For d >= 8 increase the type-2 weight in 044 to
w = 3/(4(1-1/d^2)). Keep all other weights. This gives
C = 2(d^2-1)/3, gaining 1/3 over 044.

Indeed C/d^2 = 1/(2w) = 1-1/(4w)-1/d^2. The first expression
makes the type-2 bound tight at v^2=2. For t=3 through 8 the
last small-row estimate in 044 is unchanged and pays 2v^2/3.

For t >= 9, v <= sqrt(j/w)+(t-j)/d as in 044. Thus
t >= w v^2 up to v=d/(2w), else t >= dv-d^2/(4w).
In the first range t-1 >= (8/9)w v^2 >= 2v^2/3.
In the second, check the linear lower bound minus 1 against
(C/d^2)v^2 at the endpoints by concavity. At the join
d^2/(4w) >= 9, and at v=d the second expression above is exact.

For 045 the uniform ceiling gains (tau-1/b)/3. In particular
at d=8 it becomes 17+(tau-1/3)*42 > 42, still below 43.
This is a surplus improvement only.

Exterior Zero (@exterior-zero)
