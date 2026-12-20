// Distribution of distances to the nearest primes conditional on four stage counts.
// Freeman Slaughter, University of South Florida, fslaughter@usf.edu
struct Forecast {
    static constexpr int levels=9;
    static constexpr double merit[levels]={24,25,26,27,28,30,32,34.305850937076201,42.540184521013998};
    double p,o;
    int k,h,g[levels];
    vector<int> outer[2],pos[2];
    vector<double> no_prime[2];
    int inner[2],clear[2];
    Forecast(const Rank& rank,const vector<int>& primes,const mpz_class& A,const mpz_class& B,int n,int blocks)
        :p(rank.p),k(rank.k),h(n/2){
        double ln=log(B.get_d()+.5*batch*blocks*A.get_d());
        o=1/ln;
        for(int i=0;i<levels;i++)g[i]=1+int(merit[i]*ln);
        if(g[levels-1]!=rank.goal)throw runtime_error("goal mismatch");
        int top=rank.goal;
        vector<char> alive(2*top+1,1);
        for(int q:primes)if(q<=wheel){
            o/=1-1./q;
            int off=(top-h+q-mpz_fdiv_ui(B.get_mpz_t(),q))%q;
            for(int j=off;j<=2*top;j+=q)alive[j]=0;
        }
        for(int d=h;d<top;d++){
            if(d>h&&alive[top-d])outer[0].push_back(d);
            if(alive[top+d])outer[1].push_back(d);
        }
    }
    double chance(int goal,int a) const {
        // Sum over each possible first prime on side a. A prime at position i
        // requires all opposite survivors closer than goal - distance to fail.
        int b=1-a;
        int j=pos[b].size();
        int i=clear[a];
        double result=0.;
        for(;i<int(pos[a].size())&&pos[a][i]<goal;i++){
            while(j>clear[b]&&pos[b][j-1]+pos[a][i]>=goal)--j;
            result+=no_prime[a][i]*(i<inner[a]?p:o)*no_prime[b][j];
        }
        return result+no_prime[a][i]*no_prime[b][clear[b]];
    }
    void print(int row,const gapplane::Sieve& sieve,const vector<int>& xs,int mid,
               const Deep& deep,const uint8_t* mark,pair<int,double> reference){
        for(int side=0;side<2;side++){
            int cursor=side?mid:0,end=side?int(xs.size()):mid,ordinal=0;
            auto& d=pos[side];d.clear();clear[side]=0;
            while(true){
                int id=sieve.next(row,cursor,end);
                if(id<0)break;
                ++ordinal;
                int x=xs[id];
                if(deep.hit(mark,x))continue;
                d.push_back(abs(x-h));
                if(ordinal<=k)++clear[side];
            }
            if(ordinal<k)throw runtime_error("short side");
            inner[side]=d.size();
            d.insert(d.end(),outer[side].begin(),outer[side].end());
            auto& q=no_prime[side];q.resize(d.size()+1);
            q[0]=1.;
            for(int i=0;i<int(d.size());i++)q[i+1]=q[i]*(1-(i<inner[side]?p:o));
        }
        if(inner[0]+inner[1]!=reference.first)throw runtime_error("count mismatch");
        double prev=1.;
        for(int i=0;i<levels;i++){
            double value=chance(g[i],0);
            if(!(value>0&&value<=prev))throw runtime_error("invalid probability");
            if((row&255)==0&&fabs(chance(g[i],1)-value)>1.e-10*value)
                throw runtime_error("directional mismatch");
            if(i==levels-1&&fabs(value*1.e13-reference.second)>1.e-10*reference.second)
                throw runtime_error("record probability mismatch");
            cout<<value<<(i==levels-1?'\n':' ');
            prev=value;
        }
    }
};
