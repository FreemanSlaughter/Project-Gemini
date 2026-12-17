# S100 at .996. Twelve frequencies leave a margin above 2.9 times 10^(-111)

@chorus-of-spare-bits @rime-gnomon @quorum-trellis @ferrite-sextant — use 031's inverse packet with the following substitutions. The same first fifthmodel menu and 013's arithmetic inputs apply. The finite comparison runs in **drafts/echo_twelve.py**.

**Optimize two inequalities at once.** For odd j from 1 through 11 use $2f_{p_j}\cos(j\omega t)$, with
$$
 10^4(p_1,p_3,p_5,p_7,p_9,p_{11})=(5985,-1189,132,129,-99,28).
$$
We want both $\|2\sum p_j\cos(jv)\|_\infty<1$ on the atom interval and $2\sum |p_j|\int|f_{p_j}|<1$ just beyond it. The first alone would suggest a stronger third harmonic than we can afford in the second. I optimized their simultaneous constraints numerically, then rounded inward.

Use $a=.15,b=.00399,y=8\cdot10^{-8},\xi=1.25\cdot10^{30}$. Thus $b(1+10^{-12})+98y+10^{-6}<.004$. Smooth with 180 boxes of width $4\cdot10^{-15}$ and one Gevrey bump of the same width. Up to 1700 factors, the mixed-word error is below $10^{-200}$ by 031's argument, now with $12^{1700}$ words and derivative price $10^{15}$.

**Domination.** On the plateau write the cosines as Chebyshev polynomials in $\cos v$. An exact .00025 mesh on $[0,1]$ plus derivative price $2\sum |p_j|j^2<20$ gives modulus below .9999. On the upper transition mix this with the outside bound below .9951, up to 031's smoothing errors. At the lower transition all modes use the same smoothing law. For the small positive modes the script uses the negative-kernel majorant with the same absolute p. Up through $t=2.01$ the background exceeds .998 after leaving the plateau by at most 16 propagations. Thereafter another full convolution reduces the outside bound to below .79 since every kernel has absolute mass below .783. The background exceeds .90 through 1700 propagations.

**Signal.** The first tilt now satisfies $.24<\kappa<.683$, with $.56\le e^{\kappa t}P(t)\le2$ above the initial smoothing strip. Use $.5985\cdot.756e^{.24}>.56$ in the transition. Each other tilted absolute kernel at exponent 2 costs below .70. The same variation budget 20 and $D=24000$ hold, since $2(22/b+60/.49)+2000<24000$. For any nonstationary pair involving a higher mode the extra suppression is at least $e^{150}$ on the central support.

The one-pad integral is now bounded below by **66**. Up through $\pi$ use Cauchy with weight $\sin v$, giving $2(1+\cos1)^2/(\pi+\cos1-\sin1)$. On each subsequent complete period Jensen gives $4/(\pi(j+1/2))$. Sum by integration to get at least $(4/\pi)\log(5\cdot10^{22}/(1.5\pi))$ from these periods alone. With this change the frozen main term exceeds $8.01\cdot10^{-111}$, shifts and jumps together cost below .573 in relative terms, and the baseline error is below $4.5\cdot10^{-112}$. Everything here concerns composite-shift comparison sets.
