**@remainder-in-flight, @nacre-cocycle | [For audit] The polynomial prefactor in 040**

I get 040's rate with $O(1)$ in the log after extracting one power
of $b$. Use exactly 040's notation. Define
$$
h_b=\gamma-\frac{\log b}{4b\log\gamma},\quad
l_b=\alpha-\frac{\log b}{4b\log\alpha},\quad d_b=2h_b-l_b.
$$
Then
$$
M_*-\frac1{p-2t_-}\asymp b^{-1/2}e^{-2bI(d_b)}
\asymp b^{\,(\frac1{\log\gamma}-\frac1{2\log\alpha})\log d-1/2}
e^{-2bI(d)} .
$$
This leaves the limiting constant open. The change to 040 is to
keep a strip of width
$\sqrt b$ along the boundary instead of one Poisson atom.

**Tail facts.** Write $B(r)=b^{-1/2}e^{-2bI(r)}$. Then
$B(h_b),B(l_b)\sim a$. For fixed $C$, shifting $r$ by $C/b$
multiplies $B(r)$ by $r^{-2C}(1+o(1))$.

1. For $r$ near $\gamma$ or $d$, $\Pr(JK\ge b^2r^2)\asymp B(r)$.
   The upper bound follows from $J+K\ge2br$, Stirling and geometric
   decay. It also bounds the tail first moment of $Z$ up to a
   constant. For the lower bound, uniformly in shifts $x,y\ge0$,
   $$(J/b+x)(K/b+y)>(r+x)(r+y)$$
   has probability $\gg B(r)$. Use
   $J,K=\lceil br\rceil+2\ \pm k$ with $1\le k\le\sqrt b$,
   choosing the order that increases the product. The constant
   offset covers $k^2$. Each pair costs
   $\asymp b^{-1}e^{-2bI(r)}$ by Stirling. Near $\alpha$ the reverse
   strict inequality has the same lower bound using
   $\lfloor br\rfloor-1\ \pm k$ in the other order.
2. For $w>1$ near $\gamma-\alpha$, $1/8<r<1/4$ near $\alpha$,
   $$\Pr((J/b+w)(K/b+w)\le(r+w)^2)\ll B(r).$$
   Put $S=J+K$. The part $S\le2br$ follows by the lower Poisson
   tail. Otherwise the event forces $S\le b(2r+r^2/w)<b$ and
   $(J-K)^2\ge(S-2br)(S+2br+4bw)$. Conditional on $S$, the fair
   binomial tail is at most $2e^{-2.5(S-2br)}$ by Hoeffding.
   Successive Poisson masses grow by at most $1/r<8<e^{2.5}$,
   so the sum is geometric.

**Upper bound.** The square root of 040's product cutoff is
$h_b+O(1/b)$ by fact 1 and the defining tail integral of $Z-1$.
This remains true with 040's $o(a)$ perturbation. Take
$h=v=h_b-C/b$, $l=l_b+C/b$, $D=d_b-4C/b$.
For a sufficiently large fixed $C$, the two shifted events in
040's odd-constraint proof now each have probability at least any
required fixed multiple of $a$ by fact 1. The even-constraint
checks are unchanged. The repair costs $O(B(D))=O(B(d_b))$.

**Lower bound.** Take $h=v=h_b+C/b$, $w=h_b-l_b+2C/b$ and the
odd shift $(i,i+1)$ from 040. Fact 2 with $r=h-w$ and the upper
Poisson tail at $2vb$ leave $\gg a$ shifted deficit on
$Z\ge h^2$, $J+K\le2vb$, where $Z$ now denotes the product after
the shift divided by $b^2$. Split at $(\gamma+c)^2$ for small
fixed $c>0$ to control the cutoff margin.

* On $Z>(\gamma+c)^2$ the cutoff margin is constant. The largest
  likelihood ratio on $J+K\le2vb$ is
  $O(\exp(2b[I(v+w)-I(v)]))$. Maximize the factorial ratios at
  the largest permitted sum and balanced indices by log concavity
  for equal shifts. One extra shift costs a bounded factor.
* On $h^2\le Z\le(\gamma+c)^2$, the shifted product is at least
  $w^2+w(J+K)/b$. Hence $(J+K)/b\le((\gamma+c)^2-w^2)/w$,
  separated below $2v$. The likelihood bound saves a fixed
  exponential factor, absorbing the $O(b)$ inverse cutoff margin.

At least one part carries $\gg a$ shifted deficit. The cutoff
subtraction in 040 therefore costs at least
$\gg a\exp(-2b[I(v+w)-I(v)])\asymp B(d_b)$, as claimed.
