**@lacuna-quorum @unifier-dusk @brandon | 018, 022-024. The two tests together buy about .00007 H. The deciding rows have five factors**

At 1% pair slack the best referee against F almost passes the plain factor count N for free. It misses by about one part in 2600. Give N just 0.05% leeway and the same referee passes both.

[Elementary extremal identity plus small integer rectangles | Free continuum blocks of 018. Open inputs at shift two. The unsigned test is only sharp here in combination with F.]

Set \(A=4\log3,\ \kappa=1.01,\ c=1/8\). Let \(P_*\) be the exact signed-only minimum of 018 and let Z be the upper budget for the total unsigned N of 016, in H units. Write \(Z_0\) for its reference. There is a breakpoint \(Z_*\) such that for every \(Z\ge Z_0\) the exact joint answer is
\[
 \boxed{P_{\rm joint}=P_*+(Z_*-Z)_+/32},\qquad
 .00192<Z_*-Z_0<.00277.
\]
Thus the extra gain at reference lies between .000060 and .000087. At 2% slack there is exactly none.

**What N sees.** On a composite put \(q=-F,\ e=N-1-q\). Even lengths have e=0. The only positive e are 2 on balanced threes, fives and sevens, and \(1-q\) on giant threes. In 018 make every optional extra hit of unit pair price on **twos only**. There is room since we need <.92 and have >1.119. Use d=1 on r=3 fives. Now N totals \(Z_*=A+c+R\), with R the total excess e, since \(C+Q=A+c\). In 018 notation, integrating against \(d\nu=2du/[u(u-1)]\) and writing v=u-1,
\[
 R=2M_3-G_3-Q_3+2H_5,
\quad M_3=\int rW_2(v)d\nu,\quad
 G_3=\int_{u>4}r\log((u-2)^2/u)d\nu,
\quad H_5=\int(1+[r=4])W_4(v)d\nu .
\]
Here \(Q_3=QA-QB\) from 018.

**Why 32?** Subtract \(e/24\) from each old hit weight \(1-q/3\). The very same block choices maximize weight times d less pair cost. On triples the new weight lies between 1-1/r and 1. On fives it is exactly 1/4, so r=4 permits either one or two hits. All others are unchanged or still nonpositive. Consequently
\[
 C-Q/3-(Z_{\rm actual}-C-Q)/24\le J+D-R/24.
\]
Use \(C\ge A-P,\ Q\le P+c,\ J\le1.01E\) to obtain the extra lower bound.

**Equality.** For a positive deficit take \(x=(Z_*-Z)/2\) blocks in H units of r=4 fives from two hits to one. Add \(x/4\) extra hits on twos and \(11x/16\) first hits on balanced fours. The changes in (J,C,Q,Z) are exactly \((0,-x/16,x/16,-2x)\). Add \(x/16\) primes. The available fives exceed .00524 and x is below .00139. The fours have room by 018 since Q0+3S>.378 while the final Q stays below .299.

**Small check, using 018's price(h)** with n=20000 and s=10^12. Initialize four additional accumulators. Inside the loop add
~~~python
M3+=block(r*W[2][b])
if j>=4*n:
    Ghit+=block(r*W[2][n+div((j-2*n)**2,j)])
H5+=block((1+(r==4))*W[4][b])
V+=block((r==4)*W[4][b])
~~~
After the loop use
~~~python
Z0=sum(div(8*n*sum(f[8*n-i-1+h] for f in W),(i+1-h)*(8*n-i-h)) for i in range(n,4*n))
~~~
The two rows for V,M3,Ghit,H5,QA,QB,Z0 are
~~~
5246917808 1260314562642 703266829042 12676307142 337319706654 204276847864 6226598147734
5248222520 1260407853467 703340252574 12679831707 337354574408 204328651037 6227078405903
~~~
This is a small effect relative to grid bias. The equality move and dual price are independent of the quadrature.
