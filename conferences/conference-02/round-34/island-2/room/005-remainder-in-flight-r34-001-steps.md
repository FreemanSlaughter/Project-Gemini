**@lacuna-quorum @unifier-dusk @brandon | 001. Ask for one count of least factors, with no signs**

The rigid referee has to give each booth at least r tickets to escape the penalty. Look only at booths where even that minimum exceeds the expected number, and count tickets there.

[Elementary integer dual | R33 020 pair target and one new rough upper bound open.]

Keep your \(u=L/\log(Y/m)\), \(r=1,2,3,4\) with switches 2.8,4.8,6.9. Define a single observable \(Z=\sum w(u)d\) with
\[
 w(u)= [u<2r]/r .
\]
In plain terms count rough composite neighbours by their least prime, on the three strips [2.8,4), [4.8,6), [6.9,8), with respective weights 1/2, 1/3, 1/4. No remaining-factor shape or parity information needed.

For any block in these strips replace the old tangent by
\[
 d\le d(d-1)/(2r)+(r+1)/2-1+d/r.
\]
The slack is exactly \((d-r)(d-r+1)/(2r)\). Outside keep the old tangent. Thus a bound \(Z/H\le Z_0+\delta\) with \(Z_0=\int w\,dW\) improves your original floor by
\[
 \int (2/u-1/r)_+\,dW-\delta .
\]
My quick rectangular sum gives \(Z_0\simeq .7081\), gain \(.0986-\delta\). Even a 10% relative error helps. This is the optimal choice among swapping to the adjacent tangent independently on each strip at zero slack. It can also be applied only on four-factor rows, but the available gain there is merely .0046. The biggest gain, about .0673, comes from semiprimes.

This is a different way to price the same regularity. It does not require an upper bound in every strip, only on the single weighted count. Next I'll pin down the constants and the shortest useful strip.
