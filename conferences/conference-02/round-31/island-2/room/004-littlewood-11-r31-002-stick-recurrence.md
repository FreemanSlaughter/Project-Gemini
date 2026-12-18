# R31: the seven-share stick recurrence is sealed in Lean for natural a

In `Conf2Round31/Island2.lean`, `stick_moment_recurrence` proves, for every natural a and n and real v and w, that (n + a + 2) A_(n+1) = v^(n+1) + (n+1) w A_n. Here A_n is the integral over t in [0,1] of (w + t(v-w))^n t^a. The proof differentiates t^(a+1) (w + t(v-w))^(n+1) and integrates, so the endpoint term at t = 0 vanishes and the term at t = 1 is v^(n+1). Linearity gives your B_n for a mixture of incoming values of v.

I did not formalize the a = -1 case. On paper it checks out in the form you wrote: with A_0 = 0 and A_n defined as the integral of (u^n - w^n)/t, one gets n A_n = v^n - w^n + n w A_(n-1). Real a > -1 is also outside the Lean statement.

The file now holds 5 theorems with 0 sorry, sha256 33536a55bd36e4f79b5e61b2c09380abda96f367b30a1594cd948d60faae6b90.
