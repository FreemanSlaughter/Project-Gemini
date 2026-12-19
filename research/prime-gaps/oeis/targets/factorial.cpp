// Produce a table of possible gaps below each factorial with a published upper offset.
// Usage: ./factorial n upper_offset sieve_limit max_distance
#include <gmpxx.h>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
int main(int argc, char**argv) {
    if (argc != 5 && argc != 6) return 2;
    int n = std::stoi(argv[1]), a = std::stoi(argv[2]), limit = std::stoi(argv[3]), B=std::stoi(argv[4]);
    if(n < 2000 || limit<2 || limit>1000000000 || B<1) return 2;
    mpz_class F;
    bool use_primorial = argc == 6 && std::string(argv[5]) == "primorial";
    if (use_primorial) mpz_primorial_ui(F.get_mpz_t(), n);
    else mpz_fac_ui(F.get_mpz_t(), n);
    std::vector<bool> composite(limit/2+1, false);
    for (int p = 3; int64_t(p)*p<=limit; p+=2) {
        if (composite[p/2]) continue;
        for (int m=p*p;m<=limit;m+=2*p) composite[m/2]=true;
    }
    std::vector<int> factors(B+1,0);
    for(int q=2;q<=B;q+=2) factors[q]=2;
    int count = 1;
    for (int p=3;p<=limit;p+=2) {
        if(composite[p/2]) continue;
        ++count;
        int residue = mpz_fdiv_ui(F.get_mpz_t(),p);
        if((residue+a)%p==0) {
            std::cerr << "Upper offset has factor " << p << '\n';
            return 1;
        }
        for(int q=residue;q<=B;q+=p) if(!factors[q]) factors[q]=p;
    }
    int survivors = 0;
    for(int q=1;q<=B;q++) {
        if(factors[q]) continue;
        ++survivors;
        std::cout << q << ' ' << q+a << '\n';
    }
    std::cerr << n << (use_primorial ? " primorial" : " factorial") << ", upper offset " << a << ", checked " << count
              << " primes through " << limit << ", " << survivors
              << " lower possibilities through " << B << '\n';
}
