// Exact conditional model when the target length is at least the sieve width.
struct Rank {
    vector<double> edge,empty;
    double C=0,p=0,f=0;
    int goal,k;
    Rank(int n,const mpz_class &A,const mpz_class &B,int blocks,int prefix,
         const vector<int>& primes,const Deep& deep,bool extended):k(prefix){
        double L=log(B.get_d()+0.5*batch*blocks*A.get_d());
        goal=1+int(42.540184521013998*L);
        if(goal<n || n%2 || n<2 || k<0 || k>64)
            throw runtime_error("requires even N<=goal, 0<=K<=64");
        vector<bool> left(goal+1,true),right(goal+1,true);
        p=1/L;
        double outside=p;
        for(int q:primes){
            p/=1-1./q;
            if(q>wheel) continue;
            outside/=1-1./q;
            int r=mpz_fdiv_ui(B.get_mpz_t(),q);
            for(int j=(r+q-1)%q;j<=goal;j+=q) left[j]=false;
            for(int j=(q-(r+n)%q)%q;j<=goal;j+=q) right[j]=false;
        }
        if(extended) for(auto &v:deep.primes)p/=1-1./v.q;
        f=1-p;
        vector<double> l(goal+1,1.),r(goal+1,1.);
        for(int i=0;i<goal;i++){
            l[i+1]=l[i]*(1-outside*left[i]);
            r[i+1]=r[i]*(1-outside*right[i]);
        }
        // Exterior endpoints -1-i and n+j. Their gap is n+1+i+j.
        int need=max(0,goal-n-1);
        C=l[need];
        for(int i=0;i<need;i++)C+=l[i]*outside*left[i]*r[need-i];
        edge.resize(n);
        for(int x=0;x<n;x++)
            edge[x]=x<n/2 ? r[x+goal-n] : l[goal-1-x];
        empty.assign(n+1,1.e13);
        for(int i=0;i<n;i++)empty[i+1]=empty[i]*f;
    }
    pair<int,double> score(int row,const gapplane::Sieve& sieve,const vector<int>& xs,
                   int mid,const Deep &deep,const uint8_t *mark) const{
        double both=C;
        int count=0;
        for(int side=0;side<2;side++){
            int j=side?mid:0,stop=side?int(xs.size()):mid,ordinal=0;
            double value=0;
            while(true){
                int id=sieve.next(row,j,stop);
                if(id<0)break;
                int x=xs[id];++ordinal;
                if(mark&&deep.hit(mark,x))continue;
                ++count;
                if(ordinal>k)value=(value+p*edge[x])/f;
            }
            if(ordinal<k) throw runtime_error("short side");
            both+=value;
        }
        return {count,empty[count]*both};
    }
};
