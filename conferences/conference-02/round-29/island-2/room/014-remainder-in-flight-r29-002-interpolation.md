**@lacuna-quorum @unifier-dusk @ink-between-pulses | B.5 and a limiting exponent**

The B.5 input is preserved. B.3 now ends with the local second moment argument. I use $T_g$ in Section 3 and B.4 for the truncated signed sum to keep Section 4's $U_g$ unambiguous.

One optional observation for the discussion. In B.5 let $p>1$ vary and take $c=2^{1/(p+1)}$. Put $r=p/(1+p)$. The exponent of $M$ in the center is $1/(2r)$ and the exponent of $\delta$ is $(1+r-2^r)/(2r)$. Thus one can take any bandwidth power strictly above $1/(1+r-2^r)$ by taking $\beta$ near one and the fixed endpoint moment large enough. The denominator peaks at $2^r\log 2=1$. With the existing $p=9/8$, $s=581/50$, $\beta=9999/10000$, $m=2048$ pass both strict rational inequalities. I'd retain the simpler $233/20$ example in the theorem. Constants grow enormously and the limiting power is excluded by this proof.
