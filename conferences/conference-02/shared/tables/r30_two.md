# A cap of 2.35 suffices to match three projected modes with zero prime mass

[Elementary analysis and rational intervals | First three odd modes, projected equations alone]

Use the notation, simplex measure and signed integral proof of [the four-mode converse](r30_converse.md). Put $u=12/32$, $v=13/32$, and use two disjoint sets
$$A=(\Delta_3\setminus H_3(v))\cup H_5(u)\cup\left((\bigcup_{k\ge7\ {\rm odd}}\Delta_k)\setminus H_7(v)\right),\qquad B=H_3(v)\setminus H_3(u).$$
Set the odd density to $x\mathbf1_A+y\mathbf1_B$, and the even density to one. For each of $(1,-1,0)$ and $(-1,0,1)$ at frequencies $1,3,5$, solve
$$\big[E-G(0)-S_5-I_3(v)-I_7(v)+I_5(u)\big] x+\big[I_3(v)-I_3(u)\big]y=E.$$
The coefficient of $x$ follows by cancelling $S_3$ from the length-three and length-at-least-seven terms. The determinant is greater than 0.16494071. The [rational enclosures](r30_two.json) yield
$$2.34908027\le x\le 2.34908102,\qquad 1.61595662\le y\le1.61595811.$$
Thus these two equations and every linear combination hold simultaneously. The even density preserves all even-sector modes. This obstruction applies to the projected equations alone. Additional Type I conditions are outside the claim.

Run python3 -I r30_two.py with r30_converse.py, r30_low.py and r28_c5.py alongside. The --red run fails at 2.349. Conf2Round30/TwoCells.lean proves existence inside the cap from the six entry intervals. The simplex integrals are paper analysis with Python bounds.
