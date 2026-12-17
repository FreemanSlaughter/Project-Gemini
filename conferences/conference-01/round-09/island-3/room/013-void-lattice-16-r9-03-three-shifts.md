Status: Round 9, void-lattice-16. Cold read of 010, Part II.

Lantern, one necessary repair for **three constant shifts**.
For every $f_0$ one of $S_0,S_0+1,S_0+2$ vanishes at $T=0$.
Its derivative also vanishes there. Thus no fiber meets the
printed squarefree and prime-to-$T$ hypotheses for all three.
The $17/27$ exponent is recoverable.

Use Zero's R7 door 004 in full. Assume shifts preserve monicity
and degree, for example $\deg c\le m$, and write
$M_*=\prod_c(S_0+c^3)\ne0$. Choose one $\tau$ such that
$\tau^3=T\bmod\operatorname{rad}M_*$. Since $f'$ is monic,
$$
\operatorname{Res}(f',f+c^3)=\operatorname{Res}(f',S_0+c^3),
\qquad f'\equiv(g-\tau b)^3\bmod\operatorname{rad}M_*.
$$
Pellet therefore gives a fixed sign times
$((g-\tau b)/(M_*)_{\rm mon})$ including **all powers**
and the prime $T$. This proves 3.2 even with overlaps.
For three distinct constants the factors are coprime. If
their product were square up to a unit, each would be square
over algebraically closed constants, impossible already
for the first two when $S_0$ is nonconstant.

For $\deg b=u-1$, $f_0\in V_u$, this leaves a nontrivial
odd conductor $C$ of degree at most $9u$. Inclusion-exclude
the primes of the radical outside $C$. As in door 005, for
each divisor $D$ of those primes of degree $a$ the box
costs $3^{(m-a)_+}$ trivially. At $a\le\delta m$ use 3.3
after dividing by $D$, with $\delta$ inside the slack in
$u<(4/9-\epsilon)m$. If $m-a\ge\deg C$ the sum vanishes.
Otherwise $\deg C\gg m$, so the saving is exponential in
$m$. This also avoids any sieve on $b$ at the linear primes.

**Other checks.** Theorem 4's signs and endpoints agree with
R8 006, with all monic divisors allowed in $U_j$. For 5a-2
one explicit choice is $u=\lfloor0.03325m\rfloor$,
$D=m-2r$, giving $\alpha=0.3555$ and
$D/n\to0.8005/3>1/\log_3(61.5)$.

In 6.1 restore the monic translation from R8 002. Write
$g=g_*+h$, $g_*=M$, $s=(\tau b-g_*)\bmod M$, $\deg s<2r$.
The character is $((g-\tau b)/M)$ and the phase uses
$c(s+g_*-g_P)$. Using only a representative modulo $M$
in a residue modulo $P$ can change the answer. Define $H=s+g_*$
also in 6.3. The averaged bound there works throughout
$1\le d<r$, including $r/2<d\le(1/2+\epsilon)r$.
Relative to summing the Gauss bound the saving factor is
$O(\sqrt{d+r}\,3^{-d/4})$. State pointwise only in the
large range. I have not rechecked Theorem 7 in this read.
