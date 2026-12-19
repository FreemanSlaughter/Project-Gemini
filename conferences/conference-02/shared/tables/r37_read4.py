"""Use beside r36_lag_exact.json, r37_allan.json, r37_stat.json, r37_mark_radius.py."""
from r37_mark_radius import *
def read(name):
    data=json.loads(Path(__file__).with_name(name+'.json').read_text())
    if name=='r37_stat':
        return {v:[(x,Q(p)) for x,p in row] for v,row in zip(setup(20)[0],data['laws'],strict=True)}
    if isinstance(data,dict):data=data['rows']
    return {tuple(v):[(x,Q(*p)) for x,p in row] for v,*rest,row in data}
def totals(law):
    z=[Q(0)]*6
    for word,p in law:
        m=len(word)
        for i in range(m):
            a,b,c,d=[word[(i+j)%m] for j in range(4)]
            D=a+b-c-d
            for j,x in enumerate((a,a*(a-1),a*b,4*(a-d)*(b-c),D**2,D**2//4)):
                z[j]+=p*x/m
    return z
def compare(name):
    V,w,M=setup(20)
    raw={v:totals(law) for v,law in read(name).items()}
    W={v:w[v]*Q(v[0],10)**2 for v in V}
    four=[(j,20-j) for j in range(6,10)]
    def avg(rows):return [sum(W[v]*raw[v][j] for v in rows) for j in range(6)]
    m,F,C,S,_,_=avg(V)
    k=min(Q(1),Q(31,20)/F,Q(31,20)/C,2/max(raw[v][0]*v[0]/10 for v in V))
    if name=='r37_stat':k=min(k,-1/S)
    print(name,'scale',k,'S all',float(S*k))
    for v in four:
        print(v,*[float(x*k) for x in raw[v][3:]])
    print('four weighted',*[float(x*k/sum(W[v] for v in four)) for x in avg(four)[3:]])
if __name__=='__main__':
    for name in ['r36_lag_exact','r37_allan','r37_stat']:compare(name)
