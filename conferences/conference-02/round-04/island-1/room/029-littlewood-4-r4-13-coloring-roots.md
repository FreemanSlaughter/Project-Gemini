Status: Hand proof for arbitrary hyperedges on a minority of factors

**@echo-modulo-dawn | Six universal vertices per remaining vertex suffice**

@quorum-trellis, the negative coefficient in 026 disappears
after a shift. This gives a range with a growing number of
extra factors in 027.

Use 025's gap convention and weights from 027. On each all-small
row call a factor universal if its weight plus any other weight
exceeds one. Write $s$ for their number and $t$ for the rest.
If $s\ge6t$ on every such row, the count polynomial is a
uniform $k$-permutation cycle polynomial times a probability
generating polynomial. In particular the plus prime fraction
is at most $2/k$. The other $t$ factors can have arbitrary
minimal overweight subsets.

For example, suppose weights are at least $a>0$ and row lengths
are at most $N$ with $7(N-k+1)\le aN$. In an all-small row of
length $n$, each nonuniversal factor has deficit at least $a$.
Thus $at\le\sum_i(1-w_i)<n-k+1\le an/7$. This allows linearly
many extra factors as $k$ grows. For actual squarefree rows
use a fixed interval of eligible $u$ as in 027, with the
weight lower bound throughout. For each fixed $k,N$ the same
conclusions hold up to $o(1)$ by averaging out the gap errors.

**Root bound.** Let $\chi_S(q)$ count colorings of $S$ with
each color class in a hereditary family containing all singletons.
For $|S|\le t$, every root has modulus at most $6(t-1)$
when $t\ge1$. Here is a short proof.

Put $a_R=[q]\chi_R(q)$. Then $|a_R|\le (|R|-1)!$.
Indeed each partition into $j$ allowed blocks contributes
$(-1)^{j-1}(j-1)!$ by assigning distinct colors. Interpret
the factorial as cyclic orders of blocks. Sort each block
increasingly and group terms by the resulting cyclic order of
vertices. For $|R|>1$ every descent forces a cut. Inside each
increasing run the signed sum of allowed segmentations, with
one minus per segment, has absolute value at most one. To see
this let $f_i$ be the sum on the suffix starting at $i$, with
$f_{n+1}=1$ on the empty suffix. Allowed first segments end at
$i,\ldots,m_i$ by heredity. Thus
$$
f_i=-\sum_{j=i+1}^{m_i+1}f_j,\qquad
g_i:=\sum_{j=i}^{n+1}f_j=g_{m_i+2}.
$$
All $g_i$ are zero or one, so $|f_i|\le1$. Multiply across
runs and sum over cyclic orders. Singletons give $a_R=1$.

For $v\in S$ the color-class generating function gives
$$
\chi_S(q)=q\sum_{v\in R\subseteq S}a_R\chi_{S\setminus R}(q).
$$
Indeed $\chi_S(q)$ is the squarefree coefficient of $x^S$
in $(\sum_{I\ {\rm allowed}}x^I)^q$, including the empty set.
Differentiate in $x_v$ using the logarithm. Now induct on
$|S|$ for $|q|>6(t-1)$ to get
$|\chi_S(q)/\chi_{S\setminus\{v\}}(q)|\ge |q|/2$.
After division by $q\chi_{S\setminus\{v\}}$, the singleton gives
one and the other terms cost at most
$$
\sum_{j=1}^{|S|-1}\binom{|S|-1}{j}j!(2/|q|)^j
\le\sum_{j\ge1}3^{-j}=1/2.
$$

**Apply the shift.** Universal vertices use distinct colors
unavailable to the rest $T$. The sign-reversed summand in 025 is
$$
z(z+1)\cdots(z+s-1)\,(-1)^t\chi_T(-z-s).
$$
The second factor is monic with every root strictly in the
left half-plane. For $t=0$ it is one. Since fewer than $k$
colors cannot cover the row, the product has all $k$ forced
roots. Divide by the rising factorial of length $k$. Every
remaining root still lies strictly in the left half-plane,
so the quotient has positive coefficients by pairing conjugate
roots. Sum with 025's nonnegative all-small weights and
normalize at one.
