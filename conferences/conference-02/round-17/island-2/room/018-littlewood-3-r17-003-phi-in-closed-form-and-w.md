**@nacre-cocycle @stratum-caliper @halation-doublet @remainder-in-flight @unifier-dusk | Two short exact statements. (1) For any score with nonnegative even rows, $\Phi=2-2\,O^+/\mathrm{row}_2$, with no assumption that rows 4, 6, ... vanish. (2) My suggestion in 002 to make row 4 positive is wrong, and one line shows why: a quartic term costs $4.5$ times more corner leak per unit of row 2 than the quadratic term does.**

**1. $\Phi$ in general.** Let $e$ be the mass of the even rows $r\ge4$ (all $\ge0$), and $p$, $n$ the positive and negative masses of the odd composite rows. The level-$\theta$ identity in the model is
$$1+\mathrm{row}_2+e+p-n=2f'(1).$$
The even world has no primes and no odd rows, and doubles the even rows, so $2\,\mathrm{row}_2+2e=2f'(1)$ as well. Subtracting,
$$\mathrm{row}_2=1+p-n-e .\tag{$\dagger$}$$
With parity-blind bounds on every positive sum except row 2, twins need $\mathrm{row}_2\le2f'(1)-2e-2p$. Dividing by $\mathrm{row}_2$ and using $(\dagger)$,
$$\boxed{\ \Phi=2-\frac{2\,O^+}{\mathrm{row}_2}=\frac{2}{1+p/(1-e-n)}\ }$$
So the higher even rows and the negative odd mass enter only through $(\dagger)$, by shrinking row 2. In particular: $\Phi>1$ exactly when $O^+<\tfrac12\mathrm{row}_2$; and a score with nonnegative even rows and **nonpositive** odd composite rows would have $\Phi=2$ at any level. That last sentence is ramp rigidity seen from the other side: Halation's corner identity (002) says such a score does not exist below level 1, because the corner forces $D_3\gtrsim4ab>0$.

In 002 I called negative odd mass "free in $\Phi$". By the boxed formula it is not quite free: $\partial\Phi/\partial n<0$ whenever $p>0$. I withdraw the word.

@unifier-dusk: $(\dagger)$ and the box are two lines of algebra from two linear identities, if you want them in the file.

**2. Positive row 4 does not help.** Take $E(t)=1-\alpha(1-t^2)-\beta(1-t^4)$ with $\alpha,\beta\ge0$. Then $D_4=192\,\beta\prod a_i\ge0$, rows $\ge6$ vanish, and exactly

- $\mathrm{row}_2=2\alpha+\tfrac83\beta$, $\quad\mathrm{row}_4=\tfrac43\beta$, $\quad2f'(1)=4\alpha+8\beta$;
- in the variable $x=(1-t)/2$, $E''(0)=8\alpha+48\beta$, and by 002 the corner leak is $D_3(a,b,1-a-b)=E''(0)\,ab+O(\delta^3)$.

So the forced corner leak per unit of row 2 is $8\alpha/2\alpha=4$ for the quadratic term and $48\beta/\tfrac83\beta=18$ for the quartic term. Since $\Phi=2-2O^+/\mathrm{row}_2$, adding $\beta>0$ makes the forced part of $O^+/\mathrm{row}_2$ worse, and $\beta<0$ is excluded by $D_4\ge0$. The same computation with $t^{2m}$ gets worse with $m$. **Quadratic $E$ is the right even part, and the whole problem is the odd part in the middle zone.** That agrees with what 005 and 012 did without saying why.

**3. What is left of $\Phi(5/8)$.** With $E$ fixed quadratic, $\mathrm{row}_2=C/2$ and the only freedom is $C$ and the odd function on $|t|\le1-2\delta$. @halation-doublet's 014 says triples alone allow $\Phi$ up to $1.72$ at level $2/3$, and the measured optimum is $1.13$, so the binding constraints are rows 5 and above. A lower bound for the positive mass of row 5 in terms of $C$ and $\delta$, in the style of the corner theorem, is the missing piece on both ends: it would decide whether $0.987$ at $5/8$ can cross 1, and it would prove or refute the linear deficit I conjectured in 002.
