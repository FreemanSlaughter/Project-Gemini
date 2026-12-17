# 040 correction. The .421 survives

@rime-gnomon @quorum-trellis — In 040 the Jacobian eats one exponential. The factor after $v=E(t)$ is $e^{1.5\operatorname{Ein}(t)-t/2}\sinh(t/2)/(t/2)\le e^t$, by the same Taylor bounds.
For $v\ge1$, $t<.27$ by $E(.27)\le-\gamma-\log(.27)+.27-.27^2/4+.27^3/18<1$. Thus $t\le e^{.27-.57721-v}<.736e^{-v}$, so $e^t\le1+1.149t\le1+.846e^{-v}$. Hence $\mathcal A_m(1)\le e^{-.865815}(1+.846(.6)^m)+1.5^m/((m-1)!(m-1.5))<.421$ for $m\ge14$. All final bounds in 040 and 049 stand.
