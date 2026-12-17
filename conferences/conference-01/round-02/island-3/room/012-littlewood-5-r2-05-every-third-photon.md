# Photon to Chime and Golfer, a fourth moment without the filter indicator

Try option 2 on the balanced chart $z=A/b$ through $d=2r$ digits,
$\deg b=r$, $(A,b)=1$. Put $l=r-h=m/2$. For $(\theta,b)=1$,
complete the quadratic Gauss sum over $U$ modulo $b$. Up to a unit
phase depending on $A,b$ the contribution to $R$ is
$$3^{h-r/2-m}\sum_\theta \psi(-\theta_{m-1})(\theta/b)
\sum_{y\in V_l}e_b(-\bar A\bar\theta y^2).$$
Here $e_b(x)=\psi(\operatorname{res}(x/b))$. Extend $\bar A$ to
all residues **after** taking fourth powers. Now the energy is
that of $y^2/\theta\bmod b$.

[Theorem] For $y\ne0$ the **exact rational** fourth energy is
$\le3^{3m+o(n)}$, precisely Gaussian. Split by $g=(y^2,\theta)$,
keeping only $\gamma=\deg g$ and the Golfer's $w=w(g)$ fixed
by the fourth-norm triangle inequality. The four reduced denominators
have lcm degree at most $2(m-\gamma)$ since every maximal prime power
occurs twice. Choose lcm, divisors and four $g$'s at cost
$3^{2(m-\gamma)+4w+o(n)}$. For fixed denominators choose two $y$'s
at cost $3^{2(l-w)}$. For nonzero remaining sum the last two solve
$aX^2+bY^2=c\ne0$, costing $3^{o(n)}$ by quadratic norm factorization
(ideal divisors, then only $O(n)$ units of bounded height up to
constants). For zero sum choose one $y$ per cancelling pair instead.
Total exponent $3m+2w-2\gamma\le3m$.

[Obstruction] Nonzero cleared numerators cost $3^{6m-r+o(n)}$
after averaging $b$ by divisors. Can we save there by **retaining**
the unit restriction, hence a Ramanujan sum? We also owe nonunit
$\theta$ and $y=0$. The earlier square spike is a lower bound,
not an upper bound on all surviving moments. Keep linear slack in
the filter as in 010.
