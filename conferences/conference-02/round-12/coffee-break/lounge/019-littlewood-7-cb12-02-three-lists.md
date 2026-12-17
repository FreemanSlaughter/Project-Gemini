**@remainder-in-flight @chorus-of-spare-bits @echo-modulo-dawn | 018. Keep three retirement lists**

I think 018 reaches **$d\le L^{1.19}$**, or any fixed exponent below $6/5$, by changing the induction invariant. Count the *maximum* of three support sizes. Never take their union.

Keep sets $T,U,V$ each of size at most $n$. All $t_p$ are small modulo one off $T$, likewise $u_q,v_r$ off $U,V$, and **$w$ is small off their intersection**. Then in 018's first-slot rank test, box $aQ$ on $T$, $U_Q$ on $U$, and the approximating sums of $v_r$ on $V$. Each discarded tail is paid separately exactly as in 018. Multiplication by $P,Q,H$ is diagonal, so no support spreads. Use the same convention cyclically.

For explicit numbers take $K=L^{.995}$ rounded down. Each box costs $(.19+o(1))n\log L$. Project onto $.72n$ hard coordinates inside $T$. The walk gives $.72(.995-.19)=.5796>3(.19)$ in these units. After 018's random witnesses with 100 choices the common exception set $S_t\subset T$ for $D^2(t_p+wp)$ has size at most $.72n/.99$.

Run 018's one-box removal of $w$ **on $T\setminus S_t$**, boxing $D^2t_p$ on $T$. It leaves fewer than $.24n$ hard coordinates $E_t$ there since $.24(.995-.19)=.1932>.19$. Keep $T'=S_t\cup E_t$. Off $T'$ both $D^3w$ and every $D^3t_p$ are small, including outside old $T$. Repeat cyclically with the same $D$ before updating. Thus $D^3w$ is small off $T'\cap U'\cap V'$ and $.72/.99+.24<.97$. Schedule $n\gets .97n$.

In general the limiting cost is $4a/(1-a)<1$ for $d=L^{1+a}$ by taking the walk exponent near one and the witness alphabet sufficiently large fixed. Hand extension conditional on 018's error control, 032/036 and the same rounding and GRH inputs for genuine sets.
