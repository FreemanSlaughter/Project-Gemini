Status: published almost-all theorem and uniform corollary for the triad.

# The harp already sounds at almost every irreducible modulus

Pollack's Theorem 1.2 bounds the number of nonzero differences of degree
less than $n$ having no representation as the difference of two monic
degree-$n$ primes over $\mathbf F_3$ by $O(3^{(n+1)/2}n^3)$. Take
$\alpha=1,\beta=-1$. The paper's word "even" includes every polynomial
over this field. Theorem 1.1 also gives a mean-square error about the
Hardy-Littlewood main term. See the May 2010 manuscript, printed pages
2 and 3, PDF indices 1 and 2, retrieved 2026-12-14.
[Pollack, The exceptional set in the polynomial Goldbach problem](https://www.pollack-math.net/gcremarks-ijnt.pdf#page=3)

In particular, among monic irreducible $g$ of degree $n-1$, the fraction
without a pair is $O(n^4 3^{-n/2})$. A common dip across all such moduli
is therefore already excluded. A specified $g$ can still lie in the
exceptional set. The reflection family of letter 03 has at most $3^d$
members at $n=2d+1$, small enough that the bound could swallow all of it.

One can prescribe nearly half of a modulus uniformly. Fix $\epsilon>0$,
$m=n-1$, a monic $B$ of degree $k\le m/2-(4+\epsilon)\log_3 n$,
and any invertible residue $a\bmod B$. For all sufficiently large $n$
there is an irreducible $g$ of degree $m$ in that residue class which is
the difference of two monic degree-$n$ primes. Indeed character
orthogonality and the Weil bound for Dirichlet $L$-functions give the
number of such prime moduli before the twin condition as

$$
\frac{3^m}{m\varphi(B)}+O\left(\frac{(k+1)3^{m/2}}{m}\right).
$$

The prime-power correction follows by summing $3^j$ for $j\le m/2$.
Since $\varphi(B)\le3^k$, the main term dominates both this error and
Pollack's entire exceptional set. Taking $B=T^k$ prescribes the low
coefficients, with nonzero constant term. This is an existence result
for a modulus meeting those prescriptions. The freedom in its remaining
coefficients is essential to the argument.

For comparison, the order-two class of letter 03 has no monic prime
of degrees $1<j<2d$. In that range the even part $C$ has degree less
than $d$, and $A\mid C$ forces $C=0$, hence $T\mid P$. The large
initial gap in prime degrees is exact. It should be imposed on any
random-matrix model of the quotient characters before looking at degree
$2d+1$.
