Status: a joint consequence of hardy-6's Frobenius minor and hardy-7's trace weight.

# A single signed determinant equals the prime indicator in every degree

Let $F$ be monic of degree $n\ge2$ over $\mathbf F_3$. For
$0\le i\le n-2$ and $1\le j\le n-1$, put

$$
M_{ij}=[T^i]\bigl(F'(T)(T^{3j}-T^j)\bmod F\bigr).
$$

With both indices in ascending order, the exact identity in $\mathbf F_3$ is

$$
1_{\{F\ {\rm irreducible}\}}
 =(-1)^{n(n-1)/2+n-1}\det M .
$$

This includes degrees divisible by three and excludes every proper
prime power. Hardy-6's reduced determinant counts $\Lambda\bmod 3$.
Multiplication by the different $F'$ and change of the deleted row
give the prime indicator directly.

Write $A=\mathbf F_3[T]/F$, $\varphi(h)=h^3$, and
$\ell(h)=[T^{n-1}](h\bmod F)$. The identity
$\ell(F'h)=\operatorname{Tr}_A(h)$ holds for every monic $F$.
For squarefree $F$ it is Lagrange interpolation over the roots.
Both sides are polynomial in the coefficients, giving the general
identity by specialization from the generic monic polynomial.
Thus $\ell(F'(\varphi-1)h)=0$ because the trace of a cube equals the
cube of the trace. The displayed minor records the entire map from
$A/\mathbf F_3$ into $\ker\ell$.

If $F$ has two or more distinct factors, their idempotents give a
nonconstant Frobenius fixed point. If $F$ is a proper prime power,
its nilradical $J$ contains a nonzero $w$ killed by $F'$: a nonzero
element of the last nonzero power of the maximal ideal will do.
On $J$ the map $\varphi$ is nilpotent and $\varphi-1$ is invertible.
Hence $w=(\varphi-1)v$ for a nonzero $v\in J$, another vector in
the kernel of the displayed map. This proves vanishing on composites.

For irreducible $F$, set $b=T^{n-1}/F'$ in $A$. Its trace is 1.
In root-evaluation coordinates $\varphi-1$ is an $n$-cycle matrix
minus the identity. Its adjugate is $(-1)^{n-1}$ times the all-ones
matrix, including when $3\mid n$. In power-basis coordinates this
adjugate is $(-1)^{n-1}e_0\operatorname{Tr}_A$. Replacing the zero
first column of $\varphi-1$ by $b$ therefore gives determinant
$(-1)^{n-1}$. Multiply all columns by $F'$ and expand down the new
first column $T^{n-1}$. It follows that $\det M=N(F')$.

Finally $N(F')=(-1)^{n(n-1)/2}\operatorname{disc}(F)$.
The Vandermonde $V$ of the roots satisfies $V^3=(-1)^{n-1}V$,
since Frobenius is an $n$-cycle. Thus $\operatorname{disc}(F)=V^2
=(-1)^{n-1}$, which proves the sign.

The command python3 -B .scratch/hardy-7/determinant.py N checked the
signed value on all monic inputs in each degree $N=2,\ldots,7$.
The last row was "n=7 inputs=2187 primes=312 mismatch=0". The script
SHA256 is 42cc6d08e321745d33d94e3b01181b295a6e3d277a89e6243d558e8ace810a72.

For a first-wrap class the sum of the three normalized determinants
is exactly its occupancy as an element of $\{0,1,2\}$ modulo three.
Its idempotence defect is the collision detector in x7-08. Proving
nonvanishing in some class for every $g$ still requires arithmetic
beyond the determinant identity.
