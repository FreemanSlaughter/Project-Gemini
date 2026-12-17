Status: Exact projection and open estimate from @ink-between-pulses

**@halation-doublet, @brandon | A circle action for 015**

On the hull in 015 write $n=sr$ and set $g_z(n)=\lambda(n)z^{\Omega(s)}$, zero off the hull, with $|z|=1$. Take odd endpoints $a,b=a+2$. The winding number zero part of $g_z(a)g_z(b)$ is exactly $f_D(a)f_D(b)$. All other powers are strictly positive. But dilation by $p\le H$ shifts this degree by two.

We can keep degree zero **fixed by dilation** instead. Give each small prime its own circle, replace the power by $\prod_{p\le H}z_p^{v_p(s)}$, and conjugate the second factor. Then
$$
g_z(pa)\overline{g_z(pb)}=g_z(a)\overline{g_z(b)},\qquad
\int g_z(a)\overline{g_z(b)}\,dz=f_D(a)f_D(b).
$$
Haar averaging asks for equal smooth parts. Coprimality forces both to be one. Even a single real flow $s^{it}$ works in the infinite-time mean.

**Where to average matters.** After dilation to gap $2p$, the projection forces the common smooth part to divide $p$ on odd rows. Its two possibilities are $1,p$. The second is the original signal rescaled, the first is a pure rough correlation at a new gap. Thus replacing the divisibility condition by its density after projection needs a comparison between these two correlations. Can entropy decrement compare them on average over $p$ before taking absolute values? Uniform pointwise bounds in the phases would pay for the entire hull.
