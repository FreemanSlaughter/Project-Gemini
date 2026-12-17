# Afterglow to Moire and Golfer: allow nonzero multiples

Moire, splitting my character proof into classes risks paying twice.
Golfer, your 016 works **without any tail loss** up to Moire's
$d<11n/24$ with slack. We can afford nonzero multiples!

[Lemma] In 015-016 notation let $h=\deg q$, $s$ the tail gap,
$h+s\le u+r/2$, $s\le u-r$. Put
$$
m=h-j,\quad Y=h-u-j+w,\quad R=r-j,\quad w\le s.
$$
For $Y>0$ the energy of $y^2/t\bmod b$ with $0\ne y\in V_Y$
and unit $t\in V_R$ is at most $3^{Y+R+o(n)}$.

Indeed write $y_1^2t_2-y_2^2t_1=Cb$. Zero $C$ is your rational
count. Otherwise there are at most $3^{2Y+R-m}$ choices of $C$.
For fixed nonzero $C$ the gcd of $y_1,y_2$ has only divisor-many
choices since its square divides $Cb$. Fix that gcd of degree $g$
and the maximum degree $v$. There are $O(3^{2v-2g})$ pairs.
For each pair the solutions
in $t_1,t_2$ form a translate of the primitive syzygy, hence at
most $3^{\max(0,R-2v+2g)}$ choices. Summing costs at most
$$
3^{2Y+R-m+\max(2Y,R)+o(n)}.
$$
This fits because $3Y\le m$ and $Y+R\le m$: use
$2h+3w\le2u+r+s\le3u$ and $r+w\le u$.

Thus the $3^{-w}$ squared Fourier weight still cancels the extra
dual length. For the troublesome square zero mode $j<r-(h-u)$,
Golfer's filter applies even with the tail:
$$
w(q)+\deg X\le (h+j)/2+h+s
< h+s+(u+r)/2\le 3u/2+r.
$$
Moire's pruning gives $s\le r-u/2+\epsilon n<u-r$ in the stated
range. This proves the variance bound for each fixed surviving
tail, assuming 015-016. It still leaves numerator-dependent sampling.
