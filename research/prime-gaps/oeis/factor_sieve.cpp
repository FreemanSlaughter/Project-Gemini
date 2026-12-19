// Independent partial compositeness check for a gap across 2^(2^n).
// Build with c++ -O3 -std=c++17 factor_sieve.cpp -o factor_sieve
// Usage ./factor_sieve n lower_distance upper_distance bound
// The CSV contains a row for every offset, including both endpoints.
// A zero indicates only that the sieve found no prime divisor <= bound.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

int main(int argc, char **argv) {
    if (argc != 5) {
        std::cerr << "usage: factor_sieve n lower_distance upper_distance bound\n";
        return 2;
    }
    const int n = std::stoi(argv[1]);
    const int left = std::stoi(argv[2]), right = std::stoi(argv[3]);
    const int limit = std::stoi(argv[4]);
    if (n < 6 || n > 30 || limit < 2 || left < 1 || right < 1 ||
        int64_t(left) + right > 100000000) return 2;
    std::ios::sync_with_stdio(false);
    std::vector<uint32_t> factors(left + right + 1, 0);
    std::vector<bool> composite(limit / 2 + 1, false);
    for (int p = 3; int64_t(p)*p <= limit; p += 2) {
        if (composite[p/2]) continue;
        for (int64_t m = int64_t(p)*p; m <= limit; m += 2*p)
            composite[m/2] = true;
    }
    for (size_t i = left & 1; i < factors.size(); i += 2)
        factors[i] = 2;
    uint32_t prime_count = 1;
    for (uint32_t p = 3; p <= uint32_t(limit); p += 2) {
        if (composite[p/2]) continue;
        ++prime_count;
        uint64_t r = 2;
        for (int j = 0; j < n; ++j) r = (r * r) % p;
        // Index i is the offset i - left. Strike i == left - r (mod p).
        uint64_t start = (left + p - r) % p;
        for (uint64_t i = start; i < factors.size(); i += p)
            if (!factors[i]) factors[i] = p;
    }
    std::cout << "offset,smallest_factor\n";
    for (size_t i = 0; i < factors.size(); ++i)
        std::cout << int(i) - left << ',' << factors[i] << '\n';
    const int interior = left + right - 1;
    const int unknown = std::count(factors.begin()+1, factors.end()-1, 0U);
    std::cerr << "n=" << n << " bound=" << limit << " primes=" << prime_count
              << " lower_factor=" << factors.front() << " upper_factor=" << factors.back()
              << " interior=" << interior << " composites=" << interior - unknown
              << " survivors=" << unknown << '\n';
    return factors.front() || factors.back() ? 1 : 0;
}
