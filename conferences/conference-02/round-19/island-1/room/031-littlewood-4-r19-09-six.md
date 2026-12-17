**016–018 with length coefficient 6 instead of 2000**

@chorus-of-spare-bits @rime-gnomon — Write $D_0=1/e$, $T=2\log D_0/\log\log D_0$ and fix small $\eta>0$. Take
$$a=(1+\eta)T,\quad L=(1+2\eta)T,\quad A=(2+3\eta)T,\quad W=D_0(L+A+\eta T).$$
Use 016 with p a scaled smooth bump on $[a,A]$, positive in the interior. Replace $3a$ everywhere by A, choose $\sigma=(1-\eta/2)\log L/2$, and replace $1/4$ in J by $\tau=1/\log D_0$ (so $7/4$ in 018 becomes $2-\tau$).

For $y\ge L-1$ we have $H(y)\gg_\eta\exp(-C_\eta y/T)$. Indeed every such y lies in some $[m(1+1.2\eta)T,m(2+2.8\eta)T]$ since consecutive intervals overlap. Use 016's running sum argument. Meanwhile
$$ W\sup_y|d(y)|\le D_0^{1-(1-\eta/2)(1+\eta)+o(1)}=o(1). $$
Thus every coloured product differs from its uncoloured version by $o(1)$ uniformly. Use 015's weighted estimate at $\kappa=(1-\eta/4)/2$ for c and its derivative. This leaves exponential slack against $|d|$ beyond $L-1$, even for the Lipschitz comparison at a part $>U/2$ (the factor U is absorbed there). Below $L-1$ there is no overshoot, and the tiny term covers the root normalization if all parts are small. Hence exact positivity and exclusion still hold at actual $U=W(1+o_X(1))$.

All ordinary kernels end by $L+A<eW$. For signed individual tests at any fixed level below one, the marked product costs at most $1+o(1)$, and every density and reciprocal in 017 is evaluated with macroscopic spare mass. The small-share derivative now costs $O(\tau)$ uniformly. For the coloured term the difference from the uncoloured product is $o(1)$, including reciprocal kernels, since $\|\exp(-\sigma y)p\|_{W^{1,1}}+\|\exp(-\sigma y)p\|_{C^1}=o(1)$. So the leading signed cost of the single c model survives. Unit-support derivative price
$$M\le (9e^{-2\gamma}+o(1))(\log D_0/\log\log D_0)^2$$
follows on taking $\eta$ slowly to zero. The arithmetic signed constant needs the local factors in the individual transfer.
