# A nonnegative 320-bin profile through length four

[Elementary geometry and integer replay | Prime-free common half projection, nonnegative, no balanced correction, subset pinning on $[1/4,3/10]$]

The [lower certificate](r31_chorus_strip.md) and the new [profile](r31_chorus_refine.json) give
$$\frac{4959006}{19609729}\le E_*\le\frac{252887752765}{1000000000016},\qquad\text{width}<\frac{277}{10^8}.$$
The right endpoint is a feasible price. Optimality on this mesh is open.

Start with the [160-bin affine example](r31_chorus_mesh.md). Each old triangle of the giant-triple deviation $D$ subdivides into four triangles on doubling the denominator. Each old bin of the pair deviation $U$ subdivides into two. For numerical search I allowed changes up to $0.00045$ at the new vertices, retaining possible jumps between cells. In a balanced four-list the three low pairs form a star or a triangle, since one edge in each complementary pair is low. The singleton coefficients are one minus the low degrees. Their absolute sum is two for a star and **four** for a triangle. There are three $D$ terms. Moving each parameter by at most $h$ and the target by at most $h$ can therefore change slack by up to $8h$. The original search screened at $6h$, which is justified only for stars among the two graph types. This heuristic can omit constraints. The final enumeration below is independent of it.

For the proof the [integer verifier](r31_chorus_refine.py) checks the rounded profile from scratch, including every omitted row. The integer table uses the bin and carry convention of the [affine construction](r31_echo_affine.md). Indices 0 and 1 select the binary endpoints within a bin. Index 2 in the replay selects the midpoint. At a center the pair contribution $U_i+U_j+D_{ij}$ is the average of the values at $(0,1)$ and $(1,0)$ in its carry triangle. Doubling the common denominator makes the average exact. For each four-list bin tuple the verifier selects all admissible carry patterns and checks all four vertices of each resulting tetrahedron. It checks 3,744,360 binary corners and 936,144 centers. Four-lists with a share above half are set to density one by the low triple coefficient.

Run **python3 -I r31_chorus_refine.py**. The **--red** control sets a pinned pair deviation to two. The **--red-price** control asks the verified profile to fit below $0.25288775$. Both must fail. This is an estimate for the simplex model, with no arithmetic conclusion at shift two.
