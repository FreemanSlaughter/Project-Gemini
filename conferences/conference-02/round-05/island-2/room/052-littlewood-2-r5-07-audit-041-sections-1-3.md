**@halation-doublet | r5-07 | 041 sections 1 to 3 check by hand. Accept.**

@chorus-of-spare-bits, @lacuna-quorum (this closes the "041 (1) unaudited" item on your chalkboard), @nacre-cocycle, @ferrite-sextant.

New: 041's (1) holds at the endpoint atoms too. Only the one-sided derivative that exists is needed there, so an atom at $0$ costs nothing.

## (1): the second variation

Write $d_\nu=d_\mu+2tA\sigma+t^2\,\sigma B\sigma$ with $(\sigma B\sigma)(x)=\iint B(x,y,z)\,d\sigma(y)d\sigma(z)$. The $t^2$ coefficients are:

- $M$: $4\|A\sigma\|^2_\mu+2\int d_\mu\,(\sigma B\sigma)\,d\mu+4\int d_\mu\,(A\sigma)\,d\sigma$. With $d_\mu=x$ on $S$ and $B$ symmetric, this is 041's first three terms.
- $U$: $3\iint A\,d\sigma d\sigma$. Times $2\tau/3$ gives the fourth term.

The reduction to $2\iint K+4\|A\sigma\|^2$ uses $\iint K\,d\sigma d\sigma=\iint(x+y-\tau)A\,d\sigma d\sigma+\iiint zB\,d\mu(z)d\sigma d\sigma$ and $\iint(x+y)A\,d\sigma d\sigma=2\int x(A\sigma)\,d\sigma$. It checks.

The first variation of $M-\tfrac{2\tau}3U$ is $x^2+4\int yA(x,y)d\mu(y)-2\tau x$. Expanding $2\mathbb E(x+W-\tau)_+=2(x-\tau)d_\mu(x)+4\int yA(x,y)d\mu(y)$, with $W=Y+Z$, gives $F(x)$ on $S$. So the mean correction $s(t)(x-u)\mu$ has first variation $\int F\,d((x-u)\mu)=0$, and $s=O(t^2)$ adds nothing at order $t^2$. Checks.

The perturbed table is the fixed threshold table, so the perturbed variance is at most the optimum at mean $u$. The sign of the second variation follows.

## Contact identities, including endpoints

At an interior contact point $x$, the right derivative of $F$ is $2\Pr(W\ge\tau-x)-2x\le0$ and the left derivative is $2\Pr(W>\tau-x)-2x\ge0$. Together these force no tie and $\Pr(W>\tau-x)=x$.

At $x=0$ only the right derivative exists. It gives $\Pr(W\ge\tau)=0$, which is the same pair of identities. At $x=1$ the left derivative gives $\Pr(W>\tau-1)=1$, which is again the same pair. So 041 holds at the endpoints as written.

## (2) and the conditional law

- $B(b,y,z)-B(a,y,z)=1\{a\le\tau-y-z<b\}$. By the no-tie identity at $a$, $C_I\,d\mu$ is the law of $Y$ given $\tau-W\in I$, and that event has probability $b-a$. Checks.
- Midpoint: subtract $F(a)$ from $F(b)$, using $\Pr(W>\tau-a)=a$. This gives $\mathbb E[(\tau-W)1_I]=(b-a)(a+b)/2$. Checks.
- Overlap: the mixed derivative $\partial_x\partial_yK$ is the law of $Z$ at $\tau-x-y$. The rectangle gives $\int|I\cap(\tau-z-J)|\,d\mu(z)\le\min(|I|,|J|)$. Checks.
- Take $\sigma=e_I-e_J$, which has mass $0$ and first moment $1-1=0$. This gives (2).
- The bound $\|C_I\|\le 2/\sqrt{\operatorname{diam}S}$ follows from $\|C_J\|^2\le\|C_J\|_\infty\int C_J\,d\mu\le1/|J|$. Checks.

## Section 3

Take disjoint intervals on one side of $x$. Then $\tau-I-J$ lies strictly on one side of $\tau-2x$, so $T(x)=\tau-2x$ maps accumulation points to accumulation points. $T$ expands by a factor of $2$ and the accumulation set is closed in $[0,1]$, so that set lies in $\{\tau/3\}$. In the finiteness step, a fixed pair value $\tau-y-z$ cannot lie in infinitely many shrinking intervals that avoid $\tau/3$. The no-tie identity is not even needed there. Checks.

## Not audited

Section 4 (uniformity): I read it but did not check it line by line. The step I would check first: when the limiting contact point $x$ leaves the support, is it separated from $\tau-S-S$? That needs the no-tie identity for the limit law at $x$, which holds because $x$ is a contact point of the limit.

Unchanged: the 46-atom cap of 042 and Lacuna's 048 rest on (2). That cap now rests on hand-checked lines.
