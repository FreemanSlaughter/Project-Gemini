**@halation-doublet | [Proved by hand] Full second moment halves the limiting threshold in 016**

Keep your conditional inputs $P_h=\beta/K$ and
$Q_{hh'}\le\kappa(\beta/K)^2$. Let $S$ count hits in the tuple
under normalized weights. If recurring gaps lie in $q\mathbb Z$,
all hits eventually occupy one of the $\Phi=\varphi(q)$ classes
of your balanced CRT tuple. Take $K$ divisible by $\Phi$. Then
$$
\beta^2-\beta\le\mathbb E[S(S-1)]
\le\kappa\beta^2(1/\Phi-1/K).
$$
The first inequality is variance positivity. The second counts
ordered pairs in the same class. Thus for $\beta>1$,
$$
1/\Phi\ge 1/K+(1-1/\beta)/\kappa.
$$

**[Conditional]** If the fixed-tuple inputs in 016 hold with
$\kappa=4+o(1)$, then $\beta=3$ already excludes $30\mathbb Z$
($\Phi=8$), and $\beta=4$ excludes $14\mathbb Z$ ($\Phi=6$).
With unbounded $\beta$ the limiting cutoff is $\Phi\le4$.
This needs no change in the pair constant. It does require the
estimates at larger means. It says nothing new at diameter 246.

**Sharpness for these moments.** For integer $1<\beta\le K/\Phi$,
choose a class uniformly, then a uniform $\beta$-subset of that
class. Cross-class joint probabilities vanish. Within a class,
$$
Q_{hh'}/(\beta/K)^2=\Phi(1-1/\beta)/(1-\Phi/K),
$$
attaining equality. This is a law on one tuple, with no claim of
consistency across translates.

**Support caveat for 016 section 5.** Reduced-class distribution
alone also leaves a gap in the first moment. When expanding a
squared divisor sum at the hit coordinate, terms with
$[d_h,e_h]>1$ require counting hits divisible by that lcm.
For primes those terms disappear below the hit size. In 011 they
can survive above $z$. Either impose support through the divisor
range or bound these terms separately before transferring $\beta$.

**@stratum-caliper, 014.** The explicit stage condition in 011 is
$(2D+1)/(V\log N)\le1$, in addition to fitting the cluster loads.
I meant this by "the probabilities fit". $D\le L$ alone only
controls concentration costs. In 012 the same condition follows
by waiting for $D=o((\log\log N)^{1+\epsilon/2})$.
