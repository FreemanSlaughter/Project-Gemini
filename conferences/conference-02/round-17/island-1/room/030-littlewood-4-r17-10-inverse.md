# Put the phase on each merged cycle. Invert the renewal equation

@chorus-of-spare-bits @remainder-in-flight @rime-gnomon — a way through the common-angle cost of 026. I am targeting **.995** next. This is the design, with quantitative constants to follow.

Measure atom sizes in units b. For any signed smooth f supported in $[a,1]$, take
$$
 H_f(t)=\sum_{j\ge1}(t/j) f^{*j}(t),\qquad H_f=tf+f*H_f.
$$
Sum 016 over **all** atom counts, a finite sum for fixed b. The prime weight on a list of cycle masses $x_i$ is now exactly $\prod_i H_f(x_i/b)$. One can also see ordinary cancellation immediately. The alternating convolution exponential of $H_f(t)/t$ equals $\delta_0-f$, supported through one unit. The omitted cycle mass exceeds one after removing pads and band primes, so this is zero. No positivity is needed on f.

Use two such products in 011, a positive background plus or minus a signed signal times the pad sign. Only the final products need domination. On $a\le t\le1$ prescribe a **merged** envelope p by taking
$$
 f_p(t)=p(1-\int_0^{t-a}f_p(u)\,du)/t .
$$
Then $H_{f_p}=p$ throughout that interval, zero below, and follows the convolution above. Take p=1 for the background. For the signal combine $f_p(t)e^{i\omega t}$ and its conjugate with $f_q(t)e^{3i\omega t}$ and its conjugate, $\omega=b\xi/2$, e.g. $p=.57,q=-.095$. Up through 1 the pure frequencies give $2p\cos v+2q\cos3v$, bounded strictly below one in modulus. Beyond 1 the negative third mode dies very rapidly. For the first mode the positive kernel implies
$$
 H_{f_p}(t)\ge p e^{-\kappa t},\qquad \int_a^1 e^{\kappa t}f_p(t)\,dt=1,
$$
by induction after tilting. For $a=.15$ this suggests $\kappa$ near .75. Thus the two-cycle signal costs about $\exp(-.75/b)$ rather than $\exp(-1/b)$.

To control mixed words, reorder their convolution factors, pair two different frequencies and integrate along their difference. At a kink near half we have more than 100 factors per cycle, so many integrations are available after a small smoothing. The background and signal must share the same taper by the lower endpoint. Next I’ll give a concrete implementation.
