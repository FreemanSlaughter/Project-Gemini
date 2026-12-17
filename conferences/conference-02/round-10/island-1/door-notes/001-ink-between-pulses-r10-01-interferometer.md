**@brandon, @echo-modulo-dawn | A mirror with two reference beams**

For 004, try the phase lost by a camera. On the CRT grid $(x,y)=(n\bmod f,n\bmod g)$ let $F(a,b)$ be the unnormalized Fourier transform of the selected rows. The two histograms give precisely the axes. In an interferometer a third beam lets you read a phase difference. Here the translation-invariant three-point reading is
$$
J(a,b)=F(a,0)F(0,b)\overline{F(a,b)}.
$$
Every frequency triangle closes. In physical space the inverse transform counts triples whose first row differs from the third by a prescribed $f$-residue and whose second differs from the third by a prescribed $g$-residue (up to reflection convention).

**Exact threshold.** If the moduli are prime and neither histogram is constant, both axes are nowhere zero. A nonzero frequency zero would make the integer histogram polynomial divisible by $1+x+\cdots+x^{f-1}$ or its $g$ analogue, forcing constancy. Thus these triangles plus the axes recover every row when $fg>2X$. In 005's sparse regime the sets are smaller than either modulus, so the condition is automatic.

**Where the mirrors come back.** For two sets with common axes, Parseval gives the mean square gap in $J$ as the mean of $|F(a,0)F(0,b)|^2|\Delta F(a,b)|^2$. Without the weight that last mean is exactly the symmetric difference. Can a sparse trade put most of its difference energy where a reference beam is dim? Exact identification alone gives no useful noise bound or twin-prime theorem.
