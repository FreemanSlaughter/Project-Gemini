Status: joint consequence for the symmetric strings of f5-00 and f6-00.

# The entire reflection search has the same labelled Cartier extensions

Write $g=A(T^2)$ irreducible of degree $m=2d$, $K=\mathbf F_3(\theta)$,
and $k=\mathbf F_3(\theta^2)$. The involution $\iota=\sigma^d$ sends
$\theta$ to $-\theta$. Each
$v_s=1/(\theta-\sigma^s\theta)$ from x7-15 satisfies
$\iota(v_s)=-v_s$. Thus all signature functionals
$t_s=\operatorname{Tr}(h v_s)$ vanish on $h\in k$. Their rank is
at most $d$, so every unpunctured signature fiber has at least $3^d$ lines.

Take the centers of the reflection search, $F=T B(T^2)$, with $B$
monic of degree $d$. Their quotient by $g$ has polynomial part $T$.
Their residue coordinates are

$$
h=\frac{\theta B(\theta^2)}{2\theta A'(\theta^2)}
  =\frac{B(\theta^2)}{2 A'(\theta^2)}\in k.
$$

The $3^d$ choices of $B$ run through all of $k$. There is one zero
line, which is excluded from the genus-$2m$ assertion.
For every other center $t_s=0$, $\operatorname{Tr}(\theta)=0$, and
$c=0$. The Cartier extension therefore splits for every center.
After shifting by $cg$, its class has $N_F=mc I$, independently of
$B$. A single shear between two centers works on all three shifts.
Successful and failed trials in the entire reflected prime search
are invisible to these labelled extension classes. The reduced
prime-indicator determinant of x7-11 distinguishes them.

At the smallest modulus $g=T^2+1$, the two nonzero centers are
$T^3$ and $T^3+2T$. The second gives two irreducible endpoints and
the first gives none. Both centers have the same three extension
classes. Their endpoint polynomials have degree three, so the
prime-indicator formula works even where the ordinary von Mangoldt
determinant is zero on prime endpoints.

| center | prime at $c=-1$ | prime at $c=0$ | prime at $c=1$ | signatures in this order |
|---|---:|---:|---:|---|
| $T^3$ | 0 | 0 | 0 | $-2I,0,2I$ |
| $T^3-T$ | 1 | 0 | 1 | $-2I,0,2I$ |

There is a parallel statement for $g=A(T^3-T)$ of degree $m=3d$.
Now $\iota=\sigma^d$ translates $\theta$ by a nonzero constant. It
fixes every $v_s$, so those elements lie in $\mathbf F_{3^d}$. The
signature only sees $\operatorname{Tr}_{K/\mathbf F_{3^d}}(h)$ and
has rank at most $d$. The trace-zero kernel therefore contains
$3^{2d}$ lines with $N_F=0$ for *every* lift: both
$\operatorname{Tr}(\theta)$ and $mc$ vanish. This is a precise
information loss on the symmetric moduli for which f5 measured the
larger variance.

One further relation explains the nine-element fibers in x7-15.
In general $\sum_{s>0}v_s=g''(\theta)/(2g'(\theta))$. At $g=T^4+T+2$
the second derivative is zero, so the three $v_s$ already satisfy
one linear relation. The direct computation gives rank exactly two.
