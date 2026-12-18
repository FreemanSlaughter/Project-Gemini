#include <bits/stdc++.h>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
using I=long long;
using H=__int128;
using W=uint64_t;
constexpr int n=95,N=n*n*n;
int t[n],u[N],w[N];
struct Row{
 int p,mx=0;
 vector<int8_t> c; I sq=0;
 Row(int q):p(q){
  vector<int> a(p,-1);a[0]=0;
  for(int j=1;j<p;j++)a[j*j%p]=1;
  W neg[n][61]={},nz[n][61]={};
  for(int i=0;i<n;i++){
   int count=0;
   for(int v:t)count+=(v-t[i])%p==0;
   mx=max(mx,count);
   for(int j=0;j<p;j++){
    int z=a[(t[i]+j)%p];W b=W(1)<<(j%64);
    if(z<0)neg[i][j/64]|=b;
    if(z)nz[i][j/64]|=b;
   }
  }
  int k=0;
  c.resize(n*(n+1)*(n+2)/6);
  for(int i=0;i<n;i++)for(int j=0;j<=i;j++)for(int h=0;h<=j;h++){
   int x=0;
   for(int l=0;l<(p+63)/64;l++){
    W m=nz[i][l]&nz[j][l]&nz[h][l];
    W y=neg[i][l]^neg[j][l]^neg[h][l];
    x+=__builtin_popcountll(m)-2*__builtin_popcountll(y&m);
   }
   assert(abs(x)<=125);
   c[k]=x;
   w[k]=(i==j&&j==h?1:i==j||j==h?3:6);sq+=x*x*w[k++];
  }
 }
};
I dot(int* a,int* b){
 I s=0;
 for(int j=0;j<n*n;j++)s+=a[j]*b[j];
 return s;
}
int main(int argc,char** argv){
 assert(argc==2); FILE* f=fopen(argv[1],"wb");assert(f);
 for(auto &x:t)assert(scanf("%d",&x)==1);
 vector<Row> rows;
 int cs=0,total=0,spectral=0,miss=0;
 I low=LLONG_MAX;
 for(int q=101;q<=2897;q+=2){
  bool ok=true;for(int j=3;j*j<=q;j+=2)if(q%j==0)ok=false;
  if(!ok)continue;
  Row y(q);
  for(auto& x:rows){
   int p=x.p;
   I B=n*(p-1)*(q-1);
   for(int i:t)for(int j:t)if(i!=j)B-=((i-j)%p?1:p-1)*((i-j)%q?1:q-1);
   I A=B/(3*p*q+n*(p+q));
   I L=(2*A-3)*B-A*A*(3*p*q+n*(p+q))-n*n*(p*x.mx+q*y.mx);
   assert(A>=2 && L>0);
   total++;
   if(H(L)*L>H(x.sq)*y.sq){cs++;continue;}
   I S=0;for(int k=0;k<(int)x.c.size();k++)S+=abs(x.c[k]*y.c[k])*w[k];
   if(L>S)continue;
   spectral++;
   int k=0;
   for(int i=0;i<n;i++)for(int j=0;j<=i;j++)for(int h=0;h<=j;h++){
    int v=x.c[k]*y.c[k];k++;
    u[i*n*n+j*n+h]=u[i*n*n+h*n+j]=u[h*n*n+i*n+j]=u[h*n*n+j*n+i]=u[j*n*n+i*n+h]=u[j*n*n+h*n+i]=v;
   }
   I M=0; I G[n][n]={};
   for(int i=0;i<n;i++){
    I a=0;
    for(int j=0;j<n;j++)a+=abs(G[i][j]=(i>j?G[j][i]:dot(u+n*n*i,u+n*n*j)));
    M=max(M,a);
   }
   if(H(L)*L<=H(N)*M){printf("miss %d %d L %lld S %lld M %lld\n",p,q,L,S,M);miss++; for(auto& row:G)for(auto entry:row)fwrite(&entry,sizeof(entry),1,f);}
   else {assert(H(L)*L<=LLONG_MAX);low=min(low,L*L-N*M);}
  }
  rows.push_back(move(y));
 }
 assert(fclose(f)==0);printf("%d cauchy\n",cs);
 printf("%d pairs %d spectral %d miss min %lld\n",total,spectral,miss,low);
}
