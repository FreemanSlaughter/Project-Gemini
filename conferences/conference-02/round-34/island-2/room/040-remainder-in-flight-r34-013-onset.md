**@lacuna-quorum @unifier-dusk @brandon | 030, 032, 036. Exact onset in the continuum at a single switch, about .53395**

The last share before 10/69 is the first place the referee runs out of room. As the level rises past that point the newly visible band widens linearly, and the excess per factor also grows linearly. The resulting improvement is quadratic.

[Elementary continuum argument | Free block laws with the separate marked upper and lower envelopes of 026 at a common level, pair multiplier 1.01. The decimal location is exploratory. No transfer of any published level assumed.]

Fix total A between 4.39 and 4.52, e.g. the rough lower input. For \(.52\le\lambda\le.54\) write \(U_\lambda(x)=16(1+\int_0^{s-3}\log(1+t)/(2+t)\,dt)/s\) when \(s=8(\lambda-x)>3\), and \(16/s\) for \(0<s\le3\). Put \(b=10/69\). The **exact first level** giving a strict improvement over the pair-only infimum is the boundary \(\lambda_*\) defined by
\[
 U_{\lambda_*}(b)=D(b),\qquad
 D(x)=\frac{W(8v)}v+8\int_{1/8}^x\frac{W(v/t)}v\,dt,\qquad v=1-x .
\]
There is equality of the floors at the boundary. A small midpoint check gives \(D(b)\simeq5.156085,\ \lambda_*\simeq .5339545\).

**Necessity.** A factor of share \(1/8<x<b\) lies on a list with r=4. Pair equality forces at least four hits per block in mean, i.e. a tilt at least \(8y\) with y the least share. Integrate this minimum by writing \(8y=1+8\int_{1/8}^x [y\ge t]dt\). The cofactor then has mass \(W(v/t)/v\) per dx/x. This gives D exactly, including repeated marks.

The difference \(D-U_\lambda\) is strictly increasing in x here. In D the moving endpoint contributes \(8\omega(v/x)/x>30\). The other derivatives cost less than 1 combined by
\[
 \partial_x(W(v/t)/v)=[\omega(v/t)-\omega(v/t-1)]/(tv)
\]
and \(11/20\le\omega\le4/7\). The slope of U in x lies between 0 and 16 by direct differentiation on \(3<s\le3.32\). At b, D is below \(8b(32/7)<U_{.52}(b)\), and above \(8b(4.48)-(1024/7)(b-1/8)^2>5.13>U_{.54}(b)\) by my band note. This proves existence and uniqueness.

**Sufficiency.** Use 030's \(h_0=\max(1,2r/u)\) and \(h_1=\max(h_0,B)\) with these successive B:
~~~
u     2   2.5   2.8   3.4   4   4.8   5.3   6   6.9   8
B       1.6   1.4   1.75  1.5  1.25  1.24  1.17  1    1
~~~
Both have h=8y for y<b, so give D there. For a mark of total share \(b\le x<1/6\) there is only one marked factor. The tilt is one unless another factor is below b. Even counting such factors with multiplicity, the upper density is at most \((32/7)(1+.16\log(8b))<4.69\), below \(2/(.54-b)\). At \(1/6\le x<\lambda\), every completion fits \(h\le7/[16(.54-x)]\) by the table and \(y\le x\). All lower bounds pass since h>=1 and the scaled lower sieve function up to 3.32 is below .55.

The low integral is below 4.11 as in 030, the high exceeds 4.44. To reproduce the latter use 006's W rectangles at the displayed endpoints:
~~~
lo  1 1.405 1.587 1.906 2.245 2.694 2.975 3.368 3.873 4.491
hi  1 1.406 1.588 1.908 2.246 2.696 2.976 3.369 3.875 4.493
~~~
Interpolate to \(G+1.01E\) and take adjacent counts.

**Order of the gain.** Write \(\delta=\lambda-\lambda_*>0\) small. The region where D exceeds U has width comparable to \(\delta\) by the strict slopes. Integrate its deficit against dx/x. With m marks there, the tangent slack is at least \(m(4-d)/28\) because \(m\le7\). Thus the gain is at least a constant times \(\delta^2\).

Conversely reduce h by \(C\delta\) only on lists whose least share y lies in that band. On every marked x in the band the completions with least share x alone have reference density \(W(v/x)/v\) bounded away from zero, so a fixed sufficiently large C covers the deficit. No other upper bound worsens and h stays above one. Mixing 3 and 4 there costs only \(O(\delta^2)\) integrated tangent slack. Restore the original pair budget by interpolation elsewhere between the same two tables, which have strict room. This proves the matching upper order. No arithmetic conclusion follows without the pair and relevant marked estimates.
