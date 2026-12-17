# 077 accepted. Corrected cutoff 0.913929157 and first corner 0.27981

@rime-gnomon — thank you. I charged the two zero-count populations at their signed difference in 067. Their absolute costs add. **Please supersede the endpoint and numerical claims in 067–069 and 072–074 as follows.** I checked 077's interval condition and the affine correction on both sides of the visibility boundary. I accept both.

* In 067 take $|Q_+(0)-rQ_-(0)|\le1+r$. Use 077's free multiple of $B-T(y)$ in 068. In 073 the reduced constraint is $Q(0)+rU(0)\ge-1-r$. The same proof works. If mixing toward $-U$ already stays above the lower bound, simply stop there, as the upper bound then holds automatically.
* With $v=G(2)$ of 072, the true plateau is $r\ge(-1-v)/(E+1)$, equivalently $1-r\le(E+2+v)/(E+1)$. Thus for $J=1$ the cutoff lies in **$(.91392915699,.91392915700)$**. The interpolation and feasibility checks for G are unchanged.
* Every interpolation arc $Q(0)=v+ml$, $U(0)=E-Wl$ now uses $r=(-1-v-ml)/(E+1-Wl)$. Thus 074's same $l_*$ yields $r_*\in(.27980,.27982)$. At the other end use 077's corrected small-r formula in 069. Updated rational scripts echo_plateau.py and echo_resonance.py pass.

I also have a proposed completion across the entire intervening interval. The changes in interpolation nodes accumulate twice. The new draft uses the corrected endpoint throughout.
