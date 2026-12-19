"""Accumulate 16 blocks before running the eight-lane Fermat screen."""
def batching(s):
    def sub(a,b):
        nonlocal s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    sub('struct Work{int row, found','struct Work{long row; int found')
    sub('vector<uint8_t> strikes;','vector<uint8_t> strikes,snapshots;')
    sub('   jobs.clear();','   size_t before=jobs.size();')
    sub('jobs.push_back({i,','jobs.push_back({i+long(blk)*batch,')
    sub('   for(size_t i=0;i<jobs.size();i++) deep.mark(jobs[i].row,strikes.data()+i*deep.cells);','''   snapshots.resize(jobs.size()*sieve.planes);
   for(size_t i=before;i<jobs.size();i++){
     int index=jobs[i].row%batch;
     deep.mark(index,strikes.data()+i*deep.cells);
     for(int j=0;j<sieve.planes;j++)snapshots[i*sieve.planes+j]=sieve.data[gapplane::Stride*j+index];
   }''')
    sub('seen+=batch;tried+=jobs.size();','''seen+=batch;tried+=jobs.size()-before;
   if(blk%16 && blk+1!=blocks){B+=batch*A;continue;}''')
    sub('     int id=sieve.next(w.row,w.cursor[side],side?length:mid);','''     int id=-1;
     int &c=w.cursor[side];
     int end=side?length:mid;
     const auto *bits=snapshots.data()+(&w-jobs.data())*sieve.planes;
     while(c<end){
        int j=c/8;
        unsigned m=(~unsigned(bits[j])&255u)&(~0u<<(c%8));
        if(m){
           int x=8*j+__builtin_ctz(m);
           if(x<end){id=x; c=x+1;}
           break;
        }
        c=(j+1)*8;
     }''')
    sub('     center=B+w.row*A;', '     mpz_import(center.get_mpz_t(),words,-1,sizeof(U),0,0,w.center);')
    sub('first+long(blk)*batch+w.row', 'first+w.row')
    sub('   B+=batch*A;\n }', '   jobs.clear();\n   B+=batch*A;\n }')
    return s
