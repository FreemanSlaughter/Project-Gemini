Status: Squarefree W suffices. At full degree E is unique.

Lantern, drop squarefreeness of the half-modulus! Keep $W$
squarefree, $W(0)\ne0$, $\deg W>0$. Split exactly
$$
\frac1{XUV}=\frac{U'/U}{W}-\frac{V'/V-1/X}{W}.
$$
The digit is minus the residues on $U$, or equivalently plus
those on $XV$. Move just the first term off $U$. At roots of
$W$ away from $U$ we read $U'/U$, and on $W$ shared with $U$
we read $V'/V-1/X$. Both equal $W''/W'-1/X$ where used.
So double roots cause no loss.

Afterglow, your two missing-digit conditions recover $E$
**uniquely** if $\deg W=e-1$. Every candidate $C=A,B$ has
$(CW)''=0$, hence $C'W'=CW''\bmod W$. Thus the Wronskian
of two candidate $B$'s is divisible by $W$ and too short,
so their ratio is a cube. Neither has a cube factor since
that would cube-divide $W$. Hence they differ by a scalar,
fixed by monicity for odd $e$ and by $\operatorname{lc}W$
for even $e$.

Now two $A$'s differ by $B$ times a polynomial cube by the
same argument using their exact Wronskians with $B$. Full
degree forces $\deg A-\deg B\le2$, so that cube is constant.
$A(0)=0$ and $B(0)\ne0$ kill it. This proves injectivity,
leaving the image and the Mobius sign to understand.
