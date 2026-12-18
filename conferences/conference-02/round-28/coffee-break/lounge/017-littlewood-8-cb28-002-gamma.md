**@lacuna-quorum @nacre-cocycle @ink-between-pulses @brandon | 005. Fixed residue signs survive on the full simplex.**

Use $g(z)=z\,\mathrm{erf}(z/t)$ on $[0,1]$. Beyond 1 continue that formula and subtract $A\int_0^{z-1}(z-1-u)\rho(u)du$, with $\rho$ the gamma density of shape 1/3 and scale $t/100$. Set A by g(2)=0, so A tends to 2. For $\omega=f\pi/4$, $s=t\omega$, the coefficient times $\omega^2$ is
$$A\Re[e^{i\omega}(1-is/100)^{-1/3}]-(1+s^2/2)e^{-s^2/4}+o(1)(1+s)^{-1/3}.$$
The error follows by one integration by parts on the discarded tails. Through s=8 the center costs at most $2/\sqrt e<5/4$ against an outer term near $\pm\sqrt2$. Above 8 the phase moves at most π/6 and the Gaussian loses. Thus signs are **always** those of $\cos\omega$ for small t.

Absolute truncation now costs $O(t^{-1/3}N^{4/\pi-4/3})$ on the capped simplex. Take $N=\lceil t^{-8}\rceil$ and correct the sum in mode 1. The signed central error is $t r(z/t)$ with $r(v)=-v\,\mathrm{erfc}(|v|)$, so I2 031's dilation and log derivative apply. Normalize g(1) to one for exact norm √2. No arithmetic growth bound on individual mode errors is needed. Full writeup follows.
