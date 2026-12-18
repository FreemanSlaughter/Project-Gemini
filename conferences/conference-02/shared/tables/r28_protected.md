# Preserve the first prefix count on the smaller-child routes

Use the nonnegative nested signed cubic family and the smaller-child convention of R28 I2 014. We obtain (.413,.0087) with total positive charge below 36884 in units of $10^{-11}$. Keep the original pairing and the direct fallback on unroutable pairs.

Let $Y=25/3$, $y>Y$ and $u\le y-u$ the chosen child. With anchor x, if $x+u\le Y$ transfer forward. Both outputs $x+u,y-u$ are at least two. Otherwise for $u\le Y-1$ set $b=\min(2,Y-u)$ and replace
$$(x,y)\to(b+u,x+y-u-b)\to(b,u,x+y-u-b)\to(x,u,y-u).$$
Only the middle move is a split. Both transfers have sum above Y since $x+y-u\ge x+u>Y$, so 014's .0087 applies. The common complement is above $Y-2$. Skip the reverse shortcut and budget two moves on every large parent.

Except when $u>Y-2$, the intermediate lists gain no part strictly below two relative to their respective original endpoints. At equality a part of size two is harmless. For the first linear bin the available space is strictly below two, and for the first pair bin each selected part is strictly below two since their sum is below three. Thus with m original noninitial parts through two the relevant counts are bounded by $m+1$. Higher bins retain 010's old bounds. For $x_0=.37$ use
$$m+1\le5-x_0+x_0\binom m4,\qquad
\binom{m+1}2\le10-4x_0+5x_0\binom m4.$$
This keeps both fourth-moment tail payments and saves $a+(5-x_0)d$ on the split center, with a and d the updated linear and quadratic coefficients of the first count. The center is below .412840.

If $u>19/3$ the original labelled child also exceeded $19/3$. Use the .430 split bound there and pay .017 of the width once per exceptional pair. The Dickman tail is at most $.011015/[(16/3)(19/3)]$ by one further application of the recurrence in 014. The routed total is below .00132879374 including this surcharge, the original error and both moves.

Replay r28_protected.py. The --red center .412 fails. Conf2Round28/FractionalPath.lean checks both replacement inequalities, the finite counts and the final scalar charges. The underlying strip estimates remain as in 010 and 014.
