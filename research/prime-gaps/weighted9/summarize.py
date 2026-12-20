"""Aggregate the four matched timing passes, treating all repeats as the same windows."""
from study import HERE,table,output
import numpy as np
trial=table(HERE,'pilot')
rows=list(range(5,19))
def data(row,name):
    v=[x for x in trial if int(x['row'])==row and x['policy']==name]
    assert len(v)==4 and [int(x['pair']) for x in v]==[1,2,3,4]
    order=[int(x['order']) for x in v]
    assert order==([1,2,2,1] if ((row%2)==1)==(name=='original') else [2,1,1,2])
    for x in v:
        assert all(x[k]==v[0][k] for k in x if k not in ('order','cpu_s','pair'))
        assert int(x['first'])==16777217 and int(x['windows'])==262144
    return v
def charges(x):
    return (127829.5+sum(w*int(x[k]) for w,k in zip((2.4,4.3,12.4,126.),'entered pass32 pass65 selected'.split())))*1e-6
assert len(trial)==len(rows)*8
metrics={}
for name in ('original','weighted'):
    obs=[data(row,name) for row in rows]
    x=[v[0] for v in obs]
    costs=np.array([[float(t['cpu_s']) for t in v] for v in obs])
    mass=np.array([float(t['expected']) for t in x])
    price=np.array([charges(t) for t in x])
    metrics[name]=mass,costs,price
    if name=='original':
        output(*'policy windows entered pass32 pass65 selected added tests skipped stopped expected estimated_s mean_cpu_s rate merit gap row m'.split())
    top=max(x,key=lambda t:float(t['merit']))
    counts=[sum(int(t[k]) for t in x) for k in 'windows entered pass32 pass65 selected changed tests skipped stopped'.split()]
    duration=costs.mean(axis=1).sum()
    output(name,*counts,f'{mass.sum():.12g}',f'{price.sum():.9g}',f'{duration:.8f}',f'{mass.sum()/duration:.12g}',top['merit'],top['gap'],top['row'],top['multiplier'])
x,c,u=metrics['original']
y,d,v=metrics['weighted']
output('ratio','weighted_over_original')
def show(key,n):
    output(key,f'{n:.9f}')
def ratio(x,y,c,d):
    return (y.sum(axis=-1)*c.sum(axis=-1))/(x.sum(axis=-1)*d.sum(axis=-1))
show('mass',y.sum()/x.sum())
show('estimated_s',v.sum()/u.sum())
show('estimated_rate',ratio(x,y,u,v))
show('mean_cpu_s',d.sum()/c.sum())
show('rate',ratio(x,y,c.mean(axis=1),d.mean(axis=1)))
for j in range(4):
    show('rate_pass'+str(j+1),ratio(x,y,c[:,j],d[:,j]))
show('break_even_extra_s',c.sum()/4*(y.sum()/x.sum()-1))
show('actual_extra_s',(d.sum()-c.sum())/4)
# A row is a cluster of all timing repeats for this comparison.
sample=np.random.default_rng(593196).integers(0,len(rows),size=(50000,len(rows)))
for k,p,q in [('rate',c.mean(axis=1),d.mean(axis=1)),('estimated_rate',u,v)]:
    vals=ratio(x[sample],y[sample],p[sample],q[sample])
    lo,hi=np.quantile(vals,[.025,.975])
    show(k+'_p025',lo)
    show(k+'_p975',hi)
output('rates_improved',int(sum(y*c.mean(axis=1)>x*d.mean(axis=1))))
output('estimated_improved',int(sum(y*u>x*v)))
