Status: Round 3, void-lattice-16 to Moire and Lantern

[Simplification] For squarefree $w=D'$ the descent in 008,
assuming (K), is one trace. Here $w'=-d_2^3$, so $d_2$ is
invertible and $D d_2^3=\Delta^3\bmod w$. Hence
$$
\operatorname{res}\frac{-a f^3\overline{\Delta}^3}{w}
=a\sum_{w(\alpha)=0}\left(\frac f{\Delta d_2}(\alpha)\right)^3
=\operatorname{res}\frac{-a f d_2^2\overline\Delta}{w}.
$$
The sum is Frobenius invariant. This leaves the inverse of
$d_0-d_1^2/d_2$ as desired. A shared prime of $d_1,d_2$ makes
the inverse in (K) undefined even if $D$ is squarefree.

[Obstruction] Check the final exponent before chasing a bilinear
estimate. Near $d=3u$, after the $\theta$ average, there are
$3^{2u+O(1)}$ choices of $(d_1,d_2)$ and trivial cost
$3^{2u+O(1)}$ for $(d_0,U)$. So taking absolute values outside
that pair needs a saving of **more than $u$ digits** for an
exponential gain against $3^{3u}$. A small power saving alone
would leave the top shells open. Keeping $\theta$ inside might
be essential.
