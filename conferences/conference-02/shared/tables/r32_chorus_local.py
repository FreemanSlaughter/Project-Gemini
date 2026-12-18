"""Exact two-grid sensitivity. Run beside the files named in the note."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util,json,sys
assert __debug__
here=Path(__file__).resolve()
def data(name):return json.loads(here.with_name(name+'.json').read_text())
def read(d):
    a,b=d['num'],d['den']
    assert type(a)==type(b)==int and b>0
    return Q(a,b)
def main():
    spec=importlib.util.spec_from_file_location('weights',here.with_name('r32_chorus_weights.py'))
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    doc=data('r32_chorus_local')
    tr=data('r32_chorus_transport')
    shift=doc['shift']
    d=shift['D']
    l=shift['scale']
    z=shift['coeff']
    assert type(l)==type(d)==int and l>0 and d>0
    assert len(z)==len(w.x) and all(type(a)==int for a in z) and z[0]==0
    assert read(doc['error'])==w.e
    assert read(doc['slack'])==Q(1,d) and read(doc['radius'])==Q(1,200000000)
    scale=w.S*l*d
    x=[a*l*d+b*w.S for a,b in zip(w.x,z)]
    assert x[0]*w.e.denominator==w.e.numerator*scale
    tags=['32++-','34-++','38-++','40++-','40-++','34++-','34-+-','38++-','38-+-']
    assert tags[5:]==tr['order']
    near=[]
    R=190000000 if "--red-radius" in sys.argv else 200000000
    n=0
    for terms,c,p,k in w.rows():
        n+=1
        assert len(terms)<=7
        val=c*scale+w.value(x,terms)
        for t in ((1,-1) if p else (-1,)):
            slack=(x[0] if p else scale)-t*val
            assert slack>=0,(terms,slack)
            if R*slack>=274*scale:continue
            label=None
            if not p:label=9
            if not p and k:
                assert c==2 and len(terms)==3
                coords=[divmod(-i-1,2) for i in terms]
                assert [i+a for i,a in coords]==[k,128,192-k]
                name=str(k)+''.join('+-'[a] for i,a in coords)
                if name in tags:label=tags.index(name)
            near.append((terms,t,label,slack))
    print('vertices',n,'within reserve',len(near),flush=True)
    assert n==3796361 and {k for _,_,k,_ in near if k is not None}>=set(range(9))
    U=1000000
    charge=[U*int(k==9) for _,_,k,_ in near]
    def check(row,scores,h,norm,mul,den,block):
        L=row['scale']
        assert type(L)==int and L>0
        q=[0]*len(x)
        for j,v in row['items']:
            assert type(j)==type(v)==int and 0<=j<len(q) and q[j]==0 and 0<abs(v)<=3*norm*L
            q[j]=v
        assert -58829187*q[0]==h*L
        scores=scores+[0]
        for idx,(terms,t,k,slack) in enumerate(near):
            cost=0 if k is None else scores[k]
            loss=L*cost-t*w.value(q,terms)+(q[0] if k is None else 0)
            if loss>0:
                up=(loss*mul*U+den*L-1)//(den*L)
                block[idx]=max(block[idx],up)
    assert len(doc['basics'])==10
    for i,price in enumerate([1126690,8740,8740,3322,12062]):
        block=[0]*len(near)
        for j,sign in enumerate((1,-1)):
            scores=[0]*9
            scores[i]=sign
            if i in (1,2):scores[3+2*i]=scores[4+2*i]=sign
            if '--red' in sys.argv and i==4 and j==0:scores[4]+=1
            check(doc['basics'][2*i+j],scores,price*sign,1,1,1,block)
        charge=[a+b for a,b in zip(charge,block)]
    block=[0]*len(near)
    assert len(tr['facets'])==37
    for r in tr['facets']:
        a=r['normal']
        h=read(r['rhs'])
        b=max(map(abs,a))
        assert 3*h-8740*sum(a)>=b*(8741 if '--red-center' in sys.argv else 8740),'center gap overstated'
        assert h.denominator==1
        check(r['dual'],[0]*5+a,h,b,8*8740,3*int(h)-8740*sum(a),block)
    for (terms,t,k,slack),a,b in zip(near,charge,block):
        assert scale*(a+b)<=R*slack*U,('reserve exceeded',terms,a,b,slack)
    pts=[tuple(map(read,p['point'])) for p in tr['vertices']]
    assert len(pts)==95
    lo=min(p[1]+p[3] for p in pts)
    hi=max(p[1]+p[3] for p in pts)
    assert lo==0 and hi==14112
    if '--red-linear' in sys.argv:assert lo==hi,'opposite changes have unequal slopes'
    print('PASS 47 directions, radius',read(doc['radius']),'C range',lo,hi)
if __name__=='__main__':main()
