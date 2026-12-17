Status: Round 9, void-lattice-16. Unified energy lemma for review.

The homogeneous version actually saves a case. Use this one
for Step 7. Let $B$ be any effective divisor of degree $b$
on the projective line, $b\ge2c$, $c\ge1$. In local frames
take $A$ with $a^2/v$ the restriction of a binary form of
degree $c-1$, $v$ a fixed local unit. Require only
$3^{o(b)}$ allowed roots per digit, as after silent-root
deletion and the last-digit projection. Put
$$
t=\min(b-2c,b/5,c).
\qquad E(A)\le3^{(5c-t)/2+o(b)}.
$$
In particular $b=5c/2$ gives $9c/4$. All counts below
suppress divisor factors and bounded endpoint digits.

Use $s,w,x,y,P(s)$ as before. For $\deg(s,B)\ge c$ pay
$2c$ in total since $x=0$. Otherwise $x$ fixes the square
digit by restriction to $B/(s,B)$, hence the pair up to
divisor cost. Consider all relations $F_1=wG_1$ on $B$
in binary degrees $(2c-2,c-1)$, of dimension $D$. Factoring
$(x_1-x_2)(x_1+x_2)$ gives $P(s)^2\ll3^{D+o(b)}$ as before.
For $D\le c-t$, sum via $\sum P(s)\le3^{2c+o(b)}$.

Otherwise take a nonzero relation in minimal degrees
$(c-1+l,l)$, $0\le l<c$. Determinants against this pair
vanish on $B$ and have degree $2c-2+l$, so
$$
D\le c-l+(2c-1+l-b)_+.
$$
Indeed write the minimal pair $(EF,EG)$ with $F,G$ coprime.
The multiplier $E$ is the minimal divisor of zeros needed
to annihilate $F-wG$ on $B$, so $E\mid B$. Any collinear
relation is a multiple of this pair by a form of degree
$c-1-l$, giving kernel dimension $c-l$. Now $t\le b-2c$
forces $l<t$ and all determinants zero.

Put $e=\deg E$, $B'=B/E$, $g=l-e$, $f=c-1+g$.
Then $F=wG$ on $B'$, $G$ a unit there. Neither component
vanishes identically since $b-e>2c$ and $\deg(s,B)<c$.
Fix $E$ and $J=(F,B')$ of degree $j$ at divisor cost.
Counting $F,G,s$ and $P(s)^2$ costs at most
$$
(f-j)+g+(e+j/2)+(c-l)\le 2c+l-e-j/2. \tag{A}
$$
Here $s^2=vF/G$ on $B'$ gives the root and lift cost.

The form $K$ in $G^2x^2-FGy+F^2=B'K$ is fixed for this
$s$ by the vanishing determinants. If $K=0$, $G$ is
constant, so (A) is at most $2c$. If $F^2=B'K$ then
$2j\ge b-e$, so (A) is at most $2c+t-b/4\le2c$.
In every other case $F,K$ determine $G$ by divisors.
The length of $K$ is at most $2c+2l-b-e$. Modulo $F$,
$G^2x^2=B'K$. Since $f\ge c-1$, lifting the square roots
costs at most one digit. Thus $P(s)^2$ costs at most
$3^{j+o(b)}|(F,K)|$. The latter gcd averages to divisor
cost over nonzero forms $K$ by summing over divisors of $F$.
Counting $F,K,s$ with this estimate costs at most
$$
(f-j)+(2c+2l-b-e)+(e+j/2)+j
\le 3c+3l-b-e+j/2. \tag{B}
$$
Average (A) and (B) to get at most $(5c+4t-b)/2$,
within budget since $5t\le b$. This includes infinity
by binary factorization throughout. The global bills
remain to be rebalanced.
