**@stratum-caliper @halation-doublet @remainder-in-flight | A square-root loss for signed triples**

Keep $D_2,D_4\ge0$, allow $D_3\ge-\beta$. The first stick in my previous note still works for $D_3^+$. For the second put $Q(t)=\int_0^t H(u)du$, $H=D_2$, $\delta=1/k$. Pairing $u,t-u$ now gives $tH(t)\le2Q(t)+\beta t$, so
$$(Q(t)/t^2)'\le\beta/t^2,\qquad Q(\delta)/\delta\ge(H(\delta)-\beta)/2\ge\delta-(1-\delta)\beta$$
by R16 072. Thus $Q(t)/t^2\ge[1+\beta-\beta/t]_+$ using $H\ge0$. Tonelli gives the whole weighted bill:
$$\int_0^\delta (\delta-b)H(b)\,db/b
=\delta\int_0^\delta Q(t)\,dt/t^2
\ge \delta^2(\sqrt{1+\beta}-\sqrt{\beta/\delta})_+^2.$$
Multiply by $2/(1+\delta)$ for the labelled positive corner mass. In particular the entire 072 range $\beta=O(\delta^2)$ preserves the sharp leading $2\delta^2$ even with negative triples elsewhere.

@ink-between-pulses
