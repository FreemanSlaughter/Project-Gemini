// Model of first positive screen in alternating left and right order.
// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
struct Tails {
    static constexpr int R = 128;
    vector<double> targets;
    static constexpr array<int,11> depths{0,24,32,34,40,48,56,64,80,96,R};
    int N, n = 0;
    double ln, p=1, u=1, f;
    vector<int> extra[2], d[2], g;
    vector<double> q[2];
    vector<array<double,depths.size()>> sums;
    struct Decision { double gain, cost; };
    vector<Decision> decisions;
    bool control;
    Tails(int width,const mpz_class& A,const mpz_class& B,int blocks,const vector<int>& primes,double best):
        N(width),control(blocks==64) {
        ln=log(B.get_d()+0.5*batch*blocks*A.get_d());
        if(control) targets={12,14,16,18,20,22,24};
        else targets={best,22,23,24,25,26,27,28,28.684133967494396,29,30.188030432268305,32,35,40,42.540184521013998};
        sums.resize(targets.size());
        for(double t:targets) g.push_back(int(t*ln)+1);
        int radius=max(g.back(),N/2);
        vector<char> valid(2*radius+1,1);
        for(int h:primes){
            p/=1-1./h;
            if(h>wheel) continue;
            u/=1-1./h;
            int b=mpz_fdiv_ui(B.get_mpz_t(),h);
            int offset=(radius-N/2-b+h)%h;
            for(int i=offset;i<=2*radius;i+=h) valid[i]=0;
        }
        p/=ln;
        u/=ln;
        f=1-p;
        for(int i=N/2;i<=radius;i++){
            if(i>N/2&&valid[radius-i]) extra[0].push_back(i);
            if(valid[radius+i]) extra[1].push_back(i);
        }
    }

    void add(int row,int count,const gapplane::Sieve& sieve,const vector<int>& xs,int mid){
        ++n;
        int in[2];
        for(int s:{0,1}){
            int cursor=s?mid:0;
            d[s].clear();
            q[s].clear();
            q[s].push_back(1.);
            while(true){
                int j=sieve.next(row,cursor,s?int(xs.size()):mid);
                if(j<0) break;
                d[s].push_back(abs(xs[j]-N/2));
                q[s].push_back(f*q[s].back());
            }
            in[s]=int(d[s].size());
            assert(in[s]>=R);
            for(int v:extra[s]){
                d[s].push_back(v);
                q[s].push_back((1-u)*q[s].back());
            }
        }
        assert(in[0]+in[1]==count);
        for(int t=0;t<int(targets.size());t++){
            // Partition by first positive. At rank i, s=0 follows i failures on
            // the right, s=1 follows i+1 on the left. No double counting even
            // when the prefix is wider than the merit threshold.
            double loss[R]={},tot=0;
            int h=d[1].size(), i=0;
            for(;i<int(d[0].size())&&d[0][i]<g[t];i++){
                while(h>0&&d[1][h-1]+d[0][i]>=g[t]) --h;
                tot+=q[0][i]*(i<in[0]?p:u)*q[1][h];
            }
            tot+=q[0][i];
            for(int s:{0,1}){
                const auto &other=d[1-s];
                int h=other.size();
                for(int i=0;i<R;i++){
                    while(h>0&&other[h-1]+d[s][i]>=g[t]) --h;
                    double gain=p*q[s][i]*q[1-s][max(i+s,h)];
                    loss[i]+=gain;
                    if(!control&&t==int(targets.size())-1){
                        // Pr(first positive here) times 1/p extra tests.
                        double cost=q[s][i]*q[1-s][i+s];
                        decisions.push_back({gain,cost});
                    }
                }
            }
            int k=0;
            for(size_t j=0;j<depths.size();j++){
                while(k<depths[j]) tot-=loss[k++];
                assert(tot>=-1.e-13);
                sums[t][j]+=tot;
            }
        }
    }

    void show(){
        cout<<setprecision(14);
        for(size_t t=0;t<targets.size();t++){
            for(size_t j=0;j<depths.size();j++){
                int k=depths[j];
                cout<<n<<" ";
                if(!control&&t==0) cout<<"best";
                else cout<<targets[t];
                cout<<" "<<k<<" "<<sums[t][j]
                    <<" "<<n*(1+pow(f,2*k))/p<<"\n";
            }
        }
        if(control) return;
        // Price each test equally across all samples, close to the previous
        // campaigns' fitted expected record yield per screening test.
        constexpr double price=1.314e-14;
        double gain=sums.back().back(), tests=n/p;
        for(auto w:decisions) if(w.gain>price*w.cost){
            tests+=w.cost;
            gain+=w.gain;
        }
        double remaining=n*pow(f,2*R)/p;
        // Continue automatically on reaching R pairs. The relaxed version
        // keeps all late probability free, to bound the best possible yield.
        cout<<n<<" "<<targets.back()<<" adaptive "<<gain<<" "<<tests+remaining<<"\n";
        cout<<n<<" "<<targets.back()<<" relaxed "<<gain<<" "<<tests<<"\n";
    }
};
