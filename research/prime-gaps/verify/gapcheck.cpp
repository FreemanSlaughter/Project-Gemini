// Standalone verifier for a single gap. Does not use a search sieve or its logs.
#include <gmpxx.h>

#include <charconv>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <string_view>
#include <vector>

using std::cerr;
using std::cout;
constexpr unsigned bases[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53};
constexpr unsigned limit = 1000000;

// A failing strong test proves compositeness. Skip bases outside [2,n-2].
unsigned witness(const mpz_class& n) {
    if (n < 5) return 0; // Called only for odd n >= 3.
    mpz_class d = n - 1, minus_one = d, x;
    const auto s = mpz_scan1(d.get_mpz_t(), 0);
    d >>= s;
    for (unsigned a : bases) {
        if (a >= minus_one) break;
        x = a;
        mpz_powm(x.get_mpz_t(), x.get_mpz_t(), d.get_mpz_t(), n.get_mpz_t());
        if (x == 1 || x == minus_one) continue;
        for (mp_bitcnt_t j = 1; j < s; ++j) {
            x = (x * x) % n;
            if (x == minus_one || x == 1) break;
        }
        if (x != minus_one) return a;
    }
    return 0;
}

bool endpoint(const mpz_class& n, const char* side) {
    if (mpz_probab_prime_p(n.get_mpz_t(), 25) == 0 || witness(n)) {
        cerr << "Rejected composite " << side << " endpoint " << n << '\n';
        return false;
    }
    // The first 12 prime bases suffice below 2^64 (Sorenson & Webster).
    cout << side << '=' << n << ' '
         << (mpz_sizeinbase(n.get_mpz_t(), 2) <= 64 ? "prime" : "probable_prime") << '\n';
    return true;
}

// Sieve offsets i = 1..g-1 with a proper divisor of p+i. Start at r^2 or later.
std::vector<int> divisors(const mpz_class& p, unsigned g) {
    std::vector<int> result(g);
    std::vector<bool> composite(limit + 1);
    for (unsigned long r = 2; r <= limit; ++r) {
        if (composite[r]) continue;
        if (r <= limit / r)
            for (unsigned j = r*r; j <= limit; j += r) composite[j] = true;
        const unsigned long square = r*r;
        unsigned long i = r - mpz_fdiv_ui(p.get_mpz_t(), r);
        if (p < square) {
            if (square - p.get_ui() >= g) break;
            i = square - p.get_ui();
        }
        for (; i < g; i += r)
            if (!result[i]) result[i] = static_cast<int>(r);
    }
    return result;
}

int main(int argc, char** argv) {
    static_assert(sizeof(unsigned long) >= 8, "64-bit unsigned long required");
    if (argc != 3 && argc != 4) {
        cerr << "Usage: gapcheck P G [CERT.tsv]\n";
        return 2;
    }
    std::string_view ps(argv[1]), gs(argv[2]);
    unsigned g = 0;
    auto parsed = std::from_chars(gs.begin(), gs.end(), g);
    if (ps.empty() || ps.find_first_not_of("0123456789") != ps.npos ||
        parsed.ec != std::errc() || parsed.ptr != gs.end() || !g || g > 100000000) {
        cerr << "Expected decimal P >= 2 and 1 <= G <= 100000000.\n";
        return 2;
    }
    const mpz_class p(argv[1], 10);
    if (p < 2) return 2;
    cout << "GMP=" << gmp_version << " reps=25 additional_strong_bases=";
    for (unsigned a : bases) cout << ' ' << a;
    cout << '\n';
    if (!endpoint(p, "left") || !endpoint(p + g, "right")) return 1;
    std::vector<int> cert = divisors(p, g);
    unsigned mr = 0;
    for (unsigned i = 1; i < g; ++i) {
        if (cert[i]) continue;
        unsigned a = witness(p + i);
        if (!a) {
            cerr << "Rejected gap. No compositeness witness at offset " << i
                 << ", n=" << p + i << '\n';
            return 1;
        }
        cert[i] = -static_cast<int>(a);
        ++mr;
    }
    if (argc == 4) {
        std::ofstream out(argv[3]);
        out << "gap-v1\t" << p << '\t' << g << '\n';
        for (unsigned i = 1; i < g; ++i)
            out << i << (cert[i] > 0 ? "\tD\t" : "\tM\t") << std::abs(cert[i]) << '\n';
        out.close();
        if (!out) { cerr << "Failed to write certificate.\n"; return 2; }
    }
    long exp = 0;
    const double mantissa = mpz_get_d_2exp(&exp, p.get_mpz_t());
    const long double logp = std::log((long double)mantissa) + exp * std::log(2.L);
    cout << "gap=" << g << " interior_composites=" << g-1
         << " proper_divisors=" << g-1-mr << " strong_witnesses=" << mr
         << " merit=" << std::fixed << std::setprecision(12) << g / logp << '\n';
}
