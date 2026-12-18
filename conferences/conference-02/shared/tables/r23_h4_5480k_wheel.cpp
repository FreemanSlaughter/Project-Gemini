#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

static void check(bool b, const char* msg) {
    if (!b) throw runtime_error(msg);
}

int main() {
    constexpr int k = 5480000;
    constexpr int u = 23100000;
    constexpr int a = 230000;
    constexpr int n = 2 * u + 1;
    // Entry j represents even integer 2*(j - u) in [-2u, 2u], automatically missing 1 mod 2.
    vector<char> alive(n, 1);
    vector<bool> prime(k + 1, true);
    prime[0] = prime[1] = false;
    for (int i = 2; i <= k / i; ++i)
        if (prime[i])
            for (int j = i * i; j <= k; j += i) prime[j] = false;
    // Omit 0 mod p for all odd primes 3 <= p <= a
    for (int p = 3; p <= a; p += 2)
        if (prime[p])
            for (int j = u % p; j < n; j += p) alive[j] = 0;
    int init_cnt = 0;
    for (char c : alive) init_cnt += c;
    check(init_cnt == 5756734, "init count mismatch");
    int used = 0;
    for (int p = a + 1; p <= k; ++p) {
        if (!prime[p]) continue;
        int best = n, r = -1;
        for (int i = 0; i < 8192 && best; ++i) {
            int cost = 0;
            for (int j = i; j < n && cost < best; j += p) cost += alive[j];
            if (cost < best) { best = cost; r = i; }
        }
        check(r >= 0, "residue search failed");
        if (best > 0) ++used;
        for (int j = r; j < n; j += p) alive[j] = 0;
    }
    check(used == 40436, "used prime count mismatch");
    int total_surv = 0;
    for (char c : alive) total_surv += c;
    check(total_surv == 5607828, "total survivor count mismatch");

    constexpr int left = -46180124;
    constexpr int right = 44066432;
    check(right - left == 90246556, "diameter mismatch");
    int jL = u + left / 2;
    int jR = u + right / 2;
    check(alive[jL] == 1 && alive[jR] == 1, "endpoints not both surviving");
    int hits = 0;
    for (int j = jL; j <= jR; ++j) hits += alive[j];
    check(hits == k, "window count != k");
    // Red endpoint control: trimming rightmost point drops count strictly below k
    check(hits - alive[jR] == k - 1 && hits - alive[jR] < k, "red endpoint control failed");
    cout << "PASS H4 WHEEL: k=" << hits << " interval=[" << left << "," << right
         << "] diam=" << (right - left) << " (endpoint-tight, red=" << (hits - 1) << ")" << endl;
    return 0;
}
