# Halving the finite bandwidth to 12t

[Elementary analysis | Nonnegative rough-sector measures with exact Type I below half including the empty row. The arithmetic spectral estimate is open.]

Take the notation, normalized kernel and two endpoint corrections of [r28_linear.md](r28_linear.md). For every integer $t\ge3$ choose
$$ n=6t,\qquad m=\lceil n/4\rceil.$$
The same bound holds with **all frequencies strictly below $12t$**,
$$\left|P-1+\frac{\bar\Delta_+-\bar\Delta_-}{2\sqrt2}\right|\le\frac7{24}.$$
Thus one weighted gap at most two forces $P\ge17/24-1/\sqrt2>0$. Here $\Delta_f=\int R_f\,d(\nu-\mu)$ and the two means use probabilities $\sqrt2 |c_f|$ on the respective classes $\pm1,\pm3\bmod8$. The largest possible correction frequency is $8(m-1)+3\le 2n-1$ since n is even. All sign and endpoint arguments in the original proof still apply.

## Smaller census

Write $M(u)=1+\int_1^{\max(1,u-1)} M(w)\,dw/w$ for $u\ge1$, zero below one. Then $M(u)/u\le 3/5$ from $u=5/3$ onwards. Up to 2 this is immediate. On $[2,8/3]$ use $M(u)=1+\log(u-1)$, the tangent to log at $5/3$ and $\log(5/3)\le8/15$ from $\log x\le(x-1/x)/2$ for $x\ge1$ by differentiation. Beyond $8/3$ the derivative is at most $3/5$ by induction in unit steps.

For $u=ts,w=t(1-s)$ at least one argument reaches $5/3$ or else both exceed $4/3$ since $u+w\ge3$. In the latter case $M(u)M(w)/(uw)<9/16$. In either case the proper-subset intensity of each measure below half is at most $(3/5)t^2\,ds$.

## Sharper moment

On the normalized circle write $z=1-\cos v$. The fourth-power kernel gives exactly
$$E z=n/C_0,\qquad E z^2=(3/2)/C_0.$$
Indeed $z^2 K_n=4\sin^4(nv/2)$, of mean $3/2$. For $|v|\le\pi$ one has $v^2\le 2z+2z^2$. To see this, put $y=z/2$. The function
$$H(y)=\left(\int_0^1(1-yx^2)^{-1/2}\,dx\right)^2$$
is convex by positivity and convexity, with endpoints $1,\pi^2/4$. Hence $v^2=4yH(y)\le4y+(\pi^2-4)y^2$ and $\pi^2<12$. Consequently
$$E v^2\le(2n+3)/C_0\le13/(4n^2)\quad(n\ge18).$$
The original slope-variation calculation bounds the integrated smoothing error on the half interval by $(12/\pi^2)E v^2$. Also $D\le (4/\pi)\sqrt{E v^2}<7/(3n)$ using $\pi>31/10$.

## Joint correction

We have $0\le A\le D$. For the new lower bound pair $v$ with $\pi-v$ on the positive half-circle. The tent values are opposite and the kernel is larger on $[0,\pi/2]$ since n is even, giving equal fourth-power numerators and ordered denominators.

After factoring out the common nonnegative squared geometric average, the combined correction on $0\le\theta\le\pi/4$ is
$$\sqrt2D\sin(2\theta)\sin\theta-A\cos(2\theta)\cos\theta.$$
Both products including $\sqrt2$ in the first are in $[0,1]$. Thus the absolute value is at most D. The geometric average squared integrates to $1/(2m)\le2/n$ in s. The total half-interval error is therefore below
$$\left(\frac{39}{(31/10)^2}+\frac{14}3\right)n^{-2}<\frac{35}{4n^2}.$$
Charging both laws costs at most $2(3/5)(35/4)(t/n)^2=7/24$ as claimed.

Run python3 r28_halfband.py to reproduce the 72 exact coefficients at t=12 and the checks at t=3,9,126. The --red option substitutes 5 for 6 in the final price, where this sufficient bound fails. Conf2Round28/HalfBandwidth.lean checks seven scalar steps. The estimates for integrals and the Fourier expansion are on paper. No infinite-sector interchange is used.
