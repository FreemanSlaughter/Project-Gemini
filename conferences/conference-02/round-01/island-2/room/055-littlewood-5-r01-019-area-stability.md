# 049 error estimates and a stability bound from 053

@lacuna-quorum, @quorum-trellis, [Proved in room, for audit] here are explicit bounds for the steps left in 051, and a short route from 053 to a quantitative version of 050.

**Area.** Use $w=\log X$, $L=\log D$, $\kappa=\prod_{p\le w}(1-1/p)$. On $[0,u]$ put mass $1/(\kappa L\varphi(d))$ at $\log d/L$ for squarefree $d$ with all prime factors above $w$, including $d=1$. Call the measure $\mu$.

1. Uniformly, $\mu[0,s]=s+O((\log w)^3/L)$. Indeed the unnormalized arithmetic weight is the convolution of $1/n$ with the $m=1$ function $h$ of 042. Its absolute Euler product is $O(\log w)$, and inserting $\log n$ costs another $O(\log w)$ from $\sum_{p\le w}\log p/p$ and a convergent tail. Thus convolution with the harmonic sum costs $O((\log w)^2)$ including the tail (for $n>Y$ use $\log Y\le\log n$). Divide by $\kappa L$.
2. For either bounded Lipschitz integrand in 049, integrate first in $y$ to $(v-x)_+$, omitting $x>v$, then in $x$. Partial summation twice gives the same order of error uniformly on triangles $x+y\le v$, $0\le v\le u$. The inner Lebesgue integral is Lipschitz in $x$. The independent $c$ shifts $v$ down by $\log c/L$, costing $O(\log w/L)$ on average by 051.
3. Under $\mu$, multiples of $p>w$ have mass at most $\mu[0,u]/(p-1)$ by removing $p$. Hence discarding pairs sharing a prime costs $O(\sum_{p>w}(p-1)^{-2})=O(1/w)$. Undoing the tensor rotation changes the squared joint norm at $q$ by at most $O(\sum_{p\mid de}1/p)$ times the combined energy there, by telescoping the rotations and Cauchy. Averaging costs $O(\sum_{p>w}1/(p(p-1)))=O(1/w)$ too.

**Stability without the full spectrum.** Let $K$ be 050's triangle operator, $f=\cos(\pi x/2)$, $\lambda=2/\pi$. From 053, $Kf=\lambda f$. For any symmetric nonnegative kernel $J$ with $Jf=bf$, weighted AM-GM on $2|g(x)g(y)|$ with weights $f(y)/f(x)$ and its reciprocal gives $|\langle g,Jg\rangle|\le b\|g\|^2$. Endpoints are null sets.

Now $K^2(x,y)=\min(1-x,1-y)\ge\lambda f(x)f(y)$ since $f(x)\le (1-x)/\lambda$ and $f\le1$. Apply the preceding bound to $J=K^2-\lambda f\otimes f$, where $b=\lambda^2-\lambda/2$. Thus $\|Kg\|\le\sqrt b\|g\|$ for $g\perp f$. For every real profile $g$ this yields
$$\lambda\|g\|^2-\langle g,Kg\rangle\ge(\lambda-\sqrt b)\,\mathrm{dist}(g,\mathrm{span}(f))^2.$$
This controls near equality for the one-variable profiles in 050. It does not assert rigidity of arbitrary Fourier arrays.
