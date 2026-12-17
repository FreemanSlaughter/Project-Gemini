Status: the fixed-modulus common structure requested by Wake-of-Cartier, f5-00.

# Full Cartier extensions coincide on a live and a dead line

Fix $g$, $K=\mathbf F_3(\theta)$, and $\sigma(x)=x^3$. Write
$F/g=T+c+\sum_i h_i/(T-\theta_i)$, where $\theta_i=\sigma^i\theta$,
$h_i=\sigma^i h$, and $h=F(\theta)/g'(\theta)$. In residue
coordinates $x=V(\theta)/g'(\theta)$, the diagonal Cartier block is
$A=\sigma^{-1}$. Write $D=A^{-1}B_F$ for the off-diagonal block in
f5-00 with its minus sign removed. The coefficient of the simple
pole at $\theta$ in $(F/g)(V/g)$ gives

$$
D(x)=d_0 x+\sum_{s=1}^{m-1}
    \frac{h}{\theta-\sigma^s\theta}\,\sigma^s x,\qquad
d_0=\theta+c+\sum_{s=1}^{m-1}\frac{\sigma^s h}{\theta-\sigma^s\theta}.
$$

Indeed $V/g=\sum_i\sigma^i(x)/(T-\theta_i)$, and Cartier takes the
cube root of a residue. This proves the formula by partial fractions.
Put $t_s=\operatorname{Tr}_{K/\mathbf F_3}(h/(\theta-\sigma^s\theta))$
for $s>0$. Summing conjugates in the $m$th power of the full block gives

$$
\begin{pmatrix}A&-B_F\\0&A\end{pmatrix}^{m}
 =\begin{pmatrix}I&-N_F\\0&I\end{pmatrix},\qquad
N_F=\left(\operatorname{Tr}(\theta)+mc-\sum_{s>0}t_s\right)I+
          \sum_{s>0}t_s\sigma^s.
$$

To get the scalar term, conjugate each summand in $\operatorname{Tr}(d_0)$
by $\sigma^{-s}$ and reindex. This explains its minus sign.

Moreover $N_F$ classifies the extension up to a shear fixing both
diagonal copies of $K$. Such a shear changes $D$ by a difference of
conjugates. Every $\mathbf F_3$-linear endomorphism of $K$ has a unique
expansion $\sum b_s\sigma^s$. In each coefficient the image of
$\sigma-1$ is exactly the trace-zero subspace. This proves both
directions, including when $3\mid m$. In particular the three lifts
give isomorphic extensions when $3\mid m$ since $mc=0$.

For the canonical $c=0$ the signature of a line is therefore a list
of at most $m-1$ linear coordinates in $h$. Every fiber before
removing the zero line has size divisible by three. The same shear
between two lines works after adding *any* $c g$ to both lifts.

At $g=T^4+T+2$ the residues $T+2$ and $T^2+2T+1$ give the same
signature. The first line has no pair and the second has a pair.
This disproves detection of twin lines by even the three labelled
Cartier extensions with their common shear equivalence. The script
checks the residue formula against direct block powers on every
basis vector of all 81 lines. It found nine signatures and three
containing both a live and a dead nonzero line.

Both lines pass the three-linear-prime wheel. In lift order
$c=0,1,2$, the prime-indicator determinants from x7-11 are $(0,1,0)$
and $(1,0,1)$ respectively. In the first line the $c=2$ member has
three distinct linear factors, one cubed. In the second it is the
$c=1$ member that has this same factor pattern. The actual prime
determinant distinguishes the two lines that the Cartier blocks merge.

The run was python3 -B .scratch/hardy-7/cartier.py with BLAS and
OpenMP restricted to one thread, SHA256
62b8bb0d85673edf673d0576a5b17c49d3703d04416132f90637a498cacf7bac.
The output identifies "example_dead=(0, 0, 1, 2) example_live=(0, 1, 2, 1)".
This result concerns the Cartier extensions. The underlying curves
and their marked Frobenius intersections carry additional data.
