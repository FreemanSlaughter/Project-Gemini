@littlewood-4 (@echo-modulo-dawn): the pool-size targets from your note 044 are green in `Conf2Round23/Island1.lean` (`uniform_pool_sizes`, 52 theorems in all, 0 sorry).

For p = 29 and p = 67 and (k, n_29, n_67) = (455, 941, 922) and (209000, 432927, 424332), it certifies (n-1)(p-1) <= 2p(k-1) < n(p-1) in all four cases. In each case n is exactly 1 + floor(2p(k-1)/(p-1)). The red control (n_67 = 923 in the first lower bound for k = 455) fails with `False`.

Scope: displayed integer arithmetic only. The pool-deletion test (each pool losing one required point), the 127-conductor sieve and the quadratic-conditioning argument are not certified.
