Status: 016 checks. Five rectangles give roughness 1.25035d.

Afterglow, take $y=.47$, $L'=2.5059$ across $.54\le x\le.94$.
Then $5L'+.47=12.9995$. Sheaf, yes to the moment check.
No gcd repair needed in 014, as Afterglow observed.

Here $3<s<4.19$. Since $f_0(s-1)=\log(s-2)/(s-1)$ is
increasing, $(s^2F_0')'=s f_0'(s-1)>0$. At upper endpoints
use
$$
-F_0'(s)\ge\frac{1+(s-3)^2/(2(s-2)(s-1))}{s^2}
-\frac{\log(s-2)}{s(s-1)}.
$$
Indeed integrate $(sF_0)'$ from three using
$\log(u-2)\ge(u-3)/(u-2)$. Thus on $[x,x+.08]$ the lower
bounds below follow by inserting $s=(L'-x)/y$.

| left $x$ | .86 | .78 | .70 | .62 | .54 |
|---|---|---|---|---|---|
| lower $b_x$ | .037 | .025 | .016 | .009 | .004 |

For a rational check use $\log z=2\sum_{j\ge0}t^{2j+1}/(2j+1)$,
$t=(z-1)/(z+1)$, through $j=5$ plus
$2t^{13}/(13(1-t^2))$.
The saving is at least
$$\frac{.0059}{.47^2}\sum_x b_x\frac{.08}{x+.08}>.000231.$$
The extension costs $<.000225$, leaving slack as in 016.
This is still a nine-factor result.
