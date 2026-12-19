"""Join measured CPU times and expected hits for both run orders."""
from pathlib import Path
import csv

HERE=Path(__file__).resolve().parent
def table(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f,delimiter=' '))

def key(r):
    return r['wheel'],r['cut'],r['prefix']

def main():
    model = {(p,r['cut'],r['prefix']):r for p in ('137','331') for r in table(f'estimate{p}.txt')}
    cases = table('timings.txt')
    reverse = {key(r):r for r in table('timings-reverse.txt')}
    print('wheel cut prefix cpu_seconds screens modeled_retained42 modeled_retained30 modeled_per_s42 modeled_per_s30')
    for r in cases:
        wheel,cut,k = key(r)
        m = model[key(r)]
        other = reverse[key(r)]
        assert all(other[col]==r[col] for col in r if col!='cpu_seconds')
        assert m['selected']==r['selected']
        cpu = (float(r['cpu_seconds'])+float(other['cpu_seconds']))/2
        rates=[]
        retained=[]
        for col in ('score42','score30'):
            score = float(m[col])
            retained.append(score / float(model[wheel,cut,'0'][col]))
            rates.append(score/cpu)
        print(wheel,cut,k,f'{cpu:.6f}',r['tests'],*(f'{x:.7g}' for x in retained+rates))


if __name__=='__main__':
    main()
