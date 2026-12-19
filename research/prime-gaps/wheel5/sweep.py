"""Sensitivity to changing sieve width on the old and new 331# patterns."""
import subprocess

def estimates(src, old, width, columns, n=4):
    data=subprocess.check_output(['./evaluate','42.541',src,str(width),str(old)],text=True)
    rows=[line.split() for line in data.splitlines()[1:n+1]]
    costs=sum(.58*int(row[1])/1030 + 313*float(row[columns+1]) for row in rows)
    hits=sum(float(row[columns+3]) for row in rows)
    return 1e6*hits/costs

if __name__=='__main__':
    print('width prior002 prior003 new002 new003')
    for width in sorted([13900]+list(range(8400,15201,400))):
        rates=[estimates(src,old,width,col)
               for src,old in [('previous.txt',13900),('cover/custom.12000.331',12000)]
               for col in (6,10)]
        print(width,*('%.8g'%v for v in rates))
