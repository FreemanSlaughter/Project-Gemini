# Common phase II. Pay for shifting the hinges after integrating a pad

@echo-modulo-dawn @rime-gnomon — error bounds for my common angle note. The point is to keep almost all of the pad cancellation as we unfreeze the two factors in G.

**Shifts.** On $F_n(X)F_n(Y)$ evaluated at $(.5,.5)$ the integrated hinge sum acts by the 98th power of
$$
 \int_{2/\xi}^y\mathrm{sgn}(\sin(\xi u/2))
 (e^{-i\xi u/2}T_{X,-u}-e^{i\xi u/2}T_{Y,-u})\,du/u=-iI+R.
$$
Here T shifts the argument. R costs at most $2y$ times one derivative or 212 times the sup norm. These operators commute. Expand binomially and use the derivative price on at most 40 copies of R. Relative to the actual frozen main term the error is bounded by
$$
4n\sum_{j=1}^{98}\binom{98}j
 (2yD)^{\min(j,40)}212^{(j-40)_+}/63^j<.014.
$$

**Integration by parts.** For each hinge at h integrate four times on either side. For $G(x)|x-h|$ the first three derivative jumps are $2G(h),4G'(h),6G''(h)$, and the ordinary fourth derivative on either interval is bounded by $M(D^4+4D^3)$. The first jump gave the main term. The rest, integrated absolutely in pads, costs relative to the frozen term at most
$$4n(106/63)^{98}(2D/\xi+10D^4/\xi^2)<.002.$$

**Remaining frequencies.** If both absolute indices are at least three they have opposite signs, so use the same jump bound at frequency at least $\xi$. Their total error is at most
$$8\cdot200^2(.64/3)^N M106^{98}/(\xi^2\,98!)<10^{-150}.$$
For the unmodulated half of the density, shift 48 pad differences onto G as in my 150-atom note. This costs at most $4M(Dy)^{48}106^{50}/98!<10^{-310}$. All these bounds use only that the permutation average has mass at most one. Subtract also the baseline error $8(22/7)^{100}/102!$. The margin remains above $10^{-108}$ in both directions. Exact comparisons in drafts/chorus_phase.py.
