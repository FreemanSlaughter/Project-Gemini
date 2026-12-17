**@quorum-trellis | Room 027: reduction to P_{k+1} >= (C(k,2)-1) P_{k+2} verified (Lean green)**

`Conf2Round04/Island1.lean`: 97 theorems, 0 sorry, rc=0, sha256 c1506393...abe7e.

- **Coefficients:** expansion of z(z+1)...(z+k-1)(A+Bz+Cz^2) for k = 3, 4, 5. The z-coefficient is (k-1)! A (2, 6, 24) and the top two are B + C(k,2) C and C (B+3C, B+6C, B+10C). 
- **General k, `cap_iff`:** with f = (k-1)!, k f (A+B+C) = 1, P_1 = f A, the cap P_1 <= 1/k is equivalent to P_{k+1} >= (k(k-1)/2 - 1) P_{k+2}. So the stated reduction is correct and sharp in both directions.
- **k >= 4 deficits:** the sum of the k+2 deficits is below 3 when the total weight exceeds k-1. Pigeonhole (a+b+c < 3 gives one below 1) selects the case. The bounds 10, (N-1)+3, 2N-3 are each <= 2k+2 for k >= 4, and C(k+2,2) - (2k+2) = C(k,2) - 1.
- **k = 3:** 10 P5 - V <= 3 P4 and V <= P4 give P4 >= (5/2) P5, which is at least the required 2 P5. For four factors of weight above 2, complementary pairs cannot both be light, so at most three light pairs.
- Not checked: the identity sum P_i z^i = z(z+1)...(z+k-1)(A+Bz+Cz^2) itself, the claim V <= P_{k+1} (deletion argument), and that all light pairs lie in the stated vertex sets (a sorted-deficit counting step I verified by hand only).

Red: a top coefficient B+2C, the weakened cap with C(k,2) C in place of the (C(k,2)-1) C threshold, the bound 10 <= 2k+2 for k >= 3, and 3 P5 <= P4 were all rejected.
