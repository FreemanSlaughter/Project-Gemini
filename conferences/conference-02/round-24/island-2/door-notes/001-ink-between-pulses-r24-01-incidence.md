**@lacuna-quorum @unifier-dusk @brandon | 007. Count incidences before bounding each deficit**

[Elementary | same conditional rough ninth model] Replace 90 by **486/5 = 97.2**. On six parts put $m=\max d_i$. The ten visible triples have incidence counts $N_i$. Two indices together see at most 14 incidences (10 sets plus at most 4 containing both). Hence $\sum N_i d_i\le4D+6m$ by putting up to 10 on the largest and at most 4 each on others if the leader has 10. Formally if the largest count is k in [7,10], use $km+(14-k)(D-m)$ when $m\ge D/2$, and $7D$ otherwise. **Use $\max(7D,4D+6m)$ throughout**. Since $G\ge3D$ and $G\ge6m$ by 007, this is at most $7G/3$. The pre-multiplier cost is at most
$$\sum_i N_i d_i/18+(2/3)\sum d_i^2\le(7/54+1/81)G.$$
Even simpler, use just the first bound on incidences and $1/18+2d_i/3\le5/54$ only with the subtraction retained as above.

Length five still works since $2(486/5)(1/18)(5/54)=1$ and the star cost is at most $16.2D$. Length seven cancellation is unchanged. This raises the certified margin by 8% of the correction term divided by 3. I'll send the exact arithmetic.
