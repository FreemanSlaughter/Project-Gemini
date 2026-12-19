// Conditional model over measured sieve survivors.
// Prefix mass removed by stopping early is computed explicitly on both sides.
struct Profile {
 static constexpr int maxk=64;
#ifdef INCLUDE24
 static constexpr int targets=3;
#else
 static constexpr int targets=2;
#endif
 struct Stat {
   long n=0;
   double totals[targets][maxk+1]={};
 };
 map<int, Stat> columns;
 int gap[targets], N;
 vector<int> extra[2],d[2];
 vector<double> q[2];
 double inside=1, outside=1;
 int K;
 Profile(int n, const mpz_class& A,const mpz_class& B,int blocks,const vector<int>& primes) : N(n){
   if(N%2 || N>50000) throw runtime_error("even length required");
   K=wheel>=331?64:25;
   double ln=log(B.get_d()+0.5*batch*blocks*A.get_d());
   gap[0]=1+int(42.540184521013998*ln);
   gap[1]=1+int(30.188030432268305*ln);
#ifdef INCLUDE24
   gap[2]=1+int(24*ln);
#endif
   int radius=max(gap[0],N/2);
   vector<char> valid(2*radius+1,1);
   for(int p:primes){
     inside/=1-1./p;
     if(p>wheel)continue;
     outside/=1-1./p;
     long rem=mpz_fdiv_ui(B.get_mpz_t(),p);
     for(int i=(radius-N/2-rem+p)%p;i<=2*radius;i+=p)valid[i]=0;
   }
   inside/=ln; outside/=ln;
   for(int i=N/2;i<=radius;i++){
     if(i>N/2&&valid[radius-i])extra[0].push_back(i);
     if(valid[radius+i])extra[1].push_back(i);
   }
   cerr<<"ln "<<setprecision(12)<<ln<<" inside "<<inside<<" outside "<<outside
       <<" thresholds "<<gap[0]<<' '<<gap[1]<<endl;
 }
 void add(int row,int count,const gapplane::Sieve& sieve,const vector<int>& xs,int mid){
   int stop[2]={mid,int(xs.size())},s[2]={};
   int total=0;
   for(int side=0;side<2;side++){
     auto& a=d[side];auto& z=q[side];
     a.clear();z.clear();z.push_back(1.0);
     int cursor=side?mid:0;
     while(true){
       int j=sieve.next(row,cursor,stop[side]);
       if(j<0)break;
       a.push_back(abs(xs[j]-N/2));z.push_back(z.back()*(1-inside));
     }
     s[side]=a.size(); total+=s[side];
     if(s[side]<K) throw runtime_error("Insufficient central survivors");
     for(int x:extra[side]){a.push_back(x);z.push_back(z.back()*(1-outside));}
   }
   if(total!=count)throw runtime_error("Count disagrees");
   auto& col=columns[count];col.n++;
   for(int t=0;t<targets;t++){
     const int g=gap[t];
     if(d[0][K-1]+d[1][K-1]>=g)throw runtime_error("Prefix losses can overlap");
     double lost[maxk]={},both=0;
     for(int side:{0,1}){
       int h=d[1-side].size();
       int i=0;
       double value=0;
       for(;i<int(d[side].size())&&d[side][i]<g;i++){
         while(h>0&&d[1-side][h-1]+d[side][i]>=g)h--;
         double mass=q[side][i]*(i<s[side]?inside:outside)*q[1-side][h];
         value+=mass;
         if(i<K)lost[i]+=mass;
       }
       value+=q[side][i];
       if(side==0)both=value;
       else if(abs(both-value)>both*1e-10)throw runtime_error("Directional probability mismatch");
     }
     for(int k=0;k<=K;k++){
       col.totals[t][k]+=both;
       if(k<K)both-=lost[k];
     }
   }
 }
 void show() const{
   cout<<"cut prefix selected tests_model score42 score30"<<(targets==3?" score24":"")<<"\n"<<setprecision(12);
   Stat acc;
   for(const auto& [c,v]:columns){
     acc.n+=v.n;
     for(int k=0;k<=K;k++){
       for(int t=0;t<targets;t++)acc.totals[t][k]+=v.totals[t][k];
       double tests=acc.n*(1.+pow(1-inside,2*k))/inside;
       cout<<c<<' '<<k<<' '<<acc.n<<' '<<tests;
       for(int t=0;t<targets;t++)cout<<' '<<acc.totals[t][k];
       cout<<'\n';
     }
   }
 }
};
