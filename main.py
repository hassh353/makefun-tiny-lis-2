from bisect import*
import sys,os,glob
def s(t):
 d=iter(map(int,t.split()));o=[]
 for _ in[0]*next(d,0):
  b=[]
  for _ in[0]*next(d):x=next(d);j=bisect_left(b,x);b[j:j+1]=[x]
  o+=str(len(b)),
 return'\n'.join(o)+'\n'if o else''
t=sys.stdin and sys.stdin.read()or''
if t.strip():print(s(t),end='')
else:
 os.makedirs('/output',exist_ok=1)
 for f in glob.glob('/input/*.in'):open('/output/'+os.path.basename(f)[:-3]+'.out','w').write(s(open(f).read()))
