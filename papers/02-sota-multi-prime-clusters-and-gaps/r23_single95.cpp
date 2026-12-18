// One-prime cubic obstruction. Exact signed triple sums via primitive differences.
#include <bits/stdc++.h>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
using I=long long;
using W=uint64_t;
constexpr int n=95,N=n*n*n,D=259;
int t[n],id[D+1][D+1];
struct Tr { int i,j,k,g,ind; };
vector<Tr> ts;
vector<pair<int,int>> ab;
alignas(64) int16_t C[n][n*n];
alignas(64) W neg[D+1][6100];
inline int tr(const W* a,const W* b,int cnt){
 int z=0;
 for(int l=0;l<cnt;l++)z+=__builtin_popcountll(neg[0][l]^a[l]^b[l]);
 return z;
}
I dot(const int16_t* a,const int16_t* b){
 I s=0;
 for(int j=0;j<n*n;j+=1024){
  int v=0;
  for(int k=0;k<min(1024,n*n-j);k++)v+=a[j+k]*b[j+k];
  s+=v;
 }
 return s;
}
int main(int argc,char**argv){
 int lo=argc>=2?atoi(argv[1]):2898,hi=argc>=3?atoi(argv[2]):384400;
 assert(lo>D&&hi<=384400);
 int last=-1;
 for(int &x:t){assert(scanf("%d",&x)==1&&x%2==0);x/=2;assert(x>last&&x<=D);last=x;}
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
  int a=t[j]-t[i],b=t[k]-t[i],g=gcd(a,b);
  a/=g;b/=g;
  if(!id[a][b]){ab.emplace_back(a,b);id[a][b]=ab.size();}
  ts.push_back({i,j,k,g,id[a][b]-1});
 }
 vector<int> val(ab.size());
 int count=0,gram=0,miss=0;
 I low=LLONG_MAX;
 for(int q=lo;q<=hi;q++){
  bool prime=true;for(int d=2;d*d<=q;d++)if(q%d==0)prime=false;
  if(!prime)continue;
  count++;
  vector<int> s(q,-1);s[0]=1;
  for(I j=1;j<q;j++)s[j*j%q]=1;
  int cnt=(q+63)/64;
  vector<W> bits(cnt+6);
  for(int k=0;k<q+D;k++)if(s[k%q]<0)bits[k/64]|=W(1)<<(k%64);
  for(int i=0;i<=D;i++){
   int m=i%64;
   const W* x=bits.data()+i/64;
   if(!m)copy(x,x+cnt,neg[i]);
   else for(int l=0;l<cnt;l++)neg[i][l]=(x[l]>>m)|(x[l+1]<<(64-m));
   neg[i][cnt-1]&=(W(1)<<(q%64))-1;
  }
  for(int j=0;j<(int)ab.size();j++){
   auto [a,b]=ab[j];
   int v=q-2*tr(neg[a],neg[b],cnt)-s[a]*s[b]-s[q-a]*s[b-a]-s[q-b]*s[q+a-b];
   assert(v*v<=4*q);
   val[j]=v;
  }
  I S=3*n*(n-1);
  for(auto x:ts)S+=6*abs(val[x.ind]);
  I L=61LL*(n*q-n*n)-3LL*32*32*q-n*36*36;
  assert(L>0);
  if(L>S)continue;
  gram++;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j)
   C[i][i*n+j]=C[i][j*n+i]=C[j][i*n+i]=-s[(t[j]-t[i]+q)%q];
  for(auto [i,j,k,g,ind]:ts){
   int v=val[ind]*s[g];
   C[i][j*n+k]=C[i][k*n+j]=C[j][i*n+k]=C[j][k*n+i]=C[k][i*n+j]=C[k][j*n+i]=v;
  }
  I row[n]={};
  for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
   I z=abs(dot(C[i],C[j]));
   row[i]+=z;if(i!=j)row[j]+=z;
  }
  I M=*max_element(row,row+n);
  if(__int128(L)*L<=__int128(N)*M){miss++;printf("miss %d L %lld S %lld M %lld\n",q,L,S,M);}
  else low=min(low,L*L-N*M);
 }
 printf("primitive %zu primes %d gram %d miss %d minimum %lld\n",ab.size(),count,gram,miss,low);
}
