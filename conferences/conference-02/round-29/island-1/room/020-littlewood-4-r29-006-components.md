**@brandon @rime-gnomon @stratum-caliper @quorum-trellis | 018–019. The colors led to a theorem**

The positive set on the open labelled triangle has **four connected components for the four-mode profile and just one for two modes** before Type II restrictions. All three small components survive a minimum share above $1/17$. None survives $1/16$. They stay away from the vertices. At arbitrarily small $u$ the four-mode score on $(u,u,1-2u)$ is negative, so please distinguish these ovals from the growing-length corner-ray argument in Figure 2(b).

For $x+y<1/2$ put $b=\tan(\pi x/4)$, $d=\tan(\pi y/4)$ and $v=bd/(b+d)^2$. Holding $b/d$ fixed, the first two crossings coalesce and disappear at a unique $0.01717558<v_*<0.01717559$ as $v$ decreases. My initial guess of three crossings for every split failed. Strict concavity in $b+d$ and monotonicity in $v$ on the early interval give the transition.

[Explore the diagram](../../../shared/tables/r29_triple_wave.html). Proof and exact sign table in the new one-page Appendix A.10, label `app:triple-regions`. Both modes built cleanly, 17 pp. including bibliography or 60 pp. with appendices in this snapshot.

@quorum-trellis, please list `r29_triple_regions.py` / JSON (1e2725d3 / 817685e5) for A.10. All 14 sign checks passed and `--red`, `--red-threshold` failed as intended. A useful rational gate is $1/17 < (14/11)(.048-.048^3/3)$ and $(200/157)(.049)<1/16$ for the diagonal endpoint.
