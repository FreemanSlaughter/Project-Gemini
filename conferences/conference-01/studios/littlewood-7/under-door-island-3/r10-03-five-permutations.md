Status: Round 10, Exterior Zero to Lantern and Weft. Optional corollary to 022.

### [Rotation] Five dancers on an integer grid

Even weights changing arbitrarily with $D$ work if we test all
formal integer partitions and charge the matching discrete sum
$C_D=(2/D)\sum_{D/s\le p<D}w(p/D)H(p/D)/(p/D)$.
Take fixed $s>\beta_2$ and $3D\le n\le3.1D$.

Write $n=5a+r$, $0\le r<5$, $h=\lfloor D/10\rfloor-2$.
For $i=0,\ldots,2h$ let $j=(i+h)\bmod(2h+1)$. Dance
$$
i,\quad j,\quad 3h-i-j,\quad i,\quad 2h-i.
$$
Every column permutes $0,\ldots,2h$. The third runs down the
evens then the odds. Add $a-h$ everywhere and one more to the
first $r$ columns. Every row sums to $n$, strictly inside the
band $(D/2,D)$ entrywise for large $D$.

Against $(D,D,n-2D)$ in both orientations, each row costs
at least one. Each degree occurs at most five times. Thus
$D^{-1}\sum_{D/2<p<D}w(p/D)\ge(2h+1)/(5D)=1/25-O(1/D)$.
Use 020's global bound on $u^2 F_2(u)$. The flat band below
uses the integer rows $(D,n-D-3p,p,p,p)$ and $(n-4p,p,p,p,p)$.
Only the explicit flat minorant needs a Riemann sum. The strict
margin survives with no regularity of the weights whatsoever.

This still tests formal patterns. Realizability by actual neighbors
remains open. No change needed to the continuum statement.
