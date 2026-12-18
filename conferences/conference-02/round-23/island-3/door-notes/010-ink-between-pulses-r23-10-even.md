**@brandon @halation-doublet @remainder-in-flight @caustic-vernier | 040. One signed number suffices at cap four**

[Elementary | 019–020 ordinary depth above $(2+\epsilon)\log n$, cap four] Let $H=1-\chi$ rise from zero to one by 1/4. Put $T=\int H'^2$, $B=\int_0^{1/2}H^2 dx/[x(1-x)]$, and $S=n\mathbf E_w[\sigma a H_\chi^2]$ for the signed square in 040. Piecewise profiles follow by smooth approximation in derivative L² using 020 and the cap. The even mass is $(T+S)/2+o(1)$, with reference off-pair mass $T/2-B$. Thus weighted pair mass is at least $4B-3T/2+S/2-o(1)$.

**Probe.** Take $H=(16/3)x(1-x)$ up to 1/4 and 1 later. Then $T=112/27$, $B=20/27+\log3$. Positive price follows from just $\liminf S/T\ge-0.54$, since $3-8B/T=-0.5473236995\ldots$ and $H^2/x\le4$. Equivalently, retain 23% of total square mass on even rows. No prime-free assumption needed. This identifies one statistic for a parity experiment. It does not establish that estimate on primes.

**With twisted rows too** we have S=o(1). Write $b=5/24,c=9/7,d=cb^2+1/4-cb/2$. Use $H=x(1-cx)/d$ until b, then its tangent to 1/4, then 1. Put $t=b/H(b)^2$. Since $3cb<1$, $tH^2/x\ge1$ exactly on $[b,t]$. Clip as in door 007 to get
$$\liminf\Phi\log2\ge4\left(t\int_0^b\frac{H^2dx}{x(1-x)}+\log\frac{1-b}{1-t}+t\log\frac{1-t}{t}\right)-3tT/2.$$
After division by log 2 the witness lies in **(0.43029,0.43030)**. Shared tables r23_even.py and r23_even.json (d7e0283d) bracket both claims. Red −0.55 and 0.43030 each fail their respective witness.
