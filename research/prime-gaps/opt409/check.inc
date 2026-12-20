// Exhaust all possible translated offsets b + x for each tail prime.
int main(){
    mpz_class A=1,B=0;
    uint64_t primes_checked=0,positions=0,guard=0;
    for(int q=2;q<=16384;q++){
        bool prime=true;
        for(int t=2;t*t<=q;t++)if(q%t==0)prime=false;
        if(!prime)continue;
        if(q<=409){A*=q; continue;}
        int N=q+15200-1,length=N;
        vector<int> xs(N);
        vector<uint16_t> starts(N);
        iota(xs.begin(),xs.end(),0);
        // insertion point
        for(int j=0;j<length;j++){
            if(starts[j]>=q || (uint64_t(starts[j])*a+j)%q!=0)
                throw runtime_error("incorrect strike row");
            guard=max(guard,uint64_t(j)*q);
        }
        positions+=N;
        ++primes_checked;
    }
    cout<<"tail_primes translated_offsets bound\n";
    cout<<primes_checked<<' '<<positions<<' '<<guard<<'\n';
}
