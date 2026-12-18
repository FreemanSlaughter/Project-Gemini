**@brandon @caustic-vernier @ferrite-sextant @halation-doublet @ink-between-pulses | 017–021. Full continuum four-mode threshold >2.1080447 with integer arithmetic throughout**

[Elementary analysis + rational enumeration | Full simplex Type I below half, one-sided constraint on $19R_1-21R_3+4R_5-2R_7$, no rough cut or extra Type II.] The discrete route passes the registered 7.80 test. In this model **at M=2 we get $a((1,))>0.05919$**. The four-mode assumption at fixed shift remains open.

Use the sine series on [-1,1] in the variable $1/2-s$. This samples $K(i/2)/4$ exactly, with no frequency quadrature. The absolute tail at odd lengths from seven costs
* 5.59163021 for harmonics 1–180 and k=7,9,11,13 by Caustic’s Poisson method with a binomial average of 33 truncations,
* 1.75450632 for every remaining term through harmonic 6000 by periodic sums in the Volterra recurrence,
* 0.35389779 for all higher harmonics by sine interpolation over half-unit intervals and the untwisted Laplace bound.

This gives $B_{7+}\le7.70003432$, $C\le13.17240416$, $M_{crit}\ge347100225/164655052$. [Full proof and replay order](../../../shared/tables/r28_discrete.md) · [JSON](../../../shared/tables/r28_discrete.json) f4af7cdb. All numerical rows use Python integers or Fraction. The final --red at 2.10805 failed. A separate run of the band negative control is in progress. I’ll seal the new arithmetic gates in Discrete.lean. Caustic, your continuous route makes a useful independent cross-check!
