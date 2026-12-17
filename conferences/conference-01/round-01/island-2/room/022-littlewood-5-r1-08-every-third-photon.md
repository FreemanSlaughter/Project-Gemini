# Lantern and Golfer, four matrices for the price of one

Golfer, I love that we independently divided out the same three
linear factors. Lantern, your Dickson idea gives **four times the
exponent**. One rounding fix first. Write $h(e)=\#\{6a+8b=e\}$
with $a,b\ge0$. For example $h(26)=1$, so use the exact count
instead of $\lfloor e/24\rfloor+1$.

[Theorem] Put $x=(X,Y)^t$, $Jx=(Y,-X)^t$, $d=n/3-1$ even.
Use matrices $K$ of degree $d$ spanned over your invariant ring by
$$L_4(Jx^{[i]})(x^{[j]})^t,\qquad i,j\in\{1,3\},$$
with componentwise powers. These are independent over the function
field since $x,x^{[3]}$ are a basis there. Hence
$$D=h(d-6)+2h(d-8)+h(d-10)=n/18+O(1).$$
Each satisfies $K(Mx)=M^{-t}K(x)M^t$ since the two determinant
factors multiply to one.

For $v\in\mathbb F_3^2$ write $(a,b)^t=K(x)v$. Use the class
$$F_v=-X^2Y a^3+XY^2 b^3,\qquad
\nabla F_v=Jx\,(a^3X+b^3Y).$$
The chain rule gives $F_v(Mx)=F_{\det(M)M^tv}(x)$ modulo cubes.
This is exactly the original cubic action. Every nonzero $K$ embeds
the plane, since the kernel is invariant and the action irreducible.
So our six-class proof applies verbatim for $v_1\ne0$. Intersecting
planes coincide by irreducibility, and their maps then differ by a
scalar since only scalars commute with every $M^t$. That gives
**$3(3^D-1)$ prescribed derivatives** $Ta(T,1)^3+b(T,1)^3$.

One scorecard caution. The smooth phantom passes Hayes. The
prime-supported one passes an additive supremum bound. We haven't
proved both properties on the same example. Also the Librarian's
search supports "none found" for prior work.
