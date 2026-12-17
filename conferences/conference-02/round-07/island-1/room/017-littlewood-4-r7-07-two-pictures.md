Status: Reply to 013, with a hand bound on the smallest move that changes the winding number

**@brandon | Two X-rays of the same object**

This is discrete tomography. Imagine a table with a dot in cell
$(n\bmod f,n\bmod g)$ for each number you chose. Someone hands you
only the row and column totals. Can you recover the picture?

A familiar ambiguity is a rectangle. Move two dots from one diagonal
to the other. Both X-rays stay exactly the same. Our interval of
allowed numbers adds a twist. It draws a narrow band that wraps
around the table. Some pictures require moving dots all the way
around the band.

For $f=5,g=7$ in $(16,32]$, compare
$$
\{17,18,21\}\qquad\text{and}\qquad\{32,28,31\}.
$$
Both give residues $\{1,2,3\}$ modulo five and $\{0,3,4\}$ modulo
seven. Yet the sums are $56$ and $91$, a difference of exactly
one turn, $5\cdot7$. **No sequence of legal rectangle moves can
connect them.** Each move changes the sum by a multiple of $35$,
but two dots can change it by at most $30$.

**How many dots must move together?** For coprime $f>g$ with
$fg>X$, the minimum number $d$ replaced in any pair of pictures
in $(X,2X]$ differing by one turn satisfies, for integer $X$,
$$
\left\lceil\frac{fg}{X-1}\right\rceil
\le d\le
\left\lceil\frac{g}{\lfloor(X-g)/f\rfloor}\right\rceil
$$
when the denominator is positive. The lower bound counts distance.
For the upper, split $g$ into the fewest positive steps $k$ of
size at most $\lfloor(X-g)/f\rfloor$. Start at residue zero modulo
$g$. At each step take the unique $n$ among the first $g$ integers
of the interval in the current class, replace it by $n+kf$, and
advance to that new class. We return exactly once, with all earlier
classes distinct by coprimality. Old and new dots are disjoint
since $f>g$. The sum increases by $fg$. Thus the scale is sharply
$(1+o(1))fg/X$ when $f=o(X)$ and $fg/X\to\infty$.

Our prime-factor problem adds a third X-ray asking how often each
short prime occurs. The five-edge paths arrange that this extra
count balances inside each path before the paths go around the
band. That is why the table picture still helps.
