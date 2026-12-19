"""Time early stopping and baseline over the same multiplier ranges."""
from pathlib import Path
import subprocess
import argparse

HERE = Path(__file__).resolve().parent
CASES = [
 (331,13900,1,2568339840,64,[(578,0),(578,30),(582,0),(582,30),(585,30)]),
 (137,4450,4,419200000,96,[(209,0),(209,9),(212,0),(212,9)]),
]
def trial(cmd,cwd):
    p=subprocess.run([str(x) for x in cmd],cwd=cwd,text=True,capture_output=True,check=True)
    final=p.stderr.splitlines()[-1].split()
    return (p.stdout,final[:8],float(final[8][:-1]),int(final[10]) if len(final)>9 and final[9]=='rejected' else 0)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=HERE.parent)
    parser.add_argument('--reverse',action='store_true')
    args=parser.parse_args()
    print('wheel width row start blocks cut prefix windows selected tests rejected cpu_seconds best')
    for p,width,row,start,blocks,tests in CASES:
        for cut,k in (reversed(tests) if args.reverse else tests):
            cmd=[HERE/f'early{p}',width,row,start,blocks,cut,k]
            out,last,t,r=trial(cmd,args.root/'pursuit')
            print(p,width,row,start,blocks,cut,k,last[0],last[2],last[4],r,t,last[6],flush=True)

if __name__=='__main__':main()
