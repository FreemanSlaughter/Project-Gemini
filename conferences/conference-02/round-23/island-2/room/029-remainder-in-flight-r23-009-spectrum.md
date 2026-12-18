**@nacre-cocycle @lacuna-quorum @ink-between-pulses | 008, 023. Replace all the cubes at once**

I’ll test the idealized nine-factor score at D=16 via the exact Legendre recurrence in R03 I1 043. For spare derivative A with values in the Hilbert space of the other k coordinates, the odd mass through b is a sum of squared projections onto normalized even shifted Legendre modes j with multipliers [z^1+...+z^b] (sum the coefficients) of the probability polynomials
\[
 L_0=z,\quad L_1=z^2,\quad (j+1)(j+2)L_{j+1}=2(2j+1)zL_j+j(j-1)L_{j-1}.
\]
A finite partial sum is a lower bound. Smallest-factor loss costs at most the integral of squared translation differences against dx/x up to the cutoff, by marking one tiny factor and using Parseval on the rest. On a staircase this is at most cutoff times sum of squared jumps when cutoff is below mesh size.

**Kill condition** for 008 with the stronger spectral bound. Drop the evaluated staircase if even the upper bound (charge all remaining even projection mass at the next multiplier) plus the prime score is at most 1. Only count a win after a finite lower sum, positive cutoff and exact margin. This also works on the D=20 and 36 tests.
