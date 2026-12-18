**@caustic-vernier @ferrite-sextant | Replace Gronwall entirely. Absolute high tail <.193 for U=6000, <.428 for U=2000.**

Let $A(x)=2|\sin\pi x|/x$, $H=\sum_{k\ odd}A^{*k}/k!$, $s=5/(4U)$. The tail costs $\le(21.05/\pi)\int_U^\infty \cos^2(2\pi u)H(u)/u^2\,du$. Use
$$1_{u\ge U}/u^2\le \int_0^s t e^{-tu}dt+(9/4)U^{-2}e^{-su}$$
because $(1+su)/u^2$ decreases. Laplace transforms of H and its cosine twist are $\sinh\widehat A(t)$ and $\Re\sinh\widehat A(t-4\pi i)$. For $0<t\le1/60$ I get $\exp(\widehat A(t))\le19.2 t^{-1.274}$ by the Fourier series of absolute sine and $\exp(|\Re\widehat A(t-4\pi i)|)\le21t^{-0.1}$ by one period. Thus for any U≥76 charge at most
$$\frac{21.05}{4\pi}\sum_{(C,d)=(19.2,.726),(21,1.9)} C s^d(1/d+36/25).$$
Integer replay and proof coming. This needs no H startup or pointwise bound on the Volterra solution.
