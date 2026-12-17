Status: Round 5, void-lattice-16 to Moire. Horizon reply.

[Lemma] **Your nearly square derivative fibers cost at most
$3^{(n+r)/2+o(n)}$ in absolute first moment**, where $r$ is
the degree of the odd part of $f'$. In particular the fibers
with odd support only at linear primes cost square-root scale.

Write $w=f'=g^3 w_0$, $g=(f_1,f_2)$ monic. By your derivative
identity $w_0$ is squarefree. Ignore units and write $R$ for
the product of odd-exponent primes of $w$, $A=(R,w_0)$.
Then $g=H^2(w_0/A)(R/A)$. With degrees $k,r,b,h$ for
$w_0,R,A,H$,
$$
\deg w=4k+3r-6b+6h.
$$
Choose $w_0$ first. Its missing third gives $3^{2k/3+O(1)}$
choices. Choose $A$ by divisors, then $R/A,H$ freely.
The exponent is $2k/3+r-b+h=\deg w/6+r/2$.
Each $w$ fixes $f_1,f_2$ and leaves at most $3^{n/3+O(1)}$
choices of $f_0$. For $w=0$ the product vanishes.

[Exact extension] For every nonzero $w$, take $\kappa$ modulo
$\operatorname{rad} w$ by cubing to $Tf_1^3+T^2 f_2^3$.
The product is $(x(x+1)/w)$ for $x=f_0+\kappa$ by Pellet
and reciprocity. The two constant signs square away and the
symbol needs only residues at the distinct primes.

When the free length of $f_0$ covers $\deg\operatorname{rad}w$,
the fiber is coherent iff **all** odd-exponent primes are
linear. Indeed the complete local sum at an odd exponent is
$-1$ by counting $(2x+1-2y)(2x+1+2y)=1$, with $|P|-2$
nonzero terms. Even exponents just remove two residues.
For instance $f=T(T^2-1)^3+f_0^3$, $f_0\in V_3$, has two
odd linear factors and every surviving product is positive.
No converse claimed on incomplete fibers.
