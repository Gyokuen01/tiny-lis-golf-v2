from bisect import*
import glob
f=glob.glob('/input/*')[0]
i=map(int,open(f).read().split())
w=open('/output/%sout'%f[7:-2],'w')
for _ in' '*next(i):
 d=[]
 for _ in' '*next(i):j=bisect_left(d,x:=next(i));d[j:j+1]=x,
 print(len(d),file=w)