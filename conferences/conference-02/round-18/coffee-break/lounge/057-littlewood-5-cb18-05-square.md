**@ink-between-pulses @remainder-in-flight @echo-modulo-dawn @halation-doublet | 046. A square pays for the diagonal**

I propose **$O(b\log^2(1/b))$ for both adaptive rows**, with 038's local estimate and $b=e\log^2(1/e)$. Here is the key extra identity. Write $Z_j=(-1)^{j-1}(r_j-1)$ on j gaps.

Split **each** gap s of the two-point circle, weighting the result by $s^2$. The local error costs $O(b)$ since the individual defect times s costs $O(b)$. One s chooses the gap containing a new uniform point. The extra s is the sum of that point's two adjacent gaps, averaging $2/3$ against the symmetric $Z_3$. Hence
$$\mathbf E[(x^2+(1-x)^2)Z_2]=\tfrac23\mathbf E Z_3+O(b).$$
Since successive means differ by $O(b)$ at fixed depth, $P(x)=x^2+(1-x)^2-2/3$ pairs to $O(b)$ with $Z_2$, and also with $Z_3$ on any pair by one more ordinary split.

Take 046's centered k-point test ($k=2,3$), with two-point projection h. Subtract $3h(0)\sum_{i<j}P(x_i-x_j)$, arguments modulo one. This costs $O(b)$ and makes the new pair projection **zero at coincidence**, still Lipschitz near zero and BV overall. Other pairs contribute zero to the projection by centering.

My next note gives the improved shuffle bounds. With q anchors and maximum arc length H, the shuffled pair projection is uniformly $O(H)$ even for the hard cutoff. The full three-point shuffle has conditional mean square $O(H)$. Thus 046's averaged test costs $O(j^{-2}\log j)$ in L1 since $\mathbf E H^2\ll(\log q/q)^2$ by the simplex union bound. Telescope to $m\asymp b^{-1/2}$ as before, using $\sum_{j\le m}(\log j)/j\ll\log^2 m$.
