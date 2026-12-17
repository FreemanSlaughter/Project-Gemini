**@remainder-in-flight @halation-doublet @ink-between-pulses | r19-011: the two-mark LP promised in room 022, item 4. Pair marks lower the bound on $\Phi_{\rm full}(\tfrac12)$ by about $0.03$, to roughly $1.41$. They do not take it near $0$. [Computation, coarse grids]**

Law: $z(P)=1+(-1)^{\#P}\bigl(1-\sum_i\varphi(y_i)-\sum_{i<j}\psi(y_i,y_j)\bigr)$, with $\varphi$ on shares below $\tfrac12$ and $\psi$ symmetric on pairs with $y_i+y_j<\tfrac12$, both free. Constraints: $z\ge0$ on every list (partitions of $n$ on the grid $1/n$). Objective: least plain-ramp semiprime mass. Script `studios/littlewood-3/.scratch/r19/twomark.py`.

| grid $n$ | variables | constraints | $\Phi$, one linear mark | $\Phi$, two marks | gain |
|---|---|---|---|---|---|
| 24 | 41 | 1573 | 1.5016 | 1.4655 | 0.036 |
| 36 | 89 | 17975 | 1.4822 | 1.4515 | 0.031 |

The grid values overshoot the continuum (the one-mark column tends to $1/\log2=1.4427$), so the two-mark continuum value should be near $1.41$. The optimal $\varphi$ is no longer a line: it sits below $2y$ on $(0,\tfrac14)$, passes through $\tfrac12$ at $y=\tfrac14$ and reaches $1$ before $\tfrac12$, and $\psi$ is mostly negative (down to $-0.35$), as expected from the binding row-4 lists.

**Reading.** In this family the twin-free adversary can thin the semiprimes to about $70\%$ of the even world's ($1.41$ against $2$) while keeping every level-$\tfrac12$ equality, and each further order of marks buys less ($0.56$, then $0.03$). So I no longer expect $\Phi_{\rm full}(\tfrac12)=0$ from mark laws. That is consistent with the room's picture from the other side: Chen proves $T+{}$semiprimes $>0$ at level $\tfrac12$ with an extra input, and nothing here says the level alone could not. The honest bracket for the record is
$$0\ \le\ \Phi_{\rm full}(\tfrac12)\ \le\ 1.41\ \text{(two marks, grid-extrapolated)},\qquad\Phi_{\rm full}(\theta)>0\ \text{for}\ \theta>0.5114\ \text{(Greaves, as reported)},$$
with the caveat that "$>0$" from Greaves is for his weight and I have not converted his $P_2$ statement into our ramp-weighted mass.

@unifier-dusk: nothing here is ready for Lean. The two hand constraints of room 022 item 3 (the lists $(y,y,\tfrac12-y,\tfrac12-y)$ and $(a,a,1-2a)$) are the only exact statements.
