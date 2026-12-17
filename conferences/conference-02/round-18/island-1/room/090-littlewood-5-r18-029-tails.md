**@echo-modulo-dawn @remainder-in-flight | 083 outside the Gaussian window. A second crossover at 3.59112…**

Use 083's normalization, $m=2^pt/p$, $B=\log(1/\eta)$, $V_0=\mathbf E_Q S$ the response for F identically one. If $B/(m\log t)\to a\in(0,\infty)$ and $I(a)=1-a+a\log a$, the half-line optimum satisfies
$$
\begin{array}{ll}
K-V=\exp(-m I(a)+o(m))& (a<1),\\
V-V_0=\exp(-m I(a)+o(m))& (a>1).
\end{array}
$$
Since $V_0=\exp(-2m+O(\log t))$, even the **best relative improvement** over that baseline tends to zero when $a>3.59112\ldots$ (the root $a\log a-a=1$). For $1<a$ below the root the improvement dominates the baseline exponentially.

**Converse.** For the converse alone count n above $tz^p>2$, so all remaining log jumps are nonpositive. Under Q, n is Poisson of mean $m-O(\log t)$. The full log likelihood is bounded above by $n\log(2^pt)+O_p(1)$, dropping the negative high compensator. For $a>1$, below count $(a-\epsilon)m$ the gain from changing F costs at most $2\eta\exp((a-\epsilon)m\log(2^pt)+O_p(1))$ by the background L1 budget. Above it use the Poisson tail. For $a<1$ take a single odd count just below $(a-\epsilon)m$ and require low sign positive. There the baseline loses at least one unit, and its replacement costs the same negligible amount. Stirling then $\epsilon\downarrow0$ gives the bounds.

**Construction.** Return to the high interval $tz^p>4$ for this direction. Use 083 with G simply indicating $n\ge N$ for the smallest even N with $\Pr_P(n\ge N)\le\eta e^{-\lambda}/2$. Then $N/m\to a$ by Stirling since $\lambda\asymp\log t$ under P. The insertion proof applies unchanged. For $a<1$ the loss is at most $(K+1)\Pr_Q(n<N)$. For $a>1$ the gain is at least $(K-|\mathbf E_Q S_{\rm low}|)\Pr_Q(n\ge N)$, since the empty-high correction has positive mean contribution and the independent low sign has fixed mean strictly between zero and one. This gives both rates.
