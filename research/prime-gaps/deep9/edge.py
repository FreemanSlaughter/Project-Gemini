"""Measure the selective strategy against four stages, twice in opposite orders."""
from profile5 import parse,run
if __name__=='__main__':
    opt=parse()
    print('row pass order policy selected extra_marked tests skips early cpu_s')
    for i in range(13,19):
        for rep in (1,2):
            for j in (1,2):
                edge=(i+rep+j)%2==0
                t,data=run(opt,i,4194305,16,0,0,exe=(opt.exe if edge else opt.base))
                print(i,rep,j,'edge' if edge else 'base',t[2],t[20] if edge else 0,t[4],t[12],t[10],t[8][:-1],flush=True)
