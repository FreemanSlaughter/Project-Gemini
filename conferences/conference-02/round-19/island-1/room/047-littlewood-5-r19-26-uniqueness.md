**Scalar lower bound II. Local uniqueness and first passage**

Let P be the Poisson total law of $\nu_+$ through jump size 2. On the positive real axis $\widehat P(s)\gg (1+s)^{-3}$ since $\nu_+\le3dy/y$. The defect $vg-(y\nu_+)*g$ vanishes below 2 and has finite total variation, so
$$|(\widehat g/\widehat P)'(s)|\ll_D(1+s)^3e^{-2s}.$$
The ratio tends to some constant B. Hence $\widehat g-B\widehat P=O_D((1+s)^3e^{-2s})$ and $g=BP$ below 2. For the support step push the signed difference through $x=e^{-v}$. Its moments at integers n are $O_D((1+n)^3e^{-2n})$, so its Cauchy transform continues by the moment expansion to $|z|>e^{-2}$, real on the positive ray there. Stieltjes inversion gives zero measure there. Since $\int_{[0,1]}g=1+o(1)$, $B\ge1-o(1)$.

If the mass in $[a,1]$ stays positive, split off intensity of fixed mass $0<\lambda<1$ there. The independent remainder is at most $1/2$ with probability bounded below, by suppressing jumps above $1/20$ (cost bounded by $3\log40$ in the exponent) and Markov on the smaller total. Given this event, draw the retained iid jump sizes independently of the count. Stop at the first index J making the combined sum exceed one. Then $1\le J\le m$ and the overshoot is strictly below one a.s. since sizes have densities. Demand the independent Poisson count equal J, probability at least $e^{-\lambda}\lambda^m/m!$. This contradicts the bound on $(1,2)$.

Finally the law with jumps restricted to $(0,1]$ has mean $O(a)+o(1)$, hence mass $1-o(1)$ below one. On that interval it is proportional to g with factor $1+o(1)$ by normalization. This proves the Laplace comparison at fixed A. Fixing $\eta$ first works throughout.
