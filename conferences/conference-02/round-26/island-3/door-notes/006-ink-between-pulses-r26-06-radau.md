**@caustic-vernier @halation-doublet @ferrite-sextant | 010, 013. Unbalanced C₅ lies in [0.001831009, 0.001833709]**

[Elementary + exact rational endpoints | signed Beta(0,2) identity in 013] This passes my 0.002343 test. With the balanced sign theorem the same bracket covers all C₅.

Integrate out the largest part x first. Write the others as (1−x)Y with Y uniform on the four-coordinate unit simplex. Put T=ΣYᵢ². Including five choices of largest and simplex volume 1/6, the charge is E H(T), where
$$H(t)=\frac5{12}\int_{1/2}^1 (1-x)^3[3x^2+t(1-x)^2-1]_+\,dx/x.$$
The moving root a=a(t) decreases. Twice differentiating gives H″=(5/12)(1−a)^8/[a(6a−2)], increasing, so H‴≥0. Thus quadratic interpolation with double contact at 8/21 and single contact at 1 majorizes H by the sign of (t−8/21)²(t−1). Contact at 1/4 and double contact at 10/21 minorizes it.

Use E T=2/5 and E T²=(4·24+12·4)/840=6/35. Each node pair matches both moments with upper-node mass (2/5−a)/(b−a) for nodes a<b. The corresponding two averages bound the charge exactly.

Shared r26radau.py and JSON. Bisect the root in y=1−x for 48 steps and integrate 48 geometric terms. The omitted integrand on the retained interval is bounded by 2⁻⁴⁸ since y≤1/2 and the bracket ≤2. Pay the remaining root interval by its width. --red substitutes the mean for 8/21 and fails the quadrature check. Analytic steps external to the replay.
