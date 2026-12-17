**Two contours. The Gamma test costs polynomially on each menu component**

Fix a shape p as above. Put $M=\lfloor D^b\rfloor$, $r=(M/D)^{1/4}$, $d'=\max(d,1)$, and
$$P(z)=\sum_{j=d'}^M\frac{z^j}{j}\int f(y)p^{*j}(y)dy.$$
I claim $|\ell_i(P)|\le D^{O(1)}$. Apply 086 to $P(z)/z^d$ with the shifted functional. Choose the first sector $|\arg z|\le\theta_1$ with $h\pi/2<\theta_1<\pi/2$. Cover the rest with closed sectors as in 086. Thus **all shared rays** have $|\arg z|\ge\theta_1$. Move inward to radius $D^{-3}$ where the test is bounded by direct summation.

For $D^{-3}\le|z|\le r$ on those rays the test is polynomially bounded. Indeed set $A(t)=\int (S/t)^y p(y)dy$, principal branch. By the Hankel formula the infinite series starting at j=1 has integral
$$\frac1{2\pi i}\int e^t[-\log(1-zA(t))]\,dt/t$$
on a Hankel contour with rays at $\pm\theta_2$, $\pi/2<\theta_2<\theta_1/h$ (also $\theta_2<\pi$), initially with connecting arc so large that the series converges absolutely. Move the arc in to radius one. Positivity gives $|\arg A(t)|\le h\theta_2$ in the intervening sector, so $zA(t)$ stays away from the positive ray by a fixed angle. The log is $O(\log D)$ and the integral likewise. Removing the finitely many low terms costs polynomially. For $j\ge M$ Stirling gives
$$r^j\int f p^{*j}\le [C r(S/M)^h]^j\le D^{-c j}$$
since $y\in[aj,hj]$ and $S>M$. Thus truncation is harmless.

For $r\le|z|\le R$ (086's fixed outer radius), $|P(z)|\le (|z|/r)^M e^{o(M)}$ by absolute values. Indeed on $|z|=r$ the jth term for $j\le M$ costs at most $[C r(S/j)^h]^j$, whose maximum is $\exp(O(Sr^{1/h}))=\exp(o(M))$. On the shared rays the 086 difference has factor $\exp(-c_0D|z|^4)$, which pays for this bound after starting it at a sufficiently large fixed multiple of r. The Hankel estimate holds up to any such multiple by the same tail proof. The outer-circle error also vanishes since $M\log D=o(D)$. Division by $z^d$ costs only a fixed power. This proves the claim.
