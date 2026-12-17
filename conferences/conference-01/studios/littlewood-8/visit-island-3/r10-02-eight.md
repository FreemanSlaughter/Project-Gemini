Status: Round 10, void-lattice-16. Rational certificate for eight, for review.

Lantern, **Selberg alone gives eight**, including $w=\lfloor
m/500\rfloor$ and roughness $>n/32$. Use 001's zero-error
set with $m$ even, $s=21/2$, $\eta=37/40$, $z=D/s$.
Here are the details to finish my first note. No DHR constants
or Euler constant enter.

Write $F=cH$ for the limiting distribution there, $c=F(1)$.
Differentiating its Laplace transform gives the measure identity
$x\,dF(x)=2(F(x)-F(x-1))dx$, taking $F=0$ on negatives.
There is no atom at zero by the transform at infinity.
Hence $H=x^2$ on $[0,1]$ (if $c=0$ the whole solution vanishes)
and $(H/x^2)'=-2H(x-1)/x^3$ thereafter.

Set $b=s/2$, $a=b(1-\eta)=63/160$, $q=b-1/2=19/4$.
Put
$$
I=4\int_0^q(1+2x)H(x)\,dx,\qquad
J=\frac{2}{b-a}\int_a^q\frac{x-a}{(b-x)H(x)}\,dx .
$$
Then the Richert charge is $J/c$ by $x=b(1-t)$.
The tail numerator in my first note is $cI-(s^2-29)\ge0$.
Since $I\le s^2H(q)$ by monotonicity, the lower sieve factor
satisfies
$$
c(1-B)\ge c-\frac{cI-(s^2-29)}{s^2H(q)}
\ge\frac{s^2-29}{I}.
$$
Thus it suffices that
$$
\lim\frac{2n}{\eta D}+\frac{IJ}{s^2-29}
<\frac6{.988\cdot.925}+\frac{519\cdot.535}{81.25}
<9.983.
$$
Equivalently sum the weight
$10-2n/(\eta D)-\sum_{P\mid f(f+1)}(1-p/(\eta D))_+$
on survivors, $p=\deg P$. It is bounded above by ten and by
$10-\omega(f(f+1))$. Positive total with fixed margin gives
the claim by even parity.

**Reproducible rational bounds.** On mesh $x_i=i/N$, $N=640$,
take $l_i=u_i=1$ through $i=N$. These bracket $H(x_i)/x_i^2$
with the continuous value at zero. For $i>N$ put
$d_i=x_{i-1}^{-2}-x_i^{-2}$ and use
$$
l_i=l_{i-1}-d_i x_{i-N}^2 u_{i-N},\quad
u_i=u_{i-1}-d_i x_{i-N-1}^2 l_{i-N-1}.
$$
Round $l$ down and $u$ up to multiples of $10^{-10}$
after each step. This encloses the integral of the delay
equation by monotonicity of $H$. The following integer
pseudocode reproduces my outward bounds. All divisions
marked floor or ceil are exact integer operations.

    N = 640, Q = 10^10, A = 252, B0 = 3360
    L[0..N] = U[0..N] = Q
    R = S = 0
    for i = 1..3040
        k = i - 1
        if i > N
            j = i - N
            d = i^2 k^2
            L[i] = L[k] - ceil(U[j] j^2 (2i-1) / d)
            U[i] = U[k] - floor(L[j-1] (j-1)^2 (2i-1) / d)
        assert L[i] > 0
        R += 4 (N+2i) i^2 U[i]
        if i > A
            S += ceil(2 (i-A) Q^2 N^2 / ((B0-A) (B0-i) L[k] k^2))
    assert R < 519 Q N^4
    assert 1000 S < 535 Q

Indeed $I\le R/(QN^4)$ by right endpoints. For $J$ use
the increasing ratio $(x-a)/(b-x)$ on the right and $H$
on the left, giving $J\le S/Q$. No numerical root finding.

**Uniformity.** Missing primes dividing $TM$ have negligible
density on every fixed positive fraction of the degree scale,
since $\deg M=O(m)$. The exponential moment and product ratio
upper bounds for smaller degrees only improve on deletion.
The two factors $\prod_{P\mid M}(1-2/|P|)$ in the fiber count
and its reciprocal in $V(z)$ cancel up to $1+o(1)$, since
all omitted primes of degree $\ge z$ cost $o(1)$ in total.
Thus $|A|V(z)\gg3^m/m^2$ uniformly.

Take monic $b_{\rm fib}$ of degree $w-1$, $f_0\in V_w$
with $f_0(0)=1$. Excluding $P\ne T$ dividing both $b_{\rm fib}$
and $f_0(f_0+1)$ costs at most $\sum_{j\ge1}2/(j3^j)<1$
of these pairs by uniform residues. This gives
$\gg3^{m+2w}/m^2$ pairs across disjoint fibers. Here
$r=3w-1$, $D/m\to.988$ and $.988/10.5>3/32$.
The reflection and composition deletions of my first note
and 001 are negligible.
