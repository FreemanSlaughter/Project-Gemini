// Approximate a central gap's probability from the actual positions, in units of 1e-13.
struct Rank {
    struct Action { float scale, add; };
    struct Plane { Action left[256], right[256]; };
    vector<Plane> planes;
    vector<double> empty;
    Rank(int N,const mpz_class& A,const mpz_class& B,int blocks,
         const vector<int>& primes,const vector<int>& xs){
        double ln=log(B.get_d()+0.5*batch*blocks*A.get_d());
        int g=1+int(42.540184521013998*ln), H=N/2;
        if(N%2 || g<H || g>N) throw runtime_error("Rank requires an even N and N/2 <= g <= N");
        double in=1/ln,out=in;
        vector<bool> outside(2*g+1,true);
        for(int p:primes){
            in/=1.-1./p;
            if(p>wheel)continue;
            out/=1.-1./p;
            int rem=mpz_fdiv_ui(B.get_mpz_t(),p);
            for(int j=(g-H-rem+p)%p;j<=2*g;j+=p)outside[j]=false;
        }
        // lack[side][d] is the empty probability beyond that edge out to
        // opposite endpoint distance g-d, with d inside this window.
        vector<double> lack[2];
        for(int side:{0,1}){
            lack[side].assign(H+1,1.);
            for(int d=H-1;d>=0;d--){
                int t=g-d-1;
                bool possible=t>=H+(side==0) && outside[g+(side?t:-t)];
                lack[side][d]=lack[side][d+1]*(1.-out*possible);
            }
        }
        empty.resize(xs.size()+1,1e13);
        for(size_t i=1;i<empty.size();i++)empty[i]=empty[i-1]*(1.-in);
        planes.resize((xs.size()+7)/8);
        for(int j=0;j<int(planes.size());j++)for(int byte=0;byte<256;byte++){
            double scale[2]={1,1},add[2]={};
            for(int h=0;h<8;h++)if(!(byte>>h&1) && 8*j+h<int(xs.size())){
                int x=xs[8*j+h]-H, side=x>=0;
                scale[side]/=1.-in;
                add[side]=(add[side]+in*lack[side^1][abs(x)])/(1.-in);
            }
            planes[j].left[byte]={(float)scale[0],(float)add[0]};
            planes[j].right[byte]={(float)scale[1],(float)add[1]};
        }
    }
    double score(int row,int count,const gapplane::Sieve& sieve) const {
        float l=0,r=0;
        const auto *ptr=sieve.data.data()+row;
        for(const auto& p:planes){
            int b=*ptr;ptr+=gapplane::Stride;
            auto a=p.left[b],c=p.right[b];
            l=l*a.scale+a.add;
            r=r*c.scale+c.add;
        }
        return empty[count]*(1.+l+r);
    }
};
