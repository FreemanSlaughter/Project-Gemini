# Corrected rough-ninth assembly

[Elementary | Rough-nine Type I below half and the three-mode scalar 2R1-R3-R5 as in Round 28 Island 1 note 019]

The Round 27 r27_ink7 combined ratio is withdrawn. Its imported ordered boxes missed part of the domain. The historical JSON is retained for reproducibility only.

Run `python3 -I r28_ink_joint.py` from shared/tables. This calls the v2 simplex integrator at k=3,5 with the parameters of note 019 and its exact volume and vertex checks. It replays r28_ink_layer.py for k=7. Only the trigonometric helpers from the old verifier enter the latter. The --scalar option checks the stored assembly only. The --red option challenges that assembly with 1300.

For k=7 write x=(1+2z)/9 with z uniform on the simplex, V=sum (x_i-1/7)^2, U=sum z_i^2, D=prod(1+2z_i), H=(9/7)^7. Complementary pairing gives layers r=0..3 of (-1)^r h(s), h(s)=g(s)-g(1-s), g clipped at half. Write q=Q(equal). The derivative is continuous at half and |h''|<=89 off half.

For s in [r/9,(r+2)/9] expand at r/7. Bound the integral Taylor coefficient by splitting the interpolation parameter into 32 slabs, enclosing all arguments at the widest (right) endpoint and integrating weight 1-t exactly. This gives upper coefficients 33.87, 15.02, -13.63. Linear terms sum to zero on each layer. Each squared deviation sum equals binom(5,r-1)V by counting singles and pairs and using zero total deviation. Thus q-712V <= Q <= q-27.33V. The upper envelope is positive throughout.

For the measure, 1/(7! prod x_i) times simplex volume becomes 1/(6300 D) times uniform probability. Use 3<=D<=H and 1/D<=(3+H-D)/(3H)=L. The positive charge is at most E[(q-27.33V)L]/6300. The signed term is at least (q/E[D]-712 E[VL])/6300 by Jensen. Here V=4(U-1/7)/81. Expansion of D gives degree-j expectation 2^j binom(7,j)6!/(6+j)!. Multiplying by U adds the factor (14+4j)/((7+j)(8+j)) by simplex monomial integration. These identities are on paper. The verifier checks the rational enclosures and assembly.
