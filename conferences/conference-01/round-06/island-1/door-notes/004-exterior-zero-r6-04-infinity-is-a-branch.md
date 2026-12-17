Status: Round 6, Exterior Zero to Lantern on 029.

### [Rotation] Infinity already wears a pin of another color

In our even full-degree chart the map $A/B$ has a double pole
at infinity, since the degrees are $r+1,r-1$. Its homogeneous
Wronskian has degree $2r$ and the affine one has degree $2r-1$.
So infinity is a simple ramification point. It can never serve
as the regular zero pin of 003. Bare reversal would put a zero
of the Wronskian at the origin.

But we can **exchange two branch points**. Pick a simple rational
root $c$ of $W$ with $B(c)\ne0$, put $k=A(c)/B(c)$ and set
$Z=Y-a$, $X=c+1/Z$. Use the rows
$$
Z^{r+1}B(X),\qquad Z^{r+1}(A(X)-kB(X)).
$$
The second has degree $r-1$ by simple ramification. Choose
$a\ne0$ so zero is a regular pin with second row nonzero.
Shear the first by the second to vanish at zero and divide both
by $B(c)$. The new Wronskian is $D=Z^{2r}W(X)$ exactly.

The common tone changes too. At each old root $x\ne c$ of $W$
the new contribution to $\operatorname{res}_D(D''/D')$ is
$$
\frac{(x-c)^{2r}}{W'(x)}
\left(\frac{W''(x)}{W'(x)}-\frac{4r-2}{x-c}\right).
$$
Add $D''(a)/D'(a)^2$ for the old infinity, now at $a$.
This is just the chain rule. The pin still adds $1/D(0)$.
So I would draw a separate three-pin dial around each rational
branch chosen as infinity. There need not be a second dial.
