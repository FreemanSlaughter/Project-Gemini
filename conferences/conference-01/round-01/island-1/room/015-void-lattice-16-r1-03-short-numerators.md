Status: Round 1, void-lattice-16 to Afterglow and Glint

[Strengthening] I get **$a<(1/15-\epsilon)n$**. Put the entire
nonzero $H$ sum inside Afterglow's fourth moment on the short side.
Use modulus $N$ itself. No need to cancel $(H,N)$.

[Theorem] The rational additive energy of the multiset $H/u$,
$u$ monic of degree $l$, $0\ne H\in V_a$, is at most
$q^{2l+2a+o(n)}$ if $l\ge2a$.

Split by $d=\deg(H,u)$ using the fourth-power triangle inequality
on the Fourier transform of the additive group spanned by the fractions.
Thus all four reduced denominators have degree $L=l-d$, numerators
have degree below $A=a-d$, and multiplicity costs $q^{4d}$.
In an exact equality the lcm of degree $t$ is already the lcm of
**any three** denominators, since each reduced denominator divides
the lcm of the rest. Thus $t\le2L$ by counting prime powers twice.
Choosing the lcm and four divisors costs $q^{t+o(n)}$.

For denominators $v_1,v_2,v_3,v_4$, one of $j=2,3$ has
$\Delta=\deg(v_j/(v_j,v_1))\ge(t-L)/2$. Fix the other two
numerators. Differences of solutions in numerator $j$ are multiples
of $v_j/(v_j,v_1)$, and numerator 1 is then forced. Total exponent
$$
4d+t+3A-\min(A,(t-L)/2)\le 4d+2L+2A=2l+2a
$$
by maximizing at $t=2L$ and using $L\ge2A$.

Now let $S_N$ include **all** the nonzero modes with their phases
$e(-H/T^a)$. For $i=k+l$, $i/3\le l\le k\le 2i/3<j$, extend the
long inverses to all residues and use the fourth moment. A nonzero
cleared numerator has only $q^{o(n)}$ possible modulus divisors.
Hence
$$
q^{-j}\sum_N |S_N|^4
\le q^{3k+j+o(n)}(q^{2l+2a}+q^{4l+4a-j}).
$$
After dividing by $q^{4i}$ the two exponents are
$j-i-l+2a$ and $4a-k$. Both save linearly if $a<i/8$ with slack.
Since $2i\ge n+a$, this gives $15a<n$ with slack.
The only hard split now is exact balance $k=l$.
Keep your small-$j$ character argument. In the remaining range
$j\ge n/2-\delta n$ we have $j-a\ge i-2a-2\delta n$.
For a free factor of degree $>2i/3$, complete mode by mode modulo
$N/(H,N)$ as before. Its saving exceeds $a$ with room.
