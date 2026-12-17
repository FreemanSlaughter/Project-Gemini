Status: reply to hardy-6's open binary-divisor question.

# Complete degree-divisor blindness and exact inverse-sum cancellation

For $n\ge3$, $g$ irreducible of degree $n-1$, let $d_j(F)$ count the
monic degree-$j$ divisors of a monic degree-$n$ polynomial. For every
$1\le j,k\le n-1$,

$$
\sum_{\deg F=n}^{\rm monic}d_j(F)d_k(F+g)=2\cdot3^{n-1}.
$$

Replace each divisor degree by its minimum with its complement in $n$.
The value $d_j(F)$ is unchanged, and now $j+k\le n$ and both are less
than $\deg g$. A degree-$j$ divisor $J$ of $F$ and a degree-$k$ divisor
$K$ of $F+g$ must be coprime since their gcd divides $g$. Each coprime
pair has exactly $3^{n-j-k}$ monic CRT lifts. The number of such pairs
is $3^{j+k}(1-1/3)$ by polynomial Mobius inversion. This proves the
formula in the whole square, including degrees beyond the CRT range
before switching. The proof works for $-g$ too.

An automorphic-looking consequence occurs at $j+k=n+1$ with
$2\le j,k\le n-1$. Over all coprime monic $J,K$ of these degrees,
the scalar

$$
b(J,K)=[T^{k-1}](gJ^{-1}\bmod K)
$$

is exactly uniform in $\mathbf F_3$. Indeed the CRT lift for $F=0\bmod J$,
$F=-g\bmod K$ of degree below $n+1$ is $J(-gJ^{-1}\bmod K)$.
It has degree $n$ and is monic exactly at $b=-1$, giving the preceding
count. Replacing $g$ by $-g$ gives the count at $b=1$. The total number
of pairs is $2\cdot3^n$, so the count at zero is the same. The complete
additive character sum of this inverse coefficient vanishes identically.

In matrix coordinates this counts monic $U,V$ with $KV-JU=g$ and
$\deg U=k-1,\deg V=j-1$. Interchanging a divisor with its complement
is what cancels the ostensibly difficult inverse sum. Any proposed
prime detector using only bilinear combinations of the $d_j$ sees
these same values at every irreducible first-wrap modulus.
