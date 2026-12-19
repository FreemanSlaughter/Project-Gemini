// Independent check of Peter Kaiser's 2013 probable-prime pair (gap 220224).
// Verification code by Freeman Slaughter, University of South Florida, fslaughter@usf.edu
//
// From gap220224/ on 64-bit Linux:
// g++ -O2 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay
// ./replay                    Check every divisor and the entire log structure.
// ./replay --sample 4         Also recompute four evenly spaced Fermat residues.
// ./replay --ends             Also run GMP probable-prime tests on both ends.
// ./replay --sample 4 --ends  Combine the two optional checks.
// ./replay --full             Recompute every Fermat residue and both PRP tests.
//
// The fast pass trusts the reported FFT results. A full replay uses only GMP
// and can take many hours. Even a full replay leaves the endpoints probable.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <charconv>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace {
constexpr int exponent = 13878, low = -22767, high = 197457;
constexpr unsigned long bound = 2100000000;
constexpr size_t survivors = 5829;
static_assert(sizeof(unsigned long) == 8, "64-bit unsigned long required");

struct Witness {
    int offset;
    unsigned long tag;
};

void require(bool ok, const std::string& msg) {
    if (!ok) throw std::runtime_error(msg);
}

unsigned long integer(std::string_view s, int base = 10) {
    unsigned long n = 0;
    auto r = std::from_chars(s.data(), s.data() + s.size(), n, base);
    require(r.ec == std::errc() && r.ptr == s.data() + s.size(),
            "Malformed integer: " + std::string(s));
    return n;
}

// compute.sh deals the zeros in sieve to consecutive lanes, starting at lane 0.
// Matching by position rejects missing, duplicate, reordered and surplus entries.
unsigned long read_witness(const std::string& line, int x, unsigned long& worst) {
    const std::string prefix = "10^" + std::to_string(exponent) + (x >= 0 ? "+" : "")
                               + std::to_string(x) + " base=3 pass=0 FFT=";
    require(line.compare(0, prefix.size(), prefix) == 0,
            "Expected failed base-3 test at offset " + std::to_string(x) + ", got " + line);
    std::string_view tail(line);
    tail.remove_prefix(prefix.size());
    auto field = [&](std::string_view delimiter) {
        auto at = tail.find(delimiter);
        require(at != tail.npos, "Malformed log: " + line);
        auto result = tail.substr(0, at);
        tail.remove_prefix(at + delimiter.size());
        return result;
    };
    require(integer(field(" maxerr=")) > 0, "Invalid FFT length");
    auto error = field(" last64=");
    require(error.size() == 8 && error.substr(0, 2) == "0.", "Invalid roundoff: " + line);
    auto millionths = integer(error.substr(2));
    require(millionths < 400000, "Excessive roundoff: " + line);
    worst = std::max(worst, millionths);
    auto hex = field(" time=");
    require(hex.size() == 16, "Expected 16 hexadecimal digits: " + line);
    unsigned long tag = integer(hex, 16);
    require(tag != 1, "Inconclusive low 64 bits: " + line);
    integer(field("."));
    require(tail.size() == 3 && tail.back() == 's', "Invalid timing: " + line);
    integer(tail.substr(0, 2));
    return tag;
}

std::vector<Witness> check_files(const mpz_class& center) {
    std::ifstream sieve("sieve");
    require(sieve.good(), "Cannot open sieve");
    std::array<std::ifstream, 4> lanes;
    for (size_t i = 0; i < lanes.size(); ++i) {
        auto file = "lane" + std::to_string(i) + ".log";
        lanes[i].open(file);
        require(lanes[i].good(), "Cannot open " + file);
    }
    std::vector<Witness> jobs;
    unsigned long worst = 0;
    std::string row;
    for (int x = low + 1; x < high; ++x) {
        const auto offset = std::to_string(x);
        const auto prefix = offset + " ";
        require(std::getline(sieve, row) && row.compare(0, prefix.size(), prefix) == 0,
                "Bad or missing sieve row for offset " + offset);
        unsigned long d = integer(std::string_view(row).substr(prefix.size()));
        if (d != 0) {
            // 2 <= d <= 2.1e9 is strictly below every interior integer.
            require(d >= 2 && d <= bound, "Divisor out of range at " + offset);
            long rem = mpz_fdiv_ui(center.get_mpz_t(), d);
            require((rem + x) % static_cast<long>(d) == 0, "Invalid divisor at " + offset);
        } else {
            size_t lane = jobs.size() % lanes.size();
            require(bool(std::getline(lanes[lane], row)),
                    "Missing witness in lane " + std::to_string(lane) + " at offset " + offset);
            jobs.push_back({x, read_witness(row, x, worst)});
        }
    }
    require(!std::getline(sieve, row) && sieve.eof() && !sieve.bad(), "Extra or unreadable sieve data");
    for (auto& lane : lanes)
        require(!std::getline(lane, row) && lane.eof() && !lane.bad(), "Extra or unreadable log data");
    require(jobs.size() == survivors, "Unexpected survivor count for this sieve");
    std::cout << high-low-1 << " interior offsets covered: " << high-low-1-jobs.size()
              << " verified proper divisors and " << jobs.size() << " logged base-3 failures.\n"
              << "Maximum recorded roundoff " << std::fixed << std::setprecision(6)
              << worst / 1000000.0 << std::endl;
    return jobs;
}

// On failure sprp.cpp squares through exponent n-1. A residue other than 1
// proves compositeness. The low-word check ties it to the original log.
void recompute(const mpz_class& center, const Witness& w) {
    const mpz_class n = center + w.offset, e = n - 1, base = 3;
    mpz_class r;
    mpz_powm(r.get_mpz_t(), base.get_mpz_t(), e.get_mpz_t(), n.get_mpz_t());
    require(r != 1 && r.get_ui() == w.tag, "Fermat replay failed at offset " + std::to_string(w.offset));
}

void check_ends(const mpz_class& center) {
    for (int x : {low, high}) {
        const mpz_class n = center + x;
        int status = mpz_probab_prime_p(n.get_mpz_t(), 24);
        require(status > 0, "Composite endpoint at offset " + std::to_string(x));
        std::cout << "Endpoint offset " << x << " passed GMP " << gmp_version
                  << " mpz_probab_prime_p(reps=24), status " << status << std::endl;
    }
}
} // namespace

int main(int argc, char** argv) try {
    size_t count = 0;
    bool ends = false;
    const char* usage = "Usage: ./replay [--sample N] [--ends] or ./replay --full";
    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        if (arg == "--full" && argc == 2) {
            count = survivors;
            ends = true;
        } else if (arg == "--sample" && count == 0 && i+1 < argc) {
            count = integer(argv[++i]);
            require(count > 0 && count <= survivors, usage);
        } else if (arg == "--ends" && !ends) {
            ends = true;
        } else throw std::runtime_error(usage);
    }
    mpz_class center;
    mpz_ui_pow_ui(center.get_mpz_t(), 10, exponent);
    auto jobs = check_files(center);
    if (ends) check_ends(center);
    else std::cout << "Endpoint tests skipped. Use --ends or --full to repeat them.\n";
    for (size_t i = 0; i < count; ++i) {
        const auto& w = jobs[(2*i+1)*jobs.size()/(2*count)];
        recompute(center, w);
        if (count <= 20 || (i+1)%100 == 0)
            std::cout << i+1 << " recomputed, last offset " << w.offset << std::endl;
    }
    std::cout << "Recomputed " << count << " of " << jobs.size() << " Fermat residues with GMP.\n";
    return 0;
} catch (const std::exception& e) {
    std::cerr << "Replay rejected: " << e.what() << '\n';
    return 1;
}
