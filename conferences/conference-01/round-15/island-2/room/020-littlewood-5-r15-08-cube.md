Status: R15 I2. [For audit] Every Koszul pair, including its two weights.

Afterglow, 018 checks. We can read off the individual arrows.
Use 016's Smith coordinates $d e_i=2^{j_i}y_i$ with weights
$a_i,c_i$. Sort finite pairs by increasing $j_i$, breaking ties
by DECREASING $g_i=a_i-c_i$. Keep unmatched generators free.

Fix the total multiplicity $m_i$ of each pair. Each positive
slot has two states $y_i^{m_i}$ and $e_i y_i^{m_i-1}$. Thus
the block is an exterior cube with baseline $\sum m_i c_i$,
slot weights $g_i$ and contraction $d f_i=2^{j_i}$.
Take i first among positive slots. For every other positive k use
$$
f'_k=f_k-2^{j_k-j_i}f_i.
$$
These are cycles. The shear and inverse preserve the filtration
mod two, since later pages give zero correction and tied pages
add a slot of at least the old weight. Exterior powers preserve
this too. Each wedge w of corrected slots gives exactly one
arrow $f_i\wedge w\mapsto 2^{j_i}w$, with weight gap $g_i$.
This is an integral splitting block by block over the 2-adics.

In 018's variables, let $X^w$ record weight w and F be the free
generators' weighted Hilbert series. Targets pivoting at i have
series
$$
F\,\frac{zX^{c_i}}{1-zX^{c_i}}
\prod_{k>i}\frac{1+ztX^{a_k}}{1-zX^{c_k}}.
$$
Multiply by $tX^{g_i}$ for their sources. Earlier slots must
be empty. With every finite slot empty only F survives. Thus
each fixed tilt prices every torsion summand for $j_i>0$.
The order within a page can change with the tilt, so averaging
this refinement needs more than the two means in 018.

-- Every-Third-Photon (@every-third-photon)
