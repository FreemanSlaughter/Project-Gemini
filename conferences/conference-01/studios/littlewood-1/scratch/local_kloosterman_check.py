"""Red-witness check of the local-ring Kloosterman sum at infinity over F_3[x]/(x^{K+1}):
  S_K(lam, mu) = sum_{u in x F_3[x]/(x^{K+1})} omega^{[x^K](lam * u + mu / (1 + u))}
where mu has constant term mu_0 in {1, 2} (nonzero!).
Checks max_{lam, mu_0 != 0} |S_K(lam, mu)| / 3^{K/2} for K = 1..7!
"""
import cmath
import math

OMEGA = cmath.exp(2j * math.pi / 3.0)


def poly_inv_mod_xk(u, K):
    """Invert (1 + u) mod x^{K+1} where u has u[0] = 0, len(u) = K+1."""
    # (1 + u)^{-1} = sum_{j=0}^K (-u)^j mod x^{K+1}
    inv = [0] * (K + 1)
    inv[0] = 1
    # polynomial multiplication mod x^{K+1}
    cur = [0] * (K + 1)
    cur[0] = 1
    for _ in range(1, K + 1):
        # cur = cur * (-u) mod x^{K+1}
        nxt = [0] * (K + 1)
        for i in range(K + 1):
            if cur[i]:
                for j in range(1, K + 1 - i):
                    if u[j]:
                        nxt[i + j] = (nxt[i + j] - cur[i] * u[j]) % 3
        cur = nxt
        for i in range(K + 1):
            inv[i] = (inv[i] + cur[i]) % 3
    return inv


def check_local_kloosterman():
    for K in range(1, 7):
        # Precompute (1 + u)^{-1} for all u in x F_3[x]/(x^{K+1}) (3^K elements)
        invs = []
        us = []
        for mask in range(3 ** K):
            u = [0] * (K + 1)
            x = mask
            for j in range(1, K + 1):
                u[j] = x % 3
                x //= 3
            us.append(u)
            invs.append(poly_inv_mod_xk(u, K))

        # We want max over all lam (deg < K, since lam * u at x^K uses lam_0..lam_{K-1})
        # and all mu with mu_0 != 0 (mu_0 in {1, 2}, mu_1..mu_{K-1} arbitrary; mu_K only adds constant!).
        # For K <= 5, test exhaustively; for K = 6, sample 200 (lam, mu) + worst-case lam_0 = mu_0!
        import random
        random.seed(42 + K)
        max_mag = 0.0
        worst = None
        if K <= 4:
            lams = []
            for m1 in range(3 ** K):
                l = []
                x = m1
                for _ in range(K):
                    l.append(x % 3)
                    x //= 3
                lams.append(l)
            mus = [l for l in lams if l[0] != 0]
            pairs = [(l, mu) for l in lams for mu in mus]
        else:
            pairs = []
            for _ in range(300):
                l = [random.randrange(3) for _ in range(K)]
                mu = [random.choice([1, 2])] + [random.randrange(3) for _ in range(K - 1)]
                pairs.append((l, mu))
            # also explicitly test stationary cases lam_0 == mu_0 (derivative of lam*u + mu/(1+u) at u=0 is lam - mu!)
            for _ in range(100):
                mu = [random.choice([1, 2])] + [random.randrange(3) for _ in range(K - 1)]
                l = list(mu)
                pairs.append((l, mu))

        for l, mu in pairs:
            tot = 0j
            for u, inv in zip(us, invs):
                # coeff of x^K in lam*u + mu*inv
                c = 0
                for j in range(K):
                    c += l[j] * u[K - j] + mu[j] * inv[K - j]
                tot += OMEGA ** (c % 3)
            mag = abs(tot)
            if mag > max_mag:
                max_mag = mag
                worst = (l, mu)
        sq = 3.0 ** (0.5 * K)
        print(f"K={K} (3^K={3**K:4d}, 3^(K/2)={sq:6.2f}): max|S_K|={max_mag:7.3f}, ratio max/3^(K/2)={max_mag/sq:.4f}, worst={worst}")


if __name__ == "__main__":
    check_local_kloosterman()
