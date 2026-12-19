"""Run next to r37_mark_radius.py, r37_stat.json, and compiled r36_lag2."""
from r37_mark_radius import *
import subprocess
def replaystat(data,exe):
    V,w,M=setup(20)
    d=10**14
    A,B=map(Q,data['AB']);assert A>0 and B>=0
    y=list(map(Q,data['y']));assert len(y)==len(M) and y[0]>0
    lines=[(Q(s),Q(b)) for s,b in data['lines']]
    def encode(xs):
        assert all((z*d).denominator==1 and abs(z)<50000 for z in xs)
        return ' '.join(str(int(z*d)) for z in xs)+'\n'
    assert all(s<=140*A for s,b in lines)
    raw=''.join(encode((A,B,s,b)) for s,b in lines)
    errors=subprocess.check_output([str(exe)],input=raw,text=True).split()
    assert len(errors)==len(lines) and all(int(e)==0 for e in errors)
    gap=sum(y)-(A+B+1)*Q(31,20)-Q(1,8)
    h={};F=C=L=Q(0)
    for v,law,(i,j,r) in zip(V,data['laws'],data['mix'],strict=True):
        mu=Q(10,v[0]);W=w[v]/mu**2
        t=Q(r);assert 0<=t<=1
        s,b=[(1-t)*u+t*u1 for u,u1 in zip(lines[i],lines[j])]
        slope=sum(row.get(v,0)*a for row,a in zip(M,y))
        gap+=W*b+2*min(0,W*mu*s-slope)
        h[v]=mass=Q(0)
        for word,p in law:
            p=Q(p);assert p>=0 and all(isinstance(c,int) and c>=0 for c in word)
            mass+=p
            for a,x in enumerate(word):
                z=p/len(word)
                h[v]+=z*x/mu
                F+=W*z*x*(x-1)
                C+=W*z*x*word[a-1]
                L+=8*W*z*x*(word[(a-2)%len(word)]-word[a-1])
        assert mass==1
    scale=min([Q(1),Q(31,20)/F,Q(31,20)/C,1/L,2/max(h.values())])
    assert L>0 and scale>0
    eps=max(abs(scale*sum(h[v]*x for v,x in row.items())-1) for row in M)
    low=gap/sum(map(abs,y))
    assert 0<low<=eps
    print('radius in 1e-10 units',floor(low*10**10),-floor(-eps*10**10),'T at .0005 in 1e-6 units',floor(10**6*20*(gap-sum(map(abs,y))/2000)/y[0]))
if __name__=='__main__':
    import sys
    replaystat(json.loads(Path(__file__).with_suffix('.json').read_text()),sys.argv[1])
