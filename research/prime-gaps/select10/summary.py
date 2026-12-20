"""Measure held-out performance of pilot-based rankings against all eligible rows."""
from plan import *
from statistics import correlation
def load():
    trained=table(HERE/'plan.tsv')
    fresh=table(HERE/'search.tsv')
    data={}
    for p,r in zip(trained,fresh,strict=True):
        assert p['row']==r['row']
        i=int(r['row'])
        assert N>=int(r['entered'])>=int(r['pass32'])>=int(r['pass65'])>=int(r['selected'])>=int(r['early'])
        assert (float(r['merit'])==0 and r['multiplier']=='0') or START<=int(r['multiplier'])<START+N
        assert int(r['gap'])%2==0 and float(r['seconds'])>0 and float(r['mass'])>0
        data[i]=(p,r)
    assert set(data)==set(range(17,129))
    return data

def arms(data):
    yield 'all',sorted(data)
    for field in ('original','mass','rate','adjusted'):
        yield field,sorted(data,key=lambda i:(-float(data[i][0][field]),i))[:28]

def totals(data,rows):
    mass=math.fsum(float(data[i][1]['mass']) for i in rows)
    seconds=math.fsum(float(data[i][1]['seconds']) for i in rows)
    fixed=math.fsum(cost(data[i][1],N) for i in rows)
    return (mass,seconds,mass/seconds,mass/fixed)

def rank(x):
    y=sorted(x)
    return [(y.index(t)+1+y.count(t)/2-0.5) for t in x]

def summary(data):
    sources=sorted({p['source'] for p,r in data.values()})
    emit=write()
    emit('method patterns windows mass seconds rate gain_pct adjusted_gain_pct low_omit_pct high_omit_pct rank_correlation best_row best_m gap merit'.split())
    base=totals(data,data)
    for label,rows in arms(data):
        best=max((float(data[i][1]['merit']),i) for i in rows)[1]
        leader=data[best][1]
        def exclude(group,s):return [i for i in group if data[i][0]['source']!=s]
        ratios=[totals(data,exclude(rows,s))[2]/totals(data,exclude(data,s))[2] for s in sources]
        x,y,z,w=totals(data,rows)
        rho='-'
        if label!='all':
            ordered=rank([float(p[label]) for p,r in data.values()])
            new=rank([float(r['mass'])/float(r['seconds']) for p,r in data.values()])
            rho=f'{correlation(ordered,new):.6f}'
        emit([label,len(rows),len(rows)*N,f'{x:.12g}',f'{y:.6f}',f'{z:.12g}',
              *(f'{100*(ratio-1):.6f}' for ratio in (z/base[2],w/base[3],min(ratios),max(ratios))),
              rho,best,leader['multiplier'],leader['gap'],leader['merit']])
if __name__=='__main__':summary(load())
