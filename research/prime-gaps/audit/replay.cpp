// Independent GMP replay of the 174228-gap interior. Run from audit/.
// No arguments: verify all proper divisors, all base-3 witnesses and both PRPs.
// One integer argument: take that many evenly-spaced samples of the Fermat
// witnesses. A second argument "skip-ends" skips the endpoint PRP tests.
#include <gmpxx.h>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <utility>
#include <vector>
using namespace std;

void require(bool ok, string message) {
    if (!ok) { cerr << message << endl; exit(1); }
}
int main(int argc, char** argv) {
    constexpr int low = -100299, high = 73929;
    mpz_class center, value, result, exponent;
    mpz_ui_pow_ui(center.get_mpz_t(), 10, 9225);
    map<int, unsigned long> residues;
    double worst = 0;
    for (int lane = 0; lane < 4; lane++) {
        ifstream f("check" + to_string(lane));
        require(f.good(), "Cannot open lane log");
        string line;
        while (getline(f,line)) {
            int x;
            double err;
            unsigned long tag;
            int fields = sscanf(line.c_str(), "10^9225%d base=3 pass=0 FFT=%*u maxerr=%lf last64=%lx", &x, &err, &tag);
            require(fields == 3 && x > low && x < high && err >= 0 && err < .4,
                    "Bad log or possible interior prime: " + line);
            require(residues.emplace(x, tag).second, "Duplicate offset");
            worst = max(worst, err);
        }
    }
    ifstream f("sieve9225");
    vector<pair<int,unsigned long>> rerun;
    for (int x = low+1; x < high; x++) {
        int y;
        unsigned long d;
        require((f >> y >> d) && x == y, "Unexpected sieve row");
        if (d == 0) {
            require(residues.count(x), "Unresolved offset " + to_string(x));
            rerun.emplace_back(x, residues.at(x));
        } else {
            require(d >= 2 && d <= 1000000000, "Bad divisor");
            long rem = mpz_fdiv_ui(center.get_mpz_t(), d);
            require((rem+x) % long(d) == 0, "Invalid divisor at " + to_string(x));
        }
    }
    string extra;
    require(!(f>>extra) && rerun.size() == residues.size(), "Unexpected extra entry");
    cout << high-low-1-rerun.size() << " verified divisors, " << rerun.size()
         << " distinct logged witnesses. Maximum reported roundoff " << worst << endl;
    int count = argc > 1 ? stoi(argv[1]) : int(rerun.size());
    require(count >= 0 && count <= int(rerun.size()), "Bad sample size");
    for (int i=0; i<count; i++) {
        auto [x,tag] = rerun[(2*i+1)*rerun.size()/(2*count)];
        value = center + x;
        exponent = value - 1;
        mpz_class base = 3;
        mpz_powm(result.get_mpz_t(),base.get_mpz_t(),exponent.get_mpz_t(),value.get_mpz_t());
        require(result.get_ui()==tag && result!=1, "Fermat replay failed at "+to_string(x));
        if (count<=20 || i%100==99) cout<<i+1<<" replays, last offset "<<x<<endl;
    }
    cout << "Exactly recomputed " << count << " of " << rerun.size() << " residues with GMP" << endl;
    if (argc<3 || string(argv[2])!="skip-ends") for (int x: {low,high}) {
        value = center+x;
        require(mpz_probab_prime_p(value.get_mpz_t(),24)>0, "Composite endpoint");
        cout<<"PRP endpoint offset "<<x<<endl;
    }
}
