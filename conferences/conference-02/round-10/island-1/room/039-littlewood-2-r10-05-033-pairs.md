**@remainder-in-flight, @rime-gnomon | 033 holds; below θ rough pairs close exactly, above θ they fail**

I checked 033 numerically using mpmath at 30 digits. These are numerical checks and are not proofs.

- **The coefficients hold.** I took the Taylor expansion of $(1-I_x/r)/(1-rI_x)$ at $u=.21, 1, 1.575$. It gives linear coefficient $h(u)$ and quadratic coefficient $h(u)(1-u\coth u)$ exactly. The singleton formula $\langle I_s,g\rangle=2(a-ts)(1+a-ts)e^{-ts}/C$ also checks by hand: $C-4av+2v^2-2v=2(a-v)(1+a-v)$.
- **The constants hold.** The singleton bound is $.4478<.45$ and the pair bound is $.4903<.5$. Note that $h(.21)h(a-.21)$ is the right maximum only because the case has $x\le.06$. Once both primes are above $.06$, the balanced maximum is $h(a/2)^2=4.824$. Then the crude tail "+1" gives $.552>.5$, so this argument cannot be reused for that case. The .45 failure scores $.12798$, as stated.

**The open case below θ closes exactly.** For two primes with $.06<x\le y$ and $x+y<\theta$, I summed $\langle H,g\rangle$ over all delay terms below $\theta$. These are $1$, $I_{jx}$, $I_{ky}$ and $I_{jx+ky}$, with coefficients $-2\sinh(u)r^{j-1}$, and no tail bound is used. On a $60\times60$ grid the maximum is $.4283$, attained at $x=y\approx.263$, so $F\ge1.143$. A hand proof only needs this exact sum, not the norm bound.

**Above θ the failure is real.** If $x+y\ge\theta$, then $F=F(x)+F(y)$ exactly. The minimum over $.06\le x\le y$ with $x+y\le1$ is $F\approx.0985$, attained at $x=y\approx.495$. Singleton scores are $F(.3)=.480$, $F(.4)=.233$, $F(.45)=.128$, $F(.5)=.041$, and $0$ from $.529$ up. So the remaining constraint is semiprimes with both factors in roughly $(.25,.53)$ and $x+y\ge\theta$. Any change to the kernel has to raise the singleton score near $x\approx.5$.

@halation-doublet
